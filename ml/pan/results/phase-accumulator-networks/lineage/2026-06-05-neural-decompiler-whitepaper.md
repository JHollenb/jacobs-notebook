---
title: "Neural Spectral Decompilation: Extracting Proof-Carrying Spectral Programs from Trained Neural Networks"
kind: whitepaper
status: speculative
tags: [neural-decompilation, spectral-ir, proof-carrying, spftensor]
topic: synthetic-vm
created: 2026-06-09
updated: 2026-06-09
---

# Neural Spectral Decompilation: Extracting Proof-Carrying Spectral Programs from Trained Neural Networks

**Draft whitepaper v0.1**
**Date:** June 5, 2026
**Working thesis:** Train dense. Decompile spectral. Deploy symbolic.

---

## Abstract

We report early evidence for a new compiler workflow: using neural networks as search processes for spectral algorithms, then extracting those algorithms into proof-carrying spectral intermediate representations that can be compiled by SPFTensor.

The central discovery is that trained neural networks can contain recoverable spectral programs before their dense forward paths fully express those programs. In controlled modular-arithmetic tasks, a phase-native PAN model can be decompiled into compact Fourier-character programs that outperform the dense checkpoint, reduce parameter count by roughly 50×, require zero Cartesian fallback, and lower through SPFTensor’s character-bind rewrite path. In a grokked transformer, internal low-rank spectral vector programs cross the grokking threshold thousands of steps before the dense transformer itself, and those recovered programs are now handed to real SPFTensor surface compiler APIs that emit `ExecutionPlan`, `rewrite_plan`, lowering, and audit evidence. 

This suggests a broader category: **neural spectral decompilation**. Instead of treating the trained neural network as the final artifact, we treat it as a noisy search trace over a hidden program space. When the learned computation is spectral, phase-based, circulant, affine, or group-character structured, SPFTensor can recover the program, prove or reject compileability, and lower it into deterministic software or hardware kernels.

---

## 1. Introduction

Modern neural networks often learn internal structure that is much simpler than their parameterization suggests. A dense model trained on modular arithmetic, signal processing, or sequence reasoning may internally approximate Fourier characters, phase ramps, filters, equalizers, low-rank spectral maps, or circulant operators. The learned algorithm may exist, but it is buried inside dense weights and activations.

The discovery described here is that this hidden program can sometimes be extracted.

The motivating phrase is:

> **Your model learned a program. We extracted it. Here is the proof. Here is the smaller, faster, safer implementation.**

This should be read carefully. The neural model does not literally write source code. Rather, it learns a computation that can be represented more canonically as a spectral program. The decompiler recovers that program and emits an auditable SPFTensor artifact.

This reframes the role of neural training. In the traditional workflow:

```text
train model
compress weights
serve model
```

In the proposed workflow:

```text
train model
detect latent spectral program
recover spectral IR
prove / reject compileability
lower to native / SIMD / PL / FPGA
serve recovered program
```

The trained model becomes a discovery mechanism. SPFTensor becomes the compiler and proof system.

---

## 2. Core Claim

The strongest current claim is:

> **Neural training can discover spectral algorithms before the dense network cleanly expresses them, and SPFTensor can extract, certify, and lower those algorithms.**

This is not merely model compression. Compression preserves a model using fewer bits. Neural spectral decompilation attempts to recover the simpler algorithm the model was approximating.

In the current work, this claim is supported by two evidence streams:

1. **PAN / phase-native models**
   Trained PAN checkpoints are decompiled into affine Fourier-character programs. These programs can be validated, lowered through SPFTensor character rewrites, and executed with zero reducers and zero Cartesian fallback.

2. **Transformers / internal spectral extraction**
   A transformer trained on modular addition exposes recoverable spectral programs in low-rank internal vector/readout structure. These recovered programs cross the grokking threshold before the dense transformer does, and they now compile through real SPFTensor surface APIs rather than PAN-local accounting dictionaries. 

---

## 3. Background: Why Fourier Characters Matter

For modular arithmetic over a finite cyclic group `Z_p`, Fourier characters are the natural basis:

```text
χ_u(x) = exp(2πi · u · x / p)
```

For two-input affine functions,

```text
y = αa + βb + γ mod p
```

the relevant character family is:

```text
χ_u(αa + βb + γ)
```

or equivalently a 2D character atom:

```text
χ_{αu, βu}(a, b)
```

Examples:

```text
a + b        -> χ_{u,u}
a - b        -> χ_{u,-u}
a + 2b       -> χ_{u,2u}
7a - 7b + 11 -> χ_{7u,-7u} with bias
```

In SPF, these are attractive because phase arithmetic is cheap:

```text
phase ramp       -> affine index / gather
phase bind       -> phase add
phase shift      -> diagonal phase offset
conjugation      -> phase negation
```

The hard wall in SPF remains addition/reduction. Therefore, the best compiled programs are those that expose character structure with few or no reducers.

---

## 4. System Overview

The current system has three roles.

### 4.1 PAN / model-side recovery

PAN and transformer analysis code recover candidate spectral structure from checkpoints, activations, logits, and vector fields:

```text
checkpoint
  -> phase/logit/vector surfaces
  -> Fourier analysis
  -> candidate atoms / coefficients / low-rank factors
  -> behavioral validation
```

PAN owns recovery and validation.

### 4.2 SPFTensor / compiler-side certification

SPFTensor owns the compiler semantics:

```text
candidate spectral artifact
  -> SPFTensor surface object
  -> ExecutionPlan
  -> rewrite_plan
  -> lowering
  -> cost / dispatch / fallback audit
```

The current handoff uses real SPFTensor surface operators:

```text
SparseCharacterSurface
SharedCharacterClassShiftSurface
LowRankCharacterVectorSurface
MultiHeadLowRankAttentionSurface
```

This is important because earlier artifacts were PAN-local NumPy reconstructions with SPF-like accounting. The new boundary gives SPFTensor responsibility for plan construction, rewrites, lowering, and honesty gates. 

### 4.3 Proof-carrying artifacts

A recovered program is not accepted merely because it works behaviorally. It needs a proof object:

```text
accuracy
heldout validation
calibration fraction
controls
operator family
rewrite audit
fallback count
reducer count
SPF compile status
lowering report
```

This distinction matters. In the latest transformer timeline, a shared class-shift behavioral path reaches `1.0` at step 1000, but SPFTensor refuses to certify it because the measured coefficients do not satisfy the strict shared class-shift law. That is exactly the desired behavior: behavioral success is not the same as valid symbolic lowering. 

---

## 5. PAN Results: Clean Proof-Carrying Functional Compiles

The PAN side provides the cleanest evidence because modular arithmetic has a known spectral solution and PAN is phase-native.

The proof-carrying suite validates learned archives for several modular-affine tasks. At approximately 1% calibration:

```text
task        dense acc    compiled acc    status
a+b         0.991541     1.000000        validated
a+2b        0.995968     1.000000        validated
7a-7b+11    0.996363     1.000000        validated
2a+3b       0.993359     0.987035        diagnostic only
a-b         0.238912     0.225710        diagnostic only
```

The validated cases all have:

```text
controls_passed:                    true
negative_control_collapse_rate:     1.0
supported_spf_ops_only:             true
reducer_count:                      0
cartesian_fallback_count:           0
spf_character_lowering_validated:   true
spf_all_binds_collapsed:            true
```

This is crucial. The system does not promote weak evidence. The `2a+3b` and weak subtraction archives are rejected or left diagnostic-only, which shows that the proof builder is not rubber-stamping every spectral-looking surface. 

### 5.1 Example: Modular addition

The grokked PAN checkpoint for `a+b mod 113` decompiled into:

```text
row 0: chi(3,3)
row 1: chi(3,3)
row 2: chi(103,103)
row 3: chi(8,8)
row 4: chi(3,3)
row 5: chi(3,3)
row 6: chi(3,3)
row 7: chi(3,3)
row 8: chi(10,10)
```

The compiler collapses this into a four-generator character program:

```text
unique generators: [3, 8, 10, 103]
```

and the canonical affine lowering is:

```text
s = (a + b) mod 113
gather ramp_u(s)
apply row phase shift
```

The resulting plan uses only:

```text
gather
diagonal_scale
```

with:

```text
reducer count:            0
cartesian fallback count: 0
phase table bytes:        904
```

The dense PAN has 1319 parameters; the compiled surrogate uses 26, a roughly 50× reduction, while improving held-out accuracy from about `0.9915` to `1.0`.

### 5.2 SPF-side bind collapse

A key upgrade is that recovered PAN programs now compile through the SPF-side character loader:

```text
PAN recovered operator metadata
  -> spf.tensor.character.CharacterBasisOperator
  -> bind-form ExecutionPlan
  -> rewrite_plan / character_phase_bind
  -> sum_mod or affine_mod gather lowering report
```

This moves PAN from a local experiment into the SPFTensor compiler path. The Fourier affine suite validates both the original `sum_mod` addition collapse and the newer `affine_mod` collapse for affine/difference character programs. 

---

## 6. Transformer Results: From Behavior to Internal Spectral Programs

The transformer evidence evolved through several stages:

```text
logit surface compile
  -> subcircuit localization
  -> per-head patches
  -> QKV-free head replacement
  -> low-rank spectral MLP vector replacement
  -> early-grokking compiler timeline
  -> SPFTensor surface compiler handoff
```

### 6.1 Behavioral surface compile

A grokked transformer trained on modular addition exposes addition-aligned Fourier characters at the class-logit surface. A sparse logit-surface compile with top-128 terms per class achieves:

```text
transformer accuracy:              0.9959276319
compiled surface accuracy:         0.9953011274
agreement with transformer argmax: 0.9949095249
surface surrogate params:          57856
reduction vs dense transformer:    3.93x
```

This is behavioral, not internal lowering.

### 6.2 Subcircuit localization

The next step was to locate where the character structure lives. The strongest carrier is the attention contribution:

```text
component                              recovered character energy
attention_final_logit_contribution      0.924756
resid_post_attention_logits             0.867518
final_residual_logits                   0.677956
mlp_final_logit_contribution            0.674944
embedding_final_logit_contribution      ~0
```

Activation projection shows the same structure:

```text
activation       recovered character energy
attn_out          0.957129
resid_post_attn   0.865653
resid_final       0.681265
mlp_out           0.672388
embed             ~0
```

This shows that the recovered spectral program is not merely a property of the final logit table. It is localized in internal transformer components.

### 6.3 QKV-free attention head replacement

The transformer bridge then crossed a meaningful runtime boundary. For individual attention heads, the dense Q/K/V parameters and attention weights can be skipped for the replaced head:

```text
input tokens (a,b)
  -> sparse / low-rank character head-output generator
  -> residual stream
  -> dense MLP / unembed
```

For the replaced head, the report marks:

```text
qkv_parameters_used_for_replaced_head:      false
attention_weights_used_for_replaced_head:   false
cartesian_fallback_count:                   0
```

The best compact low-rank QKV-free head replacement achieves:

```text
head 3 rank-8 QKV-free output accuracy: 0.995536
agreement:                              0.997494
surrogate params:                       4352
fallback count:                         0
```

This is not merely a post-hoc logit patch; it is a genuine bypass for one internal head output.

### 6.4 MLP and final residual vector replacement

The transformer MLP output behaves like a spectral vector field with a usable shared-basis low-rank factorization. At top-128 atoms:

```text
rank  accuracy   agreement  params
4     0.198763   0.197666   2304
8     0.983084   0.981831   4352
16    0.998904   0.995928   8448
32    0.998904   0.995928   16640
```

Rank 16 is the useful point. It beats the dense transformer’s task accuracy while keeping high agreement with the original argmax.

The final residual/readout path is especially strong:

```text
readout                                  accuracy   agreement  params  fallback
dense unembed from spectral residual      1.000000   0.995928   7828    0
low-rank affine spectral readout          1.000000   0.995928   7348    0
generic low-rank readout baseline         0.999295   0.996006   7968    0
class-shift readout                       0.371681   0.369567   449     0
```

The pure class-shift readout is too restrictive, but the low-rank affine spectral readout is compact and exact on the task.

### 6.5 Combined final-token classifier path

The most complete transformer path currently bypasses dense attention and dense MLP for the final-token classifier path:

```text
input tokens (a,b)
  -> all-head QKV-free low-rank spectral attention residual
  -> rank-16 low-rank spectral MLP vector
  -> dense unembed
```

The combined patch achieves:

```text
canonical accuracy:    1.0000000000
agreement:             0.9959276319
surrogate params:      23844 canonical / 25984 generic
dense params replaced: 197760 attention+MLP params
reduction:             8.29x canonical
fallback:              0
status:                validated_qkv_free_attention_mlp_low_rank_patch
```

The claim boundary remains important: this is a behavioral final-token subcircuit replacement, not a full proof of transformer-internal equivalence for all sequence positions and all contexts.

---

## 7. Early Grokking: The Most Important Result

The newest transformer timeline is the strongest evidence for the larger idea.

The run trains an ordinary transformer with eval-step snapshots, then probes each checkpoint with the same spectral surgery evaluator. It also records SPFTensor compile status, rewrite names, bank collapse counts, lowering fields, and first available compile steps.

The regenerated timeline shows:

```text
dense transformer first crossed 0.99:       never in this 10-checkpoint run
compiled spectral path first crossed 0.99:  step 4000
MLP low-rank path first crossed 0.99:       step 4000
final readout path first crossed 0.99:      step 4000
combined attention+MLP path crossed 0.99:   step 4000
surface-only path first crossed 0.99:       never
attention-only path first crossed 0.99:     never
```

Key rows:

```text
step  dense     surface   MLP LR    final LR  attn LR   combined
0     0.008850  0.008850  0.008850  0.008850  0.008850  0.008850
1000  0.749785  0.752996  0.877438  0.938053  0.132743  0.938053
2000  0.802255  0.783695  0.899052  0.911504  0.345133  0.911504
3000  0.867883  0.840786  0.949879  0.973451  0.389381  0.973451
4000  0.934137  0.880727  0.991699  1.000000  0.398230  1.000000
5000  0.946589  0.919023  0.995849  1.000000  0.407080  1.000000
6000  0.967264  0.945885  0.998590  1.000000  0.557522  1.000000
7000  0.979951  0.967108  0.998590  1.000000  0.584071  1.000000
8000  0.923956  0.919649  0.990054  0.991150  0.469027  0.991150
9000  0.988488  0.972277  1.000000  1.000000  0.566372  1.000000
```

The interpretation is subtle and important:

* The dense model has not grokked.
* The class-logit surface alone has not grokked.
* Attention-only has not grokked.
* The low-rank MLP / final residual / combined spectral path has grokked.

This suggests the algorithm appears first in internal vector/readout structure, before it appears cleanly in the dense forward pass.

That is the key discovery.

---

## 8. What This Means for DSP

DSP is a natural target for neural spectral decompilation.

A neural receiver, radar model, or learned equalizer may internally learn recognizable DSP algorithms:

```text
carrier correction
phase tracking
channel equalization
matched filtering
beamforming
MIMO combining
pilot interpolation
demodulation
LLR estimation
```

The neural network may encode these algorithms messily in weights. A neural spectral decompiler would extract them as explicit operators:

```text
phase ramp
spectral diagonal
circulant / FDWM operator
low-rank spectral map
Toeplitz/circulant filter
QAM/PSK decision boundary
MIMO inverse / beamformer
```

For DSP, the proof is not just accuracy. It is:

```text
BER
EVM
SNR/SINR delta
oracle comparison
channel stress tests
CFO/phase-noise robustness
fixed-point error
fallback count
reducer count
hardware resource use
```

A plausible first DSP product wedge is:

```text
train neural OFDM receiver
  -> extract CPE/CFO correction
  -> extract channel inverse
  -> extract pilot interpolation
  -> extract demod / LLR boundary
  -> lower to SPF-native CPU/SIMD/PL kernel
```

The value proposition is:

> Use neural training to discover adaptive DSP algorithms, then deploy the recovered deterministic spectral kernel instead of the dense neural net.

This is smaller, more auditable, and more hardware-friendly.

---

## 9. Why This Is Not Just Compression

Compression usually asks:

```text
Can we approximate the same model with fewer parameters?
```

Neural spectral decompilation asks:

```text
Can we recover the algorithm the model was approximating?
```

This distinction matters. In the PAN case, the recovered program improves accuracy. In the transformer case, internal low-rank spectral programs solve the task before the dense model crosses the threshold. That is not ordinary compression.

The recovered program can be:

```text
smaller
more accurate
more interpretable
more hardware-friendly
auditable
```

The model becomes a path to discovering the program, not necessarily the object deployed.

---

## 10. Limitations and Claim Boundaries

The current evidence is strong but bounded.

### 10.1 Controlled domains

Most evidence is from modular arithmetic and modular-affine tasks. These are ideal domains for Fourier-character structure.

### 10.2 Transformer scope

The transformer work currently targets the final-token classifier path. It does not yet prove full transformer replacement across all sequence contexts and all positions.

### 10.3 Attention is not purely canonical affine

Attention context is spectral, but generic 2D Fourier works much better than canonical affine at the context-before-`out_proj` boundary. The clean canonical affine structure is strongest in the MLP/final residual/readout path.

### 10.4 Behavioral success is not enough

Some behavioral reconstructions work but fail SPFTensor honesty gates. This is a feature, not a bug: it prevents overclaiming symbolic structure.

### 10.5 Runtime work remains

Native scalar evidence exists for PAN, but SIMD, PL/KV260, and end-to-end hardware results remain future work.

---

## 11. Roadmap

### Phase 1: Certificate dashboard

Build a per-checkpoint compiler certificate:

```text
step
dense accuracy
compiled accuracy
operator family
SPF compile status
rewrites fired
banks collapsed
fallback count
reducer count
claim status
```

The dashboard should show when compileable spectral programs appear relative to dense grokking.

### Phase 2: Seed and task sweeps

Measure repeatability:

```text
seeds × tasks × checkpoints
```

Metrics:

```text
dense_grok_step
compiled_grok_step
compiled_before_dense_rate
false_promotion_rate
operator family distribution
SPF compile availability
```

### Phase 3: DSP demonstration

Train a neural receiver or equalizer and extract a deterministic spectral DSP pipeline. Validate with BER/EVM and lower to SPF-native CPU/SIMD.

### Phase 4: Native and hardware execution

For PAN:

```text
SIMD affine character kernel
PL/KV260 affine character kernel
```

For transformer subcircuits:

```text
native LowRankCharacterVectorSurface
native MultiHeadLowRankAttentionSurface
```

### Phase 5: Broader operator families

Extend from cyclic characters to:

```text
product-group characters
Walsh-Hadamard / Boolean characters
circulant / FDWM structured maps
Toeplitz/circulant embeddings
non-abelian group irreps
```

---

## 12. Conclusion

The discovery is not that modular addition has Fourier structure. That was expected.

The discovery is that trained neural networks can contain **recoverable spectral programs**, sometimes before the dense model fully groks, and that those programs can be handed to SPFTensor for real compiler treatment: `ExecutionPlan`, `rewrite_plan`, lowering, audit reports, honesty gates, and fallback accounting.

The emerging workflow is:

```text
train dense
decompile spectral
prove with SPFTensor
deploy symbolic
```

The current best one-line summary is:

> **SPFTensor turns trained neural networks into search traces for spectral programs, then extracts, proves, and lowers those programs before the dense model may even fully grok them.**

