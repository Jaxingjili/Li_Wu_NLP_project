# S&P Global Ratings risk disclosure experiment

Can a rewrite standardize how a risk disclosure is organized while preserving the financial facts that distinguish it from a similar disclosure? We tested factual fidelity, opening order, and retrieval of the same claim.

The main benchmark uses **64 synthetic passages** grounded in S&P Global's FY2024 Form 10-K. The accompanying filing exercise uses **four verbatim excerpts** selected from a separate FY2022 semantic chunk cache. The tables below use the controlled benchmark.

## 1. Build and verify the inputs

### Controlled benchmark

We read the archived FY2024 Form 10-K Item 1A and saved six evidence anchors for mechanisms such as transaction-based ratings revenue, ratings agency rotation, regulatory costs, and rating-related litigation. Each anchor records the SEC accession, filing heading or page, location in the archived extract, and whether the disclosure applies specifically to Ratings or to the parent company. We wrote hypothetical disclosures for an unnamed rating agency using these mechanisms. [Filing anchors](sources.jsonl)

We created 16 scenarios across four themes, with four scenarios per theme. Each scenario contains two fact cards, A and B. A fact card records the agency's role, driver, transmission channel, outcome, direction, certainty, and any stated timing or scope. The A and B cards differ in one declared field. We wrote each card in both driver-first and impact-first order, giving four passages per scenario, 32 fact cards, and 64 source passages overall. RG01 was reserved for the pilot. The formal set uses RG02 through RG17. [Fact cards](fact_cards.jsonl) · [Passage review](review.md)

For example, both RG17 cards say that wider credit spreads led corporate issuers to postpone offerings that the agency had been engaged to rate. Related rating fees were payable at issuance. Card A says receipt **could** be deferred until the following quarter. Card B says receipt **was** deferred until then. A driver-first query based on card A is matched against the impact-first version of A and the impact-first version of B. The intended answer and the distractor follow from the card IDs. [Retrieval answer key](evaluation_key.jsonl)

The input checks verify 16 complete groups, two cards differing in the declared field, four unique passages per group, and two distinct and correctly labeled candidates per query. A manifest freezes the input hashes. Semantic equivalence of each pair was reviewed in an initial pass, with independent author review pending. [Snapshot validator](validate.py) · [Input manifest](manifest.json)

### How the real 10-K semantic chunks were made

The real-text examples start with a plain-text archive of S&P Global's FY2022 Item 1A, SEC accession `0000064040-23-000058`. We matched the extract's SHA-256 to the existing Risk index and reused the corresponding cached chunks. The source-preserving algorithm that built the cache worked as follows. [FY2022 Form 10-K](https://www.sec.gov/Archives/edgar/data/64040/000006404023000058/spgi-20221231.htm)

1. **Keep sentence spans.** The splitter used sentence-ending punctuation with exceptions for abbreviations, initials, acronyms and numbered Item headings. It kept start and end offsets in the source text. An overlong sentence could be split into smaller spans at a clause, whitespace or token boundary so all text remained recoverable.
2. **Embed neighboring sentence windows.** For each sentence position, the algorithm formed a window containing that sentence and up to one sentence on either side. If the window exceeded 510 content tokens, it dropped a neighboring sentence, left first, then right. It used `BAAI/bge-base-en-v1.5` and normalized the encoder's `[CLS]` vector for each window. The 510-token budget reserved two positions for `[CLS]` and `[SEP]`. [Pinned BGE checkpoint](https://huggingface.co/BAAI/bge-base-en-v1.5/tree/a5beb1e3e68b9ab74eb54cfd186867f64f240e1a)
3. **Find topic boundaries.** For each adjacent pair of contextual windows it computed cosine distance, `1 − cosine`. It calculated the 90th percentile within the filing section using linear interpolation. A distance strictly above that threshold marked a split after the current sentence. The percentile was computed per section and the boundaries were determined before excerpt selection.
4. **Apply the length safeguard.** Between semantic boundaries, the index packed consecutive source spans up to 510 content tokens per chunk. It split at the last fitting span when necessary. The final chunks had zero overlap, and concatenating them recovered the complete extract. The archived FY2022 Item 1A had 356 sentence units and 53 final chunks, with 36 semantic boundaries, 16 length safeguards, and one end-of-document boundary.

### How we selected the four excerpts

We chose one contiguous, ratings-related passage from each of four cached chunks. We kept enough neighboring sentences to retain material qualifiers and selected excerpts of about 150 BGE content tokens or fewer. For example, the 502-token chunk 29 includes a broad discussion of macroeconomic conditions. We selected its 85-token sentence about issuance volume and rating transactions, starting after the extracted page marker. Counts use the BGE tokenizer without special tokens.

| Risk focus | Chunk | Parent characters | Parent tokens | Boundary after parent | Excerpt characters | Excerpt tokens |
| --- | ---: | --- | ---: | --- | --- | ---: |
| Debt issuance and rating volume | 29 | 45872–48753 | 502 | Length safeguard | 47570–48051 | 85 |
| Demand for credit ratings | 21 | 33049–35858 | 506 | Length safeguard | 33586–34126 | 92 |
| Rating regulation and compliance costs | 20 | 30653–33049 | 438 | Length safeguard | 32287–33047 | 148 |
| Litigation and reputation | 47 | 74829–77681 | 505 | Semantic split | 76166–76642 | 84 |

Chunk numbers are one-based. Character offsets are zero-based with an exclusive end in the archived Item 1A text. We verified that every byte-for-byte excerpt sits inside its recorded parent chunk and confirmed its checksum and token count. The archive index includes the accession, SEC filing link, and checksums for the full extract and the selected slice. [Excerpt provenance](real_excerpt_index.jsonl)

## 2. Freeze the prompts and request list

The same `pilot-v1` templates were applied to all 64 formal passages.

| Condition | Request |
| --- | --- |
| W0 | Rewrite the source in plain financial disclosure prose, starting with the driver. Preserve the meaning and aim for roughly the original length with room for material conditions. |
| W1 | Use W0 with explicit instructions to retain the stated roles, direction, transmission, outcomes, certainty, conditions, quantities, timing, and mitigation. Leave unstated details unspecified. |
| H | Infer the opening order of the source and apply it to the fixed reference, “A two-day outage at our distribution center could delay customer shipments.” Preserve the facts of the reference and return the rewritten reference. |

The request assembler produced one message per passage and condition. Each request includes the source and instruction, with the fixed reference appended for H. The fact cards, order labels, and retrieval answers are used by evaluation. A local check matches every request to the exact prompt and source text and verifies the hashes of the source, prompt code, and request list. [Frozen settings and messages](generation/README.md)

## 3. Run Azure and reconcile the outputs

The formal run used Azure OpenAI v1 Responses with deployment `gpt-4.1-mini`. A read-only check before and after generation verified version `gpt-4.1-mini-2025-04-14`. All conditions used the same 512-token output cap and disabled response storage. The runner records each completed response with its passage ID, condition, exact request checksum, and token usage. The local private log also contains provider response IDs. Checkpointing allows completed items to be reused when resuming a run.

All **192 outputs** were returned, 64 per condition, with 19,359 input tokens and 5,848 output tokens reported by Azure. The shared result file retains the generated text for every condition. The same Azure deployment name and W0/W1 prompt templates were applied to the four real excerpts in a separate eight-output pilot. In chunk 20, W1 kept the possibility of higher operating costs but added an expectation of higher compliance expenses and operational complexity. The four real excerpts are qualitative checks. [Azure run summary](generation/run_summary.json) · [All formal outputs](generation/results.jsonl)

## 4. Evaluate fidelity and opening order

We shuffled the 192 outputs with seed `20261211`. The first pass recorded the observed claims and classified the first substantive clause as driver-first, impact-first, or unclear. The second pass compared W0 and W1 with the original and fact card, with the W0/W1 identity hidden in the scoring view. H was compared with the fixed reference, and its target order came from the original financial input. A material omission, change, or unsupported addition failed fidelity. Order was scored separately even when the facts failed.

| Condition | Faithful | Required order | Both |
| --- | ---: | ---: | ---: |
| W0 | 29/64 | 34/64 | 13/64 |
| W1 | 10/64 | 42/64 | 9/64 |
| H | 38/64 | 40/64 | 25/64 |

W1 improved opening order but lowered fidelity in the initial review. Of the 64 matched W0/W1 pairs, 25 were faithful only under W0 and six only under W1. For example, `RG11-A-D` says compliance costs had risen. W1 put the new regulation first but changed the increase to an expectation. W1 averaged 44.8 output tokens compared with 28.3 for W0, and common errors included added outcomes and changed certainty. H imported input facts in 25 outputs. Copying the reference would pass both checks on 32/64 inputs because half have a driver-first opening. [Annotations and error counts](evaluation/README.md)

These are initial Codex judgments. A few outputs had already been seen in generation checks. Independent author review is pending. The packet contains four complete groups, RG08, RG09, RG16, and RG17, with 48 outputs for each author to score separately. [Author review packet](evaluation/author_review)

## 5. Compare retrieval on original and rewritten text

For each of the 64 passages, the retrieval task uses two candidates from the same scenario and the opposite source order. One candidate expresses the query's fact card, and the other expresses the competing card. The query and both candidates use the same view each time, either all original text, all W0, or all W1. The scorer compares their cosine similarities. A correctly ranked match earns 1 point, a miss earns 0, and a tie earns 0.5. Candidate IDs and labels stay fixed across the three views.

- **TF-IDF.** Fit one vocabulary and inverse document frequency on the 64 original passages using word unigrams and bigrams. Reuse that fit to encode W0 and W1.
- **Sentence-BERT.** Encode the passages with the pinned `sentence-transformers/all-mpnet-base-v2` checkpoint on CPU, normalize the sentence embeddings, and rank by cosine. The longest input was 100 tokens, below its 384-token limit.
- **Paired inference.** Compute the W1-minus-original score difference for every query. Draw 16 scenarios with replacement 2,000 times, carrying all four queries together for each draw. Use the 2.5th and 97.5th percentiles of the resulting paired differences. W0 is a descriptive comparison. [Scoring rules and pinned revision](retrieval/README.md)

| Encoder | Original | W0 | W1 | W1 minus original | 95% paired interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| TF-IDF | 40/64 | 45/64 | 46/64 | +9.4 pp | −3.1 to +21.9 pp |
| Sentence-BERT | 58/64 | 50/64 | 45/64 | −20.3 pp | −34.4 to −7.8 pp |

In `RG12-B-I`, the query and correct match state that compliance costs stay higher after implementation. The distractor limits the increase to implementation. Sentence-BERT ranked the original correct pair above the distractor (0.914 vs. 0.852), but reversed that ranking on W1 (0.865 vs. 0.923). The initial review judged all three W1 texts faithful on that comparison. In this test set, original text with Sentence-BERT had the highest observed accuracy, and the TF-IDF estimate for W1 included zero. [All candidate scores](retrieval/scores.jsonl)

## 6. Verify and share the artifacts

The original passages, Azure outputs, and initial judgments join by `passage_id` and, for model outputs, `condition`. Retrieval rows use the same passage ID plus encoder and text view.

| Artifact | Records |
| --- | --- |
| [Formal source passages](passages.jsonl) and [fact cards](fact_cards.jsonl) | 64 passages and 32 cards |
| [Frozen request list](generation/requests.jsonl) and [Azure outputs](generation/results.jsonl) | 192 requests and 192 rewrites |
| [Fidelity and order judgments](evaluation/annotations.jsonl) | 192 initial decisions |
| [Retrieval scores](retrieval/scores.jsonl) and [retrieval manifest](retrieval/summary.json) | 384 graded queries and paired summaries |

Run from the repository root:

```sh
python3 benchmarks/ratings/validate.py
PYTHONPATH=src python3 benchmarks/ratings/generation/verify.py --results benchmarks/ratings/generation/results.jsonl
python3 benchmarks/ratings/evaluation/summarize.py
python3 benchmarks/ratings/retrieval/evaluate.py --verify-example
python3 benchmarks/ratings/retrieval/evaluate.py --output outputs/ratings_retrieval
```

With the archived 10-K text available at `YEAR/ACCESSION.txt` under a local directory, pass `--item-1a-dir PATH` to the first command to verify the filing anchors and excerpt slices. The retrieval run uses the pinned public embedding checkpoint and can use an offline cache. It uses the already saved Azure outputs. The stage-six rerun reproduced the published retrieval score checksum.

Codex assisted with benchmark drafting, code, analysis and the initial output judgments.
