# Li_Wu_NLP_project

The first rewrite pilot is available. [Pilot workflow and results](pilot/README.md)

The formal S&P Ratings input snapshot is available. [Sample review and validation](benchmarks/ratings/README.md)

This NLP course project studies what companies disclose in 10-K risk factors and how they draft those disclosures. Moving a natural-gas price increase from the beginning of a sentence to the end can preserve the claim. Changing a contract’s price reset from 90 days to 30 days changes the exposure.

## Planned work

1. Write matched examples with controlled facts and drafting order.
2. Use Azure API calls to standardize the writing or transfer a passage’s drafting order to a fixed reference passage.
3. Compare the original passages and rewrites using human judgments, TF–IDF, and Sentence-BERT.

## Data and handoffs

The intended empirical source is annual 10-K Item 1A (Risk Factors). Analytext is a candidate source. Our teammate has inspected some 10-K data, and the exact files and coverage are still unknown.

- **10-K data inventory.** Our teammate can record the files, coverage, and record format in [the data handoff questionnaire](docs/data_handoff.md). Loader development will begin once we have the actual format.
- **Azure access.** Our teammate will provide access later. `.env.example` contains placeholders for the API key, endpoint, and deployment.

## Directory guide

| Path | Purpose |
| --- | --- |
| `docs/` | Data handoff questionnaire |
| `src/risk_disclosure/` | Rewrite runner and module stubs for controlled examples, filings, and evaluation |
| `pilot/` | Pilot instructions, rewrites, inputs, and item-level scores |
| `data/raw/` | Local copies of source data |
| `data/processed/` | Local data prepared for analysis |
| `outputs/` | Local rewrites and evaluation results |
| `tests/` | Future tests |
