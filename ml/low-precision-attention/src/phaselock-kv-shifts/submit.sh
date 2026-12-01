#!/usr/bin/env bash
# Submit the demo as one GPU job through the mrun scheduler. Needs MRUN_URL, DEMO_HOST (GPU host
# name) and VRAM_MB; MRUN may name the mrun binary. Extra arguments go to `phaselock_demo.py run`.
# The job reads models and the dataset from the host's Hugging Face cache ($MRUN_MODELS_ROOT).
#   smoke: TAG=smoke VRAM_MB=6000 ./submit.sh --tokens 400 --window 64 --big-window 2048 --cut 300 --after 8 --steps 8
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
cp "$HERE/phaselock_demo.py" "$STAGE/"
echo "saturn-lab $(git -C "$HERE" rev-parse HEAD) dirty=$(git -C "$HERE" status --porcelain -- . | wc -l | tr -d ' ')" > "$STAGE/REVISION"
cd "$STAGE"
"${MRUN:-mrun}" submit -e "phaselock-demo-${TAG:-run}" --payload . --pin "${DEMO_HOST:?}" --gpu \
  --vram "${VRAM_MB:?}" --ram 12000 --priority 70 --timeout 900 --env-alias mrun --detach \
  --note "B1 PhaseLock cache-shift demo ${TAG:-run}" -- bash -c 'cat REVISION
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader
HF_HUB_CACHE="$MRUN_MODELS_ROOT" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 python phaselock_demo.py run "$@"' _ "$@"
