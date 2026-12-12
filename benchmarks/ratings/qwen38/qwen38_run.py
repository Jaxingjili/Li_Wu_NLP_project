"""Generate the frozen S&P Ratings requests with Qwen3.8 on Torch."""

import argparse
import fcntl
import json
from pathlib import Path

from risk_disclosure.azure_rewrites import load_bundle
from risk_disclosure.rewrites import load_completed, request_digest, request_key, save_results


MODEL = "Qwen/Qwen3.8-27B"
REVISION = "37561816e66b5b9153b1b64c10968c18c1e6f4a0"
OUTPUT_LIMIT = 512
PILOT_PREFIX = "RG02-"


def freeze_inputs():
    return load_bundle(Path(__file__).resolve().parent / "ratings/generation")


def prepare():
    from huggingface_hub import snapshot_download
    from transformers import AutoTokenizer

    snapshot = snapshot_download(
        MODEL, revision=REVISION, max_workers=4,
        allow_patterns=["*.json", "*.jinja", "*.txt", "*.safetensors"],
    )
    tokenizer = AutoTokenizer.from_pretrained(snapshot, local_files_only=True, trust_remote_code=False)
    requests, _ = freeze_inputs()
    for request in requests[:12]:
        rendered = tokenizer.apply_chat_template(
            request["messages"], tokenize=False, add_generation_prompt=True, enable_thinking=False,
        )
        if not rendered.rstrip().endswith("</think>"):
            raise ValueError("Qwen chat template did not close the thinking block before generation.")
    print(f"Verified non-thinking template and pinned snapshot: {snapshot}", flush=True)


def generate(output, pilot_only, batch_size, device):
    import torch
    import transformers
    from huggingface_hub import snapshot_download
    from transformers import AutoTokenizer, GenerationConfig, Qwen3_5ForConditionalGeneration

    requests, frozen = freeze_inputs()
    selected = [r for r in requests if not pilot_only or r["passage_id"].startswith(PILOT_PREFIX)]
    if device == "cuda":
        if not torch.cuda.is_available() or not torch.cuda.is_bf16_supported():
            raise RuntimeError("A BF16-capable CUDA GPU is required.")
        target = "cuda:0"
        hardware = {"gpu": torch.cuda.get_device_name(0)}
    else:
        target = "cpu"
        hardware = {"device": "cpu", "cpu_threads": torch.get_num_threads(),
                    "cpu_capability": torch.backends.cpu.get_cpu_capability()}
    config = {
        "model": MODEL,
        "model_revision": REVISION,
        "prompt_version": frozen["prompt_version"],
        "requests_sha256": frozen["requests_sha256"],
        "enable_thinking": False,
        "dtype": "bfloat16",
        "decoding": "greedy",
        "batch_size": batch_size,
        "max_new_tokens": OUTPUT_LIMIT,
        **hardware,
        "torch_version": str(torch.__version__),
        "transformers_version": transformers.__version__,
    }
    rows = load_completed(output, requests, config)
    pending = [r for r in selected if rows.get(request_key(r), {}).get("status") != "ok"]
    if not pending:
        return

    snapshot = snapshot_download(MODEL, revision=REVISION, local_files_only=True)
    tokenizer = AutoTokenizer.from_pretrained(
        snapshot, local_files_only=True, trust_remote_code=False, padding_side="left",
    )
    print(f"Loading {MODEL} on {target} (BF16)", flush=True)
    model = Qwen3_5ForConditionalGeneration.from_pretrained(
        snapshot, local_files_only=True, trust_remote_code=False,
        dtype=torch.bfloat16, device_map={"": target},
    ).eval()
    eos = model.generation_config.eos_token_id
    stop_ids = {eos} if isinstance(eos, int) else set(eos or [])
    generation = GenerationConfig(
        do_sample=False, num_beams=1, max_new_tokens=OUTPUT_LIMIT,
        eos_token_id=eos, pad_token_id=tokenizer.pad_token_id,
    )
    print(json.dumps(config), flush=True)

    for start in range(0, len(pending), batch_size):
        batch = pending[start:start + batch_size]
        prompts = [
            tokenizer.apply_chat_template(
                r["messages"], tokenize=False, add_generation_prompt=True, enable_thinking=False,
            )
            for r in batch
        ]
        inputs = tokenizer(prompts, padding=True, add_special_tokens=False, return_tensors="pt").to(target)
        input_lengths = inputs["attention_mask"].sum(dim=1).tolist()
        width = inputs["input_ids"].shape[1]
        with torch.inference_mode():
            completions = model.generate(**inputs, generation_config=generation)[:, width:].tolist()
        for request, length, tokens in zip(batch, input_lengths, completions, strict=True):
            stop = next((index for index, token in enumerate(tokens) if token in stop_ids), None)
            content = tokens if stop is None else tokens[:stop]
            raw = tokenizer.decode(content, skip_special_tokens=False)
            text = tokenizer.decode(content, skip_special_tokens=True, clean_up_tokenization_spaces=False).strip()
            status = "ok"
            if not text:
                status = "empty"
            elif stop is None and len(tokens) >= OUTPUT_LIMIT:
                status = "length_limit"
            elif any(marker in raw for marker in ("<think>", "</think>", "<|im_start|>")):
                status = "unexpected_control_markup"
            rows[request_key(request)] = {
                "passage_id": request["passage_id"],
                "split": request["split"],
                "condition": request["condition"],
                "generated_text": text,
                "status": status,
                "input_tokens": length,
                "output_tokens": len(tokens) if stop is None else stop + 1,
                "request_sha256": request_digest(request),
                "run_config": config,
            }
        save_results(output, requests, rows)
        print(f"{len(rows)}/{len(requests)} rows saved", flush=True)
    failed = [request_key(r) for r in selected if rows[request_key(r)]["status"] != "ok"]
    if failed:
        raise RuntimeError(f"{len(failed)} invalid outputs: {failed}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("verify", "prepare", "pilot", "full"))
    parser.add_argument("--output", type=Path, default=Path("results.jsonl"))
    parser.add_argument("--batch-size", type=int, default=4)
    parser.add_argument("--device", choices=("cuda", "cpu"), default="cuda")
    args = parser.parse_args()
    if args.batch_size < 1:
        parser.error("batch size must be positive")
    if args.phase == "verify":
        requests, frozen = freeze_inputs()
        print(f"{len(requests)} verified, frozen request SHA-256 {frozen['requests_sha256']}")
    elif args.phase == "prepare":
        prepare()
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.with_suffix(".lock").open("a", encoding="utf-8") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            generate(args.output, args.phase == "pilot", args.batch_size, args.device)


if __name__ == "__main__":
    main()
