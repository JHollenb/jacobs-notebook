# A 120-receiver array that recovers every bin of a 109 × 109 sky grid

## Summary

In an idealized calibrated narrowband interferometer, each receiver pair measures one Fourier coefficient (visibility) of the directional power, indexed by the pair's displacement modulo the grid size. On a $109\times109$ grid there are $109^2-1=11{,}880$ nonzero displacement classes, so at least 110 receivers are needed. We place 109 receivers on the parabola $(x,x^2\bmod109)$, which covers every class except the 108 nonzero vertical ones, and add 11 receivers on the vertical axis whose positions form a 12-element difference cover of $\mathbb Z_{109}$. The resulting 120 receivers plus one total-power reading determine all 11,881 bins (**exact**). Twelve vertical positions are the minimum, by a cyclotomic norm argument checked at the auxiliary prime 1307 (**exact**). A noiseless reconstruction of a random positive image has relative error $4.9\times10^{-16}$, a single receiver failure removes between 10 and 212 classes, and two baselines that coincide modulo 109 recover the sub-bin offset of an isolated off-grid source (**simulation**). The motivating application is directional dark-matter searches, where pairwise phases carry flow direction.

## Question

What is a small receiver layout whose pairwise displacements cover every nonzero class of $\mathbb F_{109}^2$, how close is it to the pair-count bound, and how fragile is it?

## Setup

Let $p=109$ and let the sky be a grid of nonnegative powers $P_m$, $m=(m_x,m_y)\in\mathbb F_p^2$. With matched angular and receiver grid steps, a receiver pair with displacement (baseline) $b\in\mathbb Z^2$ measures

$$
V(b)=\sum_{m\in\mathbb F_p^2}P_m\,e^{-2\pi i\,m\cdot b/p}.
$$

Baselines that agree modulo $p$ in both coordinates measure the same coefficient, and $V(-b)=\overline{V(b)}$. Given $V$ on all $p^2-1$ nonzero classes and a separate calibrated total power $V(0)$, the inverse discrete Fourier transform returns any power grid, including one with power in every bin. With $M$ receivers there are at most $M(M-1)$ nonzero directed baselines, so covering $11{,}880$ classes needs $M\ge110$.

**Layout.** Parabola receivers at $(x,\,x^2\bmod p)$, $x=0,\dots,108$, plus receivers at $(0,y)$ for $y\in D\setminus\{0\}$ with

$$
D=\{0,6,12,14,21,31,32,36,59,72,75,88\}.
$$

## Method

- **Parabola coverage.** For horizontal separation $d\ne0$ the vertical separation is $(x+d)^2-x^2=2dx+d^2\pmod p$. Since $2d$ is invertible, it takes each value once as $x$ runs over $\mathbb F_p$, so the parabola covers all $109\cdot108=11{,}772$ classes with $d\ne0$ exactly once. With one receiver per column it misses the 108 nonzero classes $(0,y)$.
- **Vertical repair.** The directed differences of $D$ cover every residue modulo 109, so adding the 11 points of $D\setminus\{0\}$ (the parabola already contains $(0,0)$) fills the missing line.
- **Minimality of 12 vertical positions.** Eleven points give $110$ directed differences for 108 residues, so a cover would repeat exactly one pair $\pm a$. With $\zeta=e^{2\pi i/109}$ and $S=\sum_{d\in D}\zeta^d$, that forces $S\bar S=10+\zeta^a+\zeta^{-a}$, whose rational norm is $\prod_{j=1}^{54}(10+\zeta^j+\zeta^{-j})$, independent of $a$. At the prime $1307=12\cdot109-1$, $\Phi_{109}$ splits into irreducible quadratics, so any norm of an element of $\mathbb Z[\zeta]$ divisible by 1307 is divisible by $1307^2$. Evaluating the product via $t_0=2$, $t_1=-10$, $t_{j+1}=-10t_j-t_{j-1}$ (norm $=1+\sum_{j=1}^{54}t_j$) gives a value congruent to $1194\cdot1307\not\equiv0\pmod{1307^2}$, a contradiction.
- **Checks in `src/check_array.py`.** Count coverage and multiplicities; confirm that two positive images differing only by a vertical cosine give identical parabola data; reconstruct a random exponential power grid (seed 109) from noiseless visibilities averaged over redundant pairs; remove each receiver in turn and count lost classes; for a source at grid position $(41.07,\,33.21)$, compare the two physical baselines in each of the pairs $(-4,-16)/(105,-16)$ and $(0,-21)/(0,88)$, which differ by exactly 109 steps, so that the visibility ratio is $e^{-2\pi i\delta}$ with $\delta$ the sub-bin offset.

## Results

From `results/results.json`.

| Quantity | Value | Status |
| --- | --- | --- |
| Receivers | 120 | exact |
| Nonzero classes covered by the parabola alone | 11,772 | exact |
| Nonzero classes covered by all 120 | 11,880 of 11,880 | exact |
| Directional power bins recovered (with total power) | 11,881 | exact |
| Class multiplicity: covered by 1 / 2 / 3 pairs | 9,588 / 2,184 / 108 | exact |
| Norm residue modulo $1307^2$; 1307-adic valuation | 1,560,558 $(=1194\cdot1307)$; 1 | exact |
| Relative error, noiseless reconstruction of a random positive grid | $4.9\times10^{-16}$ | simulation |
| Classes lost when one receiver fails (min–max over receivers) | 10–212 | exact |
| Sub-bin offsets recovered for an isolated source at $(41.07,33.21)$ | 0.07, 0.21 bins | simulation |

![Receiver positions and baseline coverage modulo 109 for the parabola alone and with the eleven vertical receivers.](results/coverage.png)

## What it does and doesn't show

- The coverage counts and the minimality of the 12-point vertical cover are exact statements about this model. The whole layout is within ten receivers of the pair-count bound of 110; we did not show that 120 is the minimum for the full grid.
- The model is idealized: monochromatic signals, perfectly calibrated complex gains, incoherent sources, and a sky exactly on the grid. Bandwidth smearing, noise, gain drift and real antenna responses are not modelled. The reconstruction error is for noiseless visibilities.
- Coverage is uneven: 9,588 classes rest on a single pair, so a single failure removes up to 212 classes. A fault-tolerant design would need redundant pairs for those classes.
- The off-grid offset readout assumes one isolated source. For a mixture of sources the same ratio measures disagreement with the grid model and combines several directions.
- For dark matter, this is a design benchmark only: no axion signal model or detector sensitivity enters the calculation.

## Reproduce

```bash
pip install numpy matplotlib
python3 src/check_array.py --figure results/coverage.png > results.json
```

Runs in under 1 s on a laptop. Re-run for this note: the output JSON matched `results/results.json` field for field, and `results/coverage.png` is the figure from that run. `matplotlib` is needed only with `--figure`.

## References

1. A. R. Thompson, J. M. Moran, G. W. Swenson Jr., *Interferometry and Synthesis in Radio Astronomy*, 3rd ed., Springer (2017), doi:10.1007/978-3-319-44431-4.
2. P. Pal, P. P. Vaidyanathan, "Nested arrays: a novel approach to array processing with enhanced degrees of freedom," IEEE Trans. Signal Process. 58, 4167 (2010), doi:10.1109/TSP.2010.2049264.
3. J. W. Foster, Y. Kahn, R. Nguyen, N. L. Rodd, B. R. Safdi, "Dark matter interferometry," Phys. Rev. D 103, 076018 (2021), arXiv:2009.14201.
