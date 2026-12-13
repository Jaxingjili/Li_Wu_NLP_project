"""Verify frozen requests and join original and new model outputs."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

from risk_disclosure import rewrites
from risk_disclosure.azure_rewrites import load_bundle

ROOT = Path(__file__).resolve().parent


def merge(baseline, original_results, additions, engine, output):
    all_requests, config = load_bundle(ROOT / "generation")
    old_requests, old_config = load_bundle(baseline / "generation")
    new_requests, new_config = load_bundle(ROOT / "additions/generation")
    if all_requests != old_requests + new_requests:
        raise ValueError("Original and expansion requests do not reproduce the complete input")
    combined = {}
    tokens = Counter()
    signature = None
    for part, requests, model_config in ((original_results, old_requests, old_config), (additions, new_requests, new_config)):
        is_new = part == additions
        seen = set()
        expected = {rewrites.request_key(r): rewrites.request_digest(r) for r in requests}
        for row in rewrites.read_jsonl(part):
            key = rewrites.request_key(row)
            if key in seen or key in combined or row["request_sha256"] != expected.get(key):
                raise ValueError(f"{part}: mismatch for {key}")
            if row["status"] != "ok" or not row["generated_text"].strip() or row["split"] != "test":
                raise ValueError(f"{part}: missing response {key}")
            if engine == "azure":
                if row["azure_model"] not in (config["azure"]["deployment"], config["azure"]["model_id"]):
                    raise ValueError(f"Unexpected deployment for {key}")
                if is_new:
                    tokens.update({field: row["usage"][field] for field in ("input_tokens", "output_tokens")})
            else:
                settings = row["run_config"]
                if (settings["model"] != "Qwen/Qwen3.8-27B"
                        or settings["model_revision"] != "37561816e66b5b9153b1b64c10968c18c1e6f4a0"
                        or settings["requests_sha256"] != model_config["requests_sha256"]
                        or settings["dtype"] != "bfloat16" or settings["enable_thinking"] is not False
                        or settings["decoding"] != "greedy" or settings["max_new_tokens"] != 512):
                    raise ValueError(f"Unexpected Qwen checkpoint or inference policy for {key}")
                if is_new:
                    current = {k: v for k, v in settings.items() if k != "requests_sha256"}
                    signature = current if signature is None else signature
                    if signature != current:
                        raise ValueError("Expanded Qwen results mix different inference settings")
                    tokens.update({field: row[field] for field in ("input_tokens", "output_tokens")})
            seen.add(key)
            combined[key] = row
        if seen != set(expected):
            raise ValueError(f"{part}: {len(seen)}/{len(expected)} requests completed")
    output.mkdir(parents=True, exist_ok=True)
    results = output / "results.jsonl"
    rewrites.save_results(results, all_requests, combined)
    ref = re.compile(r"\s+")
    copies = Counter()
    for row in combined.values():
        if row["condition"] == "H" and ref.sub(" ", row["generated_text"]).strip() == rewrites.REFERENCE:
            copies["additions" if int(row["passage_id"][2:4]) >= 18 else "original"] += 1
    summary = {"engine": engine, "original_requests": 192, "new_requests": 576, "total": len(combined),
               "results_sha256": sha256(results.read_bytes()).hexdigest(), "new_token_usage": dict(tokens),
               "verbatim_h_reference_copies": dict(copies), "qwen_run_config": signature}
    (output / "run_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("engine", choices=("azure", "qwen"))
    parser.add_argument("--baseline", required=True, type=Path)
    parser.add_argument("--original-results", type=Path)
    parser.add_argument("--new-results", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    merge(args.baseline, args.original_results or args.baseline / "generation/results.jsonl",
          args.new_results, args.engine, args.output)
