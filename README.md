# Li_Wu_NLP_project

The formal S&P Ratings benchmark contains **64 scenarios and 256 source passages**. GPT-4.1 mini on Azure and Qwen3.8-27B on NYU Torch each generated 768 rewrites, for 1,536 outputs in total. [Experiment report](benchmarks/ratings/REPORT.md) · [Benchmark files and model outputs](benchmarks/ratings/README.md)

This NLP course project studies what companies disclose in 10-K risk factors and how they draft those disclosures. Moving a natural-gas price increase from the beginning of a sentence to the end can preserve the claim. Changing a contract’s price reset from 90 days to 30 days changes the exposure.

## Experimental workflow

1. Write matched examples with controlled facts and drafting order.
2. Use GPT‑4.1 mini and Qwen3.8‑27B to standardize the writing or transfer the opening order to a fixed reference passage.
3. Score reference fidelity and opening order for H. Review W0/W1 fidelity and order on the original subset, and evaluate retrieval across all 256 passages with TF-IDF and Sentence-BERT.

## Data and handoffs

The controlled benchmark draws on S&P Global's FY2024 Form 10-K Item 1A risk factors. A separate filing exercise uses four verbatim FY2022 excerpts. The 16-passage Qwen2.5 pilot tested the rewrite workflow before the formal benchmark. [Filing examples](benchmarks/ratings/REPORT.md#real-filing-excerpts) · [Pilot workflow and results](pilot/README.md)

- **10-K data inventory.** Our teammate can record the files, coverage, and record format in [the data handoff questionnaire](docs/data_handoff.md). Loader development will begin once we have the actual format.
- **Azure access.** The formal benchmark used the deployment recorded in the generation run configuration. Environment placeholders are available for rerunning generation. [Generation setup](benchmarks/ratings/generation/README.md)

## Directory guide

| Path | Purpose |
| --- | --- |
| `docs/` | Data handoff questionnaire |
| `src/risk_disclosure/` | Azure and HPC rewrite runners |
| `pilot/` | Pilot instructions, rewrites, inputs, and item-level scores |
| `benchmarks/ratings/` | Main experiment report, 256-passage benchmark, model outputs, and evaluation |
| `data/raw/` | Local copies of source data |
| `data/processed/` | Local data prepared for analysis |
| `outputs/` | Local rewrites and evaluation results |
| `tests/` | Future tests |
