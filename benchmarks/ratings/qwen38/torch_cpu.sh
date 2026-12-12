#!/usr/bin/env bash
set -Eeuo pipefail
umask 077
phase=${1:?expected pilot or full}
cd "${SLURM_SUBMIT_DIR:?submit from the staged run directory}"
image=/share/apps/images/vllm-openai-20260706.sif
if [[ "$phase" == pilot ]]; then
    lscpu | grep -m1 -E '^Model name:'
    if ! grep -qE 'amx_bf16|avx512_bf16' /proc/cpuinfo; then
        echo "CPU does not advertise native BF16 instructions." >&2
        exit 22
    fi
fi
exec apptainer exec "$image" /usr/bin/env \
    PYTHONPATH="$PWD/src" \
    HF_HOME="/scratch/$USER/nlp-10k-pilot/hf-cache" \
    HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false \
    OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:?request CPU cores}" \
    MKL_NUM_THREADS="$SLURM_CPUS_PER_TASK" \
    python3 -u qwen38_run.py "$phase" --device cpu
