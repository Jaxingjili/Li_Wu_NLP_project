# Li_Wu_NLP_project

The 16-passage Qwen2.5 pilot tested the rewrite workflow before the formal benchmark. [Pilot workflow and results](pilot/README.md)

The formal S&P Ratings benchmark compares GPT‑4.1 mini on Azure and Qwen3.8‑27B on NYU Torch. [Formal experiment report](benchmarks/ratings/REPORT.md) · [All 384 rewrites](benchmarks/ratings/REWRITES.md) · [Benchmark files](benchmarks/ratings/README.md)

The expanded benchmark covers 64 scenarios and 256 source passages. [Expanded results and reproduction steps](benchmarks/ratings/expansion/REPORT_CN.md)

This NLP course project studies what companies disclose in 10-K risk factors and how they draft those disclosures. Moving a natural-gas price increase from the beginning of a sentence to the end can preserve the claim. Changing a contract’s price reset from 90 days to 30 days changes the exposure.

## Experimental workflow

1. Write matched examples with controlled facts and drafting order.
2. Use GPT‑4.1 mini and Qwen3.8‑27B to standardize the writing or transfer the opening order to a fixed reference passage.
3. Score factual fidelity and opening order. Compare retrieval on the original passages and rewrites with TF-IDF and Sentence-BERT.

## Data and handoffs

The intended empirical source is annual 10-K Item 1A (Risk Factors). Analytext is a candidate source. Our teammate has inspected some 10-K data, and the exact files and coverage are still unknown.

- **10-K data inventory.** Our teammate can record the files, coverage, and record format in [the data handoff questionnaire](docs/data_handoff.md). Loader development will begin once we have the actual format.
- **Azure access.** The formal benchmark used the deployment recorded in the generation run configuration. Environment placeholders are available for rerunning generation. [Generation setup](benchmarks/ratings/generation/README.md)

## Directory guide

| Path | Purpose |
| --- | --- |
| `docs/` | Data handoff questionnaire |
| `src/risk_disclosure/` | Azure and HPC rewrite runners |
| `pilot/` | Pilot instructions, rewrites, inputs, and item-level scores |
| `benchmarks/ratings/` | Formal inputs, outputs, evaluation, retrieval code and experiment summary |
| `data/raw/` | Local copies of source data |
| `data/processed/` | Local data prepared for analysis |
| `outputs/` | Local rewrites and evaluation results |
| `tests/` | Future tests |
