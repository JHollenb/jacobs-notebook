---
title: "Exact-Address Memory Planes for Short-Window Transformers: Multi-View Retrieval Heads, Match-Length Attention, and Frozen-Model Attachment"
author: Jacob Hollenbeck
type: research-paper
status: manuscript
---

# Exact-Address Memory Planes for Short-Window Transformers

*Multi-View Retrieval Heads, Match-Length Attention, and Frozen-Model Attachment*

Jacob Hollenbeck

## Abstract

Transformers with bounded attention windows trade long-range exact recall for compute and memory efficiency, while standard dense attention implements exact string lookup through approximate floating-point inner products. We introduce a two-plane architecture that separates exact integer addressing from floating-point content computation, enforcing a strict invariant: exact token IDs, context addresses, match lengths, and pointers never pass through floating-point operations or receive gradients. On top of this integer plane, we evaluate three modular components: (1) a multi-view addressed retrieval head (`qattach`) that routes across suffix, skip, and insertion/deletion views of a single stored state; (2) an untrained per-document exact count store (`qstore`); and (3) a content-gated match-length attention bias (`fbase_val`) adding 14,184 parameters to standard self-attention.

Attached to a frozen Qwen2.5-1.5B restricted to a 128-token window, a 2.4M-parameter addressed head inserted at layer 20 recovers 55% of the full-context WikiText-103 loss gap (56% on targets occurring only before the window). A separate matched comparison at layer 20 finds that the residual-add addressed head beats trained random pointers by 0.255 bits on out-of-window targets. Even without gradient training, a 9-weight exact document store paired with a unigram cache recovers 25.6% of the gap and locates planted facts over 800 tokens back in 64/64 queries. A 23-scalar confidence gate on that store, fitted on natural-text validation only, raises this to 31.0%. In from-scratch 34.8M-parameter lossless-vocabulary models, adding content-gated match-length bias improves a plain transformer by 0.065 bits per token for 14,184 parameters. Across from-scratch ablations, the integer plane also supports dependent two-hop lookups (13.66 to 0.70 bits on planted tasks), writable float payloads at exact addresses (4.08 to 1.10 bits on prior-value queries), and direct slot-level readability (37.8% of predictions readable off the slot list alone). Negative controls isolate exact matching from the choice of modular clock and expose a verbatim copy loop when retrieving from the training set (41.1% vs. 17.3% greedy 8-gram overlap). Recall of a once-seen planted fact depends on its key. With rare random-token keys, the confidence gate passes the planted-fact test (one-token keys 5.06 → 0.96 bits, top-1 0.97), and the trained heads and the full-context model reach 0.99–2.87 bits. With ordinary-word keys at the median natural key surprisal, every arm tested fails, including the full-context model (one-token keys: gate 5.74 bits, trained head 7.82, full context 24.7), although the store and the trained head hold the correct value on all 64 queries. Retrieval succeeds; what fails is the decision to trust it.

## 1. Introduction

Modern autoregressive transformers rely on floating-point dot products both to model smooth semantic similarity and to perform exact symbolic lookup (copying names, tracking variables, or recalling earlier clauses). When attention is restricted to a sliding window to bound KV-cache memory, exact long-range recall suffers. In our controlled 50M-token baseline, quadrupling the window from 512 to 2,048 tokens improved far-recall probe loss by only 0.30 bits while worsening overall test loss by 0.081 bits.

We give the transformer an explicit exact-integer memory plane beside its standard floating-point content plane. The integer plane computes exact context addresses, trailing match lengths, and previous-occurrence pointers directly from token IDs. The float plane remains an ordinary pre-norm transformer trained with AdamW, bfloat16 mixed precision, softmax, and cross-entropy. The planes meet through integer indexing and standard attention operations (scores, softmax weights, and weighted value sums).

- **Frozen short-window attachment (`qattach` and `qstore`).** A 2.4M-parameter multi-view addressed head on frozen short-window Qwen2.5-1.5B recovers 48%–55% of the full-context loss gap across windows of 32, 128, and 512 tokens. An untrained exact count store with a unigram cache recovers 16.8%–25.6%, and the exact store retrieves the planted source on 64/64 long-range queries. A 23-scalar confidence gate on the store, fitted on natural text only, saves a further 0.014–0.046 bits per token across the three windows.
- **Match-length attention bias (`fbase_val`).** Adding a content-gated bias indexed by exact trailing-context match length, from zero to eight tokens, to every attention head lowers plain-transformer WikiText-103 test loss by 0.065 bits per token using 14,184 added parameters.
- **Multi-view routing, writable state, and readability.** From-scratch ablations show that content-routed skip and insertion/deletion views beat matched random-view controls by 0.049 bits, that exact addresses support dependent two-hop lookups and writable float memory, and that a dedicated blind workspace acts as an inspectable retrieval register.
- **Rare and ordinary keys.** Planted facts are tested with two kinds of key. With rare random-token keys, the confidence gate passes the planted-fact test at all three windows. With ordinary-word keys, every arm tested fails to use a once-seen fact, the full-context model included, although the value is retrieved on 64/64 queries. Exact-address recall works when the key is rare; with an ordinary key the limit is the decision to trust the retrieved value.
- **Controls for exactness and retrieval artifacts.** Exact matching survives changes to address encodings, while controls give little evidence for specialized modular clocks, mirror channels, or prime bases. Training-set retrieval induces verbatim copy loops.

## 2. Architecture

### 2.1 The two-plane invariant

The integer plane holds token IDs, positions, exact context addresses, match lengths, previous-occurrence pointers, and counts. The float plane holds embeddings, residual streams, attention projections, MLPs, gates, and logits. Address arithmetic uses `int64`, and bounded match lengths can be stored as `uint8`. Exact integers retain their integer representation until they index a lookup or select a value. No gradient flows through the integer plane.

Unit tests exercise the naive failure modes and their fixes (18/18 passing).

| Standard component | Naive failure mode | Two-plane fix |
|---|---|---|
| Embedding and token IDs | Token IDs cast to bf16 collide (8,191 and 8,192) | Use integer lookup indices |
| Positional angles | fp32 angles near position $2^{25}$ drift by 0.033 rad across congruent positions | Compute the exact int64 residue before phase conversion |
| Attention keys | Packed float keys produce false matches at order 2 in fp32 and order 4 in fp64 | Use exact integer keys and interned IDs |
| Softmax masking | A row with no matches yields NaN under an all-$-\infty$ mask | Use a finite mask with explicit validity masking |
| Residual, LayerNorm, and MLP | Shared LayerNorm or MLP leaks into private workspace channels | Slice channels, separate LayerNorm, and use a dedicated reader |
| Cross-entropy | fp16 rounds $10^{-9}$ to zero before the logarithm | Use an fp32 logarithm with an explicit floor |
| AdamW | Fixed periodic or encoder tables registered as parameters drift off unit modulus by 0.002 in one step | Register fixed encoders as non-trainable buffers |
| Mixed precision and dropout | bf16 distances 300 and 301 collapse. Dropout on rotation tables distorts scores (7.49 vs. −6.02) | Keep distances int64 and disable dropout on fixed encoders |
| Count stores in training | In-document or same-document counts leak the target token | Use leave-one-out in-document counts and two-fold document-disjoint corpus stores |

### 2.2 Multi-view addressed retrieval head (`qattach`, v2–v6)

For each position $t$, the integer plane stores one compact state, a ring buffer of the last $L=8$ token IDs. A view projects that state onto retained coordinates or alignment offsets. Two positions match under a view when their projected integer states are equal.

- **Suffix views (orders 1–6).** Exact match of the last $k$ tokens, selecting up to 16 most-recent or longest-match candidate slots.
- **Skip views (14 views).** Exact match with one offset masked out, allowing a single-token substitution.
- **Insertion/deletion views (28 views).** Equality between shifted coordinate slices, allowing a single inserted or deleted token. A brute-force comparison found zero false positives and zero missed matches across 124,500 pairs.

The views share one stored state per position, saving storage and reads relative to storing a separate 64-bit hash per view while producing bit-identical match sets in the comparison. For a retrieved slot $s$ at earlier position $j<t$, let $M_v(t,j)$ be the indicator that view $v$ matches, $b(d_s)$ the integer distance bucket for $d_s=t-j$, and $r_t$ the normalized residual. The slot logit sums contributions from the matching views.

$$
\operatorname{score}(t,s)
=\sum_v M_v(t,j)\bigl[T_{v,b(d_s)}+r_t^\top w_v\bigr].
$$

The frozen attachment additionally indexes its table by an in-window flag. The head uses 16 log-distance buckets and applies one softmax over candidate slots and a learned null slot. The slot value projects the embedding of the follower token $x_{j+1}$. The constraint $j<t$ makes the follower available at query time.

In the from-scratch models, the head writes into a dedicated 128-channel blind workspace appended to the 384 ordinary residual channels. Ordinary attention and MLP blocks are sliced to the first 384 channels. Perturbing the workspace by $\pm 1000$ leaves ordinary outputs bitwise identical with zero gradient. A learned reader reveals the workspace three blocks later. The pointer mechanism also supports two extensions.

- **Dependent hops (v4).** Push the token $a$ returned by the first lookup into the ring-buffer state and perform a second exact lookup. Its hop slots enter the same softmax.
- **Writable float memory (v5).** Compute a 128-dimensional float payload from the residual at write time, store it at the position's exact integer address, and read it through the same match pointers.

### 2.3 Content-gated match-length attention bias (`fbase_val`)

To apply exact matching in standard attention without an external retrieval head or extra KV cache, we define $m(i,j)$ as the number of trailing whole tokens, capped at eight, shared by the context ending at query position $i$ and the context ending at key position $j-1$. The match uses only tokens inside the window. Each layer $\ell$ and head $h$ modifies the pre-softmax attention score as follows.

$$
s^{(\ell,h)}(i,j)
=\frac{q_i^{\top}k_j}{\sqrt{d_h}}
+g^{(\ell,h)}(i)B^{(\ell,h)}[m(i,j)],
\qquad
g^{(\ell,h)}(i)=c^{(\ell,h)}+\operatorname{LN}_1(r_i)^{\top}u^{(\ell,h)}.
$$

Here $B^{(\ell,h)}$ is a learned nine-entry table initialized to zero. The affine gate starts at one. The added term is zero at initialization. The change of attention kernel can still introduce numerical differences (§6). In a six-layer, six-head, width-384 transformer, this adds 14,184 parameters (324 bias entries, 13,824 gate weights, and 36 gate constants).

### 2.4 Frozen-model attachment (`qattach` and `qstore`)

Both mechanisms attach to frozen Qwen2.5-1.5B with attention windows of 32, 128, or 512 tokens.

- **Trained head (`qattach`).** Insert a roughly 2.4M-parameter multi-view head at the final layer or layer 20 of 28. Compare residual addition (`add`) with residual addition plus a gated pointer mixture using exact earlier key occurrence counts (`bothc`).
- **Exact count store (`qstore`).** Maintain a per-document table of (context, next token) counts for orders one through eight over raw Qwen token IDs. At the longest matched order $r$, mix the follower distribution with frozen Qwen probabilities.

$$
p(x\mid t)=(1-\lambda_r)p_{\mathrm{Qwen}}(x\mid t)
+\lambda_r p_{\mathrm{store}}(x\mid t,r).
$$

The store-only arm uses a validation-selected weight for each matched order, with weight zero when there is no match. The store-plus-cache arm selects a pair of weights per matched order and allocates the remaining probability mass to Qwen. Both arms use grid search on 12 validation articles and freeze the weights for evaluation. [Source and replay instructions](src/exact-address-memory-planes/README.md)

- **Confidence gate.** The gated arm keeps the store-plus-cache mixture but sets the store weight per position. At matched order $r$ it uses $\lambda_s=\sigma(b_r+w^\top z)$, with $\lambda_s=0$ when nothing matches, and a per-order cache weight $\lambda_u=\sigma(c_r)$.

$$
p(x\mid t)=(1-\lambda_s)\bigl[(1-\lambda_u)p_{\mathrm{Qwen}}(x\mid t)+\lambda_u p_{\mathrm{cache}}(x\mid t)\bigr]+\lambda_s p_{\mathrm{store}}(x\mid t,r).
$$

The six causal features $z$ are the frozen model's summed surprisal on the matched key tokens (clipped at 24 bits), its top-1 surprisal at the target position (clipped at 16 bits), a flag for the matched context's most recent earlier occurrence lying outside the window, $\log_2(1+\text{match count})$, the largest follower probability, and key surprisal times the out-of-window flag. Each is standardized on validation. The 23 scalars (8 order biases, 9 cache weights, 6 feature weights) are fitted by L-BFGS on the same 12 validation articles, starting from the static store-plus-cache weights, and then frozen. The gate never sees planted data. Two controls refit it with key surprisal permuted across matched positions within each article, and without the out-of-window flag and its interaction.

## 3. Experimental Setup

Experiments evaluate next-token cross-entropy in bits per token (lower is better) on WikiText-103. Reported 95% confidence intervals use 2,000 document-level bootstrap resamples (10,000 for the confidence-gate and ordinary-key analyses in §4.1). Every trained arm is a single run at seed 109 on an NVIDIA RTX 4080 (16 GB) using bfloat16 mixed precision.

- **Frozen Qwen2.5-1.5B.** Forty test articles are truncated to 2,048 tokens and contribute 76,800 scored positions at $W=128$. Scoring uses blocks of $W/4$ positions. The visible prefix starts $W$ tokens before the first target in each block, giving each target $W$ to $W+W/4-1$ visible tokens. Of the positions at $W=128$, 15,027 are `far_only` targets that occurred strictly before the window, and 22,149 are `new` targets that never occurred earlier. Controls include the window-only model (Arm A), full context (Arm B), a trained head with random earlier-document pointers (Arm D), a wrong-document store, and a document unigram cache.
- **Lossless-vocabulary from-scratch models (`fbase_val`, `fstack`).** Six-layer, six-head, width-384 transformers use 34.83M parameters, including 10.73M outside tied embeddings. The vocabulary contains the 62,775 Qwen3-0.6B IDs appearing in training plus one UNSEEN ID. Each UNSEEN test target is charged 16.44 extra naming bits so the total gives a lossless code length over the text (298,938 test positions, 244,102 raw words, and 245,569 tokenized-release words).
- **Proof-of-concept ablations (v1–v6, stack).** Six-layer, 13.87M-parameter transformers with 8,193 IDs are trained for 50M tokens (3,051 steps, $W=512$), with selected arms continued to 250M and 500M. The natural far-recall probe contains 3,448 test positions whose 8-gram repeated more than 512 tokens earlier.
- **Planted tasks.** Embed facts more than 800–1,000 tokens back in WikiText-103 filler. Test single- and two-token key recall (64 queries; for frozen Qwen, a second set of 64 replaces the random-token keys with ordinary words, §4.1), dependent two-hop recall (544 queries), variable-update memory (264–280 queries per cell), and reordered, inserted, or deleted keys (272 queries per cell). Evaluate on both in-distribution and held-out keys.

## 4. Results

### 4.1 Frozen short-window Qwen2.5-1.5B

Exact-address memory recovers over half the loss gap at a 128-token window. Losses are in bits per token.

| Arm ($W=128$, 76,800 positions) | Trained params | All bits | Gap recovered | Far-only bits (gap recovered) | New bits |
|---|---:|---:|---:|---:|---:|
| A. Window only | 0 | 3.519 | 0.0% | 4.512 (0%) | 5.600 |
| B. Full context | 0 | 3.034 | 100.0% | 2.982 (100%) | 5.408 |
| Wrong-document store | 0 (9 weights) | 3.499 | 4.0% | 4.415 | 5.602 |
| Unigram cache | 0 | 3.468 | 10.5% | 4.300 | 5.622 |
| Exact document store | 0 (9 weights) | 3.427 | 18.9% | 4.104 | 5.639 |
| Exact document store + unigram cache | 0 (per-order weight pairs) | 3.3945 | 25.6% | 3.966 | 5.651 |
| Exact document store + unigram cache, confidence gate | 0 (23 fitted scalars) | 3.368 | 31.0% | 3.854 (43%) | 5.654 |
| D. Final layer, random pointers | ~2.4M | 3.393 | 26.0% | 4.145 (24%) | 5.570 |
| C. Final layer, `add` | ~2.4M | 3.328 | 39.0% | 3.825 (45%) | 5.629 |
| C. Final layer, `bothc` | ~2.4M | 3.292 | 47.0% | 3.714 (52%) | 5.599 |
| D. Layer 20, random pointers | ~2.4M | 3.332 | 39.0% | 4.020 (32%) | 5.504 |
| C. Layer 20, `add` | ~2.4M | 3.274 | 50.0% | 3.760 (49%) | 5.515 |
| C. Layer 20, `bothc` | ~2.4M | 3.250 | 55.0% | 3.658 (56%) | 5.518 |

Random earlier pointers recover 26%–39% of the gap. The addressed residual-add arms beat their matched random-pointer controls on far-only targets by 0.255 bits [0.199, 0.321] at layer 20 and 0.312 bits [0.230, 0.397] at the final layer. The untrained exact store beats the unigram cache by 0.041 bits [0.021, 0.066] overall and 0.196 bits [0.120, 0.285] on far-only targets. At layer 20, eight frozen decoder blocks remain to integrate the retrieved context. On new tokens, the final-layer residual-add arm costs 0.029 bits, while the layer-20 residual-add arm saves 0.085 bits against the window-only baseline.

| Window | A (window) | `qstore` (+cache) | `qstore` + cache, gated | `qattach` L20 `bothc` | B (full) | `qattach` gap recovered | A − C [95% CI] |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 4.118 | 3.908 (3.848) | 3.801 | 3.605 | 3.038 | 48% | 0.513 [0.461, 0.565] |
| 128 | 3.519 | 3.427 (3.3945) | 3.368 | 3.250 | 3.034 | 55% | 0.269 [0.245, 0.296] |
| 512 | 3.181 | 3.158 (3.156) | 3.142 | 3.102 | 3.032 | 53% | 0.079 [0.064, 0.098] |

**Confidence gate.** A stored distribution can assign probability one to the correct follower while the mixture keeps the final probability low. For example, `qstore` uses $\lambda_1=0.03$ and $\lambda_2=0.055$. Common single-token contexts can be ambiguous in natural text, so increasing these weights for every match can hurt overall loss. Binning the weights by the store's own top-1 probability (36 cells) does not help: +0.0002 bits on natural text [−0.0006, +0.0009], with one-token planted keys at 4.84 bits, because that probability is 1.0 for every once-seen context. The confidence gate (§2.4) instead conditions the store weight on the frozen model's surprisal at the key and on the match itself. The table compares it with the static store + cache arm it starts from; planted results use the test described below.

| $W$ | Arm | Natural text, bits saved: all [95% CI] | Far-only [95% CI] | New | Rare keys, one-token: bits [95% CI] / top-1 | Rare keys, two-token | Ordinary keys, one-token | Ordinary keys, two-token |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 32 | Static store + cache | 0 | 0 | 0 | 3.74 / 0.19 | 2.94 / 0.59 | — | — |
| 32 | **Gate** | **+0.0464** [+0.0414, +0.0517] | **+0.0978** [+0.0858, +0.1105] | +0.0062 | **0.81** [0.70, 0.90] / 0.97 | **0.52** [0.46, 0.58] / 1.00 | — | — |
| 32 | Gate, no out-of-window flag | +0.0457 [+0.0408, +0.0508] | +0.0961 [+0.0842, +0.1086] | +0.0057 | 0.81 [0.71, 0.90] / 0.97 | 0.51 [0.45, 0.57] / 1.00 | — | — |
| 32 | Gate, shuffled key surprisal | +0.0275 [+0.0239, +0.0313] | +0.0557 [+0.0479, +0.0640] | +0.0044 | 3.33 [3.16, 3.48] / 0.34 | 2.37 [2.16, 2.55] / 0.66 | — | — |
| 128 | Static store + cache | 0 | 0 | 0 | 5.06 / 0.125 | 4.18 / 0.25 | 5.06 / 0.00 | 4.18 / 0.00 |
| 128 | **Gate** | **+0.0264** [+0.0227, +0.0307] | **+0.1122** [+0.0960, +0.1304] | −0.0032 | **0.96** [0.81, 1.10] / 0.97 | **0.55** [0.51, 0.59] / 1.00 | **5.74** [5.60, 5.84] / 0.00 | **4.71** [4.57, 4.83] / 0.03 |
| 128 | Gate, no out-of-window flag | +0.0250 [+0.0215, +0.0290] | +0.1063 [+0.0906, +0.1234] | −0.0039 | 1.01 [0.85, 1.16] / 0.97 | 0.56 [0.51, 0.60] / 1.00 | 6.07 [5.93, 6.18] / 0.00 | 4.94 [4.79, 5.06] / 0.03 |
| 128 | Gate, shuffled key surprisal | +0.0138 [+0.0117, +0.0162] | +0.0617 [+0.0524, +0.0718] | −0.0025 | 3.89 [3.54, 4.20] / 0.31 | 2.86 [2.73, 2.97] / 0.69 | 4.76 [4.63, 4.88] / 0.00 | 3.62 [3.52, 3.73] / 0.03 |
| 512 | Static store + cache | 0 | 0 | 0 | 7.64 / 0.00 | 6.64 / 0.00 | — | — |
| 512 | **Gate** | **+0.0139** [+0.0104, +0.0180] | **+0.1309** [+0.0973, +0.1680] | +0.0015 | **0.92** [0.77, 1.04] / 1.00 | **0.76** [0.67, 0.85] / 1.00 | — | — |
| 512 | Gate, no out-of-window flag | +0.0111 [+0.0080, +0.0147] | +0.0983 [+0.0680, +0.1312] | +0.0009 | 1.19 [1.01, 1.36] / 0.91 | 0.83 [0.73, 0.93] / 1.00 | — | — |
| 512 | Gate, shuffled key surprisal | +0.0088 [+0.0066, +0.0114] | +0.0737 [+0.0536, +0.0956] | +0.0020 | 4.06 [3.76, 4.30] / 0.38 | 3.66 [3.37, 3.97] / 0.53 | — | — |

On natural text the gate saves bits at every window, most on far-only targets, and costs at most 0.003 bits on new tokens (at $W=128$). At $W=128$ it moves the untrained store from 25.6% to 31.0% of the full-context gap, and to 43% on far-only targets. The same parametrization with no features, refitted on the same data, saves only +0.0001 bits, so the gain is not refitting freedom. Permuting key surprisal within each article keeps 52%–63% of the natural gain and loses the planted pass at every window. Dropping the out-of-window flag costs little at $W\le128$ and more at $W=512$.

With rare random-token keys, the frozen gate passes the planted test at all three windows without having seen planted data, at 0.81–0.96 bits for one-token and 0.52–0.76 bits for two-token keys. The one-token pass at $W=128$ is marginal: its interval reaches 1.10 bits. With ordinary-word keys the same gate fails clearly, at 5.74 and 4.71 bits and top-1 0.00 and 0.03. That is worse than the static mixture, because it gives these keys a store weight of 0.019 and 0.040 against the static 0.030 and 0.055. Its planted pass came from key surprisal at an extreme value, not from a general willingness to commit to once-seen facts.

Natural once-seen facts show the same split. The next table takes held-out positions at $W=128$ where the matched context occurred exactly once before, outside the window, and splits them by quintile of key surprisal over matched validation positions.

| Key surprisal (bits) | Right-follower positions | Bits saved by the gate on them [95% CI] | Store weight, static → gate | Wrong-follower positions | Net bits saved per position [95% CI] |
|---|---:|---:|---:|---:|---:|
| Q1 (0–0.85) | 183 | −0.070 [−0.106, −0.039] | 0.052 → 0.011 | 734 | +0.020 [+0.012, +0.026] |
| Q2 (0.85–2.26) | 287 | −0.068 [−0.089, −0.049] | 0.090 → 0.017 | 941 | +0.025 [+0.017, +0.031] |
| Q3 (2.26–4.12) | 476 | −0.116 [−0.148, −0.086] | 0.077 → 0.021 | 1,374 | 0.000 [−0.010, +0.009] |
| Q4 (4.12–7.25) | 934 | −0.080 [−0.107, −0.052] | 0.090 → 0.034 | 2,199 | −0.005 [−0.014, +0.003] |
| Q5 (7.25–24) | 2,720 | **+0.350** [+0.297, +0.398] | 0.148 → 0.245 | 2,932 | +0.086 [+0.050, +0.120] |
| of which ≥ 20 | 833 | +0.725 [+0.642, +0.839] | 0.242 → 0.535 | 402 | +0.232 [+0.120, +0.314] |
| All once-seen, out-of-window | 4,600 | +0.172 [+0.127, +0.213] | 0.122 → 0.156 | 8,180 | +0.040 [+0.025, +0.057] |

On once-seen keys whose stored follower is right, the gate is worse than the static arm in each of the four lower quintiles and gains only in the top quintile, keys of 7.25 bits and above. At $W=32$ the pattern is the same (−0.15 to −0.22 bits in Q1–Q4, +0.37 in Q5); at $W=512$ the gate is within 0.02 bits of static in Q1–Q3, +0.05 in Q4 and +0.43 in Q5. This is what natural text rewards. In the lower quintiles wrong followers outnumber right ones 2.4 to 4.0 times, and the frozen model already predicts most right followers (static top-1 0.84–0.90), so trusting these keys less saves bits overall. The planted random-token keys sit at the extreme of this distribution, with about 23.5 bits of key surprisal against a natural median of 3.15.

**Planted facts with rare and ordinary keys.** Both `qattach` and `qstore` locate the exact planted source in all 64 queries when it lies over 800 tokens earlier. The planted-task pass rule is below 1.0 bit with top-1 accuracy at least 0.75. The paper's planted keys are random token IDs absent from the document, which makes them rare: about 23.5 bits of key surprisal for one-token keys, and the 24-bit clip for two-token keys. A second set of 64 queries keeps the same documents, value tokens and source-to-query distances and replaces only the key with ordinary lowercase words: a word absent from the document for one-token keys, a bigram found nowhere else in it for two-token keys (for example "roadway", "week", "sharp decline", "supreme court"). Each key was chosen so that the frozen model's surprisal at it lies near the median of matched natural keys, and each slot was allowed to move by at most 16 tokens to find one. The achieved medians are 3.17 and 3.41 bits, and every query is a once-seen, out-of-window match whose only stored follower is the value. The ordinary-key test is at $W=128$ with one seed, and its pass and clear-fail rules were written before the runs.

| Arm ($W=128$; bits [95% CI] / top-1) | Rare keys, one-token | Rare keys, two-token | Ordinary keys, one-token | Ordinary keys, two-token |
|---|---:|---:|---:|---:|
| A. Window only | 24.7 / 0.00 | 23.1 / 0.00 | 32.9 / 0.00 | 32.0 / 0.00 |
| B. Full context | 2.87 [1.12, 4.93] / 0.81 | 1.70 [0.85, 2.81] / 0.81 | 24.69 [21.54, 27.73] / 0.06 | 20.52 [16.58, 24.53] / 0.06 |
| `qstore` (untrained, 9 order weights) | 5.06 / 0.125 | 4.18 / 0.25 | 5.06 / 0.00 | 4.18 / 0.00 |
| `qstore` + cache (static) | 5.06 / 0.125 | 4.18 / 0.25 | 5.06 / 0.00 | 4.18 / 0.00 |
| `qstore` with store-confidence cells (36 weights) | 4.84 / 0.156 | 4.32 / 0.22 | not run | not run |
| `qstore` + cache, confidence gate (frozen) | **0.96** [0.81, 1.10] / 0.97 (pass) | **0.55** [0.51, 0.59] / 1.00 (pass) | 5.74 [5.60, 5.84] / 0.00 | 4.71 [4.57, 4.83] / 0.03 |
| `qattach` L20 `bothc` | 2.62 [2.12, 3.07] / 0.66 | 1.84 [1.70, 1.98] / 0.94 | 7.82 [7.07, 8.47] / 0.00 | 7.12 [6.75, 7.53] / 0.00 |
| `qattach` final layer `mixc` | 2.28 / 0.72 | **0.99** / 1.00 (pass) | not run | not run |

Static arms give every query the same weight, so their intervals are a single point and are omitted. The window-only model cannot guess the value with either key type.

Retrieval succeeds with both kinds of key. The store holds the value as the only follower on all 64 ordinary-key queries, and the trained head has the source slot among its candidates on all 64 queries of each set. Commitment does not. With rare keys, the gate passes, final-layer `mixc` passes on two-token keys, and the full-context model reaches 2.87 and 1.70 bits. With ordinary keys no arm passes or comes close. The gate and the trained head do worse than the static store, and the full-context model, which sees the source, scores 24.7 and 20.5 bits with top-1 0.06: the frozen model copies a value after a novel random token but not after an ordinary word. The trained head shows where the loss happens. On ordinary keys it still puts 0.92 and 0.76 of its non-null pointer mass on the target value, but its mixture weight falls from 0.24–0.33 on rare keys to 0.010–0.015, with a largest single value of 0.06. Exact-address recall of a once-seen fact works when the key is rare; when the key is an ordinary word every arm tested fails, although the value is retrieved.

### 4.2 Content-gated match-length attention bias

At 50M training tokens with a lossless 62,776-ID vocabulary, adding exact match-length bias directly to self-attention improves the plain transformer by 0.0651 bits per token for 14,184 parameters.

| Arm | Added params | Test bits | Change vs. parent [95% CI] | Validation change | Overlap-free bits | Throughput |
|---|---:|---:|---:|---:|---:|---:|
| `fbase` (plain six-layer transformer) | 0 | 5.1270 | 0 | 0 | 5.3459 | 127.5k tok/s |
| `fbase_val` | 14,184 | 5.0619 | −0.0651 [−0.076, −0.056] | −0.0600 | 5.2770 | 94.9k tok/s |
| `fstack` (full integer-plane stack) | 0 | 4.4192 | 0 | 0 | 4.8977 | 49k–51k tok/s |
| `fattn_val` (`fstack` + match-length bias) | 14,184 | 4.4153 | −0.0039 [−0.0073, −0.0004] | −0.0009 | 4.8946 | 45.0k tok/s |

Attention captures from the 50M-token checkpoints show that `fbase` develops induction heads in layers 3–5. For example, L4H0 reaches lifts of 15, 37, and 60 for match lengths 1, 2, and 4, and puts 28% of its mass on matching keys when present. The `fstack` trunk puts under 3% on matching keys, consistent with its dedicated head already handling exact lookup.

| Evaluation-time ablation (test change vs. intact) | `fattn_val` | `fbase_val` |
|---|---:|---:|
| Zero match-length bias | +0.0237 [+0.0217, +0.0260] | +0.333 [+0.278, +0.398] |
| Scramble $m(i,j)$ within each query row | +0.0271 [+0.0250, +0.0296] | +0.412 [+0.343, +0.493] |
| Replace query gates with their learned intercept | +0.0221 [+0.0202, +0.0243] | +0.304 [+0.253, +0.366] |
| Cap match length at one | +0.0093 [+0.0079, +0.0108] | +0.050 [+0.044, +0.058] |

For `fbase_val`, scrambling match lengths costs more than zeroing the bias (+0.412 vs. +0.333 bits), and capping length at one costs +0.050 bits. The trained model uses both which keys match and how many tokens match. The learned bias grows nearly monotonically with match length in five of six layers.

### 4.3 Multi-view routing, dependent hops, writable memory, and readability

From-scratch ablations use 13.87M-parameter models with an 8,193-ID vocabulary, 50M training tokens, and $W=512$ unless otherwise specified.

| Arm | Description | Test bits | Far-probe bits (top-1) |
|---|---|---:|---:|
| `base` | Plain six-layer RoPE transformer | 4.5490 | 2.800 (0.587) |
| `base_w2048` | Plain transformer with 2,048-token window | 4.6298 | 2.503 (0.624) |
| `+P2` | Addressed suffix head (orders 1–6) | 4.4457 | 0.762 (0.877) |
| `+P4` | `+P2` with 128-channel blind workspace | 4.3475 | 0.693 (0.891) |
| `v2a_table` | 14 skip views with table scores only | 4.3574 | — |
| `v2a` | Suffix and 14 skip views with content routing | 4.3046 | 0.611 |
| `v6b_rand` | `v2a` plus 32 random coordinate-mask views | 4.3390 | 0.623 |
| `v6b` | `v2a` plus order-free and 28 insertion/deletion views, routed | 4.2896 | 0.601 |
| `v3a_nop3` | `v2a` plus eight global corpus slots, without count logits | 4.0135 | 0.662 |
| `stack` | v2 plus insertion/deletion, global slots, hops, and writable memory | 3.9936 | 0.653 |

Removing content-dependent routing (`v2a_table` vs. `v2a`) worsens test loss by 0.053 bits. The 32 structured views in `v6b` improve on 32 random coordinate masks matched on match rate by 0.0494 bits (structured minus random [−0.0536, −0.0450]). At 250M tokens, the v1 `all_add` stack retains a 0.161-bit overall lead over `base` (3.9449 vs. 4.1061) and a 1.80-bit lead on the far probe (0.524 vs. 2.329).

Only 1.49% of natural WikiText-103 positions are uniquely reachable via a hop. Planted benchmarks exercise dependent lookup and writable state explicitly.

| Planted benchmark | Baseline (`pl_v2a`) | Exact-memory arm | Ablation or control |
|---|---|---|---|
| Two-hop recall (v4, in-distribution / held-out) | 13.66 / 13.54 bits (0.00 / 0.00 top-1 at 16M) | 0.70 (0.985) / 3.50 (0.688) at 32M | No hop: 18.09 / 18.25. Shuffled pointers: 16.84 / 17.03 |
| Writable memory `before_last` (v5, in-distribution / held-out) | 4.08 (0.159) / 4.16 (0.150) | 1.10 (0.841) / 1.55 (0.732) | Memory masked: 4.70 (0.091) / 4.87 (0.079) |
| Writable memory `equal` (v5, in-distribution / held-out) | 0.89 (0.675) / 0.92 (0.670) | 0.04 (1.000) / 0.09 (0.989) | Memory masked: 1.12 (0.513) / 1.22 (0.506) |
| Inserted / deleted keys (v6, 16M, in-distribution) | 12.14 (0.11) / 11.86 (0.10) | 3.61 (0.60) / 3.51 (0.62) | Insertion/deletion views masked: 10.7 / 10.9 |

Linear probes compare the 128-channel blind workspace with the top 128 principal directions of the ordinary residual. Workspace probes achieve 0.973 match-length accuracy (residual: 0.491–0.510), 0.991 null-slot AUC (residual: 0.901–0.919), and 0.463 retrieved-token top-1 (residual: 0.158–0.178). A validation-tuned threshold using only the slot list reproduces the model's top-1 prediction on 37.8% of test positions in `v3a` (1.9% chance control) and 11.1% in local-only `v2a` (0.6% chance). Clustering `v2a` routing logits finds different view preferences for numbers, sentence starts, and unknown words (between-cluster variance 0.519 vs. 0.151 shuffled).

### 4.4 Negative controls

- **Address encoding and positional structure.** Base-109 ring-buffer addresses, interned integers, and random 64-bit hashes produce bitwise-identical match pointers on the validation and test positions measured. Replacing geometric RoPE with periodic clocks costs 0.071 bits. Replacing logarithmic distance buckets with a modular golden clock costs 0.024 bits. Content-gated fold biases (`fattn_mix`, −0.0087 bits) give a similar result with randomly permuted offsets (`fattn_mix_hash`, −0.0084 bits). Reflected mirror-position channels (`fworm_far_ln`, `fworm_key`) show no detectable use of the partner's content on WikiText-103 after addressing dead GELU units with LayerNorm.
- **Probing frozen Qwen.** Attention-blind subspaces hold 2.5–3.5× their dimension share of energy, and MLPs read them. The tested probes find no subspace blind to all later readers and no residual ring buffer or preferred modulus (circular $R^2\leq0$). Overlaying an eight-digit exact store into the least-read directions fails.
- **Training-store copy loops.** At 500M tokens with the lossless vocabulary, `fstack` reaches 4.0180 test bits (word perplexity 30.29 / 29.68) against `fbase` at 4.5034 (45.73 / 44.70). Disabling training-set global slots degrades `fstack` to 4.6407. In 120-token greedy generation, 8-gram overlap with training text is 41.1% for `fstack` (maximum verbatim span 103 tokens), 17.3% for `fbase`, and 14.8% for human test text. Copied phrases repeatedly match order-eight store entries. `qattach` and `fbase_val` operate on the current document or local window, so they have no access to those training-set entries.

## 5. Discussion

Both frozen-Qwen experiments show a gap between exact retrieval and output confidence. On a once-seen planted fact over 800 tokens back, the integer plane finds the right slot. A fixed per-order mixture or a generic residual write can still give the retrieved follower too little probability. Raising trust uniformly for single-token matches would also affect common keys that repeat with many different followers.

A confidence gate on the frozen model's surprisal at the key closes this gap only where the key is surprising. Fitted on natural text, it commits to random-token keys and passes the planted test at three windows, but it trusts ordinary once-seen keys less than the fixed mixture does. That is what natural text rewards: after an ordinary word, a once-seen continuation is usually not the one that recurs. The trained head, which has no key-surprisal input, behaves the same way, so it presumably reads something similar from the layer-20 residual; its diagnostics show that it trusts the retrieved slot less after an ordinary word, not which residual direction drives that. The full-context model, which attends to the source directly, also fails on ordinary keys. Exact-address recall of a once-seen fact therefore works when the key is rare and fails for every arm tested when the key is an ordinary word, while retrieval succeeds on all 64 queries. The open problem is the decision to trust a retrieved value, not retrieval.

Not run: a gate or head trained with ordinary-key planted facts in its training mix, scored on held-out planted documents under its own pre-stated test, would show whether a learned commit rule can separate a planted fact from a common phrase. The same model could use match-length attention inside the local window and mid-layer attachment for document history outside it; that combination was not evaluated.

## 6. Limitations

- **Single seed.** Every trained arm uses seed 109. Bootstrap intervals reflect document sampling. Training-seed variance is unmeasured, so differences below roughly 0.01–0.02 bits remain unresolved across training runs.
- **Kernel overhead.** The prototype custom attention bias reduces throughput from 127.5k to 94.9k tokens/s and introduces a 0.016-logit initialization difference relative to the FlashAttention parent. A frozen-zero-bias control on the same masked kernel remains open.
- **Single domain and frozen backbone.** All experiments use WikiText-103 and one frozen backbone, Qwen2.5-1.5B. WikiText-103 contains train/test passage overlap, motivating overlap-free scoring. The 500M-token from-scratch models have vocabulary gaps for chat punctuation, which maps to UNSEEN.
- **Planted keys.** With rare keys, final-layer `mixc` passes the planted criterion only on two-token keys (0.99 bits, top-1 1.00), and the trained heads leave one-token keys at 2.28–2.62 bits. With ordinary-word keys every arm tested fails, so no arm here commits to a once-seen fact unless its key is itself unusual. Final-layer `mixc` and the store-confidence arm were not evaluated on ordinary keys.
