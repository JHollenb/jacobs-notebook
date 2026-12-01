# Excerpt: blind PAN calibration ledger entry (2026-08-02)

Verbatim copy of entry MU-M11 from the author's model-understanding evidence ledger (lines 237-262 as of 2026-12-01). Wiki-style source links at the end point to the original experiment audit files, which are not copied into this notebook.

### MU-M11 — PAN's discovery gate inverted the held-out target effect and erased a trained-favored tail

- **Observation:** a zero-forward reanalysis of the round-five/F1/F2 artifacts found that the
  content discovery effect averaged `+0.0000901` bits in trained organisms and `+0.3000605` bits in
  key-cycle controls, producing `0/12` versus `12/12` discovery-gate passes. Held-out
  original-target effects reversed the classes: trained mean `+0.1722310` bits with `12/12`
  positive, control mean `-0.4167511` bits with `0/12` positive. Trained-minus-control content
  Jaccard was positive from top-1 through top-160 (`+0.3542` at top-1; `+0.3073` at top-20) but
  reversed at top-320/512 and was slightly negative over the full rank. Correct dispatch was
  dose-positive (`+0.0506/+0.0903/+0.1722` bits at top-5/10/20), while wrong dispatch averaged
  `-0.1072` bits at top-20.
- **Scope:** the same 12 trained and 12 paired key-cycle PAN organisms, committed candidate universe,
  F1/F2 score artifacts, and four operator × query strata; no new model forwards. The independent
  unit for relationship analyses is 12 lineages after fold-direction collapse where required.
- **Comparison:** trained/control pairing; discovery versus held-out scoring; correct, cyclic-wrong,
  and union dispatch; top-k prefixes versus full rank; behavior and reconstructed no-op CE.
- **Evidence profile:** intervention + held-out transport + cross-fit structure + dose + operating
  state + exact blocked permutation diagnostics + adversarial zero-forward reconstruction.
- **Boundary:** the control also has a positive correct-minus-wrong contrast and is a coherent
  conjugate computation, so this does not identify a trained-only content module. Six principal
  exploratory relationships do not survive six-test Bonferroni correction (minimum adjusted
  `p≈0.088`). Gain, tail stability, depth, behavior, and loss headroom are partly dissociated; the
  data do not select an architecture.
- **Sources:** [[../../experiments/2026-08-02-021501-pan-crossfit-selector-transport/audit/GATE_ARCHAEOLOGY_ADVERSARIAL_REVIEW|gate-archaeology adversarial review]],
  [[../../experiments/2026-08-02-021501-pan-crossfit-selector-transport/audit/CROSS_EXPERIMENT_ADVERSARIAL_SYNTHESIS|cross-experiment adversarial synthesis]],
  [[timestamps/2026/08/02/0746-the-gates-cut-out-the-shape-of-the-signal|The Gates Cut Out the Shape of the Signal]].
