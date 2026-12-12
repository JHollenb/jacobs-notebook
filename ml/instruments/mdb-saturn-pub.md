---
title: "mdb and saturn-pub: A Debugger for Frozen Models"
author: Jacob Hollenbeck
type: research-paper
status: draft
date: 2026-10-05
updated: 2026-11-30
evidence_cutoff: 2026-11-30
tags: [tools, interpretability, debugger, transformers, state-space-models, diffusion, causal-intervention, reproducibility]
---

# mdb and saturn-pub: A Debugger for Frozen Models

Jacob Hollenbeck

> Labeling convention. Every quantitative claim is marked **MEASURED** with the file that
> holds it, or **not measured** when no file does. Every interpretation is marked
> **ASSERTED**. Paths are relative to the research workspace root (`saturn-pub/`,
> `saturn-lab/`, `saturn/`, `research/`). The software described is the release at tag
> `mdb-v0.3.1` of the `saturn-pub` repository: `mdb-runtime` 0.3.1 (import `mdb`) and the
> `saturn-pub` 0.4.4 package it depends on, as both stand at that tag. Paths under `saturn-pub/`
> refer to the tagged tree, not the development branch. Paths under `analysis/` are in this
> paper's own folder.

## Abstract

Interpretability tools let a researcher hook a model, patch a value and read the output. They do
not give the model the controls a program has under a debugger: a cursor that stops inside a
layer, breakpoints and watches, stepping backward, a checkpoint that can be reopened in another
process, and a prediction that can be checked against what the native code then computes. We
describe two packages, released together, that give a frozen model those controls.
`saturn-pub` runs a native model through a family adapter as a session of typed state:
capture a cut, fork it, apply a declared intervention (an `Act`), continue natively, compare, and
commit or restore. Its adapters cover decoder language models, Mamba-1 and FLUX diffusion
transformers, batch one. `mdb` (`mdb-runtime` 0.3.1) is a gdb-style debugger built on
saturn-pub's decoder adapter for Qwen2, Qwen3, Llama and Mistral. It steps a Hugging Face decoder
one native operation at a time, stops at named values inside each layer (ports), edits them,
rewinds, keeps durable checkpoints that rehydrate bit-identically in another process and can be
exported as a directory for another project to import, seals
predictions and checks them against the native values, and labels every number with how it was
obtained. Research code that an earlier draft of this paper described as part of `mdb` — managed
branch memory with eviction and hydration, cross-process lane sessions, offline export
verification, the evidence tools and the Mamba/FLUX/SDXL debugger lanes — lives in a separate
research repository, `saturn-lab`, and is not part of the release. On the released engine we
report a Qwen2.5-1.5B self-check run on the tagged commit (504 stop probes, 0 mismatches;
observing every port leaves logits and state fingerprints byte-identical) and a verdict-stability calibration in which no effect larger
than four noise floors lost its verdict across realisations (0/214). Through saturn-pub's
circuit-tracer interop, an attribution graph's edges on Gemma-2-2B agreed with the native model's
verdict on 0.846 [0.824, 0.868] of 1000 single-feature edges. Earlier measurements made on the
research code are reported separately and are not claims about the release. We claim no novelty
for any single primitive. Four demonstrations are planned and not run; for each we state whether
0.3.1 can run it.

## 1. The problem

A causal-intervention experiment in interpretability is, operationally, a small program:
capture some internal state, change one part of it, run the rest of the model, and compare.
The standard tools make this program easy to write but leave three properties out.

*Interventions run in process and are not durable.* A patched run exists in one interpreter.
Another process, a reviewer, or the same researcher a month later cannot reopen the exact
branched state and continue it; they re-run from a script and hope the environment matches.
nnsight/NDIF (2407.14561) and pyvene (2403.07809) build an intervention graph and execute it,
locally or on a remote server, but the unit of persistence is the program and its outputs,
not a resumable state of the model.

*There is no cursor.* Hook-based tools run a forward and hand back a cache. A researcher cannot
stop between the attention softmax and the value product of one layer, look, change a value,
step on, step back, or ask what the next value will be before the model computes it. Nor does a
number say how it was obtained: a value read from the run, an exact recomputation in float64,
and a linear estimate look the same in a notebook. In bf16 these differ by more than the effects
being measured, so the question "did native code compute what I predicted" needs its own answer.

*The subject is almost always a language model.* Activation patching, attribution graphs,
SAE/transcoder readouts and steering all assume a transformer decoder. A state-space model's
recurrent/convolution state and a diffusion transformer's scheduler and latent have the same
need — stop, branch, change one carrier, continue natively, compare — but few frameworks expose
them under one interface.

A fourth, quieter problem is *who judges*. A probe, a cosine readout, or an SAE ablation is an
instrument; its verdict is a candidate. The authority that should decide whether an
intervention mattered is the rest of the real model run to completion — the native consumer.
Patchscopes (2401.06102) and SelfIE (2403.10949) already make the model's own readout the
judge of a patched state; that idea is prior, and we adopt it rather than claim it.

This paper describes a debugger that adds a cursor, durable checkpoints, checked predictions
and native-consumer verdicts to the in-process intervention, and a session layer that carries
the capture–fork–intervene–continue loop across model families. It reports what has and has
not been measured over the released code.

## 2. Design

### 2.1 Two packages, two repositories

The public `saturn-pub` repository builds two packages from one tree (`saturn-pub/README.md`;
`saturn-pub/docs/monorepo.md`):

- `saturn-pub` (import `saturn_pub`, version 0.4.4 at the tag), at the repository root: sessions,
  family adapters, declared interventions, persistence, reversible training and interop.
- `mdb-runtime` (import `mdb`, version 0.3.1), at `packages/mdb`: the port-level debugger.

The dependency runs one way. `mdb-runtime` declares `saturn-pub>=0.4.4,<0.5` and runs the model
through saturn-pub's `Session` and `DecoderAdapter`; `saturn_pub` does not import `mdb`
(`saturn-pub/packages/mdb/pyproject.toml`; `saturn-pub/docs/monorepo.md`, "the dependency
direction is `mdb -> saturn_pub`"). Neither package is on PyPI; a release is a Git tag
(`saturn-pub/packages/mdb/docs/RELEASING.md`).

The research code built on these packages was split out after commit `682dd16` into a separate
repository, `saturn-lab` (`saturn-pub/docs/monorepo.md`, "Migration and compatibility";
`saturn-pub/packages/mdb/CHANGELOG.md`, 0.3.0, "Breaking: research split to saturn-lab"). It
holds the lane-era `mdb-lanes` plug-in (durable `BenchSession` history, managed execution-state
pages, branch ownership, the Mamba/FLUX/SDXL lanes), the evidence tools
(`saturn_lab.evidence`: `bisect`, `xref`, `claims`, `cite`), the certificate panel, the
experimental shared-K/V memory, and the experiment recipes and results. Its README states that it
is not a supported library (`saturn-lab/README.md`). The engine never imports the plug-in: lane
verbs reach `mdb` only through the `mdb.lanes` entry-point group as `mdb lanes VERB`, and without
the plug-in that command exits with status 2 (`saturn-pub/packages/mdb/src/mdb/cli.py`).
`saturn-lab` and `mdb-lanes` depend on `saturn-pub` and `mdb-runtime` from `main`, not from the
tag (`saturn-lab/pyproject.toml`; `saturn-lab/packages/mdb-lanes/pyproject.toml`).

### 2.2 saturn-pub: the session loop

saturn-pub gives native execution one explicit loop (`saturn-pub/README.md`;
`saturn-pub/docs/architecture.md`):

```
capture -> fork -> inspect -> intervene -> native continuation -> compare -> commit / restore
```

The public API names its parts (`saturn-pub/docs/architecture.md`, "Primary concepts"):

- **Adapter** — validates one family's state, exposes its addresses and executes one native
  transition.
- **Session** — owns branch state and the transaction lifecycle around one adapter.
- **StateCut** — a sealed, restorable state closure bound to model identity, execution contract
  and parent identity. It holds execution tensors and weight identity, not weights.
- **Fork** — an isolated branch from a captured parent (`session.fork(parent)`); the parent and
  sibling branches are unaffected.
- **Act** — a declared intervention: its reads, writes, invalidations, parameters and numerical
  intent are stated up front, and the adapter validates slot geometry, dtype, device and family
  invariants.
- **Receipt** — immutable JSON describing one operation and its execution point.

"Exactness" means a named state boundary and numerical program reproduce bit for bit within one
numerical setting, not agreement across all kernels or devices (`saturn-pub/README.md`). The
native numerical contract binds framework and Python versions, kernel, strides, device, batch and
numerical settings; changing them requires a new adapter identity
(`saturn-pub/docs/architecture.md`).

Adapters (`saturn-pub/docs/capabilities.md`; `saturn-pub/README.md`, "Supported models"). A
generic decoder adapter covers gpt2, gpt_neox, phi, llama, mistral, mixtral, gemma, gemma2, qwen2
and qwen3 at layer and operation granularity; a Mamba-1 adapter cuts per-layer convolution and
recurrent state; DDIM, FLUX.2 Klein and FLUX.1 adapters step native denoiser blocks with the
native scheduler and VAE. The language-model adapters are batch one and greedy with eager
attention; the diffusion adapters are batch one and text-only. Each refuses an out-of-rule
configuration by naming the rule. A diffusion cut retains the scheduler state,
timesteps, cursor and RNG; reusing only a seed is not enough (`saturn-pub/docs/architecture.md`,
"AR and diffusion"). Decoder, Qwen and Mamba adapters also take `residency="streamed"`: frozen
weights stay in host memory and one native block is copied to the device at a time, with streamed
output equal to resident output bitwise on the same device (`saturn-pub/README.md`,
"Block-streamed residency").

Persistence: `LocalStore` saves a cut as content-addressed pages and tensor blobs that survive
process exit; a `ReplayBundle` packages a measured program, named branch heads, local ancestry and
provenance (`saturn-pub/docs/usage.md`). `saturn-pub debug --family ar|diffusion` opens an
in-process debugger over a tiny model, and `saturn-pub inspect` verifies a saved metadata
descriptor without torch (`saturn-pub/src/saturn_pub/cli.py`). `TrainingTransaction` makes a bounded training
interval reversible: it captures parameters, buffers, optimizer state and topology, gradients,
module modes, `requires_grad`, RNG and a caller-owned cursor, evaluates a candidate without
mutating the accepted state, and promotes or restores (`saturn-pub/docs/training.md`). A rejected
candidate means "do not continue from this state under this policy," not "the mechanism is
absent" (ASSERTED).

### 2.3 mdb: a port-level debugger

`mdb` drives a loaded Hugging Face decoder one native operation at a time
(`saturn-pub/packages/mdb/README.md`). The rest of this section is a summary of that README and
the op registry; every verb named here is registered in `saturn-pub/packages/mdb/src/mdb/ops/`.

**Ports and addresses.** A port is a named value inside one decoder layer, in native execution
order: `h, a, q, k, v, qr, kr, s, p, A, o, r, n, g, sg, u, f, m, h_out`, with `qn` and `kn` added
on Qwen3 (`mdb.engine.ports`; README, "Ports"). Each port carries the IDs of the identities its
operator relies on (`P01`–`P33`, `saturn-pub/packages/mdb/docs/PROOF-IDS.md`). One address string
names a value in the REPL, in records and in the web viewer: `t3.L1.p[h0]` is row 3, layer 1,
attention weights, head 0; `cache.L0.k[kv0,row=2]` is a key-cache cell; `clean:t3.L0.A[h1]` is the
same port in another run named `clean` (README, "Addresses").

**Motion.** `start` prefills the prompt and stops at the first stepped row; `step`, `next`,
`finish`, `until`, `advance` and `continue` move forward; `reverse-step`, `reverse-next`,
`reverse-finish` and `reverse-continue` move back from trail marks without recomputing from row 0;
`break`, `tbreak`, `watch` (on ports and on cache cells) and `condition` stop the run; `backtrace`,
`up`, `down` and `frame` walk the producer chain of a value. `start prefill=K` steps prompt rows
`K..` one at a time so their ports are stops too.

**Inspection and edits.** `print` and `x` read a value; `info` and `list` show the port program
and debugger tables. `set ADDR = VALUE [replace|add|scale|mix DOSE]` stages an edit at a port of
the pending layer or at a KV-cache cell; the value may be a number, another address, or
`ORIGIN:ADDR` from another run, which is activation patching. `commit` runs the rest of the layer
with the staged edits; `abort` drops them. `checkpoint NAME` and `restart NAME` name and return to
a cursor position.

**Predictions checked against native.** `forecast` seals two predictions of a later value before
native code runs: an exact float64 chain of the port program's identities, and an emulated chain
that rounds where eager Hugging Face rounds, using the backend's own kernels. `verify` then
compares the native value with the emulated prediction: `confirmed` within one spacing of the
dtype, otherwise `not confirmed` or `unresolved`, with the first stop where the chains part
(README, "Predictions"). `whatif ADDR=EXPR --consumer M[a,b]` seals the predicted change of a
consumer under one edit, measures it natively on a private branch, and leaves the session where
it was; `path=true` adds the downstream attention argmax moves and the frozen-selection effect.
`whatif ADDR donors=A,B,C --consumer C` (or a run-name pattern such as `donors=set-*`) takes the
value at ADDR from each donor run, measures each, and pools them (new in 0.3.1).
`compare A B --consumer C` measures two edits separately and together and reports the interaction.
`sweep PORT = ORIGIN --consumer C` patches a port from another run at every (row, layer) of a
range and returns one table of native deltas. In 0.3.1 `compare ... path=true` reports the
path-diverged verdict with the total and frozen-selection effects for each edit side (A, B, A+B),
and `sweep ... path=true` adds `path_diverged` and `frozen_delta` tables at about three times the
layer calls (`saturn-pub/packages/mdb/CHANGELOG.md`, 0.3.1, "Added"). `explain M[a,b]` splits a logit margin exactly over
its producers with a measured remainder; `reads`, `symbols` and `symbol` list who reads a value
and name bindings; `circuit` builds an exact decomposition of one margin and `circuit test ID
ref=NAME` patches its components from a reference run (knock-out, keep-only and full margins).
`sae load`, `features` and `feature` read residual SAEs and transcoders from local files and keep
the error term in every decomposition. `each SET: OP LINE` runs any verb on every prompt of a
prompt set, one run per prompt, with a summary.

**Labels and verdicts.** Every number carries one authority label: `measured` (read from native
execution), `derived-exact` (an exact identity on captured operands), `derived-local` (a
linearisation), `bound` (a theorem with stated premises; never decides a verdict) or `supplied`
(README, "Authority labels"). `whatif` and `reads` decide `effect`, `no effect` or `unresolved`
from the native change against the emulated change within one spacing at the consumer's
magnitude; every null names its donors (`no effect (1 donor)`). A second, wider floor (two
spacings at the larger logit) is used when an effect is compared across realisations of the same
forward, and `stability` marks an effect `stable` above four such floors by default (README, "Two
floors", "Verdict stability across realisations"). The label says how a number was obtained; it
does not prove the number right.

**Surfaces.** `mdb engine MODEL [PROMPT]` opens the REPL on a checkpoint directory, a model in the
local Hugging Face cache, `tiny:qwen2|qwen3|llama|mistral`, or the address of a running
`mdb serve`. `mdb serve --project DIR` serves a recorded project in a browser, and with `--tiny`
or `--model` also holds one live debugger whose actions are the same registry ops
(`saturn-pub/packages/mdb/src/mdb/cli.py`; README, "Live and remote sessions"). In Python,
`mdb.attach(model, tokenizer)` and `mdb.open_tiny(family)` return a `Debugger`; every REPL verb is
also callable as an op. `mdb.trace(model, ports=[...])` watches a forward the experiment already
runs (any batch size, sdpa, `generate`) with hooks at the same sites, read-only. `mdb.interop`
maps ports to TransformerLens hooks and nnsight paths and imports their values as origins
(`saturn-pub/packages/mdb/docs/INTEROP.md`).

### 2.4 Checkpoints, replay and reopening a run elsewhere

With a project attached (`mdb.attach(..., project=DIR)` or `mdb engine --project DIR`),
`Debugger.checkpoint(run, NAME)` and the REPL's `checkpoint NAME` store the run's state at the
cursor — per-layer K/V, the hidden carrier of a row in flight, logits, staged and committed edits,
the replay recipe and the lineage — as content-addressed tensor blobs with a sealed
`checkpoint-state` record (`saturn-pub/packages/mdb/docs/CHECKPOINT-SCHEMA.md`;
`saturn-pub/packages/mdb/CHANGELOG.md`, 0.3.0). `run.dump(PATH)` writes the same to a file.
`Debugger.run_from(PATH or record id)` and the REPL's `start from=ID|PATH` rehydrate it in any
process with no prefix recompute, bit-identical on the same model and numeric scope; another
dtype, device or weights is refused unless loaded as a labelled replica (`replica=True`)
(`saturn-pub/packages/mdb/src/mdb/ops/debugger.py`, `run_from`). A checkpoint is bound to its
numeric scope (thread count, determinism flag, matmul precision, CUDA reduced-precision flags)
(README, "Known limits").

The seal gives integrity, not authorship: a run rehydrated from a checkpoint is labelled
`from checkpoint <id>, path unverified` in every read and record until `run.verify()` replays its
recipe from the lineage root and reaches the same fingerprint; `verify=True` on `run_from`,
`restart` or `start from=` raises when it does not (`saturn-pub/packages/mdb/CHANGELOG.md`,
0.3.0). Records are JSON with a content-addressed id; `mdb records verify PATH` checks a record
file without torch (`saturn-pub/packages/mdb/src/mdb/core/migrate.py`).

0.3.1 adds export and import of bundles (`saturn-pub/packages/mdb/CHANGELOG.md`, 0.3.1;
`saturn-pub/packages/mdb/src/mdb/engine/bundle.py`). `export NAME to=DIR`
(`Debugger.export_bundle`) writes the durable checkpoint `NAME`, its replay recipe and every
project record that names its state record id to a new directory, each blob and record checked
by sha256 and seal; in another project `start from=DIR` imports it and starts there
(`Debugger.import_bundle` imports without starting). Records sealed but not stored in the
project index are not included, and the web console and the op route refuse `export` because it
writes a directory on the server. With a project attached, `checkpoints` lists the project's
durable checkpoints with their record ids in a later process, and `start from=NAME` resolves a
checkpoint name (README, "Durable checkpoints"). The lane-era `verify` and
`resume` commands that an earlier draft of this paper described exist only in saturn-lab's
`mdb-lanes` plug-in.

### 2.5 Deliberately out of scope

Neither package makes a serving-throughput claim (ASSERTED; `saturn-pub/docs/capabilities.md`:
"No claims of ... serving acceleration are made"). `saturn_pub` excludes CUDA virtual-address
aliasing, continuous batching, arbitrary model lowering and remote stores
(`saturn-pub/docs/architecture.md`, "Package boundaries"). Managed branch memory with eviction and
hydration, the evidence tools and the training version-control forest are research code in
saturn-lab and are not part of either release.

## 3. What is measured on the released code

### 3.1 The mdb engine on a real model

A self-check of port stepping on Qwen2.5-1.5B (bf16, CUDA, eager attention, one RTX 4080, torch
2.13.0+cu130, transformers 5.13.1, a 6-token prompt, 2 generated tokens) passed on the commit the
tag `mdb-v0.3.1` points to, `bb63af13`, in one run on 2026-11-30 (MEASURED,
`analysis/selfcheck-0.3.1rc.json`, summary `analysis/selfcheck-0.3.1rc-summary.json`; report
schema `mdb-engine-selfcheck-v1`, produced by `python -m mdb.engine.selfcheck`):

| Check | Result |
|---|---|
| Stop probes against the stepped values | 504 probes, 0 mismatches, 0 state changes by a probe; replica checks 56/56 equal |
| The same program run with every port observed and run plain (66 transitions) | receipts, logits and cut fingerprints byte-identical: observation does not change the run; 56/56 layer calls as expected |
| Rewind to a mid-layer checkpoint and to a token-boundary checkpoint | identical |
| Stepped logits against one full Hugging Face forward over the prompt | max \|Δlogit\| 0.25 |
| Median times | port step 1.94 ms; layer commit 2.46 ms; restore 3.62 ms; one token 87.1 ms plain, 93.4 ms stepped |

The 0.25 difference is against a single full forward over the whole prompt, a different program;
the README states that the stepped run is bitwise equal to Hugging Face's incremental program
(prefill plus one token) (README, "Measured on a real model"; not measured here: the raw record
for that comparison was not located). Two earlier runs of the same check, on 2026-11-13 at
ancestors of the tag, passed with the same probe, replica, transition and layer-call counts and
the same generated tokens (max |Δlogit| 0.3125 and 0.25; `saturn-lab/results/engine-q1-20261113/`);
their median times differ from this run's, and the cause was not measured. The README's "Measured on a real
model" section still quotes times from the earlier runs.

### 3.2 Verdict stability across realisations

Example 02 re-ran mdb's head-ablation and value-patch effects on Qwen3-0.6B-Base and Qwen2.5-0.5B
(bf16) through TransformerLens and grouped them by the size of the effect in noise floors (MEASURED,
`saturn-pub/packages/mdb/examples/02-tl-reparametrisation-floor/expected_outputs.md`; validation
log in `saturn-lab/results/mdb-examples-validation/02-tl-reparametrisation-floor/`). Above about
four floors, **0/214** effects lost their verdict on any path (110 + 104); losses sit at 1–2
floors. Any reordering moves small verdicts: on Qwen3 the kernel path dominated (60/274 lost)
and on Qwen2.5 weight processing did (82/249). The 24-item rerun shipped as the example
reproduced the original margins bitwise. ASSERTED: a verdict near the noise floor is a property of
one realisation, not of the model, and mdb's `stability` field marks it so.

Example 06 compared whole-cell interchange at a carrier cell between mdb and pyvene on
Qwen3-1.7B-Base: the two agreed on **63 of 64** flip verdicts; in the one disagreement pyvene's
change equalled the floor (mdb −0.75, pyvene −0.5, floor 0.5) (MEASURED, `saturn-pub/packages/mdb/examples/06-interchange-subspace-pyvene/expected_outputs.md`).

### 3.3 saturn-pub adapters and streamed residency

On Qwen2.5-0.5B (fp32, RTX 4080, 16 new tokens), the decoder adapter's streamed path matched the
resident path bitwise (max logit delta 0.0, greedy tokens equal, fresh-process replay exact) with
peak VRAM **1900.0 MB resident vs 541.5 MB streamed**, and was slower (**2.603 vs 1.909 tokens/s**)
(MEASURED, `saturn-lab/experiments/lm_block_residency/results/qwen2.5-0.5b.json`). The Gemma-2-2B
validation in §4 is the other real-weight check of the decoder adapter used in this paper.
`mdb`'s `Run` cannot use the streamed path (§6).

## 4. First users

Five bodies of work depend on the session loop and native-consumer judgment. All five predate the
port-level engine (mdb 0.2.0 was released on 2026-11-14,
`saturn-pub/packages/mdb/CHANGELOG.md`) and were run on the research runtime that is now split
between saturn-pub and saturn-lab. None was run on mdb 0.3. Each is cited with its own headline
numbers (MEASURED in the cited paper's folder; checked here only against those papers' text).

**Time-Formed Circuits** ([Time-Formed Circuits: Formation, Commitment, and Causal Use](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/time-formed-circuits/paper.md)). Uses capture, fork,
a late key/value band cut, and a band transplant into an unseeded recipient, judged by the
native consumer, across decoder families and a FLUX.2 diffusion transformer. Blocking the
late recipient-formed K/V band removes **73–92%** of an early seed's effect in Qwen2.5-1.5B,
Gemma-2-2B and SmolLM2-1.7B; transplanting the same band restores **71–99%** and authors the
correct answer (wrong-content control authors the wrong answer); the transplant reproduces in
four blind families (OLMo-2-1B, Pythia-1.4B, Phi-2, GPT-2 XL; rescue 0.64–1.62 of the seed
gain). A matched transcoder-feature interchange moves the identity answer at most **0.31** of
the way versus **0.94** for a native K/V cut.

**Single-Site Tests Miss Distributed Stores**
([Single-Site Tests Miss Distributed Stores](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/pointwise-instruments-miss-distributed-circuits/paper.md)). In FLUX.2 Klein
4B, ablating any one of four route components at any one denoising step leaves at least **22%**
of an identity transition intact, while ablating all four at every step leaves **0.13%** and
inserting them carries **91%**. In language models, single-layer K/V replacement removes at most
**16%** (GPT-2 small) and 8–18% (Qwen2.5-1.5B, Gemma-2-2B), while replacement across the second
half of layers removes **81–104%** and flips the top answer on 83–95% of items. TransformerLens
reproduces the implementation on GPT-2 to **1.5x10^-4 nats**; a blind-graded comparison of four
standard readouts against the model's own output gave the wrong verdict in **4 of 4** graded
cases (on cases chosen because failures were expected).

**Score Multi-Turn Interventions Against the Pass-Indexed Native**
([Score Multi-Turn Interventions Against the Pass-Indexed Native, Not a Fixed Parent](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/pass-indexed-baseline/paper.md)). Uses native continuation from the same
earlier turns as the correct baseline for a mid-context intervention. On Qwen2.5-1.5B (base),
the later-turn native answer log-probability moves a median of **2.54 nats** versus the
single-turn parent; scoring a late K/V install against the single-turn parent rather than the
pass-indexed native flips the sign and/or the 1-nat conclusion in **11 of 12** cells. The effect
reproduces on instruct weights (2.76 nats, 9/12) and at 7B (1.99 nats, 4/12) in the plain-text
regime and **attenuates to zero** in the chat-template regime (0.002 nats, 0/12), for a reason
the base experiment's own control predicts.

**One Grokked Circuit Is Not a Certificate**
([One Grokked Circuit Is Not a Certificate: Auditing Three Interpretability Instruments Against 86 Known Circuits](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/instrument-audit-interpbench/paper.md)). Scores three in-house instruments
plus standard baselines against the ground-truth circuits of all **86** InterpBench models (84
Tracr-compiled aggregated, two IOI reported separately), with the benchmark's own data generators,
seven preregistered predictions and a hash-frozen scorer. Measured no-embedding node-level mean
AUROC over the 84 Tracr models: activation patching **0.990**, EAP-IG **0.976**, EAP **0.892** (the
published ordering); gradient x activation 0.499 in its calibrated form and 0.842 without the norm
division; direct-logit write-site 0.462 baseline-relative and 0.809 as a raw RMS; subspace trace
0.665 against a matched-rank random subspace 0.644; random null 0.493. The method ranking is
unchanged between the synthetic and real generators (Spearman 0.98).

**circuit-tracer native-edge arbitration** (`saturn-lab/experiments/circuit_tracer/summary.json`,
identical to [flagship-summary.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/pointwise-instruments-miss-distributed-circuits/experiments/2026-10-05-attribution-graphs/flagship-summary.json);
interop module `saturn_pub.interop.circuit_tracer`, guide `saturn-pub/docs/circuit-tracer.md`).
Takes an attribution graph's edges and lets the unchanged native Gemma-2-2B consumer arbitrate
each, through saturn-pub's decoder adapter and the `saturn_pub.trial` seam. Over a
**preregistered** panel (sha256 frozen before the run) of 56 candidate prompts across 7 task
families, admission = native fp32 greedy top-1 equals target, `top_k = 20`, thresholds 0.5/0.1
nats: **50 of 56 admitted**, 1000 single-feature edges + 100 group interventions. The native
adapter validated first, in fp32 on CPU: stepped-vs-native max-abs logit delta **1.6x10^-5**
(`adapter_validation.max_abs_logit_delta` = 1.621e-5), 16/16 greedy exact, mid-layer cut
fresh-process replay exact; in fp32 on CUDA, streamed == resident bitwise (max logit delta
**0.0**), peak VRAM **2.4 GB streamed vs 10.6 GB resident** (`saturn-lab/experiments/circuit_tracer/README.md`,
"Adapter validation"). Single
features: **13 of 1000** individually native-necessary, graph-vs-native agreement **0.846 [0.824,
0.868]**, invert **0.001 [0.000, 0.003]**. Group interventions (50 prompts): steering the top-20 set
to −2x activation flips the native top-1 on **45 of 50** (graph agrees large on 47; agreement 0.96
[0.90, 1.00]); joint zero-ablation flips **15 of 50** (agreement 0.56 [0.42, 0.70]). Transcoder
error nodes carried **11.4–18.5%** (median 14.0%) of node influence the feature circuit never
exposes. A first run of this comparison read the tool's activation array in the wrong order and
mis-dosed every native intervention (0 single features necessary, 12 of 50 steer flips, no
zero-ablation flips); an independent reimplementation caught it, and the whole panel was rerun
under the unchanged preregistration (§6).

ASSERTED: these five share the loop's parts — capture, fork, declared intervention, native
continuation and native-consumer judgment — and none is an external user (§6).

## 5. Comparison with prior art

We claim no primitive as novel; each has a close antecedent, cited with its delta. The table is
an ASSERTED reading of each tool's documented scope, not a benchmark. The two right-hand columns
separate the debugger from the session package because their coverage differs.

| Capability | nnsight / NDIF (2407.14561) | pyvene (2403.07809) | TransformerLens | Patchscopes (2401.06102) | vLLM / SGLang (2309.06180) | Cartridges (2506.06266) | **mdb 0.3.1** | **saturn-pub 0.4.4** |
|---|---|---|---|---|---|---|---|---|
| Intervene + continue natively | yes | yes | yes | yes (own readout) | n/a | n/a | yes | yes |
| Cursor inside a layer: step, break, watch, step back | no | no | no | no | no | no | **yes** | layer/operation cuts |
| Sealed prediction checked against the native value | no | no | no | no | no | no | **yes** | no |
| Checkpoint reopened bit-identically in another process | no | no | no | no | no | partial (reusable state) | yes | yes |
| Diffusion support | no | no | no | no | no | no | no | **yes** |
| SSM support | partial (model-agnostic hooks) | partial | no | no | no | no | no | **yes** (Mamba-1) |
| Batched execution | yes | yes | yes | yes | yes | yes | no (batch one) | no (batch one) |
| Training-interval transactions | no | no | no | no | no | no | no | yes |
| Serving-grade throughput | partial (remote exec) | no | no | no | **yes** | partial | **no** | **no** |

Deltas (ASSERTED, scoped to the cited IDs):

- **nnsight/NDIF (2407.14561)** — tracing and editing any PyTorch model, batched, with gradients
  and deferred remote execution. Delta: a cursor over named native operations with checkpoints,
  reverse steps and sealed predictions; mdb takes gradients from nnsight rather than computing
  its own (README, "Compared with other tools") and offers no remote-execution service.
- **pyvene (2403.07809)** — declarative and trainable interventions over many models. Delta: one
  shared floor and built-in nulls for interchange arms, and native verdicts; mdb trains no
  subspace, and on one 64-pair task the two tools agreed on 63 flip verdicts (§3.2).
- **Patchscopes (2401.06102) / SelfIE (2403.10949)** — the model's own readout as judge of a
  patched state. This is **prior**; our native-consumer judgment is the same idea, packaged with
  a cursor and checkpoints. No novelty claimed on native-consumer readout itself.
- **TransformerLens** — the de facto hook/patch library, many families, batched, with weight
  processing. Delta: stops between native operations inside a layer and predictions checked
  against native bits; mdb is batch one, covers four families and does no weight processing.
  `mdb.interop` maps its ports to TransformerLens hooks.
- **circuit-tracer** — attribution graphs over transcoders. Delta: saturn-pub re-runs a graph's
  edges natively and compares (§4), and mdb's `circuit test` measures knock-out and keep-only
  margins of its own exact decompositions; neither builds an attribution graph.
- **vLLM (2309.06180) / SGLang RadixAttention / vAttention (2405.04437)** — production KV serving
  and CUDA-VMM KV management. Delta: none for the release; it makes **no serving-throughput
  claim**. The research-code CUDA-VMM construction in Appendix A is not part of either package.
- **Prompt Cache (2311.04934) / CacheBlend (2405.16444)** — modular KV reuse and the
  concatenation≠prefill problem. Delta: the research code *measured* that mount≠prefill (§6)
  rather than approximating around it; we do not claim their serving speedups.
- **Cartridges (2506.06266)** — a trained, reusable KV state. Delta: our reusable state is an
  exact captured checkpoint with a native continuation contract, not a trained artifact.
- **"Models take notes at prefill" (2606.17107)** — KV editing at prefill. Delta: mdb's KV edits
  are cell edits with stated realisation points and native verdicts; the editing idea is prior.
- **Git-Theta (2306.04529)** — git for model parameters. Delta: saturn-pub's
  `TrainingTransaction` promotes or restores one training interval; it does not version
  parameters across history, and parameter versioning is Git-Theta's.
- **Task/function vectors (2310.15916 / 2310.15213)**, **Prompt-to-Prompt (2208.01626)**,
  **DifFRACT (2606.15796)** — specific intervention/edit mechanisms the adapters can host as
  `Act`s or mdb edits; each is prior art for its own mechanism and we claim none of them.

**Novelty claim (ASSERTED).** We know of no prior tool that gives a frozen decoder a gdb-style
cursor over its native operations with predictions sealed before the native value exists and
checked against it in dtype spacings, checkpoints that rehydrate bit-identically in another
process, and native-consumer verdicts against stated floors; and that pairs it with a session
layer carrying capture, fork, declared intervention and native continuation across decoder, SSM
and diffusion adapters. Every primitive has a close antecedent above; the combination is the
contribution. The cross-family coverage belongs to saturn-pub's session layer, not to the mdb
debugger.

## 6. Limitations

- **No external user yet (ASSERTED).** The five first users in §4 are all the author's own work.
  No independent party has reopened a checkpoint and reproduced a result. Adoption is a claim we
  cannot make.
- **The released debugger is narrow (MEASURED in source).** `mdb` has port programs for Qwen2,
  Qwen3, Llama and Mistral only (`mdb.engine.ports.FAMILIES`); there is none for gemma or gemma2
  (README, "Not built yet"). `attach` needs eager attention, one sequence and frozen weights in
  eval mode. `Run` refuses any adapter whose execution is not resident
  (`saturn-pub/packages/mdb/src/mdb/engine/run.py`: "Run supports resident execution only"), so a
  model that only runs with saturn-pub's streamed residency — in practice one too large for the
  card — can be stepped as a saturn-pub session but not debugged port by port. saturn-pub's
  adapters are batch one (`saturn-pub/src/saturn_pub/adapters/decoder.py`, module docstring), and
  so is mdb; prompt sets run one run per prompt. `whatif` fails on MPS (no float64); CPU and CUDA
  are the tested devices. Real models run through the engine so far are Qwen2.5-1.5B,
  SmolLM2-360M, and in the examples Qwen3-0.6B/1.7B-Base and Qwen2.5-0.5B; no real Mistral
  checkpoint has been run (README, "Known limits").
- **Most tests use tiny random models (MEASURED in source).** Every automated test in the mdb
  package uses a random tiny CPU model; real-model behaviour is checked by hand on the developers'
  GPU (README, "Tests", "Known limits"). The real-model numbers in §3 are single runs.
- **Exactness is local.** A stepped run equals Hugging Face's incremental program, not one full
  forward (README, "Known limits"; max |Δlogit| 0.25 against one full forward on Qwen2.5-1.5B,
  §3.1). Batched and stepped rows can differ in the
  last bits of cached K/V, so the prefill split is carried by checkpoints, replay recipes and
  analysis records (README, "Prefill split and position patching"). Checkpoints are bound to their numeric scope.
- **The research-code results are not properties of the release (ASSERTED).** Appendix A reports
  measurements of shared K/V ancestry, managed residency, CUDA-VMM aliasing, working-set decode,
  paged archives and Mamba fork/replay. That code is in saturn-lab or the private workspace, not
  in mdb 0.3.1 or saturn-pub 0.4.4.
- **The efficiency results are not equal-semantics (ASSERTED).** The 1.859x routed working-set
  decode (Appendix A, row 4) deliberately changes the rows eligible for attention, so full dense
  logits differ; it is a fixed-prefix experiment, not a serving benchmark
  (`saturn/experiments/2026-09-26-primary-routed-working-set/FINDINGS.md`). saturn-pub's streamed
  residency is equal-semantics but trades speed for memory (§3.3).
- **Mount ≠ prefill (MEASURED).** In the two-source coherence test, pages formed *jointly*
  matched the native first-token top-1 on **6/6** panels; pages formed *independently* and then
  concatenated matched on **1/6** — mounting independently formed K/V is not equivalent to
  prefilling them in context (`saturn/experiments/2026-09-25-book-index-two-source-coherence/FINDINGS.md`).
  saturn-pub's architecture guide states the same boundary (`saturn-pub/docs/architecture.md`,
  "Memory hierarchy").
- **A sibling harness once emitted confident invalid results, and verification caught it.** The
  defect is on record (MEASURED, [Dynamic Circuits Loop Through a Stable Time Scaffold](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/time-circuit-scaffold/paper.md), Limitations, and
  `saturn/experiments/2026-10-01-qwen-routing-mediation/FINDINGS.md`): an earlier
  feedback-and-selector instrument installed a custom attention function without its matching
  causal mask, so a multi-token query chunk could attend to future tokens, and the result passed
  the instrument's own replay checks. The instrument was retired, and the affected routing
  measurement was re-run on untouched eager execution with zero future attention in every
  preceding query row. Two guards are the general form of the fix: the fine-grained
  attention-intervention panel refuses, fail-closed, decoder families whose attention layout it
  does not match, "rather than silently mismeasured"
  (`saturn-lab/src/saturn_lab/certificate/panel.py`), and the circuit-tracer integration measures
  its residual-write address alignment in fp32 rather than assuming it
  (`saturn-pub/docs/circuit-tracer.md`, "The address alignment is measured, not assumed"). The
  circuit-tracer first run in §4 is a second instance. ASSERTED: a measured alignment check and a
  fail-closed family gate are what separate a usable harness from one that is confidently wrong.

## 7. Planned demonstrations

Four demonstrations are planned and **not run** (ASSERTED). For each, the status against the
release is stated.

1. **An outside user reproduces a result from a checkpoint.** An independent party installs the
   release, takes a checkpoint the author saved, rehydrates it in a fresh process with path
   verification, and recovers the recorded continuation — closing the "no external user" gap of
   §6. *0.3.1 can run it in both forms:* `run.dump(PATH)` or `Debugger.checkpoint` writes the
   state, and `Debugger.run_from(PATH, verify=True)` or `start from=PATH verify=true` rehydrates
   and replays it; `export NAME to=DIR` writes the checkpoint with its recipe and records as one
   directory, and `start from=DIR verify=true` imports it into the outside user's project (§2.4).
   The missing piece is the outside user. *Not run.*
2. **An equal-semantics cost win.** A measured latency or memory win under identical output
   semantics (bit-for-bit logits or RGB), against a dense baseline, as opposed to the working-set
   result that changes the eligible history. *0.3.1 has no feature aimed at this.*
   The shared-ancestry and CUDA-VMM constructions it would build on are research code outside the
   release (Appendix A, rows 1 and 3). The nearest released measurement is saturn-pub's streamed
   residency, which keeps logits bitwise equal and lowers peak VRAM but is slower (§3.3), and
   mdb's `Run` cannot use it. *Not run.*
3. **An end-to-end pipeline across families.** One experiment that chains a diffusion scene
   compiled from a sealed source, an SSM state forked and replayed, and a transformer K/V band
   transplanted, under one durable session. *Needs a feature that does not exist.* mdb has no
   Mamba or diffusion port program, and a saturn-pub `Session` owns one adapter
   (`saturn-pub/docs/architecture.md`, "Primary concepts"), so the three stages would be three
   sessions, which is not this demonstration. *Not run.*
4. **Gemma-2 as a supported mdb family.** Port stepping on Gemma-2-2B with a no-op edit check,
   checkpoint/restore bit-equality and native-consumer comparisons, before Gemma-2 is listed as
   supported. *Needs a feature that does not exist:* neither 0.3.1 nor main has a gemma2 port
   program. saturn-pub's decoder adapter already steps Gemma-2-2B (16/16 greedy exact,
   fresh-process replay exact in the §4 validation), which is the session layer, not the port
   debugger. *Not run.*

## 8. Availability

Both packages are in the public repository github.com/JHollenb/saturn-pub, licensed Apache-2.0
(`saturn-pub/LICENSE`; `saturn-pub/pyproject.toml`). The release is the tag `mdb-v0.3.1`;
the branch `release/mdb-0.3` follows the 0.3 series and `main` is development
(`0.3.2.dev0`) (`saturn-pub/packages/mdb/docs/RELEASING.md`). Two changes in 0.3.1 break callers
of 0.3.0: the `checkpoint` op result's `durable.blobs` is renamed `durable.edit_blobs`, and records
that carry the SiLU rounding bound get new ids for the same inputs because the bound gained
absolute terms; records written by 0.3.0 are not rewritten (`saturn-pub/packages/mdb/CHANGELOG.md`,
0.3.1, "Changed (breaking)"). Neither package is on PyPI, so pip must be given both, from the same
ref (`saturn-pub/packages/mdb/docs/INSTALL.md`):

```bash
pip install "saturn-pub @ git+https://github.com/JHollenb/saturn-pub@mdb-v0.3.1" \
  "mdb-runtime[autoregressive] @ git+https://github.com/JHollenb/saturn-pub@mdb-v0.3.1#subdirectory=packages/mdb"
mdb version                                   # 0.3.1
mdb engine tiny:qwen2 --tokens "1 5 9 3"      # REPL on a random tiny model, CPU, no download
```

From a checkout of the tag, `pip install . "./packages/mdb[autoregressive]"` installs both.
saturn-pub's own extras are `.[ar]`, `.[diffusion]`, `.[train]` and `.[interop]`; mdb's include
`autoregressive`, `serve` (web viewer) and `interop` (TransformerLens and nnsight)
(`saturn-pub/pyproject.toml`; `saturn-pub/packages/mdb/pyproject.toml`). Python 3.10 or newer;
the two test suites run separately on Python 3.10 and 3.12 (`saturn-pub/docs/monorepo.md`). Model
weights and local result archives are not bundled.

The research repository is github.com/JHollenb/saturn-lab. It holds the `mdb-lanes` plug-in, the
evidence tools, the experiment recipes and results cited here, and is not a supported library.

## Appendix A. Earlier measurements on research code (not part of the release)

These rows were measured in September 2026 on research code that predates the split: lab
experiments in the private workspace (`saturn/`) and the lane-era runtime now in saturn-lab's
`mdb-lanes`. None of the mechanisms below ships in mdb 0.3.1 or saturn-pub 0.4.4. Each row is
MEASURED at the cited file; for rows 1–5 and 7 the FINDINGS summaries were checked and the raw
`report.json` files are archived off this machine.

| # | Demonstration | Model / family | n or scope | Headline number | File |
|---|---|---|---|---|---|
| 1 | Shared causal K/V ancestry, private futures | Qwen2.5 (24 decoder layers), virtual lane | 63-row common ancestor + two 14-row private tails; 8 generated steps | Raw committed K/V 1,118,208 vs 1,892,352 bytes = **40.91%** reduction; **8/8** tokens match the HF comparator (max logit diff 0.34375) | `saturn/experiments/2026-09-25-causal-context-vm-end-to-end/FINDINGS.md` |
| 2 | Durable residency, eviction, rollback, restart | Qwen2.5 | two resident sessions | two sessions within **1,314,816 bytes** K/V capacity, **2** LRU evictions; reload kept the cut fingerprint; **deleted the source store and reopened in a fresh process with identical next logits** | `saturn/experiments/2026-09-29-causal-context-vm-integration/FINDINGS.md` |
| 3 | CUDA virtual-memory aliasing of a shared prefix | Qwen K/V, RTX 4080 | two branches, shared physical prefix handles | both branches' attention outputs **bit-identical** to flat tensors; physical K/V **32 MiB -> 24 MiB** | `saturn/experiments/2026-09-25-virtual-context-three-closures/FINDINGS.md` |
| 4 | Routed working-set decode throughput | Qwen2.5, MPS | 17 fresh-process cells; batch-4 case mounts 128 of 32,768 rows | **16/17** keep dense top-1; batch 4: cache **1.5 GiB -> 6 MiB**, **63.99 -> 119.04 tok/s = 1.859x** | `saturn/experiments/2026-09-26-primary-routed-working-set/FINDINGS.md` |
| 5 | Small active read over a large backing archive | frozen Qwen | 2,048 fact pages; K/V in CPU | archive represents **59,356 tokens** (exceeds the 32,768-position window); selected pages answer **4/4** held questions; wrong pages **0/4** | `saturn/experiments/2026-09-24-spectral-virtual-context/FINDINGS.md` |
| 6 | Scene compiler, cross-family RGB parity | 5 diffusion families, 7 specimens | sealed source installed into a common recipient | **21/21** recorded native RGB endpoints reproduced (exact replay reproduces native mistakes too) | `research/demos/artifacts/scene-generator/artifacts/reports/cross-model-replication.json` |
| 7 | SSM fork and staged replay | Mamba-130M | no-op/uninstall/fork/replay battery | fork **bit-exact**; staged native replay max error **~2.2x10^-4** with matching argmax; clock reconstruction within ~2.8x10^-5 | `saturn/experiments/2026-09-30-mvm-mamba-cot/FINDINGS.md` |

The four efficiency results (rows 1, 3, 4, 5) have different causes — sharing removes duplicate
ancestry, hardware VMM changes the backing allocation, working-set selection reduces the rows
eligible for attention, paging changes residency — and are not additive into one serving claim
(ASSERTED).

The lane-era runtime's qualification records are in `saturn-lab/docs/QUALIFICATION.md` (MEASURED
there): a Qwen retained-cut audit in which **1,158** committed cuts agree with expected token and
logit bytes; Mamba memory and recovery with **147 evictions and 245 hydrations** and exact private
suffixes after source removal; FLUX (Klein 4B) and SDXL assays with six exact native comparisons
each. Native and virtual Qwen lanes matched on 0 of 96 logit digests: cuts from different
numerical lanes cannot be exchanged without conversion. These qualify `mdb-lanes`, not mdb 0.3.1.

## Changelog

- **2026-11-30 (mdb 0.3.1).** Describes the release at tag `mdb-v0.3.1`. §2.3 adds `whatif
  donors=` and `compare`/`sweep path=true`; §2.4 replaces "export not built yet" with the 0.3.1
  export/import bundles and the project checkpoint listing; §3.1 reports the self-check run on the
  tagged commit (one run) in place of the 2026-11-13 log; §4 states that the circuit-tracer
  adapter validation ran in fp32 on CPU and the residency check in fp32 on CUDA; §7 demonstration
  1 needs no unreleased feature; §8 gives the 0.3.1 install refs and the two breaking changes.
- **2026-11-29 (rewrite to mdb 0.3.0).** Rewritten to describe the release at tag `mdb-v0.3.0`.
  mdb is now described as the port-level debugger it is (Qwen2/Qwen3/Llama/Mistral, batch one,
  resident), with saturn-pub as the session layer it depends on, and the research code as a
  separate repository (saturn-lab). Removed as release features: managed branch residency with
  eviction and hydration, `mdb verify`/`resume`, the evidence tools, the Mamba/FLUX/SDXL debugger
  lanes and the training version-control forest. The seven runtime demonstrations and the
  lane-era qualification records moved to Appendix A, labelled as research code. Dropped: the
  saturn-pub 0.4.0 test count (no archived log), the evidence-plane statistics (no raw output
  located), the Future Forest reindex, the claims-registry check command (it no longer exists in
  saturn-pub) and the notes on trusted in-process code. Fixed the circuit-tracer adapter delta from
  4.5x10^-5 to the recorded 1.6x10^-5 and its paths. Added §3 measurements on the released engine
  and adapters, and a fourth planned demonstration (Gemma-2) with the release status of all four.
- **2026-10-05 (consistency pass).** The circuit-tracer flagship paragraph now reports the corrected rerun (13/1000 necessary, agreement 0.846, −2x steer 45/50, zero-ablation 15/50) in place of the withdrawn first-run numbers, and names the first run as a verification episode; the InterpBench summary in Section 4 now quotes that paper's real-generator primary numbers.
- **2026-10-05 (verification pass).** The causal-mask defect in Section 6 cited to its record (time-circuit-scaffold Limitations; the 2026-10-01 routing re-run); every Section 3 and Section 4 headline spot-checked against its source file.
- **2026-10-05.** First draft.

## References

- nnsight / NDIF — 2407.14561.
- pyvene — 2403.07809.
- Patchscopes — 2401.06102.
- SelfIE — 2403.10949.
- TransformerLens — (software; no arXiv ID cited here).
- circuit-tracer — (software; no arXiv ID cited here).
- vLLM — 2309.06180; SGLang RadixAttention — (software); vAttention — 2405.04437.
- Prompt Cache — 2311.04934; CacheBlend — 2405.16444.
- Cartridges — 2506.06266.
- Models take notes at prefill (KV editing) — 2606.17107.
- Git-Theta — 2306.04529.
- Task vectors — 2310.15916; Function vectors — 2310.15213.
- Prompt-to-Prompt — 2208.01626.
- DifFRACT — 2606.15796.
- First users: [Time-Formed Circuits: Formation, Commitment, and Causal Use](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/time-formed-circuits/paper.md);
  [Single-Site Tests Miss Distributed Stores](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/pointwise-instruments-miss-distributed-circuits/paper.md);
  [Score Multi-Turn Interventions Against the Pass-Indexed Native, Not a Fixed Parent](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/pass-indexed-baseline/paper.md);
  [One Grokked Circuit Is Not a Certificate: Auditing Three Interpretability Instruments Against 86 Known Circuits](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/instrument-audit-interpbench/paper.md);
  circuit-tracer arbitration `saturn-lab/experiments/circuit_tracer/summary.json` and
  `saturn-pub/docs/circuit-tracer.md`.
