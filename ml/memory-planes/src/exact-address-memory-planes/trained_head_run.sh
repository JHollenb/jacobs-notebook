#!/bin/sh
# Archived L20 bothc head on ordinary-key planted documents (evaluation only).
# QATTACH_ARCH=ARCHIVED_QATTACH_DIR ORDINARY_CAP=ORDINARY_KEY_CAPTURE_DIR sh run.sh PYTHON smoke|real OUT_DIR
# ARCHIVED_QATTACH_DIR holds cap_W128_L20/, head_W128_L20_bothc.pt and res_W128_L20_bothc.json;
# ORDINARY_KEY_CAPTURE_DIR is experiment 1(b)'s cap_W128_L20 (planted_*.npz with hL20, planted_queries.json).
set -e
cd "$(dirname "$0")"
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
export TOKENIZERS_PARALLELISM=false HF_HUB_OFFLINE=1
py="$1"; mode="$2"; out="$3"
arch="${QATTACH_ARCH:?archived qattach directory}"; new="${ORDINARY_CAP:?ordinary-key capture directory}"
if [ "$mode" = smoke ]; then NB=50; else NB=10000; fi
mkdir -p "$out"
"$py" -c 'import sys,torch,transformers,numpy;print(sys.executable,sys.version.split()[0],"torch",torch.__version__,"transformers",transformers.__version__,"numpy",numpy.__version__,torch.cuda.get_device_name(0))'
sha256sum *.py *.md run.sh | tee "$out/payload_sha256.txt"
cp trained-head-ordinary-prereg.md "$out/"
"$py" -B trained_head_ordinary.py "$arch/cap_W128_L20" "$new" "$arch/head_W128_L20_bothc.pt" "$arch/res_W128_L20_bothc.json" \
  trained-head-ordinary-prereg.md --out "$out/trained_head_ordinary.json" --n-boot "$NB" --seed 0
