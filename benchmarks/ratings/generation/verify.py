"""Verify frozen generation requests and optional Azure results locally."""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from risk_disclosure import rewrites


BUNDLE = Path(__file__).resolve().parent
BENCHMARK = BUNDLE.parent
CONDITIONS = ("W0", "W1", "H")


def check(ok, message):
    if not ok:
        raise ValueError(message)


def verify_results(path, requests, azure):
    rows = list(rewrites.read_jsonl(path))
    expected = {rewrites.request_key(request): request for request in requests}
    fields = {"passage_id", "split", "condition", "status", "generated_text",
              "azure_model", "usage", "request_sha256"}
    models = {azure["deployment"], azure["model_id"]}
    check(Counter(rewrites.request_key(row) for row in rows) == Counter(expected.keys()),
          "Results must match every frozen request exactly once")
    for row in rows:
        key = rewrites.request_key(row)
        request = expected[key]
        check(set(row) == fields and row["status"] == "ok" and row["split"] == request["split"],
              f"{key}: unexpected result fields, status, or split")
        check(row["request_sha256"] == rewrites.request_digest(request), f"{key}: request hash mismatch")
        check(row["azure_model"] in models, f"{key}: model differs from the frozen deployment")
        check(isinstance(row["generated_text"], str) and row["generated_text"].strip(),
              f"{key}: empty result")
    print("Verified one nonempty Azure response for each of the 192 frozen requests.")


def verify_snapshot(results=None):
    config = json.loads((BUNDLE / "run_config.json").read_text(encoding="utf-8"))
    manifest = json.loads((BENCHMARK / "manifest.json").read_text(encoding="utf-8"))
    input_path = BENCHMARK / "passages.jsonl"
    request_path = BUNDLE / "requests.jsonl"
    prompt_path = Path(rewrites.__file__)
    check(config["input_snapshot"] == manifest["snapshot"], "Benchmark snapshot mismatch")
    check(config["prompt_version"] == rewrites.PROMPT_VERSION, "Prompt version mismatch")
    check(config["input_sha256"] == manifest["files_sha256"]["passages.jsonl"],
          "Input hash differs from the benchmark manifest")
    for path, expected in (
        (input_path, config["input_sha256"]),
        (prompt_path, config["prompt_source_sha256"]),
        (request_path, config["requests_sha256"]),
    ):
        check(hashlib.sha256(path.read_bytes()).hexdigest() == expected, f"{path.name}: snapshot hash mismatch")

    inputs = {row["passage_id"]: row["source_text"] for row in rewrites.read_jsonl(input_path)}
    requests = list(rewrites.read_jsonl(request_path))
    expected_keys = Counter((passage_id, condition) for passage_id in inputs for condition in CONDITIONS)
    check(len(inputs) == 64, "Expected exactly 64 formal source passages")
    check(Counter(rewrites.request_key(row) for row in requests) == expected_keys,
          "Every passage must have exactly one W0, W1, and H request")
    check(Counter(row["condition"] for row in requests) == config["counts"], "Manifest counts differ from requests")

    # Compare the entire prompt text so grading fields cannot enter the request.
    instructions = {"W0": rewrites.WHAT, "W1": rewrites.WHAT + rewrites.PROTECT, "H": rewrites.HOW}
    for row in requests:
        passage_id, condition = rewrites.request_key(row)
        check(set(row) == {"passage_id", "split", "condition", "messages"} and row["split"] == "test",
              f"{passage_id} {condition}: unexpected fields or split")
        text = f"{instructions[condition]}\n\nSource passage:\n{inputs[passage_id]}"
        if condition == "H":
            text += f"\n\nReference:\n{rewrites.REFERENCE}"
        check(row["messages"] == [{"role": "user", "content": text}],
              f"{passage_id} {condition}: prompt, input, or reference mismatch")

    print("Verified 192 requests (64 W0, 64 W1, 64 H), exact messages and frozen file hashes.")
    if results is not None:
        verify_results(results, requests, config["azure"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, help="Optional shared Azure result JSONL")
    try:
        verify_snapshot(parser.parse_args().results)
    except (KeyError, OSError, ValueError) as error:
        raise SystemExit(f"Generation verification failed: {error}") from None
