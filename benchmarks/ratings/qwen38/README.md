# Qwen3.8-27B on NYU Torch

This run uses the 192 frozen requests from the S&P Ratings benchmark. It reuses the
64 formal source passages, the original W0/W1/H messages, and the 512-token output
cap. The requests are verified against the Azure run configuration before
inference. The model receives the messages only.

## Inference

- Checkpoint: `Qwen/Qwen3.8-27B` at `37561816e66b5b9153b1b64c10968c18c1e6f4a0`.
- Runtime: Torch's `vllm-openai-20260706.sif` container, using the Transformers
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
