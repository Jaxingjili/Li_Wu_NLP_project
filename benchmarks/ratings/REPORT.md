# S&P Global Ratings risk disclosure experiment

We tested whether a language model can standardize the opening of a risk disclosure while preserving the facts that distinguish it from a similar passage. The benchmark covers **64 scenarios and 256 source passages**. GPT-4.1 mini and Qwen3.8-27B each completed the same 768 requests, producing **1,536 rewrites in total**. [Source passages](expansion/passages.jsonl) · [GPT outputs](expansion/generation/results.jsonl) · [Qwen outputs](expansion/qwen/generation/results.jsonl)

## Controlled benchmark

The original 16 scenarios (RG02–RG17) contribute 64 passages. The 48 added scenarios (RG18–RG65) contribute 192 passages, with 12 new scenarios in each of the four ratings-risk themes. Each scenario has two fact cards that differ in one declared field. Each card is written twice, with either the driver or the impact first. Four passages per scenario yield 256 passages from 128 fact cards.

Fourteen evidence anchors from S&P Global's FY2024 Form 10-K Item 1A informed the scenarios. The events, conditions, and outcomes on the fact cards are controlled hypothetical variants. The frozen manifest records the input hashes, and the answer key records each query's matching passage and distractor. [Filing anchors](expansion/sources.jsonl) · [Fact cards](expansion/fact_cards.jsonl) · [Answer key](expansion/evaluation_key.jsonl) · [Manifest](expansion/manifest.json)

## Generation

| Condition | Request |
| --- | --- |
| W0 | Rewrite the source in plain financial disclosure prose, starting with the risk driver. Preserve the meaning and aim for roughly the original length with room for material conditions. |
| W1 | Apply W0 and add explicit instructions to preserve roles, direction, transmission, outcomes, certainty, conditions, quantities, timing, and mitigation. Leave unstated details unspecified. |
| H | Infer the source's opening order and apply it to the fixed reference, “A two-day outage at our distribution center could delay customer shipments.” Preserve the reference facts. |

Both models received the same English messages with a 512-token output cap. The original 192 requests and outputs per model were reused, and each model completed 576 new requests under the same prompt conditions. Each JSONL row retains the passage ID, condition, generated text, request checksum, and token counts. [Frozen requests](expansion/generation/requests.jsonl) · [Azure settings](expansion/generation/run_config.json) · [Torch settings](expansion/qwen/generation/run_summary.json)

| Model | Runtime | Original outputs | New outputs | Total outputs | Input tokens | Output tokens |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| GPT-4.1 mini, version 2025-04-14 | Azure OpenAI | 192 | 576 | 768 | 79,740 | 25,438 |
| Qwen3.8-27B | NYU Torch CPU, BF16, greedy decoding, thinking disabled | 192 | 576 | 768 | 86,468 | 20,241 |

## Results

### Same-fact retrieval

Each query has two candidates from the same scenario, both written in the order opposite to the query's source passage. One candidate shares its fact card and the other changes one fact. The query and candidates all use the same text view, either original, W0, or W1. A correct ranking earns one point, a tie earns half a point, and a miss earns zero.

| Queries | Encoder | Original text | GPT W0 | GPT W1 | Qwen W0 | Qwen W1 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| All 256 | TF-IDF | 185 | 168 | 180 | 172 | 178 |
| All 256 | Sentence-BERT | 212 | 178 | 169 | 183 | 196 |
| 192 added | TF-IDF | 146 | 126 | 136 | 133 | 138 |
| 192 added | Sentence-BERT | 154 | 128 | 124 | 136 | 144 |

Across all 256 queries, Sentence-BERT earned 212 points on the original texts, 169 on GPT W1, and 196 on Qwen W1. The paired W1-minus-original differences were −16.8 and −6.3 percentage points, respectively. The 95% scenario-bootstrap intervals were [−23.8, −9.0] for GPT and [−12.1, −0.4] for Qwen.

On the 192 added queries alone, the declines were 15.6 percentage points for GPT and 5.2 for Qwen. The intervals were [−23.4, −7.8] and [−12.0, +1.6] percentage points. GPT's decline recurred in the new batch. The new-batch interval for Qwen and the new-batch TF-IDF intervals for both models included zero. [GPT score summary](expansion/retrieval/summary.json) · [Qwen score summary](expansion/qwen/retrieval/summary.json)

For RG18-A-D, GPT W1 changed “only at quarter-end” to “primarily at the end of the quarter,” and Sentence-BERT switched from the matching passage to the distractor. For RG21-A-D, the ranking improved even though the rewrite introduced uncertainty about an impact the source described as having already occurred. Retrieval measures candidate ranking. Evaluating factual fidelity requires a separate check of the text. [Query-level scores](expansion/retrieval/scores.jsonl) · [GPT outputs](expansion/generation/results.jsonl)

### Factual fidelity and opening order

The H prompt asks each model to retain the fixed reference facts and match the source passage's opening order. The table reports the initial Codex review for GPT and the verified exact-reference matches against the target order for Qwen. A joint pass requires both criteria.

| Model and scope | Reference facts preserved | Opening order matched | Both |
| --- | ---: | ---: | ---: |
| GPT, all 256 H outputs | 168/256 | 150/256 | 99/256 |
| Qwen, all 256 H outputs | 256/256 | 128/256 | 128/256 |
| GPT, 192 added H outputs | 130/192 | 110/192 | 74/192 |
| Qwen, 192 added H outputs | 192/192 | 96/192 | 96/192 |

Qwen reproduced the driver-first reference sentence on all 256 H requests. That satisfied the order requirement on the 128 driver-first targets. On the 128 impact-first targets, it preserved the facts and opened with the driver every time. The scoring dimensions capture two separate capabilities. [GPT original H review](evaluation/summary.json) · [GPT added H review](expansion/evaluation/azure_h_additions_summary.json) · [Qwen exact-match summary](expansion/qwen/generation/run_summary.json)

Passage-level W0/W1 fidelity and opening-order judgments cover the **original 64 passages**. In that subset, GPT's faithful rewrites fell from 29 under W0 to 10 under W1, and Qwen's rose from 39 to 52. Review of the added W0/W1 outputs and independent author review are pending. The original figures and side-by-side examples document the 16-scenario subset. [Original subset analysis and figures](REPORT_DRAFTING_BRIEF.md) · [Original rewrites](REWRITES.md)

## Evaluation and reproduction

Run `python3 benchmarks/ratings/expansion/validate.py` from the repository root to check the 64-scenario snapshot. TF-IDF fits word unigrams and bigrams on the 256 original passages. Sentence-BERT uses the pinned encoder and normalized embeddings. The paired bootstrap resamples scenarios across 2,000 draws, keeping the four related queries together. [Snapshot verification](README.md#verify-the-snapshot) · [Scoring and rerun commands](expansion/REPORT.md#reproduce-the-results)

The findings describe a controlled benchmark drawn from one company's disclosures under a fixed prompt set. The 16-passage Qwen2.5 pilot and the four FY2022 filing excerpts below are separate exploratory exercises. [Pilot workflow and results](../../pilot/README.md)

## Real filing excerpts

The filing exercise used four verbatim FY2022 Item 1A excerpts, with eight exploratory GPT-4.1 mini W0/W1 outputs. The formal results above use only the synthetic benchmark. In chunk 20, W1 retained the possibility of higher operating costs and added an expectation of higher compliance expenses and operational complexity.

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

To verify the filing anchors and excerpt offsets locally, pass `--item-1a-dir PATH` to the input validator with the archived text stored at `YEAR/ACCESSION.txt`.

Codex assisted with benchmark drafting, code, analysis, and the initial output judgments.
