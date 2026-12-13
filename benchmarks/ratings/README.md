# S&P Ratings rewrite benchmark

The formal input snapshot contains 16 scenarios, 32 fact cards and 64 English passages. The scenarios use hypothetical facts grounded in S&P Global's FY2024 Item 1A ratings-risk disclosures. Conditions, events and outcomes in the synthetic passages are experimental inputs.

Compare the two formal runs and browse the generated text by original passage. [GPT‑4.1 mini vs. Qwen3.8‑27B](REPORT.md#results) · [All 384 rewrites](REWRITES.md)

The 64-scenario expansion reuses the original 16 scenarios and adds 48. [Expanded benchmark results](expansion/REPORT_CN.md)

See the [Azure generation setup](generation/README.md) for the frozen Azure requests and run settings.

See the [Fidelity and opening-order review](evaluation/README.md) for the initial scores and the independent review packet.

See the [Retrieval procedure](retrieval/README.md) for the same-fact comparison using TF-IDF and Sentence-BERT.

## What changed

- Reserved RG01 for the completed pilot. The formal set contains RG02 through RG17, with four groups per ratings-risk theme.
- Added RG17. Wider credit spreads cause corporate issuers to postpone bond offerings, which could defer the rating fees due at issuance to the following quarter (card A) or did defer them (card B).
- Reviewed all 16 formal groups for same-card equivalence, the intended A/B difference and which clause comes first. Clarified 22 passages in 13 retained scenarios, mainly to align causality, scope or modality across the two writing orders.
- Verified 64 retrieval queries. Each query has an opposite-order passage from its own fact card as the answer and an opposite-order passage from the other card in its scenario as the distractor. The correct candidate is first for 32 queries and second for 32.
- Verified exact slicing offsets for four FY2022 Item 1A excerpts. Their case-study role is separate from the scored controlled benchmark. The index records chunk numbers, offsets, token counts and hashes.

## Read the inputs

| File | Contents |
| --- | --- |
| [review.md](review.md) | All 16 scenarios with the four passages and their candidate matches. |
| [passages.jsonl](passages.jsonl) | Formal source text for the rewrite runner. |
| [fact_cards.jsonl](fact_cards.jsonl) | Structured facts for human scoring. |
| [evaluation_key.jsonl](evaluation_key.jsonl) | Order labels and exact retrieval answers. |
| [sources.jsonl](sources.jsonl) | Six FY2024 filing anchors and their attribution scope. |
| [real_excerpt_index.jsonl](real_excerpt_index.jsonl) | Provenance for the four FY2022 case-study excerpts. |
| [manifest.json](manifest.json) | The frozen snapshot and SHA-256 hashes. |

For example, `RG17-A-D` matches `RG17-A-I`. Both say that fees **could** be deferred. The distractor `RG17-B-I` says the deferral **occurred**. Both candidates start with the impact.

## Verify the snapshot

From the repository root:

```sh
python3 benchmarks/ratings/validate.py
```

To recheck the original extracts, add `--item-1a-dir PATH`. That directory should contain the archive text at `YEAR/ACCESSION.txt`. FY2022 offsets are zero-based and exclude the end. They refer to that extracted Item 1A text.

The text review is a first pass. Independent course-author review remains pending. The validation script checks the frozen files, IDs, card differences and pair assignments. It cannot judge whether two English passages express the same facts.
