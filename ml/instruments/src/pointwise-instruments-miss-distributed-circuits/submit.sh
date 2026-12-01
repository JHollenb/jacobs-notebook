#!/usr/bin/env bash
# Submit the B3 same-specimen run (same_specimen.py) as one GPU job through the mrun scheduler.
# Needs MRUN_URL, JOB_HOST (GPU host to pin), FLUX_MODEL_DIR (the FLUX.2-klein-4B directory *on the host*),
# VRAM_MB, and SATURN_PUB (a local saturn-pub checkout; saturn_pub and mdb are shipped from its tag mdb-v0.3.1).
# MRUN and GIT may name the mrun and git binaries. TAG=smoke runs gates and one arm only (no arm values).
# The result JSON goes to $MRUN_OUTBOX and to the log between ==B3-JSON-BEGIN== / ==B3-JSON-END== markers.
#   smoke: TAG=smoke VRAM_MB=12000 RAM_MB=20000 ./submit.sh   (job-bb400f1af830: peak 8.3 GB VRAM, 8.6 GB RSS)
#   full:  VRAM_MB=10800 ./submit.sh
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
GIT="${GIT:-git}"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
cp "$HERE/same_specimen.py" "$HERE/same-specimen-prereg.md" "$STAGE/"
"$GIT" -C "${SATURN_PUB:?}" archive mdb-v0.3.1 src/saturn_pub packages/mdb/src/mdb | tar -x -C "$STAGE"
{
  echo "for-public $("$GIT" -C "$HERE" rev-parse HEAD) dirty=$("$GIT" -C "$HERE" status --porcelain -- . | wc -l | tr -d ' ')"
  echo "saturn-pub mdb-v0.3.1 $("$GIT" -C "$SATURN_PUB" rev-parse 'mdb-v0.3.1^{commit}')"
} > "$STAGE/REVISION"
SMOKE=""
[ "${TAG:-run}" = smoke ] && SMOKE="--smoke"
cd "$STAGE"
"${MRUN:-mrun}" submit -e "b3-same-specimen-${TAG:-run}" --payload . --pin "${JOB_HOST:?}" --gpu \
  --vram "${VRAM_MB:?}" --ram "${RAM_MB:-12000}" --priority 70 --timeout 900 --env-alias mrun --detach --no-retry \
  --note "B3 Pointwise Instruments: FLUX.2 single-site sweep + all-step route arms, one specimen, seed 31337 (${TAG:-run})" \
  -- bash -c 'set -e
cat REVISION
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader
sha256sum same_specimen.py same-specimen-prereg.md
PYTHONPATH=src:packages/mdb/src HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 DIFFUSERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false \
  python -B same_specimen.py --model "$1" $2 --out result.json' _ "${FLUX_MODEL_DIR:?}" "$SMOKE"
