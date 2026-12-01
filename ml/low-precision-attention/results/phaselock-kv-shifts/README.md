# Standalone cache-shift demo (RUN-STATUS #41, TODO items 1–2)

This is one runnable script, `phaselock_demo.py`, run as one GPU job. It compares re-rotating a
BF16 key cache with the immutable integer-phase ring on Qwen2.5-1.5B-Instruct (BF16, revision
`989aa798`). It reports bytes, kernels, latency, loss and restart together.

- **Job.** `job-f434a52749a3` (mrun, succeeded, 258.6 s). One RTX 4080 16 GB, driver 580.159.03.
  Python 3.14.6, torch 2.13.0+cu130, CUDA 13.0, transformers 5.13.1.
- **Source.** saturn-lab branch `demos-b1-b2`, commit `01a7196`, no tracked changes. The script's
  SHA-256 `7d2fb9c9…` matches that commit's file.
- **Smoke jobs.** `job-0a02c6190f58` was killed for VRAM: the parent and the restarted child
  together used 6.6 GB against a 6 GB ask. Its automatic retry `job-7cb0555c825b` succeeded with
  identical NLLs. The real job's ask was raised to 11 GB; nothing else changed.
- **Input.** WikiText-2 raw test (`wikitext@b08601e0`, file SHA `5f1bea06…`, the same file as the
  paper). The script checked that the first 20,000 tokens hash to the paper's `0b79a8e8…`
  (match: true) and then used the first 4,096 (`8c856d26…`): 4 sinks, a 1,024-token window,
  3,067 post-fill tokens and 3,067 shifts per arm.
- **Seed.** 0, used only for the synthetic K/V fill of the cost panel. Nothing is sampled.
- **Memory.** Peak GPU memory: 4,977 MiB allocated by the main process, 3,130 MiB by the restarted
  process, and 6,892 MB for the job as the scheduler measured it (both processes).
- **Files.** `result.json` holds the full output plus the run block. `rows.npz` holds the per-token
  NLL and top-1 rows per arm (SHA `484a5874…`, recorded in `result.json`). `submit.sh` is the job
  wrapper.

All four arms share one explicit decode consumer (the checkpoint's own modules, one attention
function, BF16 softmax probabilities into the value product). Only the cache policy differs:

- `reference`: raw keys, rotated at read (pristine).
- `rerotate_bf16`: every shift rotates each surviving key by −1 position in BF16 math.
- `rerotate_fp32`: the same with FP32 math and BF16 storage.
- `ring`: keys rotated once at their absolute integer phase. A shift is head+1 and origin+1, and
  sinks are never rewritten.

The pass criteria were written into the saturn-lab README before the real run. Every number below
was read from `result.json`. The loss numbers were recomputed from `rows.npz` and match to every
printed digit.

## Results (measured)

**Cost per shift.** Full cache filled with seeded random K/V; one isolated shift under
`torch.profiler`; byte-level diff of every K/V buffer before and after.

| window | arm | K/V bytes changed by the shift | slot rows changed (of all) | CUDA kernels | shift GPU time | kernels per decode step | ms/token (median of 32) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1,024 | reference | 26,225,850 | 57,288 / 57,568 | 112 | 219 µs | 1,719 | 14.06 |
| 1,024 | rerotate_bf16 | 26,226,393 | 57,288 / 57,568 | 224 | 451 µs | 1,831 | 14.64 |
| 1,024 | rerotate_fp32 | 26,226,591 | 57,288 / 57,568 | 280 | 564 µs | 1,887 | 14.98 |
| 1,024 | **ring** | **0** | **0** | **0** | 0 | 1,803 | 14.43 |
| 32,768 | reference | 840,095,831 | 1,834,952 / 1,835,232 | 112 | 3.21 ms | 1,719 | 60.67 |
| 32,768 | rerotate_bf16 | 840,095,156 | 1,834,952 / 1,835,232 | 224 | 6.61 ms | 1,831 | 48.59 |
| 32,768 | rerotate_fp32 | 840,099,290 | 1,834,952 / 1,835,232 | 280 | 15.48 ms | 1,887 | 57.54 |
| 32,768 | **ring** | **0** | **0** | **0** | 0 | 1,803 | 42.40 |

Notes on the cost table:

- After the next token's write the ring has changed 56 rows: one slot per layer for K and for V.
  That is 27,994 bytes at W=1,024 and 25,974 bytes at W=32,768, against the 28,672 bytes written.
  The difference is bytes rewritten with identical bits; for example, layer-0 V depends only on
  the token id.
- Re-rotation changes exactly (W−1)/(W+4) of the slot rows. The bytes it changes are about 89% of
  the bytes it writes: 26.23 of 29.33 MB at W=1,024, and 840.1 of 939.5 MB at W=32,768. The
  written figure is computed as (W−1)·28 layers·2·2 heads·128·2 B. The rest are rewritten with
  identical bits.

**Loss and latency on the real stream.** W=1,024 and 3,067 post-fill tokens. The 95% interval is a
12-block bootstrap over contiguous blocks. It was added after the run and was not one of the
pre-stated measurements.

| arm | steady NLL | PPL | ΔNLL vs reference [95%] | blocks worse (of 12) | top-1 = reference | ms/token post-fill |
|---|---:|---:|---:|---:|---:|---:|
| reference | 2.26156 | 9.598 | 0 | – | – | 14.30 |
| rerotate_bf16 | 4.60447 | 99.93 | +2.343 [+1.560, +3.018] | 11 | 39.6% | 14.94 |
| rerotate_fp32 | 2.28163 | 9.793 | +0.0201 [+0.0091, +0.0309] | 10 | 91.6% | 15.27 |
| **ring** | 2.25995 | 9.583 | **−0.0016** [−0.0104, +0.0066] | 7 | 95.0% | 14.70 |

**Restart and dirty rows.** The checkpoint is taken after token 3,000. The ring is past its wrap
there: head 949, origin 1,973. Each arm's checkpoint file is 29,479,464 bytes. A new Python
process (fresh CUDA context) loads the model and the file and decodes the next 16 tokens.

| arm | 16 next-logit vectors bit-equal | max abs diff | rows changed 1 step later | rows changed 16 steps later | bytes changed 16 steps later |
|---|---|---:|---:|---:|---:|
| reference | yes | 0 | 99.58% | 99.56% | 24,981,286 |
| rerotate_bf16 | yes | 0 | 99.58% | 99.56% | 23,956,205 |
| rerotate_fp32 | yes | 0 | 99.58% | 99.56% | 24,863,304 |
| **ring** | yes | 0 | **0.097%** (56 rows) | **1.56%** (896 rows) | **403,806** |

## Pass/fail against the pre-stated criteria

| criterion | result |
|---|---|
| The ring changes 0 bytes and launches 0 kernels per shift at both windows. Re-rotation changes (W−1)/(W+4) of the rows. The ring's next write touches at most one slot per layer per K/V. | **PASS** |
| Restart: all 16 logits bit-equal, max abs diff exactly 0, for every arm | **PASS** (4/4 arms) |
| The ring ties pristine: \|ΔNLL\| < 0.005 nats | **PASS** (−0.0016) |
| Latency | reported only (no threshold) |

## What this changes in the write-up

1. **RUN-STATUS #41 and TODO 1–2.** The standalone demo now exists and reports modified bytes,
   latency, loss and rollback parity in one job. The integer-origin and position-offset
   assumptions are visible in the script. No headline claim moves.
2. **§5.1, "zero CUDA kernels at ring eviction, against 224 for the BF16 rerotation-and-copy shift
   at a full 1,024-token cache."** Reproduced by independent code: 0 vs 224 at 1,024 and again at
   32,768, and 280 for FP32-math re-rotation. "Touches at least 29.33 MB" also holds. Of those
   bytes, 26.23 MB actually change value. If any text says "changes" rather than "writes" or
   "touches", use 26.2 MB.
3. **§5.1, "In full decode, the ring arm was about 7.5% slower than BF16 rerotation."** This is
   specific to that prototype. In the demo's consumer the ring is 1.6% faster than BF16
   re-rotation at W=1,024 (14.70 vs 14.94 ms post-fill) and 12.7% faster at W=32,768 (42.40 vs
   48.59 ms). It is 2.8% slower than the pristine reference at W=1,024, because the sink frame
   needs a second query rotation (1,803 vs 1,719 kernels per step); at W=32,768 it is 30% faster
   than the reference (42.40 vs 60.67 ms). The sentence can stand, but no summary should
   generalize a ring throughput penalty. These are launch-bound eager timings, not comparable to
   §6.6's CUDA-graph numbers.
4. **§6.1, "The immutable ring now ties pristine rotate-at-read."** This is supported. It also
   holds in a consumer where both arms share one attention function that rounds softmax
   probabilities to BF16 before the value product: −0.0016 nats, interval [−0.0104, +0.0066],
   which excludes the §5.3 eager gap of +0.0145.
   That bears on the next sentence of §6.1: *"The ring's apparent quality cost in §5.1–§5.3 …
   is attention precision. The eager path rounds softmax probabilities to BF16 before the value
   product."* BF16 probability rounding by itself does not give the ring a penalty when both arms
   use the same attention code. The §5 gap more likely comes from differences between the §5.3
   reference's and the ring's eager code paths. This is inferred: the demo did not isolate which
   difference matters, and its slice is 4,096 tokens, not 20,000. The sentence should either be
   qualified ("attention numerics that differed between the two eager paths") or the mechanism
   tested.
5. **§6.4, dirty-row table.** The paper's k=1 and k=16 shifting-design rows are 99.5%; the demo
   measured 99.58% and 99.56%. The demo's ring is post-RoPE with a separate sink query frame. It
   gives K 0.097% at k=1 and K and V 1.56% at k=16, which is the k/N law. So "never rewrites sink
   rows (K 0.10% at k=1)" holds for this layout as well as for the pre-RoPE one the paper names.
6. **Intro point 4 (l.25: "rewrites no surviving key … with bit-exact restart"), contributions
   (l.44), and §6.4 "Bit-exact restart."** All four arms restart bit-exactly, both re-rotation
   arms included. Bit-exact restart comes from saving the whole cache and decoding
   deterministically; the ring does not buy it. What the ring buys is the size of the delta since
   a snapshot: 0.40 MB changed after 16 tokens, against 23.96–24.98 MB for the shifting arms (the
   full checkpoint is 29.48 MB). Reword so that restart is not presented as a ring advantage, and
   state the delta.
7. **§4 and §5.3 BF16 collapse.** BF16 re-rotation gives PPL 99.9 against 9.60 (+2.34 nats, top-1
   39.6%) after 3,067 shifts. FP32-math re-rotation gives +0.0201 nats, against §5.3's +0.0187
   and §6.1's +0.0142. Same direction and similar size; no change.

## Not covered and caveats

- Qwen3-1.7B (optional in the run card) was not run.
- No loss at 32k: the 32k panel uses synthetic K/V and measures cost only.
- The restart is a new subprocess, not `execv`. It compares 16 logit vectors after token 3,000,
  not the §6.4 setup at 32,768 tokens.
- The single unprofiled ring host-update times (1,583 ns and 511 ns) are single Python calls, not
  a median comparable to §5.1's 0.301 µs.
- Prefill NLL differs slightly for the ring (1.91577 vs 1.91684). The ring uses the integer-phase
  law at every position, the other arms the float64 law.
- The script uses one seed and one stream. The 12-block interval is post hoc.
