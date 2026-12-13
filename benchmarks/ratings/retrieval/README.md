# Same-fact retrieval for the original subset

This page documents the original 64-query run. [Full 256-query results](../REPORT.md#same-fact-retrieval) · [Full benchmarking commands](../expansion/REPORT.md#reproduce-the-results)

Each of the 64 queries ranks two opposite-order passages from the same scenario. One candidate shares the query's fact card and the other uses the competing card. Candidate IDs stay fixed for original text, W0, and W1. Both candidates and the query use the same text view. Correct choices earn one point and ties earn half. [Formal results](../REPORT.md#same-fact-retrieval)

TF-IDF uses word unigrams and bigrams fitted once on the original passages. Sentence-BERT compares the cosine of normalized embeddings from a pinned checkpoint. The bootstrap estimates the paired W1-minus-original difference by drawing 16 scenarios with replacement 2,000 times and carrying all four queries in each draw. [Pinned embedding checkpoint](https://huggingface.co/sentence-transformers/all-mpnet-base-v2/tree/e8c3b32edf5434bc2275fc9bab85f82640a19130)

Each run has 384 score records across two encoders and three text views. The records contain the candidate similarities and ranking decisions. The JSON summaries retain dependency versions, checksums, and paired intervals. [Azure query scores](scores.jsonl) · [Azure score JSON](summary.json) · [Torch query scores](../qwen38/retrieval/scores.jsonl) · [Torch score JSON](../qwen38/retrieval/summary.json)

## Reproduce

From the repository root, check scoring on a known example.

```sh
python3 benchmarks/ratings/retrieval/evaluate.py --verify-example
```

With NumPy, scikit-learn, PyTorch, and Sentence Transformers installed, rerun retrieval from the saved Azure outputs.

```sh
python3 benchmarks/ratings/retrieval/evaluate.py --output outputs/ratings_retrieval
```

For an existing model cache, set `HF_HUB_OFFLINE=1` and add `--cache-dir PATH --local-files-only`. The same script evaluates the staged Torch data. [Torch scoring commands](../qwen38/README.md#reproduce-the-scores)
