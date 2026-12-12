# GPT‑4.1 mini and Qwen3.8‑27B rewrite comparison

Both runs used the same 64 synthetic S&P Ratings passages, 192 frozen requests, and 512-token output cap. GPT‑4.1 mini ran on Azure. Qwen3.8‑27B ran on NYU Torch CPUs with BF16 weights, greedy decoding, and thinking disabled. Each model produced 64 outputs per condition.

[Read all 384 rewrites side by side](REWRITES.md) · [Azure methods](REPORT.md) · [Torch methods](qwen38/README.md)

## Factual fidelity and opening order

| Condition | GPT faithful | Qwen faithful | GPT correct order | Qwen correct order | GPT both | Qwen both |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| W0 | 29/64 | 39/64 | 34/64 | 37/64 | 13/64 | 22/64 |
| W1 | 10/64 | 52/64 | 42/64 | 51/64 | 9/64 | 42/64 |
| H | 38/64 | 64/64 | 40/64 | 32/64 | 25/64 | 32/64 |

- **W0 and W1** standardize the opening, with explicit fact-preservation instructions added in W1. The direction of the W1 fidelity effect reversed across the two runs. In RG11-A-D, Qwen W1 kept the increase in compliance costs as an observed outcome. GPT‑4.1 mini W1 described it as expected.
- **H** transfers the source opening order to a fixed reference. Qwen copied the reference verbatim for every input, so it matched all 32 driver-first sources and missed all 32 impact-first sources.

Fidelity and order scores are initial Codex judgments. Independent author review is pending. [Azure judgments](evaluation/annotations.jsonl) · [Torch judgments](qwen38/evaluation/annotations.jsonl)

## Same-fact retrieval

| Encoder | Original | GPT W0 | GPT W1 | Qwen W0 | Qwen W1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| TF-IDF | 40/64 | 45/64 | 46/64 | 39/64 | 41/64 |
| Sentence-BERT | 58/64 | 50/64 | 45/64 | 47/64 | 52/64 |

A correct match earns one point and a tie earns half. The original text had the highest Sentence-BERT score. Qwen W1 produced identical text for two inputs that differed in whether rating fees could be deferred or were deferred, producing two ties for each encoder. [RG17 rewrites](REWRITES.md#rg17) · [Azure retrieval scores](retrieval/scores.jsonl) · [Torch retrieval scores](qwen38/retrieval/scores.jsonl)

## Shared data

The JSONL files retain the exact model text, passage ID, condition, request hash, and token counts. They let teammates trace a score back to its rewrite and rerun the analyses. [GPT‑4.1 mini outputs](generation/results.jsonl) · [Qwen3.8‑27B outputs](qwen38/generation/results.jsonl) · [Inputs](passages.jsonl)
