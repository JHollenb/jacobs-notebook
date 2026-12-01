#!/bin/sh
# experiment 1(b): QSTORE_W128=ARCHIVED_W128_RECEIPTS sh run.sh PYTHON smoke|real OUT_DIR
set -e
cd "$(dirname "$0")"
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
export TOKENIZERS_PARALLELISM=false HF_HUB_OFFLINE=1
py="$1"; mode="$2"; out="$3"
T=3.1477613104894004          # W=128 median key surprisal of matched natural validation positions (qstore_gate.json)
if [ "$mode" = smoke ]; then NPL=1; NB=50; else NPL=8; NB=10000; fi
mkdir -p "$out"
"$py" -c 'import sys,torch,transformers,numpy;print(sys.executable,sys.version.split()[0],"torch",torch.__version__,"transformers",transformers.__version__,"numpy",numpy.__version__,torch.cuda.get_device_name(0))'
sha256sum *.py *.json *.md run.sh | tee "$out/payload_sha256.txt"
cp ordinary-keys-prereg.md "$out/"
"$py" -B ordinary_plant.py "$out/sel" "$T" --n-docs 8
QATTACH_OUT="$out/cap" "$py" -B ordinary_capture.py "$out/sel" 128 0 12 0 "$NPL" 20 780
"$py" -B qstore_score.py "$out/cap/cap_W128_L20" "$out/score_W128" check
"$py" -B ordinary_gate.py "${QSTORE_W128:?archived W=128 receipt directory}" "$out/score_W128" qstore_gate.json "$out/sel/selection.json" \
  ordinary-keys-prereg.md --out "$out/ordinary_gate.json" --n-boot "$NB" --seed 0
