# Archived trained head on ordinary-key planted facts: reading rule, stated before the run

Written 2026-11-29 12:31 PST, before any job for this question was submitted. The result JSON records this file's sha256.

## Question

The frozen confidence gate failed on planted facts whose keys are ordinary words (experiment 1(b), `ordinary-keys-prereg.md`): 5.74 / 4.71 bits, top-1 0.00 / 0.03. Does the paper's trained arm, the archived layer-20 `bothc` head (`qattach` L20 `bothc`, W = 128), do better on the same 64 ordinary-key queries? It is evaluated as archived, with no training and no refit.

## Design

- **Head.** The archived checkpoint `head_W128_L20_bothc.pt`, loaded strictly into the pipeline's own `QHead` (count and pointer-mixture paths on), and scored by the pipeline's own `qattach_mid.evaluate` with the pointer mixture on, exactly as the paper's run scored it.
- **Inputs.** Two existing W = 128 captures that both include the residual entering layer 20:
  - the paper's random-key planted documents (archived `cap_W128_L20`, 8 documents, 32 one-token and 32 two-token keys);
  - the ordinary-key planted documents from job `job-39411c10f3e4` (same 8 base documents and seeds, same value tokens, ordinary-word keys at the natural median key surprisal).
- **No new capture**, unless the stored layer-20 residual turns out to be unusable. If so, the reason is reported and the capture is redone with the existing `ordinary_capture.py`.
- **Intervals.** 95% document bootstrap over the 8 planted documents, 10,000 replicates. The resample indices are drawn exactly as in `ordinary_gate.py` (`numpy.random.default_rng(1)`, random-key indices first, then ordinary-key indices), so the gate and head intervals use the same resamples.

## Gates (fail loudly, checked before the ordinary-key numbers are computed)

- **G1. Same frozen model.** The hash of the frozen upper layers, final norm and embedding (`qattach_mid.upper_sha`) equals the archived run's `frozen_sha256_before`.
- **G2. Reproduction.** On the paper's random-key planted set, the archived head must reproduce the archived per-query result (`res_W128_L20_bothc.json`, `planted_check`): mean bits within 0.01 of 2.621 (one-token) and 1.836 (two-token), and top-1 differing on at most one query per key length. Rounded, these must equal the paper's 2.62 / 0.66 and 1.84 / 0.94. If G2 fails, the run stops and nothing is reported for ordinary keys.
- **G3. Validity of the ordinary split.** Every one of the 64 ordinary-key queries is present in the capture, and mean window-only (A) bits at the queries exceed 5 for each key length, so the value is not guessable.

## Reading rule (the gate test's thresholds, unchanged)

- **Pass, per key length.** Trained-head mean bits < 1.0 and top-1 ≥ 0.75.
- **Clear fail.** Mean bits ≥ 3.0 on both key lengths.
- **Fail, not clear.** Anything else that is not a pass on both.
- **Comparison.** The same head's random-key result (G2) is the reference. A drop from random to ordinary keys of more than the random-key document-bootstrap half-width is read as the head depending on the key being unusual.
- **No tuning after the result.** No refit, threshold change, or key change follows. Any variant is proposed, not run.

## Prediction (an inference, not a measurement)

- **One-token keys: clear fail, roughly 3–6 bits, top-1 at most 0.25.** The head does not see key surprisal as an input. Its gates and routing read the layer-20 residual, the exact view matches, distance and the earlier key-occurrence count. On random-token keys the residual after the key is unusual. After an ordinary word, it looks like the natural count-1 contexts the head was trained on, where the stored follower is often wrong. The frozen model is also confident at these queries: its top-1 surprisal is 1.24 bits, and full context B scores 24.7 bits. So the mixture weight that reached 2.62 bits on random keys should fall.
- **Two-token keys: fail, roughly 2–5 bits.** This is the length most likely to land below 3 bits. A two-token exact match is rarer in natural text, and the head reached 1.84 / 0.94 on random two-token keys.
- **Overall: a clear fail is more likely than not**, with two-token keys the main way it could be only a fail. A pass on either length would contradict this reasoning.
