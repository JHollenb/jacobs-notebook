# Exact-Address Memory Planes

[Manuscript](../../exact-address-memory-planes.md) · [Results](../../results/exact-address-memory-planes/)

This directory contains the code for the exact document count store and unigram cache in §§2.4 and 4.1. The replay also accepts existing `qattach` score receipts for the paired comparisons. This is the `qstore` baseline used in the paper. The confidence gate is fitted and scored in `analysis/`; the paper reports it for rare and ordinary keys.

## Run a CPU smoke check

From this directory, with Python 3.10 or later and `numpy`, `torch`, `safetensors`, and `transformers` installed:

```sh
python -B src/smoke.py
```

The smoke check uses a tiny randomly initialized Qwen model and synthetic tokens. It runs capture, verifies scoring against brute-force counts, replays the mixtures, and checks exact lookup on 64 planted queries. It requires no downloaded checkpoint or dataset.

## Replay archived scores without a model

The replay itself needs only NumPy. Each score directory contains `score_manifest.json`, per-article `val_*.npz`, `test_*.npz`, and optional `planted_*.npz` receipts. For older archives, copy `planted_queries.json` from the capture directory named in the manifest into the corresponding score directory. Pass `--qattach-dir` to add paired comparisons from existing head score files.

```sh
python -B src/qstore_replay.py results.json /path/to/W32 /path/to/W128 /path/to/W512
```

Replaying the original WikiText-103 receipts reproduced the paper's test losses, paired comparisons, document-bootstrap intervals, and planted counts. The table shows bits per token.

| Window | Frozen window | Exact store | Exact store + unigram | Full context |
|---:|---:|---:|---:|---:|
| 32 | 4.1175 | 3.9082 | 3.8478 | 3.0381 |
| 128 | 3.5186 | 3.4271 | 3.3945 | 3.0338 |
| 512 | 3.1809 | 3.1585 | 3.1559 | 3.0323 |

## Score existing captures or capture an existing checkpoint

`qstore_score.py` accepts the original capture format with per-article token IDs and bfloat16 post-norm hidden states. It projects them through the checkpoint’s existing tied embeddings. The `--check` option compares counts with brute force and checks the recomputed log-probabilities against the capture.

```sh
python -B src/qstore_score.py /path/to/captures /path/to/new-scores \
  --weights /path/to/checkpoint/model.safetensors --device cuda --check
```

For a fresh capture, point the optional capture script at a local frozen Qwen2.5-1.5B checkpoint and the WikiText-103 raw Parquet directory. This step also requires PyArrow. It runs inference on the supplied checkpoint.

```sh
python -B src/qstore_capture.py /path/to/checkpoint /path/to/wikitext-103-raw-v1 \
  /path/to/new-captures --window 128
```

The paper’s capture uses a stride of one quarter of the nominal window. Each scored position sees between `W` and `W + stride - 1` prefix tokens. The exact store sees the entire causal document prefix, chooses the longest matched context of up to eight tokens, and estimates the follower distribution from integer counts. Replay fits mixture weights on validation articles and applies them unchanged on the test and planted articles.
