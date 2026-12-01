# Experiment 1(b): pass and fail rules, stated before the run

Written 2026-11-29 10:42 PST, before any 1(b) job was submitted. The result JSON records this file's sha256.

## Question

The frozen confidence gate (`qstore_gate.json`, W = 128, fitted on natural-text validation only) passed the paper's planted test. The planted keys there are random token IDs with key surprisal of about 23.5 bits. Does the gate also commit on once-seen keys whose surprisal is ordinary?

## Design

- **Builder.** The paper's builder (`qattach_common.plant`), unchanged in everything except the key tokens (`ordinary_plant.py`). Same 8 documents (validation articles 13–20), same seeds (109 + i), same positions, so 32 one-token and 32 two-token keys, all more than 800 tokens back. The value tokens are the paper builder's own random draws, identical to the original split, so they cannot be guessed from context.
- **Keys.** Ordinary lowercase words. Each key is chosen by the frozen model's surprisal at the query position, closest to T = 3.148 bits, the median key surprisal of matched natural validation positions at W = 128.
  - A one-token key is a word absent from the document.
  - A two-token key is two words whose bigram occurs nowhere else in the document. Its first word targets T/2 and its second the remainder.
- **Store state.** The exact store sees each key exactly once (count 1), with the value as its only follower.
- **Capture and scoring.** The paper's capture (`qattach_capture.py`, with the residual entering layer 20 also saved for experiment 2) and scoring (`qstore_score.py`), both unchanged. The 12 validation documents are captured again in the same job, as a pipeline check against the archive.
- **Gate.** The frozen parameters from `qstore_gate.json` are applied without refitting (`ordinary_gate.py`). The static arms use the stored weights. The shuffled-surprisal control uses its own frozen parameters, with key surprisal permuted across matched positions within each planted document (generator seed 0). The no-boundary control uses its frozen parameters.
- **Window.** W = 128 only.

## Validity conditions (checked before the verdict is read)

- **V1.** At every query, the store's matched order equals the key length, with count 1, `far` = 1 and store target probability 1.
- **V2.** Mean window-only (A) bits at the queries exceed 5 for each key length, so the value is not guessable.
- **V3.** The achieved key surprisal, as the gate reads it from the receipts, must sit near the natural median, for each key length:
  - its median is within ±1.5 bits of the natural matched median;
  - at least 75% of keys lie between the 20th and 80th percentiles of natural matched keys (0.85–7.25 bits).

If a condition fails, the result is still reported, labelled as not meeting the design for that key length.

## Rules

- **Pass, per key length.** `gate_full` mean bits < 1.0 and top-1 ≥ 0.75. This is the paper's rule, unchanged.
- **Overall.** PASS if both key lengths pass. PARTIAL if only one does.
- **Clear fail.** `gate_full` mean bits ≥ 3.0 on both key lengths. That is less than about half of the way from the static arm (5.06 / 4.18 bits on the random-key split) to the pass line. Anything between the pass line and the clear-fail line is a FAIL, but not a clear one.
- **Consequence for experiment 2.** A clear fail means experiment 2 (the gated-mixture retrain) is not run and is reported instead. PASS, PARTIAL or a fail that is not clear means it runs.
- **No tuning after the result.** No gate refit, key change or threshold change follows the result. Any variant is proposed, not run.

## Controls and what they can show

- **Shuffled surprisal.** With ordinary keys, the true key surprisal is itself typical, so permuting it is not expected to separate much. It is reported for completeness.
- **No boundary.** Reported for completeness.
- **Random-key reference.** The original random-key split is scored by the same code. The frozen parameters must reproduce the stored 0.96 / 0.55 bits there (a script gate).

## Expectation (an inference, not a measurement)

From experiment 1(a) at W = 128, on natural one-token far keys seen once with the right follower:
- **Middle quintile** (2.26–4.12 bits): the frozen gate gives the store a mean weight of 0.016.
- **Top quintile:** the weight is 0.111.

A random value with model probability near zero would then score about −log2(0.016) ≈ 6 bits. The expected outcome is a clear fail, with one-token keys near 5–6 bits. The run measures this directly.

## Amendment, 2026-11-29 10:45 PST (after the smoke job, before the real run)

**What the smoke showed.** The smoke job `job-1ce2c703c9c0` ran the whole chain: builder on all 8 documents, capture of the 12 validation documents plus planted document 0, scoring, and the frozen gate. The chain worked, but the builder missed its design target:

- **Selection.** Key surprisal at selection had a median of 10.8 bits for one-token keys and 10.6 bits for two-token keys, against T = 3.15.
- **Validity.** V3 failed for both key lengths.
- **Cause.** At the paper's exact positions the model's next-token distribution is often so peaked that no absent ordinary word lies near T. For two-token keys, targeting T/2 for the first word made this worse.
- **Gate result seen.** I saw the smoke's frozen-gate result on planted document 0 (4 + 4 keys, outside the design): one-token 4.59 bits / top-1 0.00, two-token 2.28 bits / top-1 0.50.

**Builder changes (in `ordinary_plant.py`).** Both changes aim only at the V3 design target, which does not depend on the gate's outcome.

1. **Slot offset.** Each slot may move by up to ±16 tokens, source and query together. The source-to-query distance of every slot stays exactly the paper's (value to value: 1,200 + 50 i tokens for one-token keys and 1,224 + 50 i for two-token keys, i = 0..3), and the counts are unchanged. (The first version of this amendment gave fixed 1,200 / 1,225 distances; that was a reading error, caught by the builder's own distance check in smoke job `job-e5ecdaeefdff`.) The offset is searched together with the key.
2. **Two-token keys.** The first word is taken from the 8 most probable eligible words at each offset. The pair is chosen so that the summed surprisal is closest to T, instead of splitting T in half.

**Unchanged.** The documents, seeds, value tokens, frozen gate, validity conditions, pass rule, clear-fail rule and the consequence for experiment 2 are all as stated above. If V3 still fails, the result is reported as not meeting the design, as stated.
