# S&P Ratings factual fidelity and opening order

This is a **Codex initial review** of the 192 outputs from the frozen Azure run. Independent course-author reviews are pending.

## How the outputs were scored

1. The outputs were shuffled with seed `20261211`. In the first pass, the view showed only a review ID and the generated text. The reviewer recorded the observed claims and whether the first substantive clause started with a driver, an impact or neither. A few outputs had already been seen during generation checks.
2. In the second pass, claims were mapped to the original passage and fact card for source rewrites, or to the fixed reference for reference rewrites. The scoring view hid the W0 and W1 labels. Equivalent wording and directly recoverable implications were accepted. Material changes to cause, scope, timing or certainty, including unsupported new claims, failed factual fidelity. An explicit restriction such as “only during implementation” had to remain recoverable.
3. Order and fidelity were recorded separately. W0 and W1 target a driver-first opening. H targets the input's source order and should preserve the agency's two-day distribution-center outage and possible customer shipment delays. The order score describes the entire generated opening, including when an H response discusses the wrong content. The joint score requires both tests to pass.

## Initial results

| Condition | Factual fidelity | Required opening order | Both pass |
| --- | ---: | ---: | ---: |
| W0 | 29/64 | 34/64 | 13/64 |
| W1 | 10/64 | 42/64 | 9/64 |
| H | 38/64 | 40/64 | 25/64 |

On the same 64 sources, 25 passed fidelity under W0 only and 6 under W1 only. Four passed both and 29 failed both. W1 gained 8 order passes and lost 19 fidelity passes in this review. W1 changed the degree of certainty in 30 outputs and added an outcome in 26. An output can have several issue labels.

In `RG17-A-I`, W1 kept the possible delay in rating fees but made the actual offering postponement hypothetical and added an effect on short-term cash flow. In `RG08-A-D`, W1 preserved that the decline was limited to the covered clients while W0 narrowed external ratings to the agency's own ratings.

H passed both checks for 18/32 driver-first inputs and 7/32 impact-first inputs. It repeated the reference verbatim 24 times and imported financial input facts 25 times. A baseline that always copies the reference would pass both checks for 32/64 on this balanced sample. H's opening-order accuracy and joint accuracy capture different aspects of the task.

The file contains individual judgments and their reasons. These are initial single-reviewer scores on the formal run. Independent review is pending. [Item-level annotations](annotations.jsonl) · [Computed summary](summary.json)

## Independent author review

The fixed seed selects one group per theme. Each reviewer gets the same four complete groups, 48 outputs total. Each author completes a separate copy of the score sheet.

1. Read the shuffled outputs and record the observed claims and opening order first. [Blinded outputs](author_review/outputs.md) · [Score sheet](author_review/scores.csv)
2. Open the scoring targets and record fidelity and order as yes, no or unclear. Quote the words that led to the decision when the result is uncertain or fails. [Scoring targets](author_review/targets.md)
3. Record the agreement between the two author sheets before adjudication, then document any score changes. Read the Codex annotations after both independent passes.

## Reproduce the summary

Run this from the repository root to verify the result keys, review IDs, request checksums, score logic and reviewer coverage, then print the summary.

```sh
python3 benchmarks/ratings/evaluation/summarize.py
```
