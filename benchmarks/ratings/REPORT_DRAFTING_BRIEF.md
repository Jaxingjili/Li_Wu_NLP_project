# Drafting brief for the original 16-scenario experiment

This brief documents the original 64 passages and the figures based on them. The main report presents the full 256-passage benchmark. [Full experiment report](REPORT.md)

## 1. What the experiment asks

Can a language model make financial risk disclosures easier to compare by putting the cause first while preserving the facts that distinguish one risk from another? A rewrite can move “new regulations” before “higher compliance costs” and keep the same claim. Changing “costs rose” to “costs are expected to rise” alters the claim, even if both versions discuss the same regulation and expense.

The experiment measures three outcomes. **Opening order** asks which idea comes first in the rewrite. **Factual fidelity** asks whether the rewrite preserves the underlying claim and important qualifiers. **Same-fact retrieval** asks whether a similarity model can pick the passage with the matching facts when given a closely related distractor. A separate prompt probes whether the rewrite model can transfer opening order to a fixed reference passage. [Experiment report](REPORT.md)

### Main findings to carry into the draft

- The experiment yielded **384 formal rewrites**, with all 192 requests completed by each of two models. The formal inputs are 64 short, controlled passages.
- The detailed W1 prompt led both models to open with the cause more often than W0. Initial factual-fidelity judgments moved in opposite directions. GPT-4.1 mini fell from 29 to 10 faithful rewrites out of 64, while Qwen3.8-27B rose from 39 to 52.
- Original wording performed best for **Sentence-BERT retrieval**, at 58/64 points. GPT W1 scored 45/64 and Qwen W1 scored 52/64. With TF-IDF, GPT W1 scored 46/64 versus 40/64 for the originals. The effect of rewriting depends on the encoder and generation run.
- The RG12 worked example shows how these outcomes can diverge. The initial review found that GPT W1 preserved a timing distinction in all three passages, yet Sentence-BERT gave the distractor the higher score. Independent author review of the fidelity and order judgments remains pending. [Formal results](REPORT.md#results)

## 2. What went into the benchmark

The frozen formal dataset, `spgi-ratings-formal-v1`, contains **16 scenarios, 32 fact cards, and 64 English source passages**. Six evidence anchors from S&P Global's FY2024 Form 10-K Item 1A motivated the scenarios. The reported events, quantities, and risk outcomes in the controlled passages are synthetic experimental inputs. The four themes each contribute four scenarios. [Filing anchors](sources.jsonl) · [Snapshot manifest](manifest.json)

| Theme | Scenario IDs |
| --- | --- |
| Debt issuance and rating volume | RG02, RG03, RG04, RG17 |
| Rating demand and client loss | RG05–RG08 |
| Regulation and compliance | RG09–RG12 |
| Litigation and reputation | RG13–RG16 |

Each scenario has two fact cards, A and B. One declared fact differs between the cards, such as whether an outcome happened, which clients it affected, or how long it lasted. Each card has two versions. **D** starts with the risk driver, or cause, and **I** starts with the impact on the firm. Each scenario contributes A-D, A-I, B-D, and B-I. For example, RG12-B-I is the impact-first version of card B in RG12. The originals contain 32 driver-first and 32 impact-first passages. The two versions of a card are separately worded paraphrases with the same intended facts. The snapshot validator checks the declared card differences, the passage and candidate IDs, and the expected file hashes. [All scenarios and candidate pairs](review.md) · [Fact cards](fact_cards.jsonl) · [Original passages](passages.jsonl) · [Order labels and answer key](evaluation_key.jsonl) · [Snapshot validator](validate.py)

## 3. What we ran and what is saved

Both generation models received the same 192 frozen English requests, one per source passage and condition, with a 512-token output cap. The W1 request appends a preservation checklist to W0. The source text and instruction appear in the request. The benchmark uses the structured fact cards, order labels, and retrieval answers during evaluation. [Frozen requests](generation/requests.jsonl) · [Prompt definitions](../../src/risk_disclosure/rewrites.py)

| Condition | What the prompt asks for | What gets evaluated |
| --- | --- | --- |
| **W0** | Rewrite in plain financial disclosure prose, lead with the risk driver, preserve meaning, and stay roughly the source length with room for material conditions. | Source factual fidelity, driver-first opening, and retrieval among W0 passages. |
| **W1** | Do W0 and explicitly preserve the direction of the shock, the firm's role, transmission channel, outcome and direction, certainty, conditions, quantities, timing, and mitigation. Leave unstated details unspecified. | Source factual fidelity, driver-first opening, and retrieval among W1 passages. |
| **H** | Infer the source's opening order and transfer it to the fixed reference, “A two-day outage at our distribution center could delay customer shipments.” Use the reference facts. | Reference factual fidelity and whether the generated opening matches the source's order. |
| **Raw** | Use the original synthetic passages as the retrieval baseline. | Retrieval among the original passages. |

| Formal run | Generation settings | Saved outputs |
| --- | --- | ---: |
| GPT-4.1 mini | Azure OpenAI v1 Responses, deployment verified as `gpt-4.1-mini-2025-04-14` | 192 |
| Qwen3.8-27B | NYU Torch CPU, pinned Qwen revision, BF16, greedy decoding, batch size 4, thinking disabled | 192 |

Each run has 64 W0, 64 W1, and 64 H outputs, with one nonempty successful record per passage and condition. The 384 formal records therefore contain **256 source rewrites** for W0 and W1 and **128 reference rewrites** for H. These records contain 286 distinct texts after trimming outer whitespace. Repeated outputs include copies of the H reference. The saved rows retain passage IDs, request checksums, and generation metadata. The Qwen RG02 smoke test contributed 12 outputs that are already included in the formal count. The Azure RG01 setup check is outside the formal snapshot. [Azure configuration](generation/run_config.json) · [Qwen configuration](qwen38/generation/run_config.json) · [All formal texts side by side](REWRITES.md)

- **Early pilot.** Qwen2.5-7B-Instruct and Qwen2.5-14B-Instruct ran all three prompts on a different set of 16 passages covering energy, transport, and interest-rate risks. They produced 48 outputs each. The pilot checked generation, annotation, and TF-IDF retrieval. Its 96 records bring the saved rewrite count across the pilot and formal benchmark to **480**. [Pilot methods and results](../../pilot/README.md)
- **Exploratory real-filing examples.** A separate FY2022 S&P Global exercise selected four verbatim Item 1A excerpts from source-preserving semantic chunks. The report describes eight exploratory GPT W0/W1 outputs. The checkout includes the excerpts' provenance index. Reproducing that exercise would require the archived filing text, and checking the eight reported rewrites would require the exploratory output files. [Real-filing methods](REPORT.md#real-filing-excerpts) · [Excerpt index](real_excerpt_index.jsonl)

## 4. How we evaluated the outputs

### Factual fidelity and opening order

For each model, the outputs were shuffled using seed `20261211`. The reviewer first recorded the claims and labeled the first substantive clause as driver-first, impact-first, or unclear. W0 and W1 were then evaluated against their original passage and fact card with the condition hidden. H was evaluated against the outage reference. Equivalent wording and directly recoverable implications pass. Material additions, omissions, contradictions, and changes to qualifiers can fail. A **joint pass** requires both factual fidelity and the target opening order. Codex supplied this initial single-reviewer pass and had seen some outputs during generation checks. [Review rubric and packets](evaluation/README.md)

### Same-fact retrieval with TF-IDF and Sentence-BERT

1. Treat each of the 64 passages in turn as a query. Give it two candidates from the same scenario. One shares its fact card. The other expresses the competing card. Both candidate IDs correspond to the opposite opening order **in the original benchmark**. The correct candidate appears first for 32 queries and second for 32.
2. Keep the query and candidate IDs fixed across views. Compare original text with original text, W0 with W0, and W1 with W1 within each model's run. The rewrites can change the expressed facts or the observed opening order, and the score still uses the original answer key. All W0 and W1 outputs enter retrieval, including those that fail the fidelity or opening review. H has its own reference-transfer evaluation.
3. Fit a TF-IDF vectorizer on the original passages with word unigrams and bigrams. Use it to encode all three views. For Sentence-BERT, encode with the pinned `sentence-transformers/all-mpnet-base-v2` checkpoint at revision `e8c3b32edf5434bc2275fc9bab85f82640a19130`. Use cosine similarity to rank the two candidates. A higher cosine means the encoder placed that candidate closer to the query.
4. Award 1 point when the original same-fact candidate ranks first, 0.5 for a tie within the implementation's absolute tolerance of `1e-12`, and 0 for a miss. Report the sum out of 64. With two candidates, uniform random guessing has an expected score of 32/64.
5. For W1 versus Raw, compute a paired difference and 95% percentile bootstrap interval. Resample the 16 scenarios with replacement 2,000 times using seed `20261211`, carrying the four related queries together. The reported intervals are for the W1-minus-Raw comparisons.

This task tests recovery of original fact labels among two closely matched candidates. The score includes both the effect of rewriting the inputs and the encoder's ability to distinguish the resulting texts. Each model's retrieval JSONL has 384 rows across two encoders, three views, and 64 queries. The same 64-query Raw baseline appears in both runs. [Retrieval procedure](retrieval/README.md) · [Evaluator](retrieval/evaluate.py) · [GPT query scores](retrieval/scores.jsonl) · [Qwen query scores](qwen38/retrieval/scores.jsonl)

## 5. Results to put in the report

### Initial review results

| Model | Condition | Faithful | Target opening | Joint pass |
| --- | --- | ---: | ---: | ---: |
| GPT-4.1 mini | W0 | 29/64 | 34/64 | 13/64 |
| GPT-4.1 mini | W1 | 10/64 | 42/64 | 9/64 |
| GPT-4.1 mini | H | 38/64 | 40/64 | 25/64 |
| Qwen3.8-27B | W0 | 39/64 | 37/64 | 22/64 |
| Qwen3.8-27B | W1 | 52/64 | 51/64 | 42/64 |
| Qwen3.8-27B | H | 64/64 | 32/64 | 32/64 |

Moving from W0 to W1, GPT gained eight driver-first openings and lost 19 fidelity passes. Qwen gained 14 driver-first openings and 13 fidelity passes. Matching by source also shows the directions of change. For GPT, 25 passages passed fidelity only under W0 and six only under W1. For Qwen, two passed only under W0 and 15 only under W1. [GPT review summary](evaluation/summary.json) · [Qwen review summary](qwen38/evaluation/summary.json)

### Retrieval results

| Encoder | Raw | GPT W0 | GPT W1 | Qwen W0 | Qwen W1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| TF-IDF | 40/64 | 45/64 | 46/64 | 39/64 | 41/64 |
| Sentence-BERT | 58/64 | 50/64 | 45/64 | 47/64 | 52/64 |

| Encoder | GPT W1 minus Raw, percentage points (95% interval) | Qwen W1 minus Raw, percentage points (95% interval) |
| --- | ---: | ---: |
| TF-IDF | +9.4 (−3.1 to +21.9) | +1.6 (−10.9 to +14.1) |
| Sentence-BERT | −20.3 (−34.4 to −7.8) | −9.4 (−21.9 to +1.6) |

GPT W1's Sentence-BERT drop is the only one of these four intervals that excludes zero. Qwen W1's 52 Sentence-BERT points break down into 51 outright wins, two ties, and 11 misses. Preserve the difference between **points** and **wins** when drafting. The original Sentence-BERT score is the highest in the table, and the TF-IDF gains have intervals spanning zero. [GPT retrieval summary](retrieval/summary.json) · [Qwen retrieval summary](qwen38/retrieval/summary.json)

## 6. What went wrong and what remains open

| Failure or limitation | Evidence and implication for the report |
| --- | --- |
| **Rewrites changed the claim.** | The initial GPT W1 review tagged changed modality in 30 outputs, added outcomes in 26, added conditions in 19, and added mitigation in 17. These tags can overlap within a passage. Qwen W1's most frequent tag was an added transmission channel, in four outputs. Report these as observations from the initial review. |
| **Opening order was only partly standardized.** | W1 still left 21 GPT outputs impact-first and one unclear. Qwen W1 left 13 impact-first. The retrieval comparison consequently reflects the rewrites the models actually produced, with variation in opening, wording, length, and fidelity. |
| **H exposed copying and source leakage.** | Qwen copied the driver-first reference verbatim for all 64 inputs. It preserved the reference facts every time and matched opening order only for the 32 driver-first sources. GPT matched 27/32 driver-first and 13/32 impact-first sources, and imported financial source facts in 25 outputs. Interpret H using both scores. |
| **Similarity and factual fidelity came apart.** | The RG12 example below is a Sentence-BERT miss despite preservation of the key distinction. In RG07-A-D, GPT W1 improved the TF-IDF ranking while weakening an observed demand loss to a possible one in both same-card rewrites. A correct retrieval answer can coexist with factual errors. |
| **Different fact cards sometimes collapsed to the same wording.** | Qwen W1 used identical text for RG17-A-I and RG17-B-I, making a possible fee deferral sound realized. That produced two ties for each encoder in RG17. |
| **The benchmark is narrow by design.** | It uses 16 related clusters of short passages grounded in one issuer's disclosures and two generation runs with different runtimes. The results describe these prompts, models, and candidate pairs. The design leaves broader filing retrieval, model-wide conclusions, and the isolated effect of clause order open. |
| **Independent review is pending.** | Each author has four selected scenarios (RG08, RG09, RG16, RG17) and 48 outputs per model to review. Report agreement before adjudication when those ratings are available. For the current draft, identify the existing judgments as preliminary and attribute them to Codex. |

[GPT item annotations](evaluation/annotations.jsonl) · [Qwen item annotations](qwen38/evaluation/annotations.jsonl) · [RG07 passages](REWRITES.md#rg07) · [RG17 passages](REWRITES.md#rg17) · [Independent review procedure](evaluation/README.md#independent-author-review)

## 7. Worked example from RG12-B-I

**Question.** Can Sentence-BERT recover the timing of an increase in compliance costs after rewriting? In RG12, both cards concern new credit-rating requirements, revised procedures, and higher compliance costs. The distinguishing fact is duration. Card A limits the increase to implementation. Card B says the higher costs continue afterward.

| Role | Source passage and opening | Original wording | GPT W1 wording |
| --- | --- | --- | --- |
| Query | RG12-B-I, impact-first | “Our compliance costs rose during implementation and stayed higher afterward because new rules required us to revise our rating procedures.” | “… rise during the implementation period and remain elevated afterward …” |
| Same-fact candidate | RG12-B-D, driver-first | “… raised compliance costs during implementation and afterward.” | “… increased expenses both during the implementation phase and continuing thereafter.” |
| Distractor | RG12-A-D, driver-first | “… causing higher compliance costs only during implementation.” | “… increased compliance costs for us, which were realized only during the implementation period …” |

The query matches RG12-B-D because both describe costs that stay elevated. Both candidates are driver-first in the original design. The initial Codex review marked the query and both candidates faithful in both W1 runs. The full texts show the Qwen equivalents “remained elevated thereafter,” “during the implementation period and thereafter,” and “solely during the implementation period.” [RG12 fact cards](fact_cards.jsonl) · [All RG12 texts](REWRITES.md#rg12) · [Answer key](evaluation_key.jsonl)

| Sentence-BERT view | Cosine to same-fact candidate | Cosine to distractor | Higher-ranked candidate | Query points |
| --- | ---: | ---: | --- | ---: |
| Raw | 0.914063 | 0.851993 | RG12-B-D | 1 |
| GPT W1 | 0.864535 | 0.923328 | RG12-A-D | 0 |
| Qwen W1 | 0.904198 | 0.873368 | RG12-B-D | 1 |

**Interpretation for the draft.** The original text and Qwen W1 both ranked the correct passage first. Under GPT W1, the distractor became the closer candidate even though the initial review found the timing contrast preserved in the wording. Use this example to explain why the experiment evaluates fidelity separately from embedding-based retrieval. It illustrates how a ranking can fail and is one of the 64 queries summarized in Figure 3. [GPT cosine scores](retrieval/scores.jsonl) · [Qwen cosine scores](qwen38/retrieval/scores.jsonl)

## 8. Figures already made

### Figure 1. Opening order and factual fidelity

![Paired bar charts for opening order and factual fidelity in the originals and both models' W0 and W1 runs.](figures/style-content.png)

The left panel counts driver-first, impact-first, and unclear openings for the originals and all four model/condition combinations. The right panel counts factual-fidelity passes and fails for those four rewrite groups. Each row represents 64 passages. Use this near the first results table to show that W1's stylistic improvement was shared across models while its association with fidelity differed. The rewrite bars use initial Codex judgments. [Plot script](figures/plot_style_content.py)

### Figure 2. Wording before and after W1

![Six phrase counts shown for original passages, GPT W1, and Qwen W1.](figures/wording.png)

The chart shows how many of the 64 passages in each group contain each of six selected phrases. Matches are case-insensitive and a passage counts once for each phrase. For example, “may” occurs in 3 originals, 25 GPT W1 outputs, and 4 Qwen W1 outputs. “Is expected” occurs in 15 GPT W1 outputs and zero in the other two groups. These selected phrases illustrate framing, causality, and certainty. Length gives these counts additional context. Median lengths were 18 words in the originals, 36 in GPT W1, and 20 in Qwen W1, counting hyphenated words and words with internal apostrophes as one. Longer passages have more opportunities to include a phrase. Pair the figure with the short RG11-A-D excerpt in the report, where the initial review identified a shift from “raising our compliance costs” to “is expected to raise our compliance costs.” [Plot script](figures/plot_wording.py) · [Original passages](passages.jsonl) · [GPT W1 source records](generation/results.jsonl) · [Qwen W1 source records](qwen38/generation/results.jsonl) · [RG11-A-D texts](REWRITES.md#rg11-a-d)

### Figure 3. Sentence-BERT similarity and ranking changes

![Cosine similarity for the RG12 worked example and retrieval score changes across 64 queries for each W1 run.](figures/sentence-bert-similarity.png)

The left panel plots the two candidate cosines for the worked example in Raw, GPT W1, and Qwen W1. The farther-right dot ranks first. The right panel compares each W1 query's **retrieval points** with its Raw points. For GPT, 16 queries worsened, 45 were unchanged, and three improved. For Qwen, the counts are 10, 51, and three. The categories use the 0, 0.5, and 1 scoring rule, so moving from a win to a tie counts as worsening. Use the left panel to explain the metric and the right panel to put the individual example in context. [Plot script](figures/plot_similarity.py)

## 9. Suggested report structure and reproducibility

1. **Introduction.** Motivate the difference between moving a clause and changing a fact. State the question about style standardization, fidelity, and same-fact retrieval.
2. **Dataset and methods.** Describe the fact-card and opening-order pairing, the four themes, the frozen requests, W0/W1/H, the two generation runs, and both kinds of evaluation. Give the 16-scenario and 64-query denominators.
3. **Results.** Start with Figure 1 and the preliminary fidelity/order table. Use Figure 2 and the short RG11 wording excerpt to show what changed in the prose. Report both encoders in the retrieval table with the W1-minus-Raw intervals.
4. **Worked example and analysis.** Walk through RG12-B-I with Figure 3. Discuss when rewriting changed the underlying facts, when it preserved them and changed retrieval, and why H needs both fidelity and order scores.
5. **Limitations and conclusion.** Note the controlled inputs, paired scenarios, preliminary review, and separate exploratory material. The central conclusion is that style standardization, factual fidelity, and same-fact retrieval can move independently. Acknowledge Codex's role in benchmark drafting, code, analysis, and the initial output judgments.

To regenerate the original-subset figures from the saved rows, install Matplotlib and run `python` on each of `benchmarks/ratings/figures/plot_style_content.py`, `benchmarks/ratings/figures/plot_wording.py`, and `benchmarks/ratings/figures/plot_similarity.py` from the repository root. Retrieval can be rerun separately using the saved text and cached encoder. The offline check reproduced all query decisions and aggregate results for both models using temporary copies of the original Git bytes. The small cosine differences were below one millionth. A Windows checkout with CRLF can trip the evaluator's frozen-file checksum check, so preserve the original LF bytes when staging the benchmark for a rerun. [Original figure scripts](figures/) · [Retrieval commands](retrieval/README.md#reproduce) · [Qwen scoring setup](qwen38/README.md#reproduce-the-scores)
