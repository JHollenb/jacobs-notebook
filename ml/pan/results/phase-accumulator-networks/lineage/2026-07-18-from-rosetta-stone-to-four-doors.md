---
created: "2026-07-18T00:00:00"
title: "From Rosetta Stone to the Certified Microscope: Four Doors Out"
type: blog
date: 2026-07-18
date-updated: 2026-07-18
status: living-post
claim_status: synthesis-over-measured-corpus
workspace: ~/domains/experiments/2026-07-18-011953-observatory-moonshots/
tags: [blog, rosetta, pan, model-observatory, certified-microscope, model-analysis, capability-formation]
---

# From Rosetta Stone to the Certified Microscope: Four Doors Out

*A program-level retrospective — how five weeks of instrument-building grew out of one idea, what the instruments have actually proven, and the four moonshots now within reach.*

## I. The idea that survived its own project

On June 12 an investigation was opened with a strange premise: use a **PAN** — a phase-accumulator network whose computation we understand *exactly* — as a **known key-map to decode an unknown computation**. A Rosetta Stone: put the readable computation next to the unreadable one, and translate.

The first target was cryptography, and it mostly died. Reversing a genuine one-way function memorized its training set and scored 0.000 held-out — the wall behaving exactly as advertised. What survived from that sub-arc was a reframing (leaky ECDSA concentrates its secret into *phase*, where an FFT reads it directly — 30/30 toy recoveries) and a slogan that still organizes our thinking: **phase is reversible and universal; magnitude is lossy and specific**. The quantum-VM detour ("a quantum computer is a PAN amplifier stack; speedup = rank × magic") was parked with one flagged, never-approved claim to its name.

Then the target switched from crypto to transformers, and the idea caught. The "Fully Mapping a Transformer" sweep (June 14–16, run across gpt2, pythia, Qwen) produced the conceptual payload the whole program now stands on:

- A transformer is **not one global FFT** — it is a **fibre bundle**: local operator frames connected layer to layer.
- The **phase leg is universal and reversible** — the routing grammar survives recursion and looks the same across models.
- The **magnitude leg is lossy and model-specific** — content collapses to rank 1–2 at the "work" layers, differently per model.
- Same phase grammar, **different pipeline schedule** — models differ like dialects, not like alien ISAs.

And it produced a **vocabulary** — route, carrier, payload, clock, readout, sink, address, selector — the Rosetta Table.

Then, on June 17, we did the thing that made everything after trustworthy: an **epistemic reset**. Every claim was re-derived inside one repo from scratch, with a hard rule — *measured* requires an in-repo computation, an explicit null, and survival under adversarial review. Refutations are retained, never deleted. The prior work became untrusted folklore until re-proven.

Here is the part worth noticing: **the Rosetta Stone was never one project. It was a discipline wearing a project's clothes.** The crypto arc died; the vocabulary and the method — *calibrate your instruments against a computation you fully understand* — became the entire program. Today the Rosetta Table ships as literal production code (`mrun.decode.rosetta_roles`), and the successor library's design doc states the inheritance plainly: "ground-truth calibration is CI — the Rosetta discipline as test suite."

## II. What the discipline built: the instrument stack

Five weeks of building under that discipline produced a full observatory for looking inside models — all of it running on one 16GB consumer GPU.

| Instrument | Side | Flagship measured result |
|---|---|---|
| **Recorder** — live physiology: per-neuron causal ablation (dCE), leverage atlases, attention two-faces, tapes | read dynamics | **Leverage ≠ content**: the high-leverage tail does ~9× the ablation damage of matched random neurons, yet decodes content *no better* (R² 0.532 vs 0.533) |
| **Decoder** — weight-only decompile: per-tensor structure, composition DAGs, functional roles | read statics | Induction circuit recovered from weights alone (causal fire z≈6.2); and the boundary result below |
| **Model MRI** — fusion report card (structure + physiology + crystallization + shuffled-weight null) | read both | **Gate-1 predictivity**: physiology beats parameter-count at predicting capability (LOMO MAE 0.1357 vs 0.1409, 5 families, ~40× size range, p≈0.002–0.004) |
| **Winder** — LoRA install / graded patch-based unwind; manufactures ground truth | **write** | Plants operators whose location we then *know*; subspace-projection kills a planted operator (1.00→0.46) while Haar-random control doesn't (0.99) |
| **Paged engine** — int8/int4/int3/int2 streamed weights, O(largest-matrix) RAM | substrate | 0.5B runs in 29 MB; a 160GB MoE forward at a 134 MB floor; paged LoRA *trains* 7B/14B on a 16GB card |
| **Tapes / mlops** — content-keyed artifact store, auto-logged | provenance | Every run pushable, replayable, and diffable |

The stack's single most load-bearing methods result deserves its own line:

> **Weights are anatomy, not physiology.** Every weight-only salience predictor we tested recovers per-neuron causal importance at shuffled-null level. One backward pass (grad×act) recovers it at Spearman ~0.99. The boundary between "what a model is" and "what a model does" sits at exactly one backward pass.

## III. What the instruments proved (the crown jewels)

Eight results, all measured, all null-controlled, all survived review:

1. **The PAN grokking mechanism, exactly** — the toy model's full computation decompiled and certified: a self-checking claim matrix, **21 pass / 0 fail**, validated across ~29 models from gpt2 to Mixtral.
2. **Weights are anatomy, not physiology** (above) — the clean instrument boundary.
3. **Operators install and beat their teacher** — a rank-8 LoRA (4.4M params) acquires a comparison operator to 1.000 held-out, beating the 3×-larger frozen teacher it learned from (0.62–0.75).
4. **Architecture beats parameters** — a 0.52M-param symbolic scheduler scores 1.000/1.000 on blind depth-5 composition where a 68×-larger flat transformer scores 0.032/0.000.
5. **A frozen 0.5B executes gold programs at 0.70/0.90** on real GSM8K — vs 0.175 for itself unaided and 0.325 for a 3×-larger model one-shotting; with a verifier at precision = recall = 1.0.
6. **Reasoning has a small ISA** — 94.9% of real GSM8K chain-of-thought steps reduce to a 4-op basis {BIND, SELECT, ACCUMULATE, COMPARE}.
7. **The RAM wall is gone** — 30B-class causal interventions run on one consumer card; the extreme decoupling demo streams a 160GB MoE at a 134 MB resident floor.
8. **Depth is curriculum-gated, not scale-gated** (this week) — a mixed-depth curriculum installs an iterable hop-operator (1.5B: 0.28→0.875, extrapolating to untrained depths); scale buys *reach*, curriculum buys the *unlock*; the operator localizes as distributed, redundant, and MLP-resident.

## IV. The walls (our fails are the map)

The program's honesty ledger is as informative as its wins. Each wall below is a *measured* fail, and each one defines a frontier:

- **Retention** — capability cartridges damage the substrate above ~2 installs (+0.75 nat retained damage vs a 0.50 ceiling; M17/M18 both failed here). *The wall the Accreting Mind must break.*
- **Specificity** — our causal-twin compiler predicted layers whose deletion removes 91% of a capability… but *random* matched-size deletions remove 74–109%. Necessity without specificity is nothing (M19, 16/33 gates). *The wall the next Mechanism-IR must break.*
- **Authorship** — free emission of novel programs is 0.000 everywhere we've measured it. Models *execute*; schedulers *author*. Two design laws replicated twice: train the interface, not the task; keep authorship in the scheduler.
- **Autonomous minting** — the self-growing ISA failed its first gate (negation mint at chance across ranks).
- **Natural transfer** — this week's depth operator did not certify on GSM8K: +0.12 looked strong until a 6-seed random-adapter null revealed draws up to +0.125. The preregistered gate caught our own false positive in real time. *The discipline works.*
- **Dark zones** — knowledge storage is behaviorally plantable but unreadable; ~90% of causal mass is unnamed by our atlases; formation (how capabilities arise during pretraining) has never been directly observed by anyone.

## V. The moat

Step back and ask what this program has that the field doesn't.

Interpretability's standard instruments — SAEs, probes, activation patching — share one structural weakness: **no ground truth**. Nobody can certify their microscope, because nobody knows what's actually inside the model they're pointing it at.

We have the one move that fixes this: **the winder manufactures ground truth.** Plant a known operator at a known site; require every reader instrument to find it; unwind it; require every instrument to go quiet. An instrument that passes that loop is *calibrated* in the only meaningful sense. Add the five-week refutation ledger (we catch our own false positives, on the record, with preregistered gates), and the paged engine (the whole lab reproduces on a consumer card), and you get the moat:

> **Calibrated instruments + write access + commodity hardware.** Nobody else runs this combination.

## VI. Four doors out

Each door is a moonshot with a G0 gate runnable on current infrastructure. None is speculative — every foundation stone below is measured.

### Door A — The Certified Microscope
*Model Observatory v1.0 as a field standard.*

**Grail:** the first interpretability suite certified against manufactured ground truth — every instrument must pass a sealed planted-mechanism challenge before its claims count. Publish the standard, the suite, and the calibration harness. The NIST of interpretability.

**Foundation:** the winder plants operators; the rosetta claim matrix is already a self-certifying CI; M18/M19's failures specify *exactly* what certification requires (local-not-cumulative correspondence; target-minus-control specificity).

**G0:** a blind challenge — one agent plants an operator (site, family, rank hidden), the instrument stack must report where and what, scored against matched-random and wrong-capability controls.

**Kill condition:** instruments keep failing specificity — the suite ends up honest but empty.

### Door B — The Formation Atlas
*Capability embryology.*

**Grail:** the first longitudinal *mechanism* atlas of capability formation — the full instrument stack run across public checkpoint ladders (Pythia, OLMo; every checkpoint × every scale), catching each operator as it crystallizes, and **forecasting a capability's arrival before it lands**. Scaling laws predict loss. We would predict *mechanism*.

**Foundation:** the capability-vector battery; the crystallization axis (grokked toy: weight-visibility 0.52→0.94; real LLM: flat — so the instrument *discriminates*); paged+batched physiology cheap enough for checkpoint×scale sweeps on one card; the F0 design already queued.

**G0:** one capability, one ladder — a formation curve plus a leading physiological indicator that predicts arrival at least one checkpoint early, null-controlled against a matched non-forming capability.

**Kill condition:** formation is instantaneous at checkpoint resolution, or nothing beats loss itself as a predictor.

### Door C — The Accreting Mind
*Already queued — the systems track.*

**Grail:** a frozen 0.6B that *grows* — operators, facts, and tool-interfaces minted in minutes, installed retention-safe, coordinated by a thin scheduler — until the accreted system beats a 10×-larger static model on a moving suite.

**Foundation:** installs are safe at low count (retention Δ=0.0); facts are plantable; the interface law is replicated; the 0.52M scheduler and the M9 executor are existence proofs for both halves.

**The wall it must break:** retention at 20+ installs — precisely where M17/M18 died. A0 (one closed accretion loop) is designed with nine review fold-ins; A1 (the retention curve) is the real gate.

### Door D — The Knowledge Locus
*Crack the darkest zone.*

**Grail:** certified read/write/**erase** of parametric knowledge. Planted-fact ground truth makes model editing *calibrated* for the first time — and certified erasure is the unlearning result the field actually wants.

**Foundation:** K0 passed (facts plant cleanly); the winder generalizes from operators to facts; M18's retention post-mortem tells us what a certificate must measure.

**G0:** K1, already designed — disjoint-anchor + free-generation recall separates anchor-cued parroting from paraphrase-invariant knowledge; then the locate leg: find the planted fact weight-only vs physiologically.

**Kill condition:** knowledge storage is genuinely distributed below instrument resolution — the 90%-dark-mass problem swallows it.

## VII. The sequencing call

**Door B is the destination; Door A's G0 is the first step through it.**

The reasoning: A's blind-challenge gate is the spine every other door needs anyway — one run certifies the instruments B will trust, and it takes days, not weeks. B is then the largest unclaimed scientific territory available to us: a predictive developmental physiology of language models does not exist anywhere, it is uniquely enabled by instruments cheap enough to run at checkpoint×scale, and its data directly feeds the acquisition-boundary program already in flight. C proceeds as the standing systems track — it does not expire. D is the sharpest single-paper strike if external impact is wanted fast.

The plan for all four lives in the workspace: `~/domains/experiments/2026-07-18-011953-observatory-moonshots/PLAN.md`.

*Everything above labeled measured is measured — in-repo computation, explicit null, adversarial review. The sequencing is judgment.*
