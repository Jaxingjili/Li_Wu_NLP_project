#!/usr/bin/env bash
set -Eeuo pipefail
umask 077
phase=${1:?expected pilot or full}
cd "${SLURM_SUBMIT_DIR:?submit this job from the run directory}"
image=/share/apps/images/vllm-openai-20260706.sif
exec apptainer exec --nv "$image" /usr/bin/env \
    PYTHONPATH="$PWD/src" \
    HF_HOME="/scratch/$USER/nlp-10k-pilot/hf-cache" \
    HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false \
    OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:-4}" \
    python3 -u qwen38_run.py "$phase"
