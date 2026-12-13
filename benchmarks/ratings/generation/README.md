# Frozen requests and Azure generation

Both models used the 192 original requests in this directory. Each request carries one source passage and its W0, W1, or H instruction. The run configuration records the input, prompt, and request hashes. The full benchmark contains 768 requests per model. [Original requests](requests.jsonl) · [Full request set](../expansion/generation/requests.jsonl) · [Prompt conditions](../REPORT.md#generation) · [Original run configuration](run_config.json)

## Verify the requests and outputs

From the repository root, verify the frozen snapshot and checked-in Azure outputs. Omit `--results` to verify the requests alone.

```sh
PYTHONPATH=src python3 benchmarks/ratings/generation/verify.py \
  --results benchmarks/ratings/generation/results.jsonl
```

Regenerate the request list with the existing dry-run entry point.

```sh
PYTHONPATH=src python3 -m risk_disclosure.rewrites \
  --passages benchmarks/ratings/passages.jsonl --dry-run
```

The complete Azure result file contains every response. Azure returned the deployment name in its responses. The runner verified the recorded model version before and after generation. [Azure outputs](results.jsonl) · [Run checksums and token usage](run_summary.json)

## Regenerate with Azure

Use the project Azure environment settings. The runner disables provider response storage and saves completed items to the local checkpoint. The shared export contains the text and scoring keys. The local checkpoint also retains the provider response IDs.

```sh
PYTHONPATH=src python3 -m risk_disclosure.azure_rewrites \
  --bundle benchmarks/ratings/generation \
  --output outputs/ratings_formal_azure.jsonl \
  --share-output outputs/ratings_formal_shared.jsonl
```

Use the same local output path to resume. The runner verifies each existing request key, checksum, and configuration. It pauses before resubmitting a request with an uncertain outcome.
