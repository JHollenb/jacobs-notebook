---
title: "Dynamic Circuits Loop Through a Stable Time Scaffold"
subtitle: "Findings-first: a query-gated store, a prospective reader, a blind locator that fails in deep nets, and a falsifier scoreboard"
author: "Jacob Hollenbeck"
type: research-paper
status: companion-manuscript
date: 2026-10-05
companion: ../time-formed-circuits/
---

# Dynamic Circuits Loop Through a Stable Time Scaffold

Jacob Hollenbeck

*Companion to [Time-Formed Circuits: Formation, Commitment, and Causal Use](time-formed-circuits.md), which establishes the circuit class this paper reuses and carries the cross-family causal-band table (its Table 2 / Figure 7).*

## Abstract

A trained language model, read for factual recall, factors into a small store that later computation reads by address and an input-dependent routing program computed from carried state. We report that factorization findings-first. (1) A byte-identical stored key/value state takes different causal authority when only the question changes: patching the queried fact rather than another fact adds a median 3.130 nats of harm to the correct answer for color (16 of 16 contrasts) and 0.583 nats for position (16 of 16). (2) A 24-coordinate reader profile frozen before evaluation predicts held spatial-relation effects across all eight held contexts, beating three frozen competitors (mapped cosine 0.954 against an operation-blind 0.566), and permuting the two trained value projections collapses it (relation 0.955 to 0.049). (3) Fine-tuning conserves where the store is read while rewriting how it is routed: the late read band is conserved across base, instruct, coder, and math variants, and the band code transfers base-to-derivative (base-to-coder 0.92) but not derivative-to-base (coder-to-base 0.34, math-to-base 0.05). (4) A fit-free locator that reads the model rather than fitting depth predicts the commit band blind in two new families (Phi-2 6 of 6, OLMo-2 5 of 6), but its band is salience, not causality: across seven models, four of them scored blind, it hits the causal commit within two layers only half the time, and a necessary late band must be found by causal search, not attention salience. (5) One band frozen before data ties a strong per-input rival across three operation classes (fixed-over-ceiling 0.85 to 1.00). (6) The cross-family common role graph is a null, and a function-vector account of the reader fails.

The headline sentence is a framing that no deterministic stateful network can violate; the falsifiable core is the store/router factorization, and we score it. Of eight commitments, six hold for this task family (query-gated participation, formed-committed-read, address and payload separation, history-formed state, prospective reader, learned organization), one fired in the present round (blind findability in deep nets), and two are narrowed by two further firings in the same round: a band-only key/value cache for old context retrieves at 0.000, and borrowed "routing" smuggles a donor's answer through its MLP gates. The surviving statement is: a late commit band exists per model for this task family, its location is architecture-dependent, and it must be found causally rather than by attention salience. Evidence is one laboratory, one harness, mostly single seed, at and below 7B.

*Scope and vocabulary. The named hypothesis is the **time scaffold**: a reusable organization of causal roles (source, address/reader, writer, carried state, consumer) laid out along ordered execution, identified by intervening on recurring roles rather than by a layer index. It is defined once here and used in standard interpretability terms throughout.*

## 1. Findings

Every quantity is measured through the model's unchanged native consumer—full-vocabulary logits or native greedy continuation for language models, the native scheduler and decoder for diffusion. Effective sample sizes are stated per claim; most language-model results are single seed under a prototype-first policy. Each number is labelled MEASURED; judgments are labelled ASSERTED.

### 1.1 A byte-identical stored state has query-dependent authority

The cleanest result holds the stored object fixed and changes only the question. In Qwen2.5-1.5B we fix a late key/value store and its intervention bytes exactly—same parent state, same layer band, same positions, same tensor digests—and change only the native question (MEASURED).

Asking for the patched fact rather than another fact increases the patch's harm to the correct answer by a median 3.130 nats for color, positive in all 16 of 16 contrasts; by 0.583 nats for position, positive in all 16 of 16; and by 3.021 nats for a position-to-color lookup, positive in all 16 of 16, with 128 directional pairing checks passing (MEASURED). The authority of the same stored object is selected by the operation, not fixed to the object. A query-dependent lookup is a compatible implementation; the result establishes selective consumption of a fixed interface, not its internal algorithm (ASSERTED).

![Figure 1. A byte-identical stored state has query-dependent authority.](images/time-circuit-scaffold/fig3_same_patch_query.png)

### 1.2 A reader profile frozen before evaluation predicts held relation contexts

A 24-coordinate signed reader profile and three competitors—an operation-blind mean, a wrong-operation profile, and a within-band coordinate permutation—were frozen before any held context was opened, then evaluated on two lexical sets crossed with two templates and two orders (MEASURED).

For relation, the frozen profile beats every competitor in raw error in all eight held contexts: mapped cosine 0.954 against the operation-blind 0.566, raw RMSE 0.029 against 0.149 (MEASURED). The prediction is operation-specific: color retains the broad shape but misses its reader ordering in five of eight, identity does not separate from the operation-blind profile, and size is unavailable under the held format (MEASURED; eight correlated contexts, single seed).

The profile depends on specific trained value projections. Permuting all 256 rows of the two layer-22 and layer-23 value projections changes the mapped cosine from 0.955 to 0.049 for relation, 0.838 to 0.110 for color, and 0.931 to 0.569 for identity, while native competence also falls (MEASURED). This is a weight-dependence result, not a behavior-matched null, because the permuted network is less competent (ASSERTED).

![Figure 2. The reader is prospective and lives in the weights.](images/time-circuit-scaffold/fig6_confirmation_results.png)

### 1.3 Fine-tuning conserves the read location and rewrites the routed code, asymmetrically

A single lineage (Qwen2.5-1.5B base, instruct, coder, math, and the two domain-instruct variants) separates the scaffold from the program (MEASURED).

The read location is conserved. The fit-free locator curve is bimodal with lobes at layers 21 to 23 and layer 27 in all six variants, and five of six peak at layer 27; the band is where even the most rewired variant is most similar to the base (math centered-kernel alignment 0.72 in band against 0.41 mid-depth) (MEASURED). Domain training is not a small nudge sparing the band: coder weights sit at cosine 0.47 to 0.72 to base and math at 0.20 to 0.42, spread evenly across depth, while instruct tuning is a uniform roughly 1.2% change (MEASURED).

The band code is shared but directional. Transplanting the formed band key/value transfers base-to-coder at 0.92 and base-to-math at 0.43, but coder-to-base at only 0.34 and math-to-base at only 0.05, against a base self-transplant bound of 0.63; instruct is symmetric with base (about 0.51 and 0.57) (MEASURED). The domain models read the base's band code, but write a drifted code the base decodes progressively worse (ASSERTED). This is the first falsifier-edge of commitment C7 (Section 2): location survives training; the code does not transfer symmetrically.

### 1.4 The blind locator: real hits, and misses that relocate the band causally

Predicting the location of the commit band is harder than predicting a reader profile, and a rule fit to depth alone fails it. A depth-fraction band (layers `[round(0.75n), round(0.96n))`) missed entirely in Pythia-1.4B, where the source-to-store dissociation instead sat at a shallower band near layer 16 (MEASURED).

A fit-free locator recovers the band where the depth rule cannot, because it reads the model. It scores each layer by the attention-weighted value contribution from the final position to the subject position, with the sink column excluded, and takes a band around its peak; the statistic and band rule were hash-frozen before any score was computed (MEASURED). Retrospectively on four known cells it beats the depth rule on mean band overlap, 0.615 against 0.490, and in Pythia-1.4B its peak lands on layer 16, the true commit, where the depth rule scores 0 (MEASURED). Blind on two further families it passes six of six interventional checks on Phi-2 (peak layer 23 is the true commit; its band carries the mediation at block 0.515 against the depth band's 0.065) and five of six on OLMo-2-1B, where the one failure is that the commit is nearly a single layer on a 16-layer model rather than distributed (MEASURED; two blind models, base models only).

The locator predicts salience, not necessity, and that gap shows in deeper nets. Across seven models including four scored blind, the locator hits the causal commit band within two layers only half the time (within-2 fraction 0.5), with mean band overlap 0.565 against a depth rule's 0.402 and a random band's 0.260 (MEASURED). Running the full source-to-store panel with the band chosen blind by the locator on four non-Qwen families, transplant sufficiency reproduces in all four (rescue 0.64 to 1.62, every confidence interval excluding 0), but block necessity holds in only two: OLMo-2-1B (1.09) and Pythia-1.4B (1.29) pass, while Phi-2 (0.03) and GPT-2 XL (0.16) fail, and for GPT-2 XL a matched-width earlier band removes more (0.364) than the locator's band (MEASURED).

A causal search then shows the two deep-model failures were locator misses, not an absent necessary band. A joint contiguous-window necessity sweep (validated as a method canary: OLMo-2-1B overlap 1.00 at block 1.087, Pythia-1.4B overlap 0.71 at block 1.44) locates GPT-2 XL's causal commit at layers 31 to 42, where the band block removes 0.888 of the seed gain against 0.160 at the blind salience band (layers 36 to 47) and collapses the correct candidate from 1.00 to 0.19; Phi-2's causal band is layers 21 to 28 at block 0.485, roughly fifteen times the 0.033 at its blind band, though no width-8 window reaches the 0.6 threshold, so Phi-2 is partly distributed (MEASURED). A split-halves check returns the identical window in 199 of 200 random row splits for GPT-2 XL and 200 of 200 for Phi-2 (181 and 200 of 200 when identities are split), with median held-out blocks of 0.888 and 0.485 (MEASURED). These rows appear in the companion paper's Table 2 and Figure 7.

The reading is that a necessary late commit band exists per model (seven of eight decoder cells, Phi-2 partly distributed), its location is architecture-dependent, and the blind attention-salience locator is a cheap but fallible finder that must be backed by causal search in deep nets (ASSERTED).

![Figure 3. A fit-free locator predicts the commit band, but by salience.](images/time-circuit-scaffold/locator_R_curves.png)

### 1.5 One band frozen before data ties a strong per-input rival across operations

A single band frozen at layers 22 to 27 before any data, at the subject key/value position, was tested on three operation classes against a non-trivial per-input oracle that searches 232 to 288 sites per input (bands of width 2 to 8, per-head subsets, operand, operator, and intermediate positions), excluding the layer-0 token-identity site (MEASURED).

The fixed band reaches 0.852 of the oracle ceiling on arithmetic, 0.950 on recall, and 1.000 on two-hop, and the oracle's best site contains the band entry layer in 100% of pairs in every class (MEASURED). The computed-arithmetic commit is two-positioned: a single-position rescue is a borderline 0.485, but the joint subject-and-second-operand band rescue is 0.925, as preregistered (MEASURED). The recall-band locator miss reproduces (layer 27 against the causal layer 22), consistent with Section 1.4 (MEASURED; single seed, one model).

### 1.6 The cross-family common graph is a null, and a function-vector account fails

A connected cross-family forecast of a held effect from the role graph gives a mean absolute error of 0.015099 logit units against 0.014593 for an operation-blind constant, ties a four-feature additive baseline to the digit at 0.015099, and wins only one of three held contexts; a common role-matcher costs 6.9125 against a depth null's 6.9511, a gap of 0.0386 (MEASURED). On these tests a shared cross-family graph cannot be told apart from addition or matched depth (ASSERTED).

![Figure 4. The cross-family common-graph claim is a null.](images/time-circuit-scaffold/fig7_honest_null.png)

The null network control is learned but bounded. On an untrained and a weight-shuffled Qwen2.5-1.5B of identical shape, the coordinate main effect that organizes the reader is 0.012 and 0.014 against 0.381 in the trained network, so the structure is learned; but both nulls have native top-1 accuracy of 0 of 96, so they are behaviorally dead, and the discriminating control (a competent non-scaffold network) is not run (MEASURED). We disclose a failed prediction in the same run: the frozen relational reader beats the operation-blind profile in the random-initialized network too, by 0.350, which weakens the learned reading for that one operation (MEASURED).

A function-vector account of the reader fails. An operation function vector (relation minus identity output-projection means) injected at layer 24 produces no top-1 flips (0 of 14) and a positive target-logprob change of +2.19 nats, and does not rebuild the relation route; the verdict is NOT a function vector (MEASURED). Caveats: the coefficient was fixed at 1.0 and not swept, the vector sums over all heads rather than top-attribution heads, the injection layer sat at the top of the searched grid, and the vector was extracted from all contexts including held ones (MEASURED). A stronger follow-up with swept scale and top-attribution heads has not been run (ASSERTED).

## 2. The architecture hypothesis and its falsifiers

The hypothesis is that the computation controlling a model's output is organized as a reusable set of causal roles—a contextual source, a live reader or transition, a writer, carried state, and a native consumer—laid out along ordered execution, such that the machinery recurs across inputs while the per-input dynamic circuit (source, address, payload, dose, timing) loops through it: `a_t = A(s, u_t, z_t)`, `w_t = W(s, u_t, z_t, a_t)`, `z_{t+1} = T(z_t, w_t)`, `y_t = C(z_{t+1}, u_t)`.

That sentence is a framing, not a finding: any deterministic stateful network satisfies it. The falsifiable core is a store/router factorization—a trained model exposes one fixed, findable interface where content is committed and later read, shared across operations, surviving continued training, sufficient as partial state, with per-input computation routed over it. Eight commitments (C1–C8) spell this out; every "held" is a retrodiction except where marked prospective.

| # | Commitment | It breaks if | Status |
|---|---|---|---|
| C1 | One fixed role mapping serves all inputs of an operation, and across operations | A per-input re-fit from a strong rival beats the frozen mapping (fixed/ceiling < 0.7 within an operation, < 0.5 on two classes) | **held** (prospective, cross-operation, one model): 0.85/0.95/1.00, best site always contains the band entry (§1.5) |
| C2 | The scaffold can be located from native reads alone | A fit-free locator, hash-frozen before the job, misses the commit band in an unseen model | **fired** for deep nets: blind locator finds salience, not the causal band, on Phi-2 and GPT-2 XL (§1.4) |
| C3 | Content forms over execution, is committed at a band, and is read there | Blocking the store leaves the effect, rescue fails, or the read is not at the stored position | **held**, one task family: seven families plus 7B, block 0.924/rescue 0.871; extended to parametric attribute, relation, two-hop content in two families |
| C4 | Participation is query-gated | A byte-identical stored state shifts answers to questions that do not address it | **held** but not distinctive: 16/16 color, 16/16 position (§1.1); any attention model predicts this |
| C5 | Address and payload are separate (K addresses, V carries the value) | A value-only swap fails to move content while a key-only swap does, or the alias residual carries the value | **held** across two architectures: value-only 0.89–0.93, key-only 0.0; key-by-value interaction +0.34 in SDXL |
| C6 | State is history-formed | Prefill(A‖B) equals a separate mount of A and B, or a model's own answers shift later baselines no more than format-matched filler | **held**: pages formed in context match native 6/6 against 1/6 for independently assembled pages; own answers add a persistent +2.25 nats |
| C7 | The scaffold survives training; the code changes | Domain training relocates the band, or band coordinates stop transferring in both directions | **fired** (edge): location conserved, but the code transfers base-to-derivative only—coder-to-base 0.34, math-to-base 0.05 (§1.3) |
| C8 | The loaded object is a program, not a direction | An installed program behaves like a steering vector | **untested**: the one transplant result computes its operation in an external program over recipient-local decoders |

### 2.1 The three falsifier-firings of the present round, and what each removes

* **Blind findability in deep nets (C2).** With the commit band chosen blind by attention salience, block necessity reproduces in the two shallow families but fails on Phi-2 (0.03) and GPT-2 XL (0.16), where the causal commit sits earlier than the salience peak (§1.4). Causal joint-window search still finds a necessary band (GPT-2 XL 0.888, Phi-2 0.485 partly distributed), so what is removed is blind salience-based findability, not the existence of the band.
* **Band-only key/value memory retrieves at 0.000 (engineering extrapolation of C3/C5).** Keeping old context (512 to 8192 tokens back) visible only in the commit band's six layers collapses in-context recall and binding to 0.000 on Qwen2.5-1.5B base and instruct, while a band-centered twelve-layer set recovers 0.34 to 0.46 (MEASURED). Storage is banded, but addressing is not: early-to-mid layers must read the past to build the query that the band commits and reads (ASSERTED).
* **Borrowed routing smuggles content through MLP gates (narrows the "router" half).** Running a recipient's payloads with a same-operation donor's full frozen routing (attention weights, MLP gate activations, normalization scales) makes the model output the donor's answer in all three operation classes (recipient-correct 0.00 to 0.03, donor-answer 0.97 to 1.00); MLP gate activations alone reproduce this, while attention weights alone or norms alone execute the recipient correctly (MEASURED). MLP gate activations carry content, not pure routing; attention patterns remain input-agnostic routing within a template (ASSERTED).

The surviving statement is narrow and sharp: **a late commit band exists per model for this task family, its location is architecture-dependent, and it must be found causally rather than by attention salience.**

## 3. Related measured results from the same runtime

Three single-cell results from the same runtime bear on the division between static infrastructure and dynamic routing:

* **Conflicting capabilities need a recipient-native dispatch gate, not a merge.** Two Pythia-70M specialist operations at layer 3 had opposing gradients (cosine −0.6303; 73.19% opposing signs); static linear, TIES, and orthogonal merges all failed, whereas preserving both behind a 513-parameter affine dispatch gate over native layer-3 state recovered both on held data (43.75% to 100%, 52.08% to 93.75%; 96/96 routes classified; fresh donor-free process reproduced) (MEASURED).
* **Useful capability lives outside the donor's geometry.** Decomposing a consumer-trained correction against a 26-D donor-target subspace showed 87.50% of held-out correction energy lay orthogonal to the donor subspace (trace imitation 47/128, donor-parallel 53/128, recipient-orthogonal 74/128, full 77/128, wrong-source 1/128) (MEASURED). In cross-family diffusion, swapping complete typed conditioner returns from SmolLM2 and Mamba for Qwen's cut RGB-MAD to Qwen from 82.32 to 23.48 (71.5%) and 83.18 to 23.96 (71.2%), while a held-out carrier cosine of 0.6602 still showed weak consumer repair (MEASURED).
* **The KV cache is a position clock plus an address plane plus a causal residual.** Over a 2,048-token natural-text stream in two small Qwen models, removing the analytic RoPE clock raised within-token phase coherence from 0.512/0.544 to 0.870/0.864 (earliest layers 0.98–1.00), while the contextual residual (0.19–0.22 relative L2) remained load-bearing: a codebook-only cache preserved only 3–8% of continuation tokens (MEASURED).

## 4. Prior art, with the delta

* **Staged factual recall and editing (Geva et al., 2023; Meng et al., 2022; Hase et al., 2023; Agarwal, 2026; Cheng & Zhang, 2026; Hochman et al., 2026).** Our delta is causal: we identify roles by signed intervention, transplant the formed band into an unseeded recipient, show one interface hosts several operations, and show query-gated authority for a byte-identical patch (§1.1).
* **Binding and function vectors (Feng & Steinhardt, 2023; Todd et al., 2024; Hendel et al., 2023).** Our unit-scale function-vector test (§1.6) fails to reproduce the signed reader (0/14 flips, +2.19 nats), stated with its caveats.
* **Model merging (Yadav et al., 2023; Sukhbaatar et al., 2024).** Our §3 dispatch result provides a controlled sign-conflict case where static merges fail and a tiny native-state gate recovers both specialists.
* **KV-cache compression (StreamingLLM; PyramidKV; cross-layer KV sharing).** Our band-only negative (§2.1, 0.000 retrieval) shows that banded KV memory must be trained in, not imposed post hoc.
* **Attribution graphs (Ameisen et al., 2025; Hanna et al., 2025).** The companion paper shows an MLP-transcoder basis places most subject influence at layer 0 and misses the attention-formed identity store in the commit band.

## 5. Limitations and outside replication

The role graph is measured most completely in Qwen2.5-1.5B and Gemma-2-2B; the source-to-store edge reproduces across six-plus transformer families and at 7B, but the cross-family common graph is a null (§1.6) and there is no positive result above 7B. Effective sample sizes are small and correlated, and most language-model results are single seed.

A retired feedback-and-selector instrument installed a custom attention function without its matching causal mask, allowing multi-token query chunks to attend to future tokens despite passing its own replay checks. All headline findings in this paper run on stock Hugging Face eager execution, and independent re-derivation on stock execution is the right validation bar.

Outside replication requires only public checkpoints (Qwen2.5-1.5B base/instruct/coder/math, Gemma-2-2B, SmolLM2-1.7B, OLMo-2-0425-1B, Pythia-1.4B, Phi-2, GPT-2 XL, Qwen2.5-7B), the five evaluation panels (§1.1–§1.6), the frozen band definitions (Qwen L22–27, Gemma L16–23, GPT-2 XL L31–42, Phi-2 L21–28), and the offline verifier (no-op, residual-write, and cache-parity canaries, plus clean top-1 admission at margin ≥ 1.0).

## Appendix A. Methods and frozen designs

* **Native consumer & numerics.** Every language-model claim uses unchanged full-vocabulary logits or greedy continuation on stock Hugging Face eager attention (CUDA, FP32, TF32 off, seed 0); 7B runs layer-by-layer to fit 16 GB VRAM.
* **Admission & gates.** A context enters a quantitative panel only if the clean model answers correctly with clean-minus-filler log-probability ≥ 1.0. Each prospective cell passes an isolated no-op, a residual-write no-op, and a cache-path parity check, or is void.
* **Freezes.** The 24-coordinate reader profile and three competitors were frozen before opening held contexts; the blind locator statistic and band rules were hash-frozen before scoring; the deep-model joint-window causal sweep was verified by split-halves stability (GPT-2 XL 199/200 by rows, 181/200 by identities; Phi-2 200/200 both).
