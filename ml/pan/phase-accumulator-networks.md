---
title: "Phase Accumulator Networks: Building the Grokking Clock Into the Architecture, and What It Led To"
author: Jacob Hollenbeck
type: research-paper
status: draft
date: 2026-12-01
tags: [phase-accumulator-network, grokking, modular-arithmetic, fourier, mechanistic-interpretability, spectral-phase-format, retrospective]
---

# Phase Accumulator Networks: Building the Grokking Clock Into the Architecture, and What It Led To

Jacob Hollenbeck

## Abstract

Nanda et al. (2023) showed that a one-layer transformer that groks modular addition implements a Fourier "clock". It embeds each input as rotations at a few key frequencies, combines them with trigonometric product identities, and reads out the class whose rotation matches. A **Phase Accumulator Network (PAN)** makes that computation the architecture instead. Each input becomes a set of learned phases, the phases add modulo 2π, a cosine gate compares the result with a learned reference, and a linear decoder maps the gates to classes. Between March and April 2026 we compared PAN with a transformer that uses Nanda's dimensions on modular addition mod P.

At P = 113 a PAN with K = 9 phase slots has 1,319 parameters, against 227,200 for the transformer (172× fewer, measured by parameter arithmetic). It reaches val_acc ≥ 0.99, but more slowly in steps than the transformer. Reliability depends on K and on how the frequencies are initialized. No seed groks at K ≤ 4, results depend strongly on initialization at K = 5 to 10, and 85 to 95 percent of seeds grok at K ≥ 11. At K = 10, random initialization groks 24 of 24 seeds across eight primes; Fourier initialization groks 20 of 24. In every grokked run inspected, the mixing matrix pairs one slot from each input at matched weight, which is the clock's signature. Quantizing phases to 16 bits at inference costs at most 0.3 points.

This paper restates those results with an evidence tag on every number. It corrects the April draft where its own data or code disagree with it. In particular, the "decoder swap" test that the draft read as evidence of extra decoder structure used a decoder that ignored the gate reference phases and the channel-to-frequency map, so it does not support that reading. The paper then traces what PAN led to:

- a spectral decompiler for trained networks;
- a "Rosetta Stone" program that uses a fully understood network to calibrate interpretability instruments, which became the instrument stack behind the author's model debugger;
- a C-program intake of a PAN checkpoint;
- the spectral phase format (SPF) branch that leads to the low-precision attention and prime-phase work.

Each step carries a date, a one-line finding, a measured or asserted tag, and a copied evidence file.

## 1. Notation and evidence tags

- P is a prime modulus. Inputs are a, b ∈ ℤ_P = {0, …, P−1}, and the target is (a + b) mod P.
- K is the number of phase slots per input. Phases live on the circle S¹ = ℝ / 2πℤ.
- A run **groks** when held-out accuracy (val_acc) first reaches 0.99. Its **grok step** is that training step, read at the evaluation cadence.
- Train/validation split: 40% of the P² pairs are used for training, and the other 60% are held out (`train_frac = 0.4`).
- **Fourier init** sets the frequencies to f_k = 2πk/P for k = 1…K. **Random init** draws f_k uniformly from [0, 2π).
- **SIFP-16** quantizes every phase to 16 bits, a step of 2π/65536 ≈ 9.6×10⁻⁵ rad. This is the phase field of the spectral phase format (SPF), a log-polar number format in which a scalar is (sign, log-magnitude, phase), so multiplying two numbers is two integer additions and composing phases is an integer add with wraparound mod 2¹⁶. SPF was the author's hardware target and the original motivation for PAN.

Every quantitative claim carries one of three tags:

- **[measured]**: the number is in a result file copied into `results/phase-accumulator-networks/`, or it follows by arithmetic or code reading from copied files.
- **[measured, CSV not preserved]**: the number was checked against the run CSVs by a line-by-line verification report written on 2026-04-18, and that report is copied here. The CSVs themselves no longer exist on the author's machines. A search of the working tree, every clone of the repository, and the cold-storage disk on 2026-12-01 found only the model checkpoints and PNG figures from that dataset.
- **[asserted]**: the number appears only in prose, such as a draft, blog post, or summary, and its raw artifacts are not available.

When a later audit overturned an earlier claim, the later verdict is the one stated, and the earlier claim is listed in Section 7.

## 2. The architecture

PAN for an N-input modular task (N = 2 for addition) is four maps. The source is copied at [`src/phase-accumulator-networks/pan/models/pan.py`](src/phase-accumulator-networks/pan/models/pan.py).

1. **Phase encoding.** Each input position i has its own learned frequencies f^{(i)} ∈ ℝ^K, and
   φ^{(i)}_k(x) = (x · f^{(i)}_k) mod 2π.
2. **Phase mixing.** Concatenate the N·K phases and apply a learned real matrix W_mix ∈ ℝ^{K×NK} modulo 2π:
   ψ_j = (Σ_m W_mix[j, m] · φ_m) mod 2π.
   In SPF hardware this would be a 16-bit integer multiply-accumulate mod 2¹⁶.
3. **Phase gate.** With a learned reference r_j,
   g_j = (1 + cos(ψ_j − r_j)) / 2 ∈ [0, 1].
4. **Decoder.** logits = W_dec g + b, with W_dec ∈ ℝ^{P×K}.

**How this relates to Nanda's clock.** If channel j puts weight 1 on slot k of input a and weight 1 on a slot of input b at the same frequency f, then ψ_j = f(a+b) mod 2π. That is a clock pair: the phase addition the transformer has to assemble from cos·cos − sin·sin products is a single linear step here. What PAN does not hardcode is the readout. Each gate is one cosine at one reference phase, so a decoder that recovers the class s = a+b from the gates needs several channels per frequency at different references, or harmonics of them. Section 4.3 returns to this point.

**Training.** The training settings below are read from the copied config and trainer [measured]:

- AdamW with lr 1e-3 and batch size 256;
- weight decay 0.01 for PAN and 1.0 for the transformer;
- a diversity penalty λ‖GGᵀ − diag(GGᵀ)‖²_F with λ = 0.01, where G is the channel activation matrix;
- early stopping at grok.

The penalty originally had a gradient bug, described in Section 7.

**Parameter count** [measured, arithmetic in [`summary.json`](results/phase-accumulator-networks/summary.json)]:

- PAN: 2K frequencies + K·2K mixing weights + K references + (KP + P) decoder weights. At P = 113 and K = 9 that is 1,319.
- Transformer baseline (one layer; d_model 128, 4 heads, d_mlp 512, ReLU, learned positions, untied unembedding): 227,200, a ratio of 172.3. Its source is copied at [`transformer.py`](src/phase-accumulator-networks/pan/models/transformer.py).

## 3. Comparison with Nanda et al.

### 3.1 Setup and how it differs from Nanda's

The transformer baseline matches Nanda et al.'s dimensions. Training differs in three ways:

- 40% training data instead of 30%;
- minibatch 256 instead of full batch;
- `torch.nn.MultiheadAttention` with biases and a causal mask.

Grok steps are therefore not comparable with the published figures, only between the two arms here. All runs used Apple-silicon MPS. The experiment YAMLs are copied in [`src/phase-accumulator-networks/experiments/`](src/phase-accumulator-networks/experiments/).

### 3.2 Head-to-head at P = 113 (K = 9, seed 42, 50k-step budget)

| Run (same YAML) | PAN grok step | TF grok step | PAN val_acc | TF val_acc | Tag |
|---|---:|---:|---:|---:|---|
| 2026-04-17, commit `cacd8fa` | 16,200 | 8,400 | 0.9901 | 0.9924 | measured ([runs.csv](results/phase-accumulator-networks/compare_2026-04-17/runs.csv)) |
| 2026-04-18, the April draft's Table 3.1 | 39,400 | 7,200 | 0.9918 (peak) | 0.9932 (peak) | measured, CSV not preserved ([verification §3.1](results/phase-accumulator-networks/pan_paper_v5_verification_2026-04-18.md)) |
| 2026-06-13, commit `216ae26` | 16,200 | 4,600 | 0.9901 | 0.9910 | measured ([runs.csv](results/phase-accumulator-networks/compare_2026-06-13/runs.csv)) |

![Figure 1](images/phase-accumulator-networks/fig_compare_reruns.png)

*Figure 1. Grok step for the identical configuration in three runs. The two surviving PAN runs are bit-identical (same grok step, same final validation loss 0.95188); the draft's 39,400 is the outlier. The transformer varies from 4,600 to 8,400. Generated from the copied CSVs by [`summarize_local_results.py`](src/phase-accumulator-networks/summarize_local_results.py).*

PAN matches the transformer's accuracy with 172× fewer parameters and needs 1.9× to 5.5× more steps [measured]. The April draft reported the 5.5× end of that range. Its own seed-42 deep dive, the same seed on the same code with a 100k budget, groks at step 16,500 [measured, CSV not preserved], which agrees with the other two runs rather than with 39,400. In the 2026-06-13 run, the ablations zero_phase_mixing, randomize_frequencies, and zero_ref_phases take PAN from 0.990 to 0.0086, 0.0108, and 0.0001 respectively (chance is 1/113 ≈ 0.0088) [measured, [ablations.csv](results/phase-accumulator-networks/compare_2026-06-13/ablations.csv)].

![Figure 2](images/phase-accumulator-networks/fig_s31_param_efficiency.png)

*Figure 2. The April draft's parameter-efficiency figure, rendered from the 2026-04-18 CSVs.*

### 3.3 The deep dive on seed 42 (P = 113, K = 9, 100k steps)

The following values are [measured, CSV not preserved] and are the verification report's §3.2 transcription:

- The run groks at step 16,500.
- Single-component ablations take val_acc from 1.000 to 0.009 (zero mixing), 0.009 (randomize frequencies), and 0.036 (zero references).
- At termination, 6 of 9 mixing rows are clock pairs, meaning the top two weights come from different inputs and agree within ±20% (`clock_compliance` 0.667). The active integer frequencies are {3, 5, 8, 10}.
- The decoder's Fourier concentration peaks at 0.872 at step 2,500, before grokking, and decays to 0.410 by step 99,500.
- At step 95,000 the SIFP-16 and FP32 accuracies agree to four decimals.

![Figure 3](images/phase-accumulator-networks/fig_s32_ablations.png)

*Figure 3. Seed-42 ablations.*

![Figure 4](images/phase-accumulator-networks/fig_s32_decoder_fourier_dynamics.png)

*Figure 4. Seed-42 metric trajectories. Decoder Fourier concentration peaks before the grok step, then decays.*

### 3.4 Seed robustness of the clock structure (K = 9, Fourier init, seeds 0–19)

These values are [measured, CSV not preserved]:

- 14 of 20 seeds grok (Wilson 95% interval 49.9 to 84.4%).
- Over the 14 grokked seeds, mean `clock_compliance` is 0.94 (range 0.78 to 1.00), and **7** seeds reach 1.00. The verification report corrected the draft's "five" to seven.
- Each grokked circuit uses 3.79 distinct integer frequencies on average (range 2 to 5).
- The frequency subsets differ across seeds, so no stable preferred set exists at this sample size.

The structure Nanda found in the transformer, matched-frequency pairs that add two input phases, is present in every grokked PAN inspected. The specific frequencies are not canonical.

![Figure 5](images/phase-accumulator-networks/fig_s33_slot_census.png)

*Figure 5. Slot census across the 14 grokked seeds.*

### 3.5 Reliability against K and initialization (P = 113, 100k steps)

| K | Fourier init grokked | Random init grokked |
|---|---|---|
| 1–4 | not run | 0/20 each |
| 5 | not run | 11/59 (18.6%) |
| 6 | 6/20 | 9/20 |
| 7 | 9/20 | 17/20 (Fisher p ≈ 0.02) |
| 8 | 9/20 | 12/20 |
| 9 | 14/20 | 15/20 |
| 10 | 11/20 | 18/20 (p ≈ 0.03) |
| 11 | 19/20 | 17/20 |
| 12 | 19/20 | 17/20 |
| 13 | 19/21 | 20/21 |
| 14 | not run | 18/20 |

[measured, CSV not preserved; verification report §3.4 and §3.8. The K = 13 Fourier median grok step is 8,000, not the 8,500 the draft gave.]

The table shows three regimes:

- **K ≤ 4:** no seed grokks.
- **K = 5 to 10:** random init beats Fourier init by 5 to 40 points. The draft's interpretation was that Fourier init starts the frequencies on the integer lattice and can trap them in an insufficient subset. That interpretation is [asserted]; no experiment isolated it.
- **K ≥ 11:** both initializations grok 85 to 95 percent of seeds.

![Figure 6](images/phase-accumulator-networks/fig_s34_k_sweep_reliability.png)

*Figure 6. Reliability against K with Wilson intervals, from the 2026-04-18 CSVs.*

### 3.6 Other primes (K = 10, 3 seeds per prime, 100k steps)

**Fourier init: 20 of 24 runs grok** [measured, [CSV](results/phase-accumulator-networks/primes_primary_k_K10_fourier_runs.csv), [summary](results/phase-accumulator-networks/summary.json)]. Every seed groks at P ∈ {43, 59, 67, 71, 97}. The four failures and their peak val_acc are:

- P89-s0: 0.398
- P113-s0: 0.652
- P127-s0: 0.310
- P127-s1: 0.901

Parameter counts run from 703 at P = 43 to 1,627 at P = 127. The three P = 97 seeds rerun with a 500k budget grok at exactly the same steps as their 100k runs (8,000, 12,000, 7,500), so no late grokking appears.

**Random init: 24 of 24 runs grok**, with median grok steps from 8,000 (P = 43) to 54,000 (P = 127) [measured, CSV not preserved].

![Figure 7](images/phase-accumulator-networks/fig_k10_fourier_cross_prime.png)

*Figure 7. Per-seed grok steps for the K = 10 Fourier-init sweep, from the surviving CSV. An x marks a seed that never reached 0.99.*

![Figure 8](images/phase-accumulator-networks/fig_s35_cross_prime.png)

*Figure 8. The draft's cross-prime figure for both initializations.*

### 3.7 Gate sufficiency and 16-bit phases

- A multinomial logistic regression fit on the K = 9 gate outputs reaches 99.9 to 100% val_acc. The trained decoders reach 99.1 to 99.3%. [measured, CSV not preserved]
- SIFP-16 at inference changes val_acc by 0.000, 0.000, and −0.003 on seeds 42, 123, and 456. The −0.003 is the undertrained seed 456 at 94.4%. [measured, CSV not preserved]

![Figure 9](images/phase-accumulator-networks/fig_s37_sfp16_quant.png)

*Figure 9. FP32 against 16-bit phase accuracy.*

## 4. What the comparison revealed

### 4.1 The clock can be the architecture, at a cost in steps and reliability

The Fourier mechanism that Nanda et al. reverse-engineered can be wired in as the network's primitive. The result uses two orders of magnitude fewer parameters and runs unchanged at 16-bit phase precision. It is not free:

- PAN takes 1.9× to 5.5× more steps (Section 3.2).
- Under-provisioned PANs are unreliable across seeds, and the outcome depends on initialization (Section 3.5).

The learned part of PAN is which frequencies to use and how to pair them. Learning that choice is where both the slowness and the seed failures appear.

### 4.2 PAN groks too, with the same ordering of events

PAN shows grokking dynamics: training accuracy saturates long before validation accuracy, and structure keeps sharpening after the grok step (Section 3.3). A June 2026 re-test (Section 5, step 6) located the grok step of PAN in a sequence. A broad, weakly load-bearing phase scaffold appears first. A small per-channel "atom program" then becomes executable through the existing decoder. Dense cleanup follows. The scaffold is necessary but not sufficient, because runs that never grok carry it too. This sequence agrees with the circuit-efficiency account of Varma et al. (2023) and with Nanda et al.'s cleanup phase.

### 4.3 The decoder-swap test does not show what the draft said

The April draft swapped the trained decoder for "a theoretical Fourier decoder" and saw val_acc fall from about 0.99 to about 0.01 on three seeds [measured, CSV not preserved]. It concluded that the decoder "is doing more than projecting onto class-indexed sinusoids."

Reading the swap code [measured, code reading; the function is `exp_decoder_swap` in the original repository's `experiments.py`, which is not copied because of its size] shows the substitute was W[c, j] = cos(c · f^{(0)}_j), with rows normalized and the bias zeroed. That decoder:

1. uses the frequency of slot j of the first encoder for decoder column j, but column j reads mixed channel j, whose frequency is set by whichever slots W_mix pairs;
2. omits the gate reference r_j;
3. has only a cosine, with no quadrature component.

For a single channel at frequency f with reference r, the best rank-one readout gives
Σ cos(fc − r) cos(fs − r) = ½[cos f(c−s) + cos(f(c+s) − 2r)].
The second term does not cancel unless channels come in quadrature pairs. So a near-chance swap result is expected from the construction alone and does not tell us what the decoder encodes.

The better-built follow-up is `decoder_analysis` ([copied](src/phase-accumulator-networks/pan/decoder_analysis.py)). It uses effective channel frequencies, the gate references, and a cosine-plus-sine basis. Even so, its notes record a clock-only accuracy of 0.07 for seed 42 and a ceiling of about 66% for a pure clock-pair cosine readout at K = 9 [asserted, code comments]. Its proposed explanation is that several channels at one frequency with different references let the decoder build harmonics [asserted]. The June decompiler's program for seed 42 fits that explanation: 6 of 9 channels sit on generator 3 (Section 5, step 2) [asserted]. The open question in the draft therefore has a concrete candidate answer, a multi-reference harmonic readout. A correctly built swap has not been run.

## 5. Lineage: from PAN to current work

Each step has a date, a finding, a tag, and a copied evidence file in [`results/phase-accumulator-networks/lineage/`](results/phase-accumulator-networks/lineage/). The PAN repository, its parallel clones, the SPF repository, the author's dated notes, and the later project directories were all searched. Steps are included only where PAN, the PAN code, or a PAN checkpoint appears explicitly, or, for SPF, where the SPF work sits in the same thread. Where the link to current work is only thematic, the step says so.

1. **2026-03 to 2026-04-18: PAN paper drafts v1 to v5.**
   - v1 (March, a single `pan.py` script) reported ≥99.1% on five primes with 619 to 1,459 parameters [asserted, [v1 draft](results/phase-accumulator-networks/pan_paper_v1_2026-03.md)].
   - On 2026-04-16 the code was rewritten as the `pan_lab` library with YAML experiments, which fixed the regularizer bug and seeded model initialization.
   - v5 (April 18) holds the results in Section 3 [measured, CSV not preserved; [v5 draft](results/phase-accumulator-networks/pan_paper_v5_2026-04.md), [verification](results/phase-accumulator-networks/pan_paper_v5_verification_2026-04-18.md)].
   - A companion F₂ⁿ analogue, the Walsh accumulator network, was drafted in the same month and is not covered here.
2. **2026-06-05: neural spectral decompilation.** The trained seed-42 PAN was decompiled into a program of four Fourier characters with generators {3, 8, 10, 103} (103 ≡ −10 mod 113). The program is `s = (a+b) mod 113`, then a table gather and a per-row phase shift. It has 26 parameters against PAN's 1,319, and held-out accuracy rose from 0.9915 to 1.0 [asserted, [whitepaper](results/phase-accumulator-networks/lineage/2026-06-05-neural-decompiler-whitepaper.md); the result directory is a broken link to artifacts no longer on disk]. The same document claimed that in a grokked transformer a compiled spectral path crosses 0.99 thousands of steps before the dense model. That claim was later withdrawn (Section 7).
3. **2026-06-08 to 06-11: spectral lenses on pretrained models.** Grokked PANs and grokked transformers served as positive controls for spectral and phase lenses applied to GPT-2, Pythia, Qwen, and SmolLM weights. Two outcomes:
   - a proposal to reframe the virtual-machine replay as a coordinate system rather than a compressor;
   - a phase-direction attention-routing op in the SPF tensor library.

   [asserted; the result directories are broken links to artifacts no longer on disk.]
4. **2026-06-12 to 06-13: the "Rosetta Stone" idea.** A network whose computation is fully known, PAN, was set next to unknown computations as a key for translating them. The first target, recovering secrets from cryptographic functions, failed, with 0.000 held-out accuracy on a genuine one-way function. The method carried forward: *calibrate instruments against a computation you fully understand*. [asserted, [2026-07-18 retrospective §I](results/phase-accumulator-networks/lineage/2026-07-18-from-rosetta-stone-to-four-doors.md)]
5. **2026-06-14 to 06-16: mapping transformers with the PAN vocabulary.** A sweep over GPT-2, Pythia, and Qwen described routing as a phase component consistent across models and content as a magnitude component specific to each model. It produced the role vocabulary route, carrier, payload, clock, readout, sink, address, and selector [asserted, same retrospective]. As of 2026-12-01 the role table exists as code in the author's run scheduler (a `rosetta_roles` symbol in its decode module) [measured, source search; not copied].
6. **2026-06-17: the epistemic reset and the full proof of the PAN grokking mechanism.** Every earlier claim was re-derived in one repository under a rule that a claim counts as measured only with an in-repository computation, an explicit null, and adversarial review. The PAN mechanism (Section 4.2) came out at **19 PASS / 7 FAIL**, with decision `WEAK_SCAFFOLD_PRECEDES_GROK_STRONG_REPLAY_LAGS`.
   - **Held:**
     - Forcing a clean direct-bind mixing matrix moves the compiled grok 7,000 to 40,500 steps earlier.
     - Forcing a rank-1 mix collapses accuracy to 0.04 to 0.07, in 4 configurations.
     - A weak scaffold precedes the grok step in 16 of 16 qualified runs.
   - **Failed:**
     - The scaffold is not sufficient for grokking.
     - Strong replay does not precede the compiled grok.
     - A narrow-sample PASS (C15) was corrected to FAIL.
   - **Transformer negative control:** dense accuracy and compiled-surface accuracy both reach 0.99 at step 800, so there is no compiled lead.

   [measured; raw JSON in cold storage, numbers from the [results summary](results/phase-accumulator-networks/lineage/2026-06-17-grok-mechanism-full-proof-RESULTS_SUMMARY.md)]. The companion "Rosetta" reading of a grokked transformer at p = 59 is a single seed [measured, [findings](results/phase-accumulator-networks/lineage/2026-06-17-rosetta-tf-findings.md)].
7. **2026-06 to 07: the instrument stack.** The June microscope virtual machine, an exact-replay tool built from PAN's spectral replay, and the Rosetta discipline grew into a recorder, a weight-only decoder, a "model MRI", a ground-truth planter, and a paged inference engine, all inside the author's run scheduler [asserted, [2026-07-18 retrospective §II](results/phase-accumulator-networks/lineage/2026-07-18-from-rosetta-stone-to-four-doors.md)]. That instrument program is what the author's current model debugger descends from; see the notebook paper [mdb and saturn-pub](../instruments/mdb-saturn-pub.md). The continuity rests on the July retrospective and on shared code names. No single artifact connects the two. [asserted]
8. **2026-07-26: certifying instruments on a known grokked circuit.** The known circuit was a transformer that grokked p = 97, 3 seeds, scored on all 9,409 pairs.
   - A reverse write-site scan was certified only for baseline-relative contrasts. Separation over random directions was 1.8 to 2.6×, which matches its oracle ceiling.
   - Gradient × activation attribution was disqualified. It assigned 0.40 of "creation" to the constant `=` embedding, against 0.04 for the MLP.

   [measured, [RESULTS.md](results/phase-accumulator-networks/lineage/2026-07-26-coupling-v2-rosetta-RESULTS.md)]. This is the direct ancestor of the notebook paper [One Grokked Circuit Is Not a Certificate](../instruments/instrument-audit-interpbench.md), which shows that calibrating on one grokked circuit does not transfer to 86 known circuits.
9. **2026-08-02: blind calibration on PAN organisms.** On 12 trained PANs and 12 paired key-cycle controls, the instrument's discovery gate passed 0 of 12 trained and 12 of 12 controls. On held-out targets the pattern reversed: the trained PANs were positive in 12 of 12 (mean +0.172 bits) and the controls in 0 of 12 (mean −0.417 bits). So the gate selected nearly the opposite of the true effect [measured per the ledger; [excerpt](results/phase-accumulator-networks/lineage/2026-08-02-blind-pan-calibration-ledger-excerpt.md), underlying audit files not copied].
10. **2026-09 to 10: the SPF branch.** SPF, the number format PAN was designed for, kept developing on its own. Its exact-integer phase arithmetic and its rounding boundaries were tested on real attention, in experiments named for the SPF-native boundary. That work became the notebook papers [Where You Round Beats How Many Bits](../low-precision-attention/rounding-placement.md) and [Rotation Swamping](../low-precision-attention/phaselock-kv-shifts.md). [asserted lineage; the measurements are in those papers]
11. **2026-10-21: prime numbers as a spectral phase field.** SPF's phase field and Fourier queries were applied to a prime helix. The work directory (`prime-spf-exploration`) is the same one that hosts the base-b experiments from 2026-11-22 and the base-109 work from 2026-11-24 onward [asserted lineage, [post](results/phase-accumulator-networks/lineage/2026-10-21-prime-numbers-as-a-spectral-phase-field.md)]. The current linearization-boundary repositories contain no mention of PAN or SPF (source search on 2026-12-01). The link from PAN to the base-109 tower is therefore SPF's phase-circle viewpoint plus directory continuity, not a shared result.
12. **2026-11-06: a PAN checkpoint compiled to C.** An automated intake compiled a trained PAN into a 19-instruction C program with 20 symbols. On all 12,769 input pairs, C and PyTorch agree on the argmax. The maximum logit error is 9.16×10⁻⁵ and the mean is 4.78×10⁻⁶ [measured, [report](results/phase-accumulator-networks/lineage/2026-11-06-cmachine-pan-intake/report.json), [verification](results/phase-accumulator-networks/lineage/2026-11-06-cmachine-pan-intake/verification.json)]. The checkpoint's SHA-256 matches P113-s0 of the K = 10 Fourier-init sweep, one of the four seeds that never grokked (peak 0.652, Section 3.6) [measured, hash comparison]. That explains the reported accuracy of 57.81% (7,382 of 12,769). The C-program fidelity result stands, but the specimen is an ungrokked PAN.

**Not traced.** No artifact links PAN directly to the symbol-table work or the time-formed-circuit papers. Those descend from the instrument program of steps 7 to 9 only in the general sense that the same calibrate-on-known-ground-truth discipline runs through them.

## 6. Scope and limitations

- Every PAN result is on one task family: modular addition, at P ≤ 127. The draft did not address modular multiplication or two-step composition. Later multiplicative and discrete-log PAN variants exist in the repository, but they are outside this paper.
- Most April numbers survive only as the verification report's transcription plus rendered figures. Of the April results, the only CSVs that survive are the K = 10 Fourier cross-prime sweep and two head-to-head runs.
- All runs used one seed list on MPS. The transformer's grok step varied from 4,600 to 8,400 across reruns of one configuration, so the step ratios in Section 3.2 are ranges, not point estimates.
- The transformer baseline does not reproduce Nanda et al.'s training regime (Section 3.1).
- The mechanism results of step 6 come from small primes (17 to 31) and K ≤ 9. That study's own results index (not copied) states that its PAN results do not transfer as measured to natural-language models [asserted].

## 7. Corrections and retracted claims

Each correction gives the latest verdict:

1. **Diversity-regularizer bug (v1 to v3).** The encoder phases were computed under `torch.no_grad()` before the Gram penalty, so the frequencies never received its gradient. Every diversity-weight sweep before v5 ran with the regularizer partly disabled. The bug was fixed and locked by a regression test (see the module docstring in the copied [`pan.py`](src/phase-accumulator-networks/pan/models/pan.py)).
2. **Unseeded initialization (v1 to v3).** Identical configurations could start from different weights. This was fixed in `pan_lab`.
3. **The "P = 97 capacity wall" (v3).** Refuted: K = 10 groks P = 97 in 3 of 3 seeds under both initializations, and 500k-step reruns grok at the same step.
4. **The per-frequency preference table (v3).** It was not reproduced at n = 20 and was withdrawn. So was the v3 recommendation of K = 9, because too many seeds fail at that size.
5. **Errors in the v5 draft found by its own verification:**
   - compliance-1.00 seeds: 5 → **7**;
   - K = 13 Fourier median: 8,500 → **8,000**;
   - K = 10 Fourier cross-prime: 22/24 → **20/24**.
6. **Internal inconsistencies in the v5 draft:**
   - The head-to-head grok step of 39,400 disagrees with the same seed's deep dive (16,500) and with two surviving reruns (16,200).
   - The gate-sufficiency table lists seeds 42, 123, and 789, but the text calls the third seed "456, undertrained."
   - The decoder-swap conclusion is not supported (Section 4.3).
7. **Transformer "compiled path leads grokking by thousands of steps" (2026-06-05).** Withdrawn. In the 2026-06-17 negative control, dense and compiled surfaces both cross 0.99 at step 800. The later microscope tool reports `compiled_before_dense = False` when the crossings coincide [asserted].
8. **Full-proof gate C15 (frozen-shuffle suppression ≤ 0.20).** Corrected from PASS to FAIL at scale, because one configuration peaks at 0.331. The qualitative causal role of the mixing matrix stands.
9. **The "21 pass / 0 fail" claim matrix in the 2026-07-18 retrospective.** This is a different, later artifact from the 19/7 gate matrix of step 6. A subsequent review judged that it counts null results as passes and works as a regression suite rather than 21 findings [asserted; the review is not copied]. The conservative figure is 19/7.
10. **Novelty of the grokked-transformer "PAN legs" reading (June).** A later review judged it a retrodiction of Nanda et al. (key frequencies, restricted loss leading validation, cleanup) and of Zhong et al. (2023) (seed-variable clock or pizza). It is not new [asserted; the review is not copied, the reading itself is in the [Rosetta findings](results/phase-accumulator-networks/lineage/2026-06-17-rosetta-tf-findings.md)].
11. **Citations in the April draft.** The draft gave Kantamneni and Tegmark (2025) a title and arXiv identifier that do not match their paper. It also cited Zhou et al.'s length-generalization paper for a Fourier-features result that belongs to a different Zhou et al. (2024). Both are corrected below. The titles and identifiers were checked against arXiv on 2026-12-01.
12. **The C intake specimen (2026-11-06).** The checkpoint is an ungrokked seed (Section 5, step 12), not a working PAN.

## References

- Nanda, N., Chan, L., Lieberum, T., Smith, J., Steinhardt, J. *Progress measures for grokking via mechanistic interpretability.* ICLR 2023. arXiv:2301.05217.
- Power, A., Burda, Y., Edwards, H., Babuschkin, I., Misra, V. *Grokking: Generalization beyond overfitting on small algorithmic datasets.* arXiv:2201.02177, 2022.
- Varma, V., Shah, R., Kenton, Z., Kramár, J., Kumar, R. *Explaining grokking through circuit efficiency.* arXiv:2309.02390, 2023.
- Zhong, Z., Liu, Z., Tegmark, M., Andreas, J. *The Clock and the Pizza: Two stories in mechanistic explanation of neural networks.* NeurIPS 2023. arXiv:2306.17844.
- Zhou, T., Fu, D., Sharan, V., Jia, R. *Pre-trained large language models use Fourier features to compute addition.* NeurIPS 2024. arXiv:2406.03445.
- Kantamneni, S., Tegmark, M. *Language models use trigonometry to do addition.* arXiv:2502.00873, 2025.
- Liu, Z., Kitouni, O., Nolte, N., Michaud, E. J., Tegmark, M., Williams, M. *Towards understanding grokking: An effective theory of representation learning.* NeurIPS 2022. arXiv:2205.10343.
- Gupta, R., Arcuschin, I., Kwa, T., Garriga-Alonso, A. *InterpBench: Semi-synthetic transformers for evaluating mechanistic interpretability techniques.* arXiv:2407.14494, 2024.
- Wilson, E. B. *Probable inference, the law of succession, and statistical inference.* JASA 22(158):209–212, 1927.
