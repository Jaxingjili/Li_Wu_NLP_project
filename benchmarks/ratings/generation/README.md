# S&P Ratings generation setup

Stage 2 froze the 192 request messages for the 64 formal passages, with 64 requests each for W0, W1 and H. The Azure model lookup succeeded for the deployment `gpt-4.1-mini` and returned `gpt-4.1-mini-2025-04-14` on December 11, 2026. The run uses the same `pilot-v1` prompts and request settings as the Azure pilot.

| Condition | Generation instruction |
| --- | --- |
| W0 | Rewrite the source in plain financial disclosure prose with the risk driver first and preserve the meaning. |
| W1 | Use W0 with explicit instructions to preserve factual direction, roles, transmission, outcomes, modality, conditions, quantities, timing and mitigation where stated. |
| H | Infer the source's opening order and use it to rewrite the fixed distribution-center reference while preserving the reference facts. |

For `RG17-A-D`, W0 and W1 both receive the same passage about rating fees that could be deferred. H receives that same source plus the fixed reference, “A two-day outage at our distribution center could delay customer shipments.” The fact cards, source-order labels and retrieval answers are for scoring. The request verifier checks that the model message contains exactly the approved text.

| File | Contents |
| --- | --- |
| [requests.jsonl](requests.jsonl) | One prepared request per line, with a passage ID, condition and exact message. |
| [run_config.json](run_config.json) | Model version, run settings, request counts and checksums. |
| [verify.py](verify.py) | Local check for counts, snapshot integrity and exact message contents. |

From the repository root, validate the snapshot:

```sh
PYTHONPATH=src python3 benchmarks/ratings/generation/verify.py
```

Reproduce the request list with the existing dry-run entry point:

```sh
PYTHONPATH=src python3 -m risk_disclosure.rewrites --passages benchmarks/ratings/passages.jsonl --dry-run
```

Stage 3 sends the prepared requests to Azure after the deployment resolves to the recorded model version. The request cap is 512 output tokens for each condition and response storage is disabled. Stage 2 used a read-only metadata lookup and built the messages locally.

## Stage 3 results

The [shared result JSONL](results.jsonl) contains the completed model text, condition, passage ID, request checksum and token usage. The [run summary](run_summary.json) records the condition counts and checksums. Azure returned the deployment name in responses. The runner independently checked the version using Azure's model lookup before and after generation.

The local run log retains provider response IDs and run configuration. The shared JSONL contains the generated text for subsequent scoring. Factual and order judgments happen in Stage 4.

Verify a downloaded result set and its match to the frozen requests:

```sh
PYTHONPATH=src python3 benchmarks/ratings/generation/verify.py \
  --results benchmarks/ratings/generation/results.jsonl
```

The formal runner accepts the existing Azure environment settings and checkpoints every completed response:

```sh
PYTHONPATH=src python3 -m risk_disclosure.azure_rewrites \
  --bundle benchmarks/ratings/generation \
  --output outputs/ratings_formal_azure.jsonl \
  --share-output outputs/ratings_formal_shared.jsonl
```

Use the same local output path to resume. The runner matches existing checkpoints by request key, checksum and configuration. When an attempt has an uncertain outcome, the runner records it beside the log and pauses before resubmission.
