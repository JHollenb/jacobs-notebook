# Two layered media with identical diffraction and 100% versus 3.05% transmission

## Summary

First-Born (kinematic) diffraction measures only the autocorrelation of the dielectric contrast. We built two one-dimensional stacks of 109 layers with identical contrast autocorrelation, so their first-Born intensities agree at every scattering wavevector. At normal incidence and the design wavelength, exact rational arithmetic gives power transmissions $T_B=1$ and $T_A=2048/67073=3.05\%$. Stack B stays perfectly transmitting through any sequence of air gaps between copies. For copies of stack A separated by random gaps quantized to $M$ levels, $-\log T$ grows by $3.4852$ to $3.4920$ per block when $M=109$, and by $3.48892$ when $M=109^2$. Two copies of A with a tuned air gap transmit $99.9933\%$ when the gap is set by two base-109 digits. The transmissions and bounds are **exact**. The ensemble means and detuning panels are **simulation** (Monte Carlo and floating-point transfer matrices).

## Question

Can two dielectric media that are indistinguishable to first-Born diffraction differ maximally in an exact Maxwell observable? How does that difference behave when blocks are concatenated with random or tuned spacers?

## Setup

- **Layers.** Each layer has width $d$. A slot is either air ($n=1$) or occupied ($n=2$). Each stack is one block of 109 slots, numbered $0,\dots,108$, between air half-spaces. Materials are lossless and nondispersive.
- **Occupied slots.** Let $U=\{0,1,12\}$ and $V=\{0,5,15,32\}$. Stack A occupies $A=U+V$ and stack B occupies $B=U-V+32$. Each has 12 distinct sites: $A=\{0,1,5,6,12,15,16,17,27,32,33,44\}$ and $B=\{0,1,12,17,18,27,28,29,32,33,39,44\}$. Their array factors are $F_U(q)F_V(q)$ and $e^{32iqd}F_U(q)\overline{F_V(q)}$, which have equal modulus. Equivalently, the two sets have the same multiset of oriented differences (checked over the integers). The sets are *homometric*, so their first-Born intensities agree at every real wavevector.
- **Wave.** At normal incidence with vacuum wavenumber $k_0$, each layer acts on $(E,\,E'/k_0)$ through
$$M_n=\begin{pmatrix}\cos(nk_0d)&\sin(nk_0d)/n\\-n\sin(nk_0d)&\cos(nk_0d)\end{pmatrix}.$$
The design point is $k_0d=\pi/4$. There, $\sqrt2M_1$ and $2M_2$ are integer matrices.
- **Gap ensemble.** Copies of a block are separated by air gaps of width $\ell=(\lambda/2)\,j/M$, with $j$ uniform in $\{0,\dots,M-1\}$ and $M=109^e$. The gap multiplies the round-trip reflection by the phase $e^{2\pi ij/M}$. The same gaps are used for both media, so the concatenated structures remain homometric.
- **Fabry–Pérot pair.** Two copies of A are separated by a tuned air gap. $\delta$ is the round-trip phase offset from resonance.

## Method

1. **Exact transfer.** Multiply the 109 integer layer matrices in rational arithmetic (`fractions.Fraction`). The power transmission between air half-spaces is $T=4/[(a+d)^2+(b-c)^2]$ for the unit-determinant transfer matrix $\begin{pmatrix}a&b\\c&d\end{pmatrix}$.
2. **Gap bound.** Appending an A block changes $-\log T$ by $-\log T_A+2\log|1-z\zeta_M^j|$, where $|z|\le r=255/\sqrt{67073}$ is bounded by the block's reflection amplitude. Averaging over $j$ and using $\prod_j(1-z\zeta_M^j)=1-z^M$ bounds the conditional mean increment by $-\log T_A+\tfrac2M\log(1\mp r^M)$. The bound holds conditionally on the whole previously assembled chain.
3. **Monte Carlo.** For $M=109$ and $109^2$, 4,096 trials (seed 109) at 1, 2, 4, 8 and 12 blocks, propagated with the scattering-matrix composition rule.
4. **Resonance.** Two lossless symmetric blocks give $T_{\rm pair}(\delta)=T_A^2/[T_A^2+4(1-T_A)\sin^2(\delta/2)]$. The gap is chosen as the nearest base-109 fraction of a half wavelength with 1, 2 or 3 digits, so $|\delta|\le\pi/109^e$. Each result is compared with a direct product of the physical layer matrices.
5. **Detuning.** The fixed design is re-evaluated at fractional wavenumber offsets between $-2\%$ and $+2\%$, with fixed indices.

## Results

From `results/layered-maxwell.json` and `results/layered-resonance.json`:

| Quantity | Value | Status |
|---|---|---|
| Oriented difference multisets of A and B equal | true | exact |
| $\sqrt2M_A$ (row major) | $(1,\ 1/16;\ -16,\ 1)$ | exact |
| $\sqrt2M_B$ (row major) | $(1,\ 1;\ -1,\ 1)$ | exact |
| $T_A$ | $2048/67073=0.0305339$ | exact |
| $T_B$, and $T$ of B through every gap sequence | $1$ | exact |
| Bounds on mean $-\log T$ increment per appended A block, $M=109$ | $3.4851753$ to $3.4920249$ | exact |
| Same, $M=109^2$ (both bounds equal $-\log T_A$ in double precision) | $3.4889179$ | exact |
| Mean $\log T$, 12 A blocks, $M=109$ (± Monte Carlo s.e.) | $-41.907\pm0.089$ | simulation |
| Mean $\log T$, 12 A blocks, $M=109^2$ | $-41.852\pm0.090$ | simulation |
| Single block at $-0.5\%$ wavenumber: $T_A$, $T_B$ | $3.53\%$, $99.07\%$ | simulation |
| Single block at $+0.5\%$: $T_A$, $T_B$ | $2.75\%$, $98.59\%$ | simulation |
| A pair, continuous resonance / antiresonance | $1.0000$ / $0.0240\%$ | exact formula, matrix check |
| A pair, gap digit $(4)$ | $76.524\%$ | exact formula, matrix check |
| A pair, gap digits $(4,32)$ | $99.9933\%$ | exact formula, matrix check |
| A pair, gap digits $(4,32,52)$ | $99.99999984\%$ | exact formula, matrix check |
| Guaranteed pair power for any resonance phase, 1 / 2 / 3 digits | $53.66\%$ / $99.9927\%$ / $99.99999939\%$ | exact |
| Two-digit pair at $-0.1\%$ / $+0.1\%$ wavenumber | $4.77\%$ / $4.37\%$ | simulation |

The formula and matrix powers for the pair agree to at least $4\times10^{-13}$ in every row. At 2, 4 and 8 blocks the Monte Carlo means lie within about 1.1 standard errors of the bound intervals. The 12-block value for $M=109$ sits $0.006$ below its interval, well inside one standard error.

## What it does and doesn't show

- **Shown:** first-Born diffraction cannot distinguish A from B, but exact normal-incidence transmission at the design wavelength separates them as completely as a lossless 1D system allows. The separation persists under random spacers: B stays at 1, while A decays exponentially in geometric mean at a rate bounded analytically.
- **Narrowband.** The 100% versus 3.05% contrast is exact only at $k_0d=\pi/4$. A $\pm0.5\%$ detuning moves the values to the table entries, and the tuned two-digit pair falls to about 4–5% at $\pm0.1\%$.
- **Idealizations.** Normal incidence, lossless nondispersive layers and perfectly flat interfaces. The ensemble statement concerns the geometric mean $\langle\log T\rangle$, not the arithmetic mean.
- **Role of 109.** The value 109 is a design choice for the block length and the gap quantization, not a physical constant. The gap bound holds for any $M$, and its correction falls as $r^M$.
- **Not included.** The source directory also contains three-dimensional vector-scattering and directional Bloch-band extensions. They are not reproduced here.

## Reproduce

```bash
cd src
python3 -B layered_maxwell.py --output layered-maxwell.json
python3 -B layered_resonance.py --output layered-resonance.json
```

Dependencies: Python 3 standard library only. Runtime: under 1 s each. Both were rerun for this note, and both outputs were byte-identical to the files in `results/`.

## References

1. U. Grimm, M. Baake, "Homometric point sets and inverse problems," Z. Kristallogr. 223, 777 (2008), arXiv:0808.0094.
2. M. V. Berry, S. Klein, "Transparent mirrors: rays, waves and localization," Eur. J. Phys. 18, 222 (1997), doi:10.1088/0143-0807/18/3/017.
3. M. Born, E. Wolf, *Principles of Optics*, 7th ed., Cambridge University Press (1999), §1.6 (stratified media and characteristic matrices).
