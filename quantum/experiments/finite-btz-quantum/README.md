# Finite BTZ, quantum side: the horizon is a boundary fixed-point count, not an entropy

**Date of run:** 2026-11-26 · **Type:** exact character sums and enumeration · **Hardware:** one local CPU process, about 30 s

## Summary

The [classical finite BTZ run](../finite-btz-classical/README.md) found that the Weil gates of the three generator classes of $SL_2(\mathbb F_p)$ do not track the quotient's horizon. This follow-up tests whether that null was a measurement artefact. Two candidate causes were the size of the Hilbert space and the choice of entropy; others were the clock's direction, the choice of Weil representation, the unipotent class, the subgroup member, and the level ($\mathbb F_p$ versus $\mathbb Z/p^2$). The null was partly an artefact. Every entropy on $\mathbb C^{109}$ is at most $\log_2109=6.768$ bits, below $\log_2434=8.762$ bits for the 434 outer-horizon orbits. The first run also measured an across-sector entropy, which falls as the horizon grows. On the regular representation $L^2(SL_2(\mathbb F_p))$, the within-sector degeneracy obeys an exact law in the horizon count over a whole subgroup family. The same law, with $p+1$ in place of $p-1$, holds for the non-split family, which has no horizon, so it measures quotient volume, not horizon. The one exact horizon-specific structure found is geometric: the horizon function factorises into the light-cone forms of the generator's fixed points on the finite boundary $\mathbb P^1\times\mathbb P^1$. Their number (4, 2, 1 or 0) is nonzero exactly when a horizon exists. That is a count, not an entropy. The predictions were frozen in [`src/DESIGN.md`](src/DESIGN.md) before any run.

## Question

Was "the gates do not see the horizon" a real absence, or an artefact of the Hilbert space, the read-out, its direction, its polarity, the unipotent phase, the family member or the level? Does any combination give an entropy that scales with the horizon count and vanishes without a horizon?

## Setup and notation

Notation for $f$, $G$, $\kappa$, the classes and the MM convention $(\gamma,\gamma^{-1})$ is that of the [classical run](../finite-btz-classical/README.md).

- **Clocks.** $s=\operatorname{diag}(g,g^{-1})$ with $g$ a primitive root (order $p-1$; "108 clock" at 109, $g=11$). $t=\begin{pmatrix}0&-1\\1&\tau\end{pmatrix}$ of order $p+1$ ("110 clock", $\tau=6$ at 109). $u_b=\begin{pmatrix}1&b\\0&1\end{pmatrix}$, $b\in\{1,\varepsilon\}$ with $\varepsilon$ the least nonsquare ("109 clock"). Family member of order $d$: $s_d=s^{(p-1)/d}$, $t_d=t^{(p+1)/d}$. $n_{\rm eff}$ is the order of the pair modulo pairs acting trivially ($(-I,-I)$ acts trivially in MM).
- **Horizon count** $A_{\rm hor}$: the number of outer-horizon orbits ($G=0$, $f\neq0$); 434 for the full 108 clock at 109. Recorded as 0 for the non-split clock.
- **Hilbert spaces.** W: Weil representation on $\mathbb C^p$ [1] (and $W_\varepsilon$, the other Weil representation, and $W^*$). W2: two-sided $\rho(\gamma_L)\otimes\rho'(\gamma_R)$ on $\mathbb C^p\otimes\mathbb C^p$. REG: the regular representation $L^2(SL_2(\mathbb F_p))$ with the pair action, $p^3-p$ dimensions (1,294,920 at 109). Its multiplicities come from the character table and were checked against brute-force cycle counts at $p=5,7,11$. BDY: $L^2(\mathbb P^1\times\mathbb P^1)$. L2: the Weil representation on $\mathbb C[\mathbb Z/p^2]$ with lifted clocks.
- **Read-outs**, from the eigenvalue multiplicities $m(\lambda)$ of the clock on a space of dimension $D$:
  - across $=H(m/D)$, the entropy of the sector label;
  - within_inv $=\log_2m(1)$, the number of invariant states;
  - within_gen $=\log_2m(\zeta)$, for a primitive eigenvalue $\zeta$;
  - swapped $=\log_2$ of the dimension of the clock-twisted sector of the permutation orbifold [2,3];
  - half: the entropy of one side of a two-sided state.

## Method

`btzq.py` computes character tables of $SL_2(\mathbb F_p)$, verified by column orthogonality and brute force, and enumerates the quadric for the geometry. It builds dense Weil matrices up to dimension $p^2\le529$ at level two, and at $p=109$ at level one. It runs a combined grid of 1,402 cells. The grid crosses space, read-out, family member, polarity, Weil variant, unipotent class and left|right clock types: the full product at $p=13$, and every pair of factors at 109. Each cell records its own quotient's enumerated $A_{\rm hor}$. `level2_geom_check.py` enumerates the level-two quadric at $p=5,7,11$. `analyze.py` fits read-outs against $\log_2A_{\rm hor}$ and $A_{\rm hor}$, searches for exact sub-relations, and tests which read-outs separate $A_{\rm hor}=0$ cells from $A_{\rm hor}>0$ cells.

## Results

Values are read from [`results/analysis.json`](results/analysis.json), [`results/results-trimmed.json`](results/results-trimmed.json) and [`results/level2_geom_check.json`](results/level2_geom_check.json). Labels are those of the source notes. **Exact** means a closed form matched at every prime where it was run, or a one-line proof. **Measured** means a number from the run. **Not supported** means the hypothesis was tested and failed.

| Hypothesis or quantity | Value ($p=109$ unless stated) | Status |
| --- | --- | --- |
| Size ceiling on $\mathbb C^{109}$ | $\log_2109=6.768<\log_2434=8.762$ bits; gap $\log_2A_{\rm hor}-\log_2p=1.993$ at 109, tending to 2 | exact |
| Larger space alone (REG invariants) | 24,086 = all orbits, not the 434 horizon orbits | not supported (as a cure) |
| Family law on REG, split family, all 10 divisors $d\ge3$ | generic degeneracy $=A_{\rm hor}(p^2+p-1)/(2p-1)$; $c=(2p-1)/(p^2+p-1)=0.018100$; also at 107 and 113 | exact |
| REG across $+\log_2A_{\rm hor}$ | 14.516438–14.516439 (spread $2.6\times10^{-7}$) | exact |
| Same law applied to the non-split family (true $A_{\rm hor}=0$) | implies 4,687.19 ($d=5,10$), 2,130.54 ($d=11,22$), 426.11 ($d=55,110$) | measured: law is a volume law |
| Two-sided Weil invariants, 108\|108, 110\|110, 109\|109 | 111, 109, 217 (1 if the unipotent classes mismatch); unchanged by polarity at 109 | exact |
| 108 clock seeing 110 clock (W2) | 1 invariant state, product state, 0 bits entanglement | exact |
| 109-clock phase (2 classes × 2 Weil reps) | 2 spectra of one shape; none gives 324 or 11,772 | not supported |
| Light-cone factorisation $G=c\prod w^{\mathsf T}\operatorname{adj}(X)v$ | holds at $p=5,7,11,13,107,109,113$ for all 11 pair types, except 2 cells where $G\equiv0$ (110\|110³ at $p=5$, 108\|108³ at $p=7$) | exact |
| $\mathbb F_p$-rational boundary fixed pairs | 108: 4; 108\|109: 2; 109: 1; 110, 108\|110, 110\|109: 0 | exact |
| Combined grid | 1,402 cells; best global fit REG within_gen $=0.987\log_2A+5.83$ ($r^2=0.990$, 72 cells, max residual 1.03 bits) | measured |
| Horizon specificity | of 56 (space, $p$, read-out) combinations, only BDY swapped (at 13 and 109) separates $A=0$ from $A>0$ | measured |
| Exact grid sub-relations | 16 distinct, all in the 108\|109 type pair; each has an exact twin in the horizon-free 110\|109 pair | exact |
| Stacked count $A_{\rm hor}\approx Z_{\rm out}\cdot\text{REG}_{\rm gen}/(p+1)$ | zero iff $A_{\rm hor}=0$ in all 232 REG cells; ratio 1.000 for all 56 108\|109 cells; 0.9955–1.0001 for 108\|108 at 109; up to 3.0 for 109\|109 | measured |
| Level-two horizon orbits, full lifted split clock | $2p(3p-2)$: 130, 266, 682 at $p=5,7,11$; 70,850 at 109 by formula | fitted on 3 primes |
| Level-two space vs horizon | $\log_2 11{,}881=13.54<\log_2 70{,}850=16.11$ bits | exact |
| Fold (first-digit) entropy of invariant states | 0.918 / 0 / 0 bits (split / non-split / unipotent lift, full clocks at $p=5$–13; split and unipotent also at 109) | measured: not supported |

## What it does and doesn't show

- **Shows:** the earlier null had two artefacts, the space size and the across-sector read-out. Fixing both gives an exact scaling law. That law holds equally for a clock family with no horizon, so it counts quotient volume ($\propto1/n_{\rm eff}$). No entropy among the 1,402 cells both scales with $A_{\rm hor}$ and vanishes without a horizon. The horizon's exact signature is the number of boundary fixed points, which is a count and not a Bekenstein–Hawking-type entropy. The stacked product rewrites the geometry as cones × cone volume ÷ clock order.
- **Predictions.** P1–P3, P5–P9, P11 and P12 held. Two parts failed. In P4, "W across + $\log_2A$ ≈ const" failed with a 1.0-bit spread from the parity of $d$; the REG version is constant to $3\times10^{-7}$, which was not predicted. In P10, the half read-out does separate the split and non-split lifts (3.39 vs 2.43 bits at $p=13$, sector-averaged), but it still does not track $A_{\rm hor}$.
- **Light-cone picture over $\mathbb R$.** The statement that BTZ horizons are null surfaces through the boundary fixed points of the identification is recalled as standard in the source notes, but no reference was re-checked. The literature in the References was cited from memory in the source and not re-read for this run.
- **Analogue.** "Horizon" is the zero set of a polynomial over a finite field: no metric signature, temperature or semiclassical limit. No thermal state was built, since a finite clock has no Hamiltonian spectrum to weight.
- **Not run.** Level-two geometry at 109, level-two non-split eigenvectors at 109, level-two cells with mixed clock types, and the full divisor product for mixed pairs at 109. The level-two horizon formula is fitted on $p=5,7,11$. The level-three form rests on $p=5$ alone and is speculative.
- **Nothing is owed to 109.** Only $p\bmod4$ matters: it decides the unipotent polarity and whether $\rho^*\cong\rho$. $\mathbb Z/111$ factorises by CRT into $\mathbb Z/3\times\mathbb Z/37$.

## Reproduce

```bash
cd src
python3 btzq.py                 # ~30 s; writes results.json (full, ~1.1 MB)
python3 level2_geom_check.py    # <1 s; writes level2_geom_check.json
python3 analyze.py              # ~0.3 s; writes analysis.json and merges it into results.json
```

Dependencies: Python 3.10, NumPy, SymPy (re-run here with NumPy 2.1.1, SymPy 1.14.0). These scripts were re-run once for this write-up. The regenerated `analysis.json` matches [`results/analysis.json`](results/analysis.json) to 6 decimal places in every field except timing, and `level2_geom_check.json` matches exactly. **Dropped for size:** the per-cell grid records `primes.13.grid` and `primes.109.grid`, about 560 kB, are removed from [`results/results-trimmed.json`](results/results-trimmed.json). Their summaries are in `analysis.json`, and `btzq.py` regenerates them. One key was renamed in the trimmed file and in `src/btzq.py` to remove a host name. It points to an earlier level-two spectrum run that is not included here. Files: [`src/btzq.py`](src/btzq.py), [`src/core.py`](src/core.py), [`src/analyze.py`](src/analyze.py), [`src/level2_geom_check.py`](src/level2_geom_check.py), [`src/DESIGN.md`](src/DESIGN.md).

## References

1. A. Weil, "Sur certains groupes d'opérateurs unitaires," Acta Math. 111, 143 (1964), doi:10.1007/BF02391012.
2. L. Dixon, J. A. Harvey, C. Vafa, E. Witten, "Strings on orbifolds," Nucl. Phys. B 261, 678 (1985), doi:10.1016/0550-3213(85)90593-0.
3. R. Dijkgraaf, C. Vafa, E. Verlinde, H. Verlinde, "The operator algebra of orbifold models," Commun. Math. Phys. 123, 485 (1989), doi:10.1007/BF01238812.
4. M. Bañados, M. Henneaux, C. Teitelboim, J. Zanelli, "Geometry of the 2+1 black hole," Phys. Rev. D 48, 1506 (1993), arXiv:gr-qc/9302012.
5. J. D. Brown, M. Henneaux, "Central charges in the canonical realization of asymptotic symmetries: an example from three-dimensional gravity," Commun. Math. Phys. 104, 207 (1986), doi:10.1007/BF01211590.
6. A. Strominger, "Black hole entropy from near-horizon microstates," JHEP 02 (1998) 009, arXiv:hep-th/9712251.
7. J. Maldacena, A. Strominger, "AdS3 black holes and a stringy exclusion principle," JHEP 12 (1998) 005, arXiv:hep-th/9804085.
8. J. Maldacena, "Eternal black holes in anti-de Sitter," JHEP 04 (2003) 021, arXiv:hep-th/0106112.
9. S. Carlip, "Conformal field theory, (2+1)-dimensional gravity, and the BTZ black hole," Class. Quantum Grav. 22, R85 (2005), arXiv:gr-qc/0503022.
10. R. Dijkgraaf, E. Witten, "Topological gauge theories and group cohomology," Commun. Math. Phys. 129, 393 (1990), doi:10.1007/BF02096988.
