# Rosetta Stone — reading TF mod-add grokking through the PAN lens

Discovery run, 2026-06-17. Not a proof, not a gate matrix. We trained a 1-layer transformer
(`TransformerBaseline`, d_model 128, d_mlp 512, p=59, train_frac 0.3, wd 1.0) until it grokked,
densely checkpointed, and watched the five PAN "legs" unfold — phase + magnitude + direction
held together. n=1 here (seed 42); seeds 43/44 replicating.

Probe: `rosetta_tf_grokking_probe.py`. Artifact: `results/rosetta_tf_p59_s42/rosetta_tf.json`.

## The run grokked cleanly

train→1.0 @ step 1000 (memorize). val plateau ~0.28 (steps 8k–23k). grok onset 24k–35k.
val 0.90 @ 33.5k, val 0.99 @ 46k. A textbook grok — gives a real transition to read.

## Per-leg alignment (PAN → TF)

| leg | PAN (measured earlier) | TF (this run) | verdict |
|---|---|---|---|
| 1 phase basis | **born** circular | **grown**, early: embedding concentrates into a handful of key freqs (1,11,12,17,18) by step 7k; top-6 energy 0.5→0.90 | SHARED, grown not born |
| 2 compile-to-atom | per-row **diagonal** (u==v) sum-character atoms | neurons sharpen (mean top-1 energy 0.033→0.154, 4×) but dominant per-neuron atoms are **single-operand** (0,k)/(k,0); diagonal (k,k) neurons a minority and **seed-variable** | SHARED compile, DIFFERENT factorization |
| 3 executable-through-existing-decoder | program lands in a **pre-built** decoder | decoder is **co-emergent and gauge-locked** — see below | **DIVERGES** |
| 5 dense readout lag | strong replay lags | compiled-surface program leads dense val by **3k–13k steps** | SHARED, strong |

(leg-4 causal handle = a follow-up intervention run.)

## The crux: leg-3, the decoder is co-emergent, not pre-built

Cross-checkpoint splice — body(step_i) + unembed(step_j), val accuracy:

- grok body + **grok** decoder (own): **0.979**
- grok body + **pre-grok** decoder (step 19k): **0.098**  ← a past decoder cannot read the grokked body
- pre-grok body + **grok** decoder: **0.054**  ← the grokked decoder cannot read a past body
- grokked body, swept over decoders: stays <0.20 until step ≥30.5k, only reaches 0.979 at ≥45.5k

So neither half is portable across the transition. PAN compiles a program *into a decoder that
already exists*; the TF **rotates body and readout together into a shared learned basis** that no
other epoch's decoder shares. The Fourier *phase structure* is the universal part; the *decoder is
a private gauge*, specific to this run-epoch. (This echoes the workspace's "phase portable, gauge
private" finding from a different angle.)

## Leg-5: the compiled program leads dense generalization

Compiled logit-surface Fourier program reaches 0.99 at step **33k**; dense val reaches 0.99 at
**46k** — a **13k-step lead**. The right Fourier structure sits in the logits long before the raw
argmax generalizes; closing the gap is the "cleanup" of the memorization component.

### Revisiting O7 (not a refutation — a regime correction)

Our earlier O7 negative control ("TF shows no PAN-style compiled-before-dense lead") was measured
at 3000 steps — *before grokking exists* in this setup (onset ~24k). Under a genuine grok the lead
is large (up to 13k steps). O7 measured a pre-phenomenon regime, not the absence of the phenomenon.

## Where the "+" lives (a real shape difference)

PAN puts a+b in per-row **diagonal** atoms. The TF's dominant neurons are **single-operand**
((k,0) and (0,k) — functions of a alone or b alone); the sum is assembled at the **readout** by
constructive interference, not inside individual neurons. The diagonal (k,k) neurons that appear
((12,12),(18,18)) are a minority and vary by seed. So same Fourier-multiplication target, different
factorization of where addition happens.

## Phase / magnitude / direction notes (held open)

- **magnitude**: neurons sharpen monotonically (top-1 energy 3–4×) — compile-to-atom is real and gradual.
- **direction**: basis goes from broad to a handful of key freqs; single-operand-dominant.
- **phase**: diagonal-neuron coherence is **non-monotone** — high (~0.95) when only 2–3 aligned
  neurons exist (memorize), collapses through onset (~0.12) as diverse-phase neurons recruit, then
  wanders (0.18–0.53). Caveat: this is a *global* coherence metric mixing frequency groups; the
  transient sum-character peak-then-settle (neu_sumchar 0.01→0.13→0.05; aligned-term 0.10→0.18→0.14)
  needs a **per-frequency** phase analysis before being read as a real overshoot vs metric coarseness.

## Caveats

n=1 (replicates running); one p (59); "compiled surface" = a logit-Fourier fit, so its "lead" is
structure-in-logits vs argmax-correctness — a specific, real sense of lead. Metrics are coarse
(global coherence, boolean diagonal test).

## Next observations (cheapest first)

1. **Replicate** seeds 43/44 (in flight) + a second p — does the leg-ordering (basis→compile→
   surface-leads-val, co-emergent decoder) hold?
2. **Per-frequency phase** lens — resolve the coherence transient; is the readout interference the
   real locus of the "+"?
3. **leg-4 causal handle** — the PAN analog of mix-pruning: force/freeze the key-frequency selection
   in the embedding and see if it moves grok onset (does TF have the same causal bottleneck?).
