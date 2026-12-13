# S&P Global Ratings risk disclosure experiment

We tested whether an LLM can standardize the opening of a financial disclosure while preserving the facts that distinguish it from a similar passage. GPT-4.1 mini and Qwen3.8-27B each ran the same 192 requests on 64 synthetic source passages. The formal benchmark contains 384 outputs. [Read all rewrites side by side](REWRITES.md)

## Results

### Factual fidelity and opening order

Joint passes require both correct facts and the target opening order. The table contains initial single-reviewer Codex judgments. Independent author review is pending. [Review procedure and packets](evaluation/README.md)

![Opening order and factual fidelity. From W0 to W1, driver-first openings rise from 34 to 42 for GPT and from 37 to 51 for Qwen. Faithful rewrites fall from 29 to 10 for GPT and rise from 39 to 52 for Qwen.](figures/style-content.png)

*Figure 1. Both models opened more often with the cause under W1. The number of faithful rewrites moved in opposite directions, falling by 19 for GPT-4.1 mini and rising by 13 for Qwen3.8-27B.*

| Condition | GPT faithful | Qwen faithful | GPT correct order | Qwen correct order | GPT both | Qwen both |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| W0 | 29/64 | 39/64 | 34/64 | 37/64 | 13/64 | 22/64 |
| W1 | 10/64 | 52/64 | 42/64 | 51/64 | 9/64 | 42/64 |
| H | 38/64 | 64/64 | 40/64 | 32/64 | 25/64 | 32/64 |

GPT-4.1 mini preserved the facts under W0 only for 25 of the matched sources and under W1 only for six. The corresponding Qwen counts were two and 15. Qwen copied the H reference for all 64 inputs, matching the 32 driver-first inputs and missing all 32 impact-first inputs. GPT-4.1 mini imported financial source details into 25 H outputs. [Azure judgments](evaluation/annotations.jsonl) · [Torch judgments](qwen38/evaluation/annotations.jsonl)

### Wording and factual changes

![Counts for six selected phrases in the originals and both W1 runs. “May” appears in 3 original, 25 GPT W1, and 4 Qwen W1 passages.](figures/wording.png)

*Figure 2. The six phrases illustrate risk framing, cause-and-effect wording, and certainty. Counts use case-insensitive whole-phrase matches, with each of the 64 passages counted at most once per phrase.*

In RG11-A-D, both W1 rewrites opened with the cause. GPT-4.1 mini changed an observed increase in compliance costs to an expectation, while Qwen3.8-27B retained the observed increase. [Full RG11-A-D passages](REWRITES.md#rg11-a-d)

| Text | Compliance cost wording |
| --- | --- |
| Original | “… **raising** our compliance costs …” |
| GPT-4.1 mini W1 | “… **is expected to raise** our compliance costs …” |
| Qwen3.8-27B W1 | “… **increased** our compliance costs …” |

### Same-fact retrieval

Scores are points across 64 queries. A correct choice earns one point, a tie earns half, and a miss earns zero. Both runs reproduced the same original-text similarities. [Azure scores](retrieval/scores.jsonl) · [Torch scores](qwen38/retrieval/scores.jsonl)

| Encoder | Original | GPT W0 | GPT W1 | Qwen W0 | Qwen W1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| TF-IDF | 40/64 | 45/64 | 46/64 | 39/64 | 41/64 |
| Sentence-BERT | 58/64 | 50/64 | 45/64 | 47/64 | 52/64 |

The original text scored highest with Sentence-BERT. The table below shows each run's W1-minus-original change in percentage points with a 95% scenario-bootstrap interval.

| Encoder | GPT W1 minus original | Qwen W1 minus original |
| --- | ---: | ---: |
| TF-IDF | +9.4 pp (−3.1 to +21.9) | +1.6 pp (−10.9 to +14.1) |
| Sentence-BERT | −20.3 pp (−34.4 to −7.8) | −9.4 pp (−21.9 to +1.6) |

![Sentence-BERT comparison for RG12-B-I and all-query W1 ranking changes. The GPT W1 distractor scores 0.923, above the same-fact candidate's 0.865. Across 64 queries, GPT worsens on 16 and improves on 3, while Qwen worsens on 10 and improves on 3.](figures/sentence-bert-similarity.png)

*Figure 3. The RG12-B-I query and its same-fact candidate say that costs stayed higher after implementation. The distractor limits the increase to the implementation period. Sentence-BERT ranked the distractor first for GPT W1 even though the initial review found that all three rewrites preserved the timing distinction. The right panel counts changes in retrieval points across the 64 queries, with ties worth half a point.* [RG12 rewrites](REWRITES.md#rg12)

- **RG07-A-D.** Azure W1 improved the TF-IDF ranking from a miss (0.147 vs. 0.161 on the original texts) to a hit (0.493 vs. 0.405). Both W1 rewrites of the matching fact card weakened an observed demand loss to a possible one. [RG07 rewrites](REWRITES.md#rg07)
- **RG17.** Qwen W1 generated identical wording for RG17-A-I and RG17-B-I, making a possible fee deferral sound like one that had already occurred. This tied both candidates on two queries for each encoder. [RG17 rewrites](REWRITES.md#rg17)

## Controlled benchmark

The 64 synthetic passages come from 16 scenarios grounded in six evidence anchors from S&P Global's FY2024 Form 10-K Item 1A. Each scenario has two fact cards that differ in one declared field, such as direction, scope, or certainty. Each card has a driver-first and an impact-first version. The manifest records the input hashes and the answer key records which opposite-order candidate shares the query's fact card. [Filing anchors](sources.jsonl) · [Fact cards](fact_cards.jsonl) · [Source passages](passages.jsonl) · [Answer key](evaluation_key.jsonl) · [Manifest](manifest.json)

The formal scenarios are RG02 through RG17. The [early Qwen2.5 pilot](../../pilot/README.md) used 16 other passages. RG01 was a four-passage Azure setup check. The Torch smoke test used RG02 and its 12 outputs are included in the 192 formal Qwen outputs.

## Generation

| Condition | Request |
| --- | --- |
| W0 | Rewrite the source in plain financial disclosure prose, starting with the risk driver. Preserve the meaning and aim for roughly the original length with room for material conditions. |
| W1 | Apply W0 and add explicit instructions to preserve roles, direction, transmission, outcomes, certainty, conditions, quantities, timing, and mitigation. Leave unstated details unspecified. |
| H | Infer the source's opening order and apply it to the fixed reference, “A two-day outage at our distribution center could delay customer shipments.” Preserve the reference facts. |

Each model received the same English messages with a 512-token output cap. Fact cards, source-order labels, and retrieval answers were used for evaluation. [Frozen requests](generation/requests.jsonl) · [Azure setup](generation/README.md) · [Torch setup](qwen38/README.md)

| Model | Runtime | Outputs | Input tokens | Output tokens |
| --- | --- | ---: | ---: | ---: |
| GPT-4.1 mini, version 2025-04-14 | Azure OpenAI v1 Responses | 192 | 19,359 | 5,848 |
| Qwen3.8-27B | NYU Torch CPU, BF16, greedy decoding, thinking disabled | 192 | 21,035 | 4,401 |

The JSONL outputs retain the passage ID, condition, exact generated text, request checksum, and token counts. [Azure outputs](generation/results.jsonl) · [Torch outputs](qwen38/generation/results.jsonl)

## Evaluation and reproduction

The fidelity assessment checks whether W0 and W1 retain the source facts and whether H retains the fixed reference facts. The order assessment labels the first substantive clause. W0 and W1 target a driver-first opening. H targets the source's opening. [Evaluation procedure](evaluation/README.md)

For retrieval, each query has one same-fact candidate and one distractor from the same scenario. Both candidates use the opposite source order. Query and candidates are all original, all W0, or all W1 in a given comparison. TF-IDF uses word unigrams and bigrams fitted once on the original passages. Sentence-BERT uses normalized embeddings from a pinned checkpoint. The paired bootstrap resamples all four queries per scenario together across 2,000 draws. [Retrieval procedure](retrieval/README.md)

Use the linked commands to verify the inputs, regenerate outputs, or reproduce scoring from the published JSONL. [Input validation](README.md#verify-the-snapshot) · [Azure generation](generation/README.md) · [Torch generation and scoring](qwen38/README.md) · [Retrieval commands](retrieval/README.md)

With Matplotlib installed, regenerate the figures from the saved JSONL files by running these commands from the repository root.

```sh
python benchmarks/ratings/figures/plot_style_content.py
python benchmarks/ratings/figures/plot_wording.py
python benchmarks/ratings/figures/plot_similarity.py
```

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
