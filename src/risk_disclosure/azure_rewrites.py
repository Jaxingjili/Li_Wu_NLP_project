"""Run risk-disclosure rewrites on Azure OpenAI, with resumable output."""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen

from . import rewrites
from .rewrites import (
    PROMPT_VERSION, load_completed, make_requests, read_jsonl, request_digest, request_key, save_results,
)


SETTINGS = ("AZURE_API_ENDPOINT", "AZURE_DEPLOYMENT", "AZURE_API_KEY")
MAX_OUTPUT_TOKENS = 512


def azure_config(env_file: Path, reasoning_effort: str | None) -> tuple[dict, str]:
    values = {}
    if env_file.is_file():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            key, _, value = line.partition("=")
            key = key.strip().removeprefix("export ").strip()
            if key in SETTINGS:
                values[key] = value.strip().strip("\"'")
    for key in SETTINGS:
        if os.environ.get(key):
            values[key] = os.environ[key]

    missing = [
        key for key in SETTINGS
        if not values.get(key) or values[key].startswith(("YOUR_", "YOUR-"))
        or "YOUR-RESOURCE-NAME" in values[key]
    ]
    if missing:
        raise ValueError("Set in the environment or .env: " + ", ".join(missing))

    endpoint = urlsplit(values["AZURE_API_ENDPOINT"].rstrip("/"))
    host = endpoint.hostname or ""
    route = endpoint.path
    project_route = re.fullmatch(r"/api/projects/[A-Za-z0-9_-]+/openai/v1(?:/responses)?", route)
    if (
        endpoint.scheme != "https"
        or endpoint.netloc != host
        or not host.endswith((".openai.azure.com", ".services.ai.azure.com"))
        or (route not in ("", "/openai/v1", "/openai/v1/responses") and project_route is None)
        or endpoint.query
        or endpoint.fragment
    ):
        raise ValueError("Use the HTTPS Azure OpenAI resource endpoint or its /openai/v1 base URL.")

    route = route or "/openai/v1"
    if not route.endswith("/responses"):
        route += "/responses"
    config = {
        "provider": "azure-openai",
        "endpoint": f"https://{host}{route}",
        "deployment": values["AZURE_DEPLOYMENT"],
        "prompt_version": PROMPT_VERSION,
        "reasoning_effort": reasoning_effort,
        "max_output_tokens": MAX_OUTPUT_TOKENS,
        "store": False,
    }
    return config, values["AZURE_API_KEY"]


class AzureHTTPError(RuntimeError):
    def __init__(self, code: int):
        hints = {
            401: "Check the API key and resource endpoint.",
            403: "Check resource permissions and whether key authentication is enabled.",
            404: "Check the resource endpoint and exact model deployment name.",
            429: "Check quota or rate limits before resuming.",
        }
        self.code = code
        super().__init__(f"Azure returned HTTP {code}. {hints.get(code, 'Check the Azure request settings.')}")


def read_azure(request: Request, api_key: str, timeout: int) -> dict:
    request.add_unredirected_header("api-key", api_key)
    try:
        with urlopen(request, timeout=timeout) as response:
            return json.load(response)
    except HTTPError as error:
        raise AzureHTTPError(error.code) from None
    except (URLError, TimeoutError):
        raise RuntimeError("Could not reach Azure or the request timed out.") from None


def verify_azure_model(config: dict, api_key: str) -> None:
    endpoint = urlsplit(config["endpoint"])
    deployment = quote(config["deployment"], safe="")
    url = f"{endpoint.scheme}://{endpoint.netloc}/openai/v1/models/{deployment}"
    model = read_azure(Request(url, method="GET"), api_key, timeout=20)
    if model.get("id") != config["expected_model_id"] or model.get("status") != "succeeded":
        raise RuntimeError("The Azure deployment did not resolve to the frozen model version.")


def azure_response(messages: list[dict], config: dict, api_key: str) -> dict:
    payload = {
        "model": config["deployment"],
        "input": messages,
        "max_output_tokens": config["max_output_tokens"],
        "store": config["store"],
    }
    if config["reasoning_effort"] is not None:
        payload["reasoning"] = {"effort": config["reasoning_effort"]}
    request = Request(
        config["endpoint"],
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    return read_azure(request, api_key, timeout=90)


def load_bundle(bundle: Path) -> tuple[list[dict], dict]:
    frozen = json.loads((bundle / "run_config.json").read_text(encoding="utf-8"))
    passages = bundle.parent / "passages.jsonl"
    manifest = json.loads((bundle.parent / "manifest.json").read_text(encoding="utf-8"))
    if (frozen["input_snapshot"] != manifest["snapshot"]
            or frozen["input_sha256"] != manifest["files_sha256"]["passages.jsonl"]
            or frozen["prompt_version"] != PROMPT_VERSION):
        raise ValueError("The generation configuration does not match the frozen benchmark or prompt.")
    requests_path = bundle / "requests.jsonl"
    for file, name in (
        (passages, "input_sha256"),
        (Path(rewrites.__file__), "prompt_source_sha256"),
        (requests_path, "requests_sha256"),
    ):
        if hashlib.sha256(file.read_bytes()).hexdigest() != frozen[name]:
            raise ValueError(f"{file.name}: snapshot hash mismatch")
    requests = list(read_jsonl(requests_path))
    counts = Counter(request["condition"] for request in requests)
    passage_count = manifest["counts"]["formal_passages"]
    if (passage_count < 1
            or counts != dict.fromkeys(("W0", "W1", "H"), passage_count)
            or counts != frozen["counts"]
            or requests != make_requests(passages)):
        raise ValueError("The formal bundle must match every frozen request.")
    return requests, frozen


def configure_formal(config: dict, frozen: dict) -> None:
    expected = frozen["azure"]
    for key in ("deployment", "max_output_tokens", "reasoning_effort", "store"):
        if config[key] != expected[key]:
            raise ValueError(f"Local Azure {key} differs from the frozen settings.")
    config.update({
        "expected_model_id": expected["model_id"],
        "run_id": frozen["run_id"],
        "requests_sha256": frozen["requests_sha256"],
    })


def submit(request: dict, config: dict, api_key: str, pending: Path | None) -> dict:
    key = request_key(request)
    attempt = {"passage_id": key[0], "condition": key[1], "request_sha256": request_digest(request)}
    if pending is not None:
        pending.write_text(json.dumps(attempt) + "\n", encoding="utf-8")
    try:
        response = azure_response(request["messages"], config, api_key)
    except AzureHTTPError as error:
        if pending is not None and error.code in (400, 401, 403, 404, 429):
            pending.unlink()
        raise RuntimeError(f"{key[0]} {key[1]}: {error}") from None
    except RuntimeError as error:
        raise RuntimeError(f"{key[0]} {key[1]}: {error}") from None

    if pending is not None:
        attempt.update({"azure_response_id": response.get("id"), "status": response.get("status")})
        pending.write_text(json.dumps(attempt) + "\n", encoding="utf-8")
    if response.get("status") != "completed":
        raise RuntimeError(f"Azure did not complete {key[0]} {key[1]}.")
    return response


def run(
    requests: list[dict],
    output: Path,
    config: dict,
    api_key: str,
    share_output: Path | None = None,
) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.with_name(output.name + ".lock").open("a", encoding="utf-8") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError(f"Another process is writing {output}") from None

        rows = load_completed(output, requests, config)
        expected_model = config.get("expected_model_id")
        models = {row["azure_model"] for row in rows.values()}
        if expected_model is not None:
            accepted_models = {config["deployment"], expected_model}
            if not models <= accepted_models:
                raise RuntimeError("Saved responses identify a model outside the frozen deployment.")
            pending = output.with_name(output.name + ".pending.json")
            if pending.exists():
                attempt = json.loads(pending.read_text(encoding="utf-8"))
                saved = rows.get(request_key(attempt), {})
                if saved.get("request_sha256") != attempt["request_sha256"]:
                    raise RuntimeError(f"Resolve the outstanding Azure attempt in {pending} before resuming.")
                pending.unlink()
            verify_azure_model(config, api_key)
        else:
            pending = None

        for request in requests:
            key = request_key(request)
            if key in rows:
                continue
            response = submit(request, config, api_key, pending)
            text = "\n".join(
                block["text"]
                for item in response.get("output", [])
                if item.get("type") == "message"
                for block in item.get("content", [])
                if block.get("type") == "output_text"
            ).strip()
            if not text:
                raise RuntimeError(f"Azure returned no rewrite for {key[0]} {key[1]}.")

            model = response.get("model")
            if expected_model is not None:
                valid_model = model in accepted_models
            else:
                valid_model = bool(model) and (not models or model in models)
            if not valid_model:
                raise RuntimeError(f"Azure returned a missing or different model for {key[0]} {key[1]}.")
            models.add(model)
            rows[key] = {
                "passage_id": request["passage_id"],
                "split": request["split"],
                "condition": request["condition"],
                "generated_text": text,
                "status": "ok",
                "azure_model": model,
                "azure_response_id": response.get("id"),
                "usage": response.get("usage"),
                "request_sha256": request_digest(request),
                "run_config": config,
            }
            save_results(output, requests, rows)
            if pending is not None:
                pending.unlink()
            print(f"{key[0]} {key[1]} saved ({len(rows)}/{len(requests)})", flush=True)
        if expected_model is not None:
            verify_azure_model(config, api_key)
        if share_output is not None:
            share_output.parent.mkdir(parents=True, exist_ok=True)
            fields = ("passage_id", "split", "condition", "generated_text", "status",
                      "azure_model", "usage", "request_sha256")
            public = {key: {field: row[field] for field in fields} for key, row in rows.items()}
            save_results(share_output, requests, public)
        print(f"{len(rows)}/{len(requests)} rewrites saved in {output}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--passages", type=Path, help="Input JSONL for a single pilot scenario")
    source.add_argument("--bundle", type=Path, help="Directory containing the frozen formal requests")
    parser.add_argument("--scenario", help="One pilot scenario ID, for example RG01")
    parser.add_argument("--env-file", type=Path, default=Path(".env"))
    parser.add_argument("--output", type=Path, help="Private resumable JSONL with Azure response identifiers")
    parser.add_argument("--share-output", type=Path, help="Results JSONL for sharing after a complete formal run")
    parser.add_argument("--reasoning-effort", choices=("none", "low", "medium", "high"))
    parser.add_argument("--dry-run", action="store_true", help="List requests without calling Azure")
    args = parser.parse_args()
    if args.bundle is None and not args.scenario:
        parser.error("--passages requires --scenario")
    if args.bundle is not None and args.scenario:
        parser.error("--scenario is only used with --passages")
    if args.share_output is not None and args.bundle is None:
        parser.error("--share-output requires a formal --bundle")
    try:
        if args.bundle is not None:
            requests, frozen = load_bundle(args.bundle)
            input_paths = [
                args.bundle / "requests.jsonl", args.bundle / "run_config.json",
                args.bundle.parent / "passages.jsonl", args.bundle.parent / "manifest.json",
            ]
        else:
            requests = [
                request for request in make_requests(args.passages)
                if request["passage_id"].startswith(f"{args.scenario}-")
            ]
            expected = {
                (f"{args.scenario}-{suffix}", condition)
                for suffix in ("A-D", "A-I", "B-D", "B-I")
                for condition in ("W0", "W1", "H")
            }
            if {request_key(request) for request in requests} != expected:
                raise ValueError("Expected four scenario inputs with W0, W1 and H for each.")
            frozen = None
            input_paths = [args.passages]
        if args.dry_run:
            for request in requests:
                print(*request_key(request))
            print(f"{len(requests)} requests prepared")
            return 0
        if args.output is None:
            parser.error("generation requires --output")
        paths = [*input_paths, args.env_file, args.output]
        if args.share_output is not None:
            paths.append(args.share_output)
        if len({file.resolve() for file in paths}) != len(paths):
            parser.error("generation requires distinct input, configuration and output files")

        config, api_key = azure_config(args.env_file, args.reasoning_effort)
        if frozen is not None:
            configure_formal(config, frozen)
        run(requests, args.output, config, api_key, args.share_output)
        return 0
    except (KeyError, OSError, RuntimeError, ValueError) as error:
        print(f"Azure rewrite run stopped. {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
