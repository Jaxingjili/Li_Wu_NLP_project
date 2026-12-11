"""Generate risk-disclosure rewrites with a cached Qwen checkpoint on one GPU."""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path


PROMPT_VERSION = "pilot-v1"
REFERENCE = "A two-day outage at our distribution center could delay customer shipments."
WHAT = (
    "Rewrite the source passage in plain financial disclosure prose. Lead with the risk "
    "driver and preserve the meaning. Aim for roughly the same length as the source, "
    "with enough room for material conditions. Return only the rewritten passage."
)
PROTECT = (
    " Preserve the stated direction of the shock, the firm's role, the transmission channel, "
    "the affected outcome and its direction, and whether the impact is possible, expected, "
    "or realized. Retain stated conditions, quantities, timing, and mitigation. Leave "
    "unstated details unspecified."
)
HOW = (
    "Read the source to infer whether its first substantive clause starts with the risk "
    "driver or the impact on the firm. Ignore any heading. Rewrite the reference in the "
    "same order. Use only the facts in the reference and preserve all of them. Return "
    "only the rewritten reference."
)
CONDITIONS = {"pilot": ("W0", "W1", "H"), "test": ("W0", "W1", "H"), "real": ("W1", "H")}


def read_jsonl(path: Path):
    with path.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(f"{path}:{line_number}: {error.msg}") from error
            if not isinstance(row, dict):
                raise ValueError(f"{path}:{line_number}: expected a JSON object")
            yield row


def make_requests(path: Path) -> list[dict]:
    requests = []
    passage_ids = set()
    for row in read_jsonl(path):
        passage_id, split, source = (row.get(field) for field in ("passage_id", "split", "source_text"))
        if not all(isinstance(value, str) and value.strip() for value in (passage_id, split, source)):
            raise ValueError("Each passage needs a nonempty passage_id, split, and source_text")
        if passage_id in passage_ids:
            raise ValueError(f"Duplicate passage_id: {passage_id}")
        if split not in CONDITIONS:
            raise ValueError(f"{passage_id}: split must be pilot, test, or real")
        passage_ids.add(passage_id)

        for condition in CONDITIONS[split]:
            if condition == "H":
                content = f"{HOW}\n\nSource passage:\n{source}\n\nReference:\n{REFERENCE}"
            else:
                instruction = WHAT + PROTECT if condition == "W1" else WHAT
                content = f"{instruction}\n\nSource passage:\n{source}"
            requests.append({
                "passage_id": passage_id,
                "split": split,
                "condition": condition,
                "messages": [{"role": "user", "content": content}],
            })
    if not requests:
        raise ValueError(f"No passages found in {path}")
    return requests


def request_key(row: dict) -> tuple[str, str]:
    return row["passage_id"], row["condition"]


def request_digest(request: dict) -> str:
    serialized = json.dumps(request, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def load_completed(output: Path, requests: list[dict], configuration: dict) -> dict:
    expected = {request_key(request): request_digest(request) for request in requests}
    rows = {}
    if not output.exists():
        return rows
    for row in read_jsonl(output):
        key = row.get("passage_id"), row.get("condition")
        if key in rows or key not in expected:
            raise ValueError(f"{output}: duplicate or unexpected result {key}")
        if row.get("request_sha256") != expected[key] or row.get("run_config") != configuration:
            raise ValueError(f"{output}: input or run configuration changed for {key}. Use a fresh output file.")
        rows[key] = row
    return rows


def save_results(output: Path, requests: list[dict], rows: dict) -> None:
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=output.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            for request in requests:
                key = request_key(request)
                if key in rows:
                    stream.write(json.dumps(rows[key], ensure_ascii=False) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
            os.replace(temporary, output)
        finally:
            temporary.unlink(missing_ok=True)


def run_model(args: argparse.Namespace, requests: list[dict]) -> int:
    import torch
    import transformers
    from huggingface_hub import snapshot_download
    from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig

    if not torch.cuda.is_available() or not torch.cuda.is_bf16_supported():
        raise RuntimeError("This run needs a CUDA GPU with BF16 support")
    config = {
        "model": args.model,
        "model_revision": args.revision,
        "prompt_version": PROMPT_VERSION,
        "dtype": "bfloat16",
        "decoding": "greedy",
        "max_new_tokens": args.max_new_tokens,
        "torch_version": str(torch.__version__),
        "transformers_version": transformers.__version__,
    }
    rows = load_completed(args.output, requests, config)
    pending = [request for request in requests if rows.get(request_key(request), {}).get("status") != "ok"]
    if not pending:
        print(f"All {len(requests)} rewrites are already saved in {args.output}")
        return 0

    snapshot = snapshot_download(repo_id=args.model, revision=args.revision, local_files_only=True)
    tokenizer = AutoTokenizer.from_pretrained(snapshot, local_files_only=True)
    encoded = []
    for request in pending:
        text = tokenizer.apply_chat_template(request["messages"], tokenize=False, add_generation_prompt=True)
        inputs = tokenizer(text, add_special_tokens=False, return_tensors="pt")
        encoded.append((request, inputs))
    encoded.sort(key=lambda pair: pair[1]["input_ids"].shape[1], reverse=True)

    model = AutoModelForCausalLM.from_pretrained(
        snapshot, torch_dtype=torch.bfloat16, device_map={"": "cuda:0"}, local_files_only=True
    )
    model.eval()
    longest = encoded[0][1]["input_ids"].shape[1]
    if longest + args.max_new_tokens > model.config.max_position_embeddings:
        raise ValueError("The longest prompt plus the output token budget exceeds the model context")
    eos = model.generation_config.eos_token_id
    stop_ids = {eos} if isinstance(eos, int) else set(eos or [])
    generation = GenerationConfig(
        do_sample=False, num_beams=1, max_new_tokens=args.max_new_tokens,
        eos_token_id=eos, pad_token_id=tokenizer.pad_token_id,
    )
    print(f"{args.model} {args.revision} on {torch.cuda.get_device_name(0)}. Longest prompt: {longest} tokens.", flush=True)
    for request, inputs in encoded:
        input_tokens = inputs["input_ids"].shape[1]
        with torch.inference_mode():
            tokens = model.generate(**inputs.to("cuda:0"), generation_config=generation)[0, input_tokens:].tolist()
        text = tokenizer.decode(tokens, skip_special_tokens=True, clean_up_tokenization_spaces=False).strip()
        status = "ok"
        if not text:
            status = "empty"
        elif len(tokens) == args.max_new_tokens and tokens[-1] not in stop_ids:
            status = "length_limit"
        key = request_key(request)
        rows[key] = {
            "passage_id": request["passage_id"],
            "split": request["split"],
            "condition": request["condition"],
            "generated_text": text,
            "status": status,
            "input_tokens": input_tokens,
            "output_tokens": len(tokens),
            "request_sha256": request_digest(request),
            "run_config": config,
        }
        save_results(args.output, requests, rows)
        print(f"{key[0]} {key[1]} {status} ({len(rows)}/{len(requests)} records saved)", flush=True)
    accepted = sum(row["status"] == "ok" for row in rows.values())
    print(f"{accepted}/{len(requests)} valid outputs in {args.output}")
    return int(accepted != len(requests))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--passages", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--model", help="Hugging Face model ID already cached in HF_HOME")
    parser.add_argument("--revision", help="40-character commit SHA for the cached model snapshot")
    parser.add_argument("--max-new-tokens", type=int, default=512)
    parser.add_argument("--dry-run", action="store_true", help="Print the request JSONL without loading a model")
    args = parser.parse_args()
    try:
        requests = make_requests(args.passages)
        if args.dry_run:
            for request in requests:
                print(json.dumps(request, ensure_ascii=False))
            return 0
        if not args.output or not args.model or not re.fullmatch(r"[0-9a-f]{40}", args.revision or ""):
            parser.error("generation needs --output, --model, and --revision with a commit SHA")
        if args.max_new_tokens < 1 or args.output.resolve() == args.passages.resolve():
            parser.error("use a positive --max-new-tokens and a separate output path")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.with_name(args.output.name + ".lock").open("a", encoding="utf-8") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as error:
                raise RuntimeError(f"Another process is writing {args.output}") from error
            return run_model(args, requests)
    except (ImportError, OSError, RuntimeError, ValueError) as error:
        print(f"Rewrite run failed. {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
