# Prereg: single-site sweep and all-step route arms on one FLUX.2 specimen and one seed (queue item B3)

Written 2026-11-30, before any model run for this item. Nothing below was changed after a result was seen. The only job run before writing this was a CPU environment probe (`job-975e34f2a0c1`, package versions and model-directory listing; no model loaded).

## Why this run

§4.1, the abstract and §5 case 1 put three numbers side by side:

> "ablating any one of four route components at any one denoising step leaves at least 22% of an identity transition intact, while ablating the same four components at every step leaves 0.13% and inserting them carries 91%, on held-out seeds."

The archived receipts behind these numbers come from two different runs:

| number | receipt | seed | prompt pair (source → target) |
|---|---|---|---|
| 22.2% (single-site floor) | `native-object-mediation.json`, min `donor_progress` over the 16 necessity cells | 7217 | "a photorealistic red fox sitting in fresh snow at dawn, soft red light" → "a photorealistic red cat sitting in fresh snow at dawn, soft red light" |
| 0.13% / 91.1% (all-step) | `circuit-panel-ledger.json`, row `identity_cat_fox` | 31337 (60660 gives −0.13% / 92.2%) | "a photorealistic black cat sitting in fresh snow at dawn, soft blue light" → "a photorealistic red fox sitting in fresh snow at dawn, soft blue light" |

So the two sides differ in seed, prompt pair and direction, not only in seed. This run measures all of them on one specimen and one seed.

## Specimen (fixed)

- Model: FLUX.2 Klein 4B, revision `e7b7dc27f91deacad38e78976d1f2b499d76a294`, BF16, 256×256, 4 steps, guidance 1.0, text-only, `max_sequence_length` 512.
- Prompt pair: the circuit-panel row `identity_cat_fox`, so the all-step arms can be checked against the archived receipt.
  - source S: "a photorealistic black cat sitting in fresh snow at dawn, soft blue light"
  - target T: "a photorealistic red fox sitting in fresh snow at dawn, soft blue light"
- Seed: **31337**. Initial noise is `torch.randn((1, 128, 16, 16), generator=CPU generator seeded 31337, dtype=float32)`, the same construction as both archived workers. Seed 31337 is one of the two held-out seeds that were not used to choose the sites. One seed only; no other seed will be run for this item.

## Sites and intervention (fixed)

- Route sites: the text-stream rows of the outputs of `joint.2`, `joint.3`, `joint.4` and `single.0`. In debugger terms, the `text` slot at boundaries `diffusion-step:s/after:joint.2`, `…/after:joint.3`, `…/after:joint.4`, `…/after:single.0`, for steps s = 0..3: 16 cells.
- An intervention at cell (site, s) replaces the `text` slot at that boundary with the other clean run's `text` at the same boundary, then lets the model run unchanged to the end. Donor values come from the two clean runs, as in both archived workers. This is the archived workers' definition of "ablate" (patch from the source run) and "insert" (patch from the target run).

## Arms (fixed)

| arm | base run | replaced cells | value | count |
|---|---|---|---|---|
| A1 single-site necessity | T | one cell | remaining | 16 |
| A2 single-site sufficiency | S | one cell | carried | 16 |
| A3 all-step ablate | T | all 16 cells | remaining | 1 |
| A4 all-step insert | S | all 16 cells | carried | 1 |

## Metric (the paper's definition, fixed)

The paper: "Effects are the fraction of the source-to-target transition remaining (necessity) or carried (sufficiency), measured on the rendered image." Both archived workers compute it as

    progress(x) = 1 − MAD(x, T_img) / (MAD(S_img, T_img) + 1e-8)

where MAD is the mean absolute difference over all 256×256×3 RGB values (0–255, as float) of the decoded images, S_img and T_img are the clean source and target renders. For a necessity arm (base run T) progress is the fraction remaining; for a sufficiency arm (base run S) it is the fraction carried.

Reported numbers:
- F = min over the 16 A1 cells (the single-site floor; the paper's 22.2% is this statistic);
- Smax = max over the 16 A2 cells;
- A = progress of A3 (the paper's 0.13%);
- I = progress of A4 (the paper's 91.1%);
- all 32 cell values, MAD(S_img, T_img), and every image's pixel sha256.

## Gates (all must pass, else the run is void and nothing is interpreted)

- G1 stepped = native: the two clean runs through the debugger's block-by-block adapter give per-step latents byte-identical to the ordinary diffusers forward on the same inputs.
- G2 exact no-op: replacing all 16 cells of T (and of S) with their own clean values gives a final latent byte-identical to the clean run.
- G3 debugger path: A3, A4, A1 at `joint.2@0` and A2 at `joint.2@0` are run a second time through the debugger's session API (fork from a captured cut, `Act.replace` on `text`, continue) and must give final latents byte-identical to the block driver.
- G4 cut resume: a session forked from a captured cut at step 2 and run to the end gives T's final latent byte-for-byte.

## Port check against the archive (reported, does not gate)

The archived seed-31337 values are A = 0.001333, I = 0.911229, MAD(S_img, T_img) = 41.6456. Differences up to 0.02 in A or I are expected from library versions (the archived workers used an older checkpoint-replay runtime; the sweep's receipt records transformers 5.14.1, and the job environment here has 5.13.1). A larger difference is reported as a port discrepancy.

## What would change the paper (fixed before the run)

- **Pattern holds on one specimen and seed:** F ≥ 0.20, A ≤ 0.05 and I ≥ 0.80. The abstract, §4.1 and §5 case 1 can then quote F, A and I from the same specimen and seed (seed 31337 is held out). "At least 22%" becomes F. The 22.2% at seed 7217 is kept only as a second specimen with its own prompt pair stated.
- **Pattern holds, floor lower:** 0.05 < F < 0.20, with A ≤ 0.05 and I ≥ 0.80. The direction of the result stands, but "at least 22%" is replaced by F, and "no component is necessary" is softened to "no single cell removes more than (1 − F) of the transition".
- **A single cell is necessary:** F ≤ 0.05. On a held-out seed some single cell removes the transition. Then §4.1, the abstract and §5 case 1 (the "misreport" verdict for the single-site sweep) must be revised.
- **All-step arms do not reproduce:** A > 0.05 or I < 0.80. The all-step numbers are not confirmed on this port. The run then does not replace any number, and the discrepancy is reported.
- **Single-site sufficiency:** if Smax ≥ 0.50, the sentence "inserting any one of them at one step leaves the fox a fox" must be revised (by the pixel metric, one cell then carries half the transition or more).

## Not decided by this run

- Whether a pixel-MAD progress value corresponds to the animal's identity. §4.6 of the paper already says progress measures reproduction of the target image, not identity. The rendered images are returned in a contact sheet; any visual reading of them is reported separately and labelled as such.
- Other seeds, other prompt pairs, other sites.
