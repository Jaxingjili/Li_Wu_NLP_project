# Qwen3.8-27B on NYU Torch

This run uses the 192 frozen requests from the S&P Ratings benchmark. It reuses the
64 formal source passages, the original W0/W1/H messages, and the 512-token output
cap. The requests are verified against the Azure run configuration before
inference. The model receives the messages only.

## Inference

- The pinned checkpoint is `Qwen/Qwen3.8-27B` at `37561816e66b5b9153b1b64c10968c18c1e6f4a0`.
- The runtime is Torch's `vllm-openai-20260706.sif` container, using the Transformers
  implementation with BF16 weights, greedy decoding, and a batch size of 4.
- Qwen's chat template explicitly receives `enable_thinking=False`.
- The pilot covers RG02 (four source passages and twelve rewrites). The full
  job resumes the same checkpoint after validating each request hash and the
  generation settings. Results are saved after every batch.

Stage `qwen38_run.py`, `torch_inference.sh`, and the project files in a Torch
scratch directory. The staged directory needs `src/risk_disclosure/`,
`ratings/manifest.json`, `ratings/passages.jsonl`, and both
`ratings/generation/{requests.jsonl,run_config.json}` from the frozen benchmark.
On a Torch CPU allocation, run the model preparation phase with the same
`HF_HOME` as the GPU wrapper. It downloads the pinned snapshot and checks its
chat template. The GPU jobs use the cached snapshot.

```sh
PYTHONPATH=src python3 qwen38_run.py verify
apptainer exec /share/apps/images/vllm-openai-20260706.sif env \
  PYTHONPATH="$PWD/src" HF_HOME="/scratch/$USER/nlp-10k-pilot/hf-cache" \
  python3 qwen38_run.py prepare

pilot=$(sbatch --parsable --account="<torch-account>" --partition=h200_public \
  --gres=gpu:1 --time=00:25:00 --cpus-per-task=4 --mem=64G torch_inference.sh pilot)
sbatch --account="<torch-account>" --partition=h200_public --gres=gpu:1 \
  --time=00:45:00 --cpus-per-task=4 --mem=64G --dependency="afterok:${pilot%%;*}" \
  --kill-on-invalid-dep=yes torch_inference.sh full
```

Use the same hardware type and software environment for a resumed run. Each
output includes the passage ID, generation condition, request hash, text,
output status, token counts, and model settings.

## CPU run

The public H200 queue had no near-term slot. The CPU pilot used the same
checkpoint, BF16 weights, prompts, and greedy decoding. The cached snapshot
was 55.6 GB. CPU jobs used 16 threads, 84 GB of Slurm memory, and an AVX-512
host with native BF16 instructions. Keep CPU and GPU checkpoints in separate
run directories.

```sh
pilot=$(sbatch --parsable --account="<torch-account>" --partition=cpu_short \
  --time=00:35:00 --cpus-per-task=16 --mem=84G torch_cpu.sh pilot)
sbatch --account="<torch-account>" --partition=cpu_short --time=01:15:00 \
  --cpus-per-task=16 --mem=84G --dependency="afterok:${pilot%%;*}" \
  --kill-on-invalid-dep=yes torch_cpu.sh full
```

Slurm job 26354764 completed the RG02 pilot with four successful outputs per
condition. Job 26355069 resumes that checkpoint. In the pilot, W1 attributed
increased refinancing to volatile interest rates in RG02-A-D. The source
described the rise in rating assignments during volatility and left the
effect of volatility on refinancing unspecified. All four pilot H outputs
copied the reference verbatim.

## Formal comparison

The CPU pilot took 2 minutes 53 seconds and the remaining 180 requests took
30 minutes 46 seconds on Torch. The complete file contains 192 successful
responses and 4,401 generated tokens. Generation uses the same English
messages and 512-token cap as the GPT-4.1 mini run. The Qwen run uses the
local tokenizer and greedy decoding. [Generation records](generation/results.jsonl)
· [Settings](generation/run_config.json) · [Verification summary](generation/run_summary.json)

| Condition | GPT fidelity | Qwen fidelity | GPT order | Qwen order | GPT both | Qwen both |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| W0 | 29/64 | 39/64 | 34/64 | 37/64 | 13/64 | 22/64 |
| W1 | 10/64 | 52/64 | 42/64 | 51/64 | 9/64 | 42/64 |
| H | 38/64 | 64/64 | 40/64 | 32/64 | 25/64 | 32/64 |

Under Qwen, W1 retained the facts in 15 cases that failed under W0 and
failed in 2 cases that passed under W0. Under GPT-4.1 mini those paired
counts were 6 and 25. In RG11-A-D, Qwen W1 kept the increase in compliance
costs as an observed outcome. GPT-4.1 mini W1 recast the increase as
expected. Qwen returned the H reference verbatim in all 64 responses. It
matched the 32 driver-first examples and missed the 32 impact-first
examples. This equals the always-copy baseline.

The fidelity and order scores are initial judgments by one Codex reviewer.
The review used the frozen facts, the original order rubric, and review IDs
created with seed 20261211. The first pass recorded claims and opening
order. The second pass checked the original facts with W0/W1 labels hidden.
The 12 pilot outputs had already been checked during generation. Identical H
references received the same claim and order judgment. Independent author
review is pending. [Judgments](evaluation/annotations.jsonl) ·
[Summary](evaluation/summary.json) ·
[Blinded review](evaluation/author_review/outputs.md) ·
[Targets](evaluation/author_review/targets.md) ·
[Score sheet](evaluation/author_review/scores.csv)

| Encoder | Raw | GPT-4.1 mini W0 | GPT-4.1 mini W1 | Qwen W0 | Qwen W1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| TF-IDF | 40/64 | 45/64 | 46/64 | 39/64 | 41/64 |
| Sentence-BERT | 58/64 | 50/64 | 45/64 | 47/64 | 52/64 |

Retrieval cells show points across 64 queries. A win earns one point and
a tie earns half. Qwen W1 had two ties per encoder. The two prompts for
RG17-A-I and RG17-B-I differ in whether fee receipt could be deferred or
was deferred. Qwen W1 made both effects definite and generated identical
texts, tying both candidates for the paired queries. All 128 Raw similarity
pairs were reproduced with the same TF-IDF fit and frozen Sentence-BERT
model. Qwen W1's change from Raw was +1.56 percentage points for TF-IDF
(95% scenario-bootstrap interval −10.94 to +14.06) and −9.38 for
Sentence-BERT (−21.88 to +1.56). [Query scores](retrieval/scores.jsonl) ·
[Retrieval summary](retrieval/summary.json) ·
[GPT-4.1 mini results](../REPORT.md)

The two runs show that W1's effect depends on the generation setup. On
these 64 synthetic passages, Qwen W1 improved both fidelity and order
over its W0 condition. The original text still had the highest
Sentence-BERT retrieval score.

## Reproduce the scores

Use Python with the versions recorded in the retrieval summary. Run from
the repository root. To use a preloaded Sentence-BERT checkpoint, add
`--cache-dir <cache-path> --local-files-only` and set `HF_HUB_OFFLINE=1`.

```sh
ratings=benchmarks/ratings
comparison=$(mktemp -d)
cp "$ratings"/{manifest.json,passages.jsonl,fact_cards.jsonl,evaluation_key.jsonl} "$comparison/"
cp -R "$ratings/qwen38"/{generation,evaluation} "$comparison/"
cp "$ratings/evaluation/summarize.py" "$comparison/evaluation/"
python3 "$comparison/evaluation/summarize.py"
python3 "$ratings/retrieval/evaluate.py" --benchmark "$comparison" --output "$comparison/retrieval"
```
