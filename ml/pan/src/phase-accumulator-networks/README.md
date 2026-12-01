# Code for "Phase Accumulator Networks"

These files are reference copies from the PAN research library, taken as of 2026-12-01. They are not a complete runnable package:

- the experiment registry (`experiments.py`, 314 KB), `grid_sweep.py`, `hooks.py`, `reporting.py` and `plots.py` were not copied;
- the imports assume the original package name, `pan`.

| Path | Contents |
|---|---|
| `pan/models/pan.py` | The PAN model: phase encoder, mixing layer, cosine gate and decoder. |
| `pan/models/transformer.py` | The one-layer transformer baseline, sized like Nanda et al.'s model. |
| `pan/models/quantize.py` | The SIFP-16 phase quantizer. |
| `pan/config.py`, `pan/data.py`, `pan/trainer.py`, `pan/analysis.py`, `pan/decoder_analysis.py` | Run configuration, modular-arithmetic datasets, the training loop, ablations, and the clock-basis decoder analysis. |
| `experiments/*.yaml` | The run specifications behind each table in the paper. |
| `summarize_local_results.py` | The only code written for this paper. It aggregates the copied CSVs into `results/phase-accumulator-networks/summary.json` and draws the two new figures. It trains nothing. |
