# PhaseLock streaming sessions and control audit — 29 September 2026

Both pinned Qwen models completed 100,000 incoming tokens under both phase laws,
with measurements at the exact 32,768-token prefix. The control audit found a
comparison-design limitation: the float64 control shares the immutable ring
cache and query-side phase folding with the integer arm. It disables only the
integer PhaseLock phase law. Calling it “non-PhaseLock” without that qualification
was misleading. This comparison isolates integer phase arithmetic; it does not
compare the complete PhaseLock architecture against unmodified Hugging Face
inference.

The control did not accidentally receive integer phases. The worker selects
`spf32` for `ring_integer` and `fp64` for `ring_float64`. The latter stores no
quantized frequencies and evaluates `cos(position * inv_freq)` and
`sin(position * inv_freq)` in float64, before conversion for FP32 rotation and
BF16 storage. CPU checks using the sealed class definitions succeeded with all
integer phase functions replaced by functions that raise an error. The integer
branch invoked those functions, and its phase values differed. These checks
used representative Qwen frequencies for both head widths and dummy caches;
they did not reload or rerun either real model. The shared contract field
`phase_width_bits: 32` describes the integer configuration; the float64 branch
does not read it. Historical artifacts remain unchanged.

For each job, the declared, scheduler-sealed, agent-executed, and collected
payload archive hashes match. Every experiment source hash in the result also
matches the sealed archive and the unpacked source still present on the GPU host.
mrun executed the declared `worker.py --model … --out …` command in that job's
payload directory, without `--smoke`. The worker puts its local vendor directory
first on the import path. The attention kernel consumes already-rotated queries
and stored keys; it does not select or compute a phase law. The inspected mrun
executor manages payload extraction, placement, resource limits and process
launch rather than model phase computation. Its planner environment fields are
not used to choose the worker's arm. No evidence of an integer-phase substitution
was found. Dynamic SPF call counters were not recorded during the historical
full jobs; that limit is explicit in the machine-readable audit.

Each arm allocates fresh cache storage and begins at token index -1. The sealed
checkpoint contracts include the arm name, and resume requires a matching
contract. Neither arm resumes the other's cut. The saved full logits, KV payload
hashes, and raw NLL files differ between arms. At 32k each arm replaces its Python
process image with `execv`, reloads the pinned model, restores its own cut, and
reproduces the next full logit tensor bit for bit. `execv` preserves the PID; the
fresh Python/CUDA image is the restart seam being tested.

The high accuracy beyond 32k is possible because **100k is elapsed stream length,
while the active cache contains four sinks and 1,024 recent tokens**. Both model
configs declare `max_position_embeddings=32768`, with default RoPE and
`rope_theta=1000000`. The experimental runner computes phases on demand at
absolute positions beyond 32k; it does not enforce that advertised position
limit. Window query/key relative distances remain small, and the query phase
used for sinks is folded separately. There is therefore no mathematical cliff
at token 32,769 in this runner. This behavior is consistent with
[StreamingLLM's finite-cache continuation mechanism](https://github.com/mit-han-lab/streaming-llm#faq),
which already demonstrated streams of millions of tokens without expanding the
resident context window. Our float64 implementation is an experimental ring
control, not a direct execution of the upstream StreamingLLM code.

Retained-fact results use the full-vocabulary next-token winner. The 100k column
is cumulative; the late column contains only the 18 retained probes near the
end of the session.

| Model | Phase law under shared ring | At 32,768 | At 100,000 | Late probes |
|---|---|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | Integer PhaseLock | 35/36 | 53/54 | 18/18 |
| Qwen2.5-0.5B-Instruct | Float64 | 35/36 | 53/54 | 18/18 |
| Qwen2.5-1.5B-Instruct | Integer PhaseLock | 33/36 | 50/54 | 17/18 |
| Qwen2.5-1.5B-Instruct | Float64 | 34/36 | 51/54 | 17/18 |

The retained facts were 45–952 tokens old, not tens of thousands of tokens old.
Evicted-fact accuracy at 100k was 1/18 for both 0.5B arms and 4/18 for both 1.5B
arms. The source value was outside the resident cache on those evicted probes;
an occasional correct answer does not establish memory after eviction. There
was one retained probe on 1.5B that float64 answered correctly and integer
answered incorrectly. Both phases missed the same late 1.5B probe. This is a
counter-trend to any claim of uniformly superior integer recall.

Both phase laws preserved recent recall near the end of these sessions. Their
post-fill top-1 agreement was 99.84% on 0.5B and 99.96% on 1.5B. The paired mean
NLL difference, integer minus float64, was -0.0003222 and -0.0000531 respectively.
These small signed effects slightly favor integer average NLL while the 1.5B
recall count slightly favors float64. A single synthetic schedule provides no
general superiority claim. Per-token paired curves and
all derived observations preserve the heterogeneous differences.
The middle of the stream contains repetitive filler without probes; its very
low loss is a property of the input. Falling cumulative perplexity is not
evidence that longer conversation improves model quality.

All four arms consumed 100,000 main-stream tokens, performed 98,972 evictions,
and reported zero surviving-key bytes rewritten. All four 32k restart seams
reproduced logits exactly. The eight generated two-turn episodes—two horizons
times two phases times two models—consumed their own generated animal choice
and recalled it correctly, with exact rollback to the parent state. Each episode
generated only four tokens including stop tokens. The main stream was
teacher-forced: fixed scripted answers entered the common future history. It
was not a 100k autonomous agent trajectory. Across the four arms there were
400,000 main token transitions and 428 additional diagnostic forwards.

| mrun job | Model | Total elapsed | Peak RSS | Peak CUDA tree |
|---|---|---:|---:|---:|
| job-f9057bec4470 | 0.5B, both phases | 1,584.9 s | 1,688.7 MB | 1,328 MB |
| job-12f57f5a475d | 1.5B, both phases | 1,890.4 s | 2,187.5 MB | 3,362 MB |

The mrun review did identify a resource-planning issue: the 1.5B plan selected
`max_batch=64`, despite the worker performing single-token, batch-one decode.
That inflated its reservation to 11,862 MB VRAM and 17,317 MB RAM. It did not
change the actual forward geometry or phase law. The healthy job completed;
future submissions should declare the planner batch override or use the measured
envelope. The initial failed 0.5B smoke and its resource/kernel-width diagnosis
remain preserved as null evidence, alongside the two successful corrected smokes.
The experiment README (saturn/experiments/2026-09-29-phaselock-long-session/README.md, not copied) records those launch details and the required Luna review.

The paper's Hugging Face sink repair is relevant and real: its later native
integration section measures the corrected coordinate handling with zero key
rerotation. The earlier statement that native perplexity had not been measured
is stale. The public [SinkCache correction](https://huggingface.co/transformers-community/sink_cache/discussions/2)
was still an open PR when checked today. Broadly claiming that our architecture
still repeatedly rewrites keys was incorrect; this harness preserves resident
keys in both arms. StreamingLLM is also already offered by
[TensorRT-LLM](https://nvidia.github.io/TensorRT-LLM/latest/legacy/advanced/gpt-attention.html#streamingllm).
Keeping only sinks and recent tokens changes accessible history, so this mode
does not satisfy every application's need for full-context attention.

The working inference is that immutable streaming storage and correct positional
handling support continued recent-context operation beyond the advertised
horizon. At 100k, integer PhaseLock and an accurate float64 implementation both
do that. These results do not establish that integer phase arithmetic is required
to cross 32k, that the model can attend to 100k resident tokens, or that an agent
can work autonomously for weeks. PhaseLock's exact integer phase composition and
absence of accumulated key rewrite rounding remain useful mechanism properties;
their unique benefit at larger clocks, lower phase precision, or repeated
relocation requires a comparison that actually stresses those differences.

A week at 100 tokens/second is 60.48 million transitions. That elapsed clock is
compatible in principle with a bounded ring and durable restart seam, but
stable recent attention alone does not supply durable task memory, tool-state
recovery or autonomous task competence. A direct weeks-agent test should
generate its own continuation, consume tool results, checkpoint and restart,
and exercise persistence of relevant state. A stock/full-cache arm plus a
StreamingLLM-style baseline would separately answer whether the complete
architecture provides the requested continuation benefit. No additional full
model runs were launched during this audit.

Mechanics and custody are verified; the scientific interpretation is exploratory;
the weeks-duration autonomous-agent claim remains open. Saturn evidence run and
verify completed with exit code 0 and no findings for both full jobs and the
shared input archive. Raw results, cuts, row files and source seals are retained:
0.5B result,
0.5B receipt,
1.5B result,
1.5B receipt,
shared input receipt, and
paper review notes.
