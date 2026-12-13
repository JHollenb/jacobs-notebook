# An infrared-first Dyson search, checked across catalogs

**WISE J125822.90+272519.4 is bright in the mid-infrared and has a nearby LOFAR radio source and a faint optical counterpart in Legacy Surveys DR10.** Those measurements favor a dust-obscured galaxy and illustrate how radio and optical follow-up can improve an infrared-selected search. [Checked catalog results](results/catalog-check.json)

## Why start in infrared?

A fully enshrouded star could be faint at visible wavelengths while radiating waste heat in the infrared. Requiring a Gaia match would exclude such an object wherever it falls below Gaia’s catalog limit. Hot dust-obscured galaxies can have similarly red colors. We use one AllWISE source near the north Galactic pole to show how catalog follow-up can constrain that ambiguity. [Dyson’s 1960 proposal](https://www.science.org/doi/10.1126/science.131.3414.1667) · [WISE discovery of hot dust-obscured galaxies](https://arxiv.org/abs/1208.5517)

## What the public data show

| Measurement | Catalog result |
| --- | --- |
| **AllWISE infrared** | Signal-to-noise of **15.3** at 12 μm and **10.9** at 22 μm, with detections at 3.4 and 4.6 μm as well. The published WISE Hot DOG color cuts accept this source through both branches. [AllWISE row](https://irsa.ipac.caltech.edu/SCS?table=allwise_p3as_psd&RA=194.59544&DEC=27.42208&SR=0.001) · [Hot DOG color cuts](https://arxiv.org/pdf/1208.5517#page=3) |
| **LOFAR radio** | LoTSS DR2 lists **ILTJ125822.95+272519.6** at **1.88 ± 0.18 mJy** at 144 MHz, **0.61″** from the WISE centroid. Its value-added catalog identifies a faint optical counterpart. [LoTSS catalog row](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J%2FA%2BA%2F678%2FA151%2Fcatalog&-c=194.5954404+27.4220753&-c.rs=8&-out.max=10&-out.all=1) |
| **Legacy Surveys optical** | In DR10 brick `1944p275`, object `5976` lies **0.07″** from the LoTSS optical position and **1.37″** from the WISE centroid. It has **r = 23.77 AB** at signal-to-noise **6.4**. [Optical field](https://www.legacysurvey.org/viewer?ra=194.59552633&dec=27.42244825&layer=ls-dr10&zoom=17) · [DR10 Tractor file](https://portal.nersc.gov/cfs/cosmo/data/legacysurvey/dr10/south/tractor/194/tractor-1944p275.fits) |

The W1–W4 Vega color is **10.286 mag**. Applying the separate zero point for each band gives approximately **10.0 mJy** at 22 μm and **0.0285 mJy** at 3.4 μm, a flux-density ratio of about **350×**. These are nominal flux densities before source-specific color corrections. [WISE photometric calibration](https://irsa.ipac.caltech.edu/data/WISE/docs/release/All-Sky/expsup/sec4_4h.html)

The positions and colors make a dusty galaxy a strong working explanation. The broad WISE beam leaves room for blends. LoTSS supplies a low-quality photometric redshift estimate, and an 8″ search centered on the optical counterpart returned no DESI DR1 spectroscopy. The precise classification and redshift remain open. [LoTSS quality flags](https://lofar-surveys.org/public/DR2/catalogues/README-v1.1.md) · [DESI DR1 cone search](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=V%2F161%2Fzcatdr1&-c=194.5955263319467+27.42244825309127&-c.rs=8)

## How to improve the search

1. **Keep the infrared-first selection.** Use Gaia and deeper optical catalogs as follow-up. Share the query, coordinates, calibrated flux densities, detection limits, and quality flags for every candidate.
2. **Check associations at each survey’s resolution.** Match using positions and uncertainties. Inspect possible blends with point-spread-function fits to the images, and use shifted positions to estimate how often chance matches occur.
3. **Measure what the pipeline recovers.** Inject simulated waste-heat sources into the same images and run confirmed Hot DOGs through the same selection. Use spectroscopy to follow up candidates whose colors remain ambiguous. In Project Hephaistos, JWST follow-up traced the infrared excesses of two candidates to background galaxies. [Hephaistos follow-up](https://arxiv.org/abs/2607.09460)

This is the distinction between detecting a source and identifying its cause. In the notebook’s black-hole echo simulation, adding phase exposed a signal the power readout missed, and an exterior circuit could still imitate it. Here, starting in infrared makes the source available for study, and radio and deeper optical data constrain its origin. [Hidden-information framework](../../../math/hidden-information/mathematics-of-hidden-information.md) · [Horizon reflectometry experiment](../horizon-reflectometry-109-beam/README.md)

## What N measurements buy

With $N$ independent, equally sensitive blocks, the flux uncertainty falls by $1/\sqrt N$ and the ideal depth gains $1.25\log_{10}N$ magnitudes. Four blocks gain **0.75 mag**, and sixteen gain **1.51 mag**. Better positions can also reduce chance catalog matches. Resolving a blend or distinguishing a cool nearby source from a redshifted hot one can require a measurement that separates their predictions. The proof works through these rates, the assumptions behind them, and how many injections would measure the gain from removing the Gaia requirement. [Proof and planning numbers](measurement-gains.md)

## Reproduce the catalog check

From this folder, run the following command with uv. The script downloads the public catalog rows and one approximately 16 MB DR10 Tractor file, computes the angular separations and photometry conversions, and prints JSON. [uv documentation](https://docs.astral.sh/uv/) · [Source](src/check_catalogs.py) · [Recorded output](results/catalog-check.json)

```sh
uv run src/check_catalogs.py > /tmp/infrared-first-catalog-check.json
```
