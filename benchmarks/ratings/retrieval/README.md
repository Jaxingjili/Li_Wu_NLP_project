# S&P Ratings same-fact retrieval

The query succeeds if the encoder ranks the passage on the same fact card above the other card in the same scenario. Both candidates have the opposite source drafting order. The original passages, W0 rewrites and W1 rewrites each use the same 64 queries, candidate IDs and answer keys. A tie counts as half a match.

## Results

| Encoder | Original | W0 | W1 | W1 minus original | 95% paired bootstrap interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| TF-IDF | 40/64 (62.5%) | 45/64 (70.3%) | 46/64 (71.9%) | +9.4 pp | −3.1 to +21.9 pp |
| Sentence-BERT | 58/64 (90.6%) | 50/64 (78.1%) | 45/64 (70.3%) | −20.3 pp | −34.4 to −7.8 pp |

W1 changed 12 TF-IDF misses into hits and 6 hits into misses. The TF-IDF interval includes zero. For Sentence-BERT, W1 changed 3 misses into hits and 16 hits into misses. The interval estimates the paired difference by resampling all four queries of each of the 16 scenarios together, using 2,000 draws. W0 is a descriptive comparison.

### Two inspected matches

- **Sentence-BERT, RG12-B-I.** The query and correct match say the higher compliance costs persist after implementation. The distractor says the rise is limited to implementation. With original text, the correct match scores 0.914 versus 0.852 for the distractor. With W1, the correct match scores 0.865 versus 0.923 for the distractor. All three W1 texts preserved their timing distinction under the initial fidelity review, so the wrong match can occur even with faithful rewrites.
- **TF-IDF, RG07-A-D.** The query and correct match link loss of demand to mandatory rotation to a different rating agency. The distractor uses removal of a rating requirement. W1 moved the correct match ahead of the distractor (0.493 vs. 0.405), reversing the original ranking (0.147 vs. 0.161). Both W1 rotation passages also weakened an observed demand loss to a possible one. A retrieval hit alone cannot establish factual fidelity.

The fidelity labels used to interpret these examples are a single-reviewer initial assessment. [Fidelity review](../evaluation/README.md)

## Reproduce

TF-IDF uses word unigrams and bigrams. The vectorizer is fit once on the original text and reused for all conditions. Sentence-BERT uses normalized embeddings and cosine similarity with a pinned model snapshot. The longest encoder input measured 100 tokens, below the snapshot's 384-token limit. [Pinned model files](https://huggingface.co/sentence-transformers/all-mpnet-base-v2/tree/e8c3b32edf5434bc2275fc9bab85f82640a19130)

See the exact dependency versions and input checksums in the [run summary](summary.json). The output file includes all 384 scored queries with both candidate similarities and the ranking decision. [Per-query scores](scores.jsonl)

From the repository root, check scoring on a small example:

```sh
python3 benchmarks/ratings/retrieval/evaluate.py --verify-example
```

With NumPy, scikit-learn, PyTorch and Sentence Transformers available, run the benchmark on CPU:

```sh
python3 benchmarks/ratings/retrieval/evaluate.py --output outputs/ratings_retrieval
```

For an existing model cache, add `--cache-dir PATH --local-files-only`. Models and tokenizers are loaded from that exact revision. Text encoding runs locally.
