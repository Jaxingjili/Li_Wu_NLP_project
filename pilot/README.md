# 10-K Risk Disclosure Rewrite Pilot

This early pilot tested the workflow on 16 passages with Qwen2.5. [Results from the later S&P Ratings benchmark](../benchmarks/ratings/REPORT.md#results)

## Files

- Each model produced 48 rewrites. [7B outputs](outputs/pilot-Qwen2.5-7B-Instruct.jsonl) · [14B outputs](outputs/pilot-Qwen2.5-14B-Instruct.jsonl)
- The 16 inputs, eight fact cards, and item-level scores are in `source_passages`, `fact_cards`, and `annotations`. [Inputs and scores](evaluation/pilot-review-codex.json)
- The rewrite prompts and generation code are in the [rewrite runner](../src/risk_disclosure/rewrites.py).

## Workflow

1. **Prepare the inputs.** Codex drafted four synthetic scenarios based on Item 1A of real 10-K filings. They cover natural gas, electricity, trucking rates, and interest rates. Each scenario has two fact cards, and each card has a driver-first and an impact-first version.
2. **Generate rewrites.** W0 asks for a driver-first rewrite that preserves the meaning. W1 adds explicit instructions to retain material facts. H rewrites a fixed reference about a two-day distribution center outage and possible shipping delays in the source's order. Qwen2.5-7B-Instruct and Qwen2.5-14B-Instruct ran all three conditions on the 16 inputs, producing 96 outputs. Both used BF16, greedy decoding, and a 512-token output limit on an NYU Torch H200 (job `26274292`). Each JSONL record includes the model revision and settings in `run_config`.
3. **Score each output.** Shuffle the outputs with seed `20261211` and read them under anonymous IDs. The observation records the claims and the order of the first substantive clause. The decision checks the claims against the fact card or H reference and explains any errors. W0 and W1 target driver-first order. H targets the source order. Codex was the sole pilot reviewer and had previously seen some examples.
4. **Run hard retrieval.** Fit word-unigram and word-bigram TF-IDF once on the 16 unrewritten inputs. Compute cosine similarity within Raw, W0, and W1. Each query has two candidates from the same scenario with the opposite source order. A matching fact card earns 1, a miss earns 0, and a tie earns 0.5. Pilot retrieval uses TF-IDF for Raw, W0, and W1. H is scored by factual fidelity and opening order.

## Pilot results

| Model | Condition | Faithful | Order match | Both pass | TF-IDF hard retrieval |
| --- | --- | ---: | ---: | ---: | ---: |
| 7B | W0 | 8/16 | 8/16 | 4/16 | 9/16 |
| 7B | W1 | 4/16 | 8/16 | 1/16 | 6/16 |
| 7B | H | 16/16 | 8/16 | 8/16 | — |
| 14B | W0 | 14/16 | 11/16 | 11/16 | 10/16 |
| 14B | W1 | 8/16 | 15/16 | 8/16 | 11/16 |
| 14B | H | 1/16 | 8/16 | 1/16 | — |

Raw scored **11/16** on hard retrieval. W1 scored higher on 14B's ordering and lower on factual fidelity for both models. In `F01-A-I`, 7B W1 turned a hypothetical rise in wholesale gas prices into an expected rise.

## Course submission

- **Gradescope.** Submit one team report PDF. Describe this pilot as a workflow check in the team report. [Final project instructions](https://gregdurrett.github.io/courses/fa2026/fp.pdf#page=4)
- **Brightspace.** Upload the core code. For this project, include the rewrite runner and prompts, the retrieval and scoring code used for the report, and this README. The item-level annotations can serve as supporting material. [Final project instructions](https://gregdurrett.github.io/courses/fa2026/fp.pdf#page=4)
- Describe Codex's role and attribute AI-generated material that appears in the submission. [Course AI disclosure policy](https://gregdurrett.github.io/courses/fa2026/index.html#academic-honesty)
