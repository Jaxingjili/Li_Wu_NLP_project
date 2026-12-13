# Expanded S&P Ratings Risk Benchmark

The expanded benchmark contains 64 scenarios and 256 source passages. RG02–RG17 are the original scenarios, and RG18–RG65 are the additions. Each scenario has two fact cards that differ in one fact. Each card has a driver-first and an impact-first passage. The expansion adds 12 scenarios in each of the four risk categories and eight traceable evidence anchors from S&P Global's FY2024 Form 10-K Item 1A. The events, scopes, and specific outcomes on the fact cards are controlled hypothetical variants. [SEC filing](https://www.sec.gov/Archives/edgar/data/64040/000006404025000052/spgi-20241231.htm)

The 192 requests in the original batch retain their original checksums. Each model received 576 additional requests, covering W0, W1, and H for each of the 192 new passages. The new inputs and prompts stayed fixed throughout generation. [Rewrite conditions](../REPORT.md#generation)

| Model | Original requests | New requests | Verification |
|---|---:|---:|---|
| GPT-4.1 mini, version 2025-04-14 | 192 | 576 | Verified the request checksums and completed retrieval scoring for 768 outputs. |
| Qwen3.8-27B, original BF16 checkpoint | 192 | 576 | Verified the request checksums and run configuration and completed retrieval scoring for 768 outputs. Torch job `26457781`. |

## Same-fact retrieval

Each query has two candidates. One shares the query's fact card, and the other comes from the same scenario with one fact changed. Both candidates use the source order opposite to the query. A correct ranking earns one point, and a tie earns half a point.

| Queries | Encoder | Original text | GPT W0 | GPT W1 | Qwen W0 | Qwen W1 |
|---|---|---:|---:|---:|---:|---:|
| 192 new queries | TF-IDF | 146 | 126 | 136 | 133 | 138 |
| 192 new queries | Sentence-BERT | 154 | 128 | 124 | 136 | 144 |
| All 256 queries | TF-IDF | 185 | 168 | 180 | 172 | 178 |
| All 256 queries | Sentence-BERT | 212 | 178 | 169 | 183 | 196 |

On the new queries, Sentence-BERT scores for W1 fell by 15.6 percentage points for GPT and 5.2 percentage points for Qwen compared with the original text. The respective 95% confidence intervals from resampling scenarios were [−23.4, −7.8] and [−12.0, +1.6] percentage points. GPT's decline recurred in the new batch. Qwen's interval included zero, as did the TF-IDF intervals for both models. TF-IDF fits its vocabulary and inverse document frequencies on the expanded set of original passages, which can change scores for the original 64 queries. [GPT scores](retrieval/summary.json) · [Qwen scores](qwen/retrieval/summary.json)

For RG18-A-D, GPT's W1 rewrite changed “only at quarter-end” to “primarily at the end of the quarter.” The same-fact candidate also introduced monitoring and expectations, and Sentence-BERT switched from ranking the correct candidate first to ranking the distractor first. For RG21-A-D, the ranking changed from incorrect to correct even though the rewrite introduced uncertainty about an impact the source described as having already occurred. Together, these cases illustrate why retrieval and factual fidelity need to be evaluated separately. [Query-level scores](retrieval/scores.jsonl) · [GPT outputs](generation/results.jsonl)

## Reference facts and opening order in H

Codex's initial review covered all 192 new GPT H outputs. Of these, 130 preserved the fixed reference facts, 110 matched the target order, and 74 met both criteria. Both criteria were met for 19 of 96 impact-first targets and 55 of 96 driver-first targets. Independent review by the authors and passage-level fidelity scoring for W0 and W1 are pending. [Initial H review and scoring criteria](evaluation/azure_h_additions_summary.json)

All 192 new Qwen H outputs matched the reference sentence verbatim after whitespace normalization. The reference itself opens with the driver, so all 96 driver-first targets met both criteria. For the 96 impact-first targets, factual fidelity was 96/96 and order accuracy was 0/96. For example, the source for RG18-A-I opens with the increase in ratings assignments, while Qwen's output still opens with the distribution center outage. A fact-only check gives Qwen 192/192. The order check shows that only half of those outputs met the full request. [Frozen order labels](evaluation_key.jsonl) · [Qwen outputs](qwen/additions/generation/results.jsonl) · [Exact-match summary](qwen/generation/run_summary.json)

Same-fact retrieval after rewriting varies with the generation model and the retrieval encoder. A model can preserve all reference facts while missing the requested opening order. Retrieval scores measure candidate ranking. Assessing W0 and W1 factual fidelity still requires direct review of the text. The experiment covers controlled scenarios from one company and one fixed prompt set per model.

## Reproduce the results

- From the repository root, run `python3 benchmarks/ratings/expansion/validate.py --item-1a-dir PATH_TO_1A` to verify the inputs and filing references. Omit the optional directory to verify the frozen files and data structure alone.
- Run Qwen on the additional requests. In the remote run directory, stage the expansion's `additions/passages.jsonl`, `additions/manifest.json`, and `additions/generation` inputs under `ratings/`. Include this repository's `src/` and the original Qwen CPU scripts. Torch job `26457781` requested 16 CPU cores, 84 GB of memory, and a time limit of 2 hours and 45 minutes. [Qwen run instructions](../qwen38/README.md)
- From the repository root, use the following commands to verify and combine the original and new Qwen outputs, then score both models with the same retrieval script and pinned Sentence-BERT checkpoint.

```sh
ratings=benchmarks/ratings
expanded="$ratings/expansion"
PYTHONPATH=src python3 "$expanded/combine.py" qwen \
  --baseline "$ratings" \
  --original-results "$ratings/qwen38/generation/results.jsonl" \
  --new-results "$expanded/qwen/additions/generation/results.jsonl" \
  --output "$expanded/qwen/generation"
python3 "$expanded/retrieval/evaluate.py" --benchmark "$expanded" --output "$expanded/retrieval"
python3 "$expanded/retrieval/evaluate.py" --benchmark "$expanded/qwen" --output "$expanded/qwen/retrieval"
```
