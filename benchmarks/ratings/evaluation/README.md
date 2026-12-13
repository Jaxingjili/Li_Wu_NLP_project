# Fidelity and opening-order review

The review packets on this page cover the original 64 passages. Codex provided the initial judgments for both models. Independent author review is pending. [Full H results](../REPORT.md#factual-fidelity-and-opening-order) · [Initial H review for the 192 added passages](../expansion/evaluation/azure_h_additions_summary.json)

## Scoring procedure

1. Shuffle each model's outputs with seed `20261211`. Record the claims and classify the first substantive clause as driver-first, impact-first, or unclear from the generated text. The initial reviewer had already seen some outputs during generation checks.
2. Compare each W0 or W1 output with its original passage and fact card with the prompt condition hidden. For H, compare the output with the fixed distribution-center reference. Equivalent wording and directly recoverable implications pass. Material changes, unsupported claims, and omissions fail. Explicit restrictions such as “only during implementation” must remain recoverable.
3. Score opening order separately, including on H outputs that contain unrelated facts. W0 and W1 target driver-first order. H targets the source's order. Count a joint pass when both fidelity and order pass. Apply the same observation and decision to identical reference copies.

[Azure annotations](annotations.jsonl) · [Azure score JSON](summary.json) · [Torch annotations](../qwen38/evaluation/annotations.jsonl) · [Torch score JSON](../qwen38/evaluation/summary.json)

## Independent author review

The fixed seed selects one complete scenario per theme. Each author receives the same four groups and 48 outputs per model.

| Run | Blinded outputs | Scoring targets | Score sheet |
| --- | --- | --- | --- |
| GPT-4.1 mini | [Read](author_review/outputs.md) | [Read](author_review/targets.md) | [CSV](author_review/scores.csv) |
| Qwen3.8-27B | [Read](../qwen38/evaluation/author_review/outputs.md) | [Read](../qwen38/evaluation/author_review/targets.md) | [CSV](../qwen38/evaluation/author_review/scores.csv) |

1. Read the shuffled outputs and record their claims and opening order.
2. Open the targets and mark fidelity and order as yes, no, or unclear in a separate copy of the score sheet. Quote the relevant words for uncertain or failed items.
3. Record agreement between the two authors before adjudication. Document any score changes, then compare with the initial Codex annotations.

## Verify the scores

Run from the repository root to check the Azure result keys, review IDs, request checksums, score logic, and reviewer coverage.

```sh
python3 benchmarks/ratings/evaluation/summarize.py
```

Use the same evaluator with the staged Torch data. [Torch scoring commands](../qwen38/README.md#reproduce-the-scores)
