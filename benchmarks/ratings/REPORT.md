# S&P Global Ratings risk disclosure experiment

## Research question

Can a rewrite standardize how a risk disclosure is organized while preserving the financial facts that distinguish it from a similar disclosure? We tested factual fidelity, opening order, and retrieval of the same underlying claim.

## Design

The formal benchmark has **16 scenarios, 32 fact cards, and 64 synthetic English passages**. Each scenario pairs two cards on the same risk topic with one intended material difference. Each card has a driver-first and an impact-first passage. The scenarios draw on six S&P Global FY2024 Form 10-K Item 1A anchors. RG01 was reserved for the pilot and the formal set uses RG02–RG17. [Inputs and passage pairs](review.md) · [Filing anchors](sources.jsonl)

Azure generated **192 outputs** with `gpt-4.1-mini-2025-04-14` and the frozen `pilot-v1` prompts.

| Condition | Task |
| --- | --- |
| W0 | Rewrite the source in plain financial disclosure prose with the driver first and preserve its meaning. |
| W1 | Apply W0 with explicit instructions to retain stated roles, direction, transmission, outcomes, modality, timing, quantities, conditions, and mitigation. |
| H | Infer the source's opening order and apply it to the fixed reference about a two-day distribution-center outage that could delay customer shipments. |

The model received the passage and prompt. H also received the reference. Fact cards and answer keys were used for evaluation. [Frozen prompts and requests](generation/README.md)

## Results

### Fidelity and opening order

The reviewer first recorded claims and opening order in shuffled outputs, then compared the outputs with their scoring targets. A material change, omission, or unsupported addition failed fidelity. Order and fidelity were scored independently.

| Condition | Faithful | Required order | Both |
| --- | ---: | ---: | ---: |
| W0 | 29/64 | 34/64 | 13/64 |
| W1 | 10/64 | 42/64 | 9/64 |
| H | 38/64 | 40/64 | 25/64 |

On the 64 matched W0/W1 pairs, 25 were faithful only under W0 and 6 only under W1. W1 averaged 44.8 output tokens, compared with 28.3 in W0. Its common errors were changed certainty and unsupported outcomes. For example, `RG11-A-D` states that compliance costs had risen. W1 kept the new regulation first but changed the increase to an expectation. H imported financial input facts in 25 outputs. Always copying the reference would have passed both H checks for 32/64 on the balanced test set. [Item-level judgments and examples](evaluation/README.md)

These scores are **initial Codex judgments**. A few outputs were seen during generation checks before the shuffled review. Independent review by both course authors remains pending. The review packet has four complete scenarios and 48 outputs per author. [Author review materials](evaluation/author_review)

### Retrieval of the same fact

Every query had two candidates from the same scenario, both with the opposite original drafting order. The same-card match earned 1 point and a tie earned half a point. The word unigram and bigram TF-IDF vocabulary was fit on original passages and reused across views. Sentence-BERT used the frozen `all-mpnet-base-v2` snapshot. [Scoring code and model revision](retrieval/README.md)

| Encoder | Original | W0 | W1 | W1 minus original | 95% paired interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| TF-IDF | 40/64 | 45/64 | 46/64 | +9.4 pp | −3.1 to +21.9 pp |
| Sentence-BERT | 58/64 | 50/64 | 45/64 | −20.3 pp | −34.4 to −7.8 pp |

Intervals use 2,000 bootstrap draws resampling whole scenarios. W0 is a descriptive comparison. At `RG12-B-I`, Sentence-BERT selected the correct original about costs staying elevated after implementation. With W1 rewrites it selected the implementation-only distractor, even though the query and both candidates retained their timing qualifiers under the initial review. [Per-query scores](retrieval/scores.jsonl)

On this controlled benchmark, W1 improved driver-first ordering but lowered factual fidelity in the initial review. Its retrieval effect depended on the encoder. The TF-IDF interval included zero, and the original passages with Sentence-BERT had the highest accuracy observed.

## Actual filing examples

Four FY2022 S&P Global Item 1A excerpts were taken from archived semantic chunks 20, 21, 29, and 47. Each received W0 and W1 in a separate eight-output pilot. In chunk 20, W1 retained the possibility of higher operating costs but added an expectation of higher compliance expenses and operational complexity. These examples are qualitative and have no denominator in the controlled tables. [Excerpt provenance](real_excerpt_index.jsonl)

## Files and reproduction

| File | Contents |
| --- | --- |
| [passages.jsonl](passages.jsonl) and [fact_cards.jsonl](fact_cards.jsonl) | All formal inputs and the facts they are designed to express. |
| [generation/results.jsonl](generation/results.jsonl) | All 192 generated texts, keyed by passage ID and condition. |
| [evaluation/annotations.jsonl](evaluation/annotations.jsonl) | All 192 initial judgments, with observations and reasons. |
| [retrieval/scores.jsonl](retrieval/scores.jsonl) | All 384 retrieval decisions, candidate IDs and cosine scores. |

From the repository root:

```sh
python3 benchmarks/ratings/validate.py
PYTHONPATH=src python3 benchmarks/ratings/generation/verify.py --results benchmarks/ratings/generation/results.jsonl
python3 benchmarks/ratings/evaluation/summarize.py
python3 benchmarks/ratings/retrieval/evaluate.py --output outputs/ratings_retrieval
```

The first three commands verify the saved artifacts and recompute the judgment summary locally. The last command recomputes the retrieval table from those saved texts using the model and dependencies in the [retrieval manifest](retrieval/summary.json). It can use a local model cache and requires no new Azure calls. The repository carries the item-level artifacts for replication. The course paper can present the tables, representative cases, and limitations.

Codex assisted with benchmark drafting, code and analysis, and provided the initial judgments described above.
