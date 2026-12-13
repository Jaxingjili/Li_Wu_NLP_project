# S&P Ratings rewrite benchmark

The formal benchmark contains **64 scenarios, 128 fact cards, and 256 English source passages**. Its four ratings-risk themes each contribute 16 scenarios. The cases use controlled hypothetical facts grounded in 14 evidence anchors from S&P Global's FY2024 Item 1A.

GPT-4.1 mini and Qwen3.8-27B each completed 768 requests. Each passage has a W0 rewrite, a W1 rewrite, and an H rewrite from each model. [Experiment report](REPORT.md) · [GPT outputs](expansion/generation/results.jsonl) · [Qwen outputs](expansion/qwen/generation/results.jsonl)

## Read the inputs and scores

| File | Contents |
| --- | --- |
| [Source passages](expansion/passages.jsonl) | All 256 controlled passages. |
| [Fact cards](expansion/fact_cards.jsonl) | Two cards per scenario, differing in one declared field. |
| [Evaluation key](expansion/evaluation_key.jsonl) | Target opening orders, matching candidates, and distractors. |
| [Filing anchors](expansion/sources.jsonl) | Fourteen FY2024 filing anchors and their attribution scope. |
| [Real excerpt index](real_excerpt_index.jsonl) | Provenance for the four exploratory FY2022 filing excerpts. |
| [Manifest](expansion/manifest.json) | Frozen scenario IDs and SHA-256 hashes. |
| [GPT retrieval scores](expansion/retrieval/summary.json) · [Qwen retrieval scores](expansion/qwen/retrieval/summary.json) | Same-fact retrieval scores and scenario-bootstrap intervals. |

Each scenario has a driver-first and impact-first passage for both cards. For example, `RG17-A-D` matches `RG17-A-I` because both say that rating fees **could** be deferred. The opposite-order distractor `RG17-B-I` says the deferral **occurred**.

## Original subset and review

RG02–RG17 form the original 16-scenario, 64-passage subset. RG18–RG65 add 48 scenarios and 192 passages. The original review packet and side-by-side rewrite viewer cover RG02–RG17. [Original passage review](review.md) · [Original rewrites](REWRITES.md) · [Original review procedure](evaluation/README.md)

The full snapshot has retrieval scores and H scores. Passage-level W0/W1 fidelity and opening-order judgments cover the original subset, and independent author review is pending. [Evaluation results](REPORT.md#results)

## Verify the snapshot

Run this command from the repository root.

```sh
python3 benchmarks/ratings/expansion/validate.py
```

Add `--item-1a-dir PATH` to verify filing anchors and excerpt offsets against archive text stored at `YEAR/ACCESSION.txt`. FY2022 offsets are zero-based and use an exclusive end. The validator checks frozen inputs, declared card differences, and pair assignments. Human review assesses factual equivalence between English passages. [Reproduction commands](expansion/REPORT.md#reproduce-the-results)
