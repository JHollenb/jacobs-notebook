# Coupling-v2 Rosetta certification — RESULTS

Date: 2026-07-26. Substrate: grokked mod-add p=97 checkpoints (CF0 arc), seeds
4001/4002/4003, full-grid acc 0.9952 / 1.0000 / 1.0000, functional-forward parity vs
nn.Module = 0 exact. Effective-n = 9409 unique inputs per eval (full grid, one batched
forward; split halves 4704/4705). All numbers MEASURED.

## Verdicts

| Instrument | Verdict |
|---|---|
| B — reverse write-site scan | **CERTIFIED (QUALIFIED)** — allowed on Qwen with usage constraints below |
| A — gradient (grad x act) attribution | **DISQUALIFIED** — fails the rosetta on component assignment |

## Substrate ground truth (re-derived, not assumed)

- The model IS a Fourier circuit but a BROAD one: top-5-freq embedding projection →
  39% acc; top-10 → 87%; top-20 → 98%. Embedding spectrum weakly concentrated
  (top freq 4.8% vs uniform 2.1%).
- Logit 2D-FFT over (a,b): 43-48% of variance exactly on the (w,±w) diagonal
  (axis terms 0.7%) → circuit freqs per seed, e.g. 4001: {23,19,5,31,2}. These match
  the unembed-FFT top freqs and the functional freqs of h_final — three independent
  extractions agree.
- Content geometry at the answer position: centered h_final eff-rank 19-25 →
  measured single-direction separation CEILING (oracle PC1 of the content covariance)
  = 1.99 / 2.58 / 2.22 x over random-direction mean; random p99 = 1.16-1.23.
- Prescription flaw (measured): embedding-FFT directions are nearly ORTHOGONAL to the
  carried content at the answer position (alignment 0.001-0.078) — attention's
  W_v/W_proj rotates the basis. Their separation is ~1.0x BY CIRCUIT STRUCTURE, not
  instrument failure. Direction families must be constructed at the site being probed.

## Instrument B — key numbers (seeds 4001/4002/4003)

- Circuit assignment (criterion i): MLP top-1 (normalized) for 100% of unembed-key and
  func_sum (cos/sin w(a+b)) directions, all seeds. ADVERSARIAL NOTE: random directions
  ALSO argmax MLP (~100%) — on this substrate the MLP write genuinely carries the most
  input-dependent content per unit norm in nearly every direction, so the ARGMAX channel
  does not discriminate. The discriminative form does: MLP share of the normalized
  profile is elevated specifically for trig-product content, ordering
  func_sum > func_a >= rand on 3/3 seeds
  (4001: 0.43 > 0.32 > 0.29; 4002: 0.64 > 0.52 ~ 0.48; 4003: 0.59 > 0.52 > 0.40),
  and attention share is elevated for a-only content (discrim +0.07..+0.12, 3/3 seeds)
  — matching the known circuit (attention carries a/b, MLP creates trig products).
- Negative controls exact: EMB("=") and proj-bias writes are input-constant → centered
  content 0 by construction; instrument reports exactly 0.
- Separation (criterion ii): validated key dirs 1.8-2.6x vs random mean; preregistered
  P2 (>=3x) FAILS — but the measured oracle ceiling is 2.0-2.6x and B's best func_sum
  direction matches PC1 within 2% (1.96 vs 1.99; 2.57 vs 2.58; 2.20 vs 2.22). Key dirs
  sit far above the random p99 (1.16-1.23). Ceiling-normalized: PASS (flagged: this
  renormalization is post-hoc, though anchored to a measured oracle, not to the
  instrument itself).
- Nulls (criterion iii): rand-vs-rand ratio 0.980-1.017, top-1 TV 0.000-0.016 — clean.
- Split-half: argmax version vacuous (degenerate argmax → marginal-match null = 1.00).
  Continuous profile split-half: same-direction r = 1.000 vs cross-direction null
  0.965-0.986 — perfectly stable, weakly specific (the substrate's profiles are
  globally similar across directions).
- Raw-vs-normalized: raw argmax also MLP here (Spearman raw-profile vs comp-norms
  -0.29), i.e. raw was not a magnitude contest on THIS model — but the normalized form
  remains mandatory (round-1 rule stands).

## Instrument A — key numbers and failure modes

- Registered grad x act: assigns dominant content creation to EMB("=") — a CONSTANT
  component that creates nothing — because its gradient varies hugely through the
  LN/attention/ReLU paths (|grad| rms 5.68 x constant activation). Normalized EMB("=")
  attribution 0.40 vs MLP 0.04. FALSE POSITIVE.
- Simultaneously assigns ~0 to EMB(a)/EMB(b) (attr std 1.8e-4; normalized 4e-4) while
  the measured causal dependence is huge (0.05-norm embed perturbation → 66% relative
  change in z at the answer position). Grad-act near-orthogonality/cancellation.
  FALSE NEGATIVE on the true sources.
- Post-hoc salvage (centered activations + norm floor; the EMB("=") argmax after
  centering alone was a 0/0 numerics artifact — normalized statistics REQUIRE a
  component-norm floor): false positive removed, but top-1 for trig-product directions
  lands on attention heads (0% MLP, hist spread over H1-H3), indistinguishable from the
  random-direction histogram; discrimination -0.013..+0.034 with sign flips across
  seeds. Fails criterion (i) in its repaired form too.
- Cross-component normalization is incoherent at pre-weight leaves (MLP hidden norm
  0.51 vs MLP write norm 0.10 → 5x penalty), and head gradients absorb MLP-mediated
  paths: the predicted A==B identity on shared components is measurably FALSE
  (maxdiff 3-5e-2 on head stds).
- A's separations (~2x, r-vs-r 0.98-1.01) are fine — it detects content; it just
  attributes it to the wrong components. Detection without localization = disqualified.

## Recommendation

Instrument B is certified for Qwen with hard usage constraints: (1) never report
argmax-over-components or absolute separation as findings — only baseline-relative
contrasts (component share for concept-directions MINUS matched random-direction
share), with rand-vs-rand calibration run every time; (2) direction families must be
constructed at the probed site (or functionally, by regression against a known/behavioral
signal) — embedding-basis directions do not survive transport through attention;
(3) constant/near-constant components need the norm floor and centered aggregation.
Instrument A (grad x act) is disqualified by the rosetta: it produced a confident false
positive on a component that creates nothing and a ~2000x-understated attribution on
the true causal sources; the centered repair still fails circuit assignment. Do not
run A on Qwen; if gradient attribution is wanted later, it must be rebuilt (e.g.
path-patching or integrated gradients) and re-certified here first.

## Files

- PLAN.md (preregistration), scripts/rosetta.py (round 1, registered),
  scripts/diagnose.py (substrate + pathology diagnostics), scripts/round2.py
  (discrimination families, A variants), scripts/round3.py (ceiling, norm floor,
  continuous split-half).
- results/rosetta_{4001,4002,4003}.json, results/summary.json (round 1);
  results/round2_*.json, round2_summary.json; results/round3.json.
- Checkpoints used: ~/domains/experiments/2026-07-23-195510-cf0-poc-grok-forecast-subspace-control/results/sweep/base/{4001,4002,4003}_final.pt
