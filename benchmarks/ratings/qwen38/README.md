# Qwen3.8-27B on NYU Torch

The published run used Torch CPUs with 16 threads and 84 GB of Slurm memory on an AVX-512 host with native BF16 instructions. It used the pinned Qwen3.8-27B revision, greedy decoding with batches of four, and `enable_thinking=False`. The runtime was Torch's `vllm-openai-20260706.sif` container. [Model and runtime settings](generation/run_config.json) · [Formal results](../REPORT.md#results)

Slurm job 26354764 generated the 12 RG02 smoke-test outputs in 2 minutes 53 seconds. Job 26355069 resumed that checkpoint and generated the remaining 180 outputs in 30 minutes 46 seconds. The published JSONL includes both jobs. [Outputs](generation/results.jsonl) · [Run log summary](generation/run_summary.json)

## Stage the inputs and model

From the repository root, prepare a directory to transfer to Torch scratch.

```sh
ratings=benchmarks/ratings
run=$(mktemp -d)
mkdir -p "$run/src" "$run/ratings/generation"
cp -R src/risk_disclosure "$run/src/"
cp "$ratings"/{manifest.json,passages.jsonl} "$run/ratings/"
cp "$ratings"/generation/{requests.jsonl,run_config.json} "$run/ratings/generation/"
cp "$ratings"/qwen38/{qwen38_run.py,torch_cpu.sh,torch_inference.sh} "$run/"
```

Run the following commands from the staged directory in Torch scratch. Use a CPU allocation to prepare the cached model and verify the frozen requests.

```sh
PYTHONPATH=src python3 qwen38_run.py verify
apptainer exec /share/apps/images/vllm-openai-20260706.sif env \
  PYTHONPATH="$PWD/src" HF_HOME="/scratch/$USER/nlp-10k-pilot/hf-cache" \
  python3 qwen38_run.py prepare
```

## Generate on CPU

Submit the smoke test and make the full job depend on its successful exit. The full job resumes the 12-output checkpoint, validates request hashes and generation settings, and saves progress after every batch.

```sh
pilot=$(sbatch --parsable --account="<torch-account>" --partition=cpu_short \
  --time=00:35:00 --cpus-per-task=16 --mem=84G torch_cpu.sh pilot)
sbatch --account="<torch-account>" --partition=cpu_short --time=01:15:00 \
  --cpus-per-task=16 --mem=84G --dependency="afterok:${pilot%%;*}" \
  --kill-on-invalid-dep=yes torch_cpu.sh full
```

For H200 runs, start from a separate staged directory. In the two submission commands, use `torch_inference.sh`, `--partition=h200_public --gres=gpu:1`, `--cpus-per-task=4`, and `--mem=64G`. Keep hardware and software consistent within a checkpointed run.

## Reproduce the scores

Run the original evaluators with the frozen inputs and the published Torch outputs. Use the Python dependency versions in the [retrieval score JSON](retrieval/summary.json).

```sh
ratings=benchmarks/ratings
comparison=$(mktemp -d)
cp "$ratings"/{manifest.json,passages.jsonl,fact_cards.jsonl,evaluation_key.jsonl} "$comparison/"
cp -R "$ratings/qwen38"/{generation,evaluation} "$comparison/"
cp "$ratings/evaluation/summarize.py" "$comparison/evaluation/"
python3 "$comparison/evaluation/summarize.py"
python3 "$ratings/retrieval/evaluate.py" --benchmark "$comparison" --output "$comparison/retrieval"
```

For an existing Sentence-BERT cache, set `HF_HUB_OFFLINE=1` and add `--cache-dir PATH --local-files-only`. For independent scoring, use the [author review packet](../evaluation/README.md#independent-author-review).
