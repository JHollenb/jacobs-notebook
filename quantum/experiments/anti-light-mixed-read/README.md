# Anti-light as a mixed read: black holes, a reflecting collar and the portal question

**Date of the runs:** 2026-12-01. **Status:** definitions and their consequences PROVED; sixteen small toy computations CHECKED (each under 10 s, run locally); two NEW AND PLAUSIBLE predictions, not tested. Predictions were preregistered before the scripts were written and scored afterwards.

## Summary

A detector records light through an even function of the field, such as intensity $|E|^2$, so it cannot tell $E$ from $-E$. We define **anti-light** as the signed part of that record that a calibrated reference brings out, the *mixed read* $F(E+L)-F(E)-F(L)+F(0)$. For intensity this is $2\operatorname{Re}(E\bar L)$, the balanced-homodyne photocurrent. It is linear and odd in $E$, and it is a difference of nonnegative records, so it never carries negative energy (PROVED). We then apply the definition to three black-hole settings and to a hypothetical "portal" (a traversable shortcut), using small explicit models. Four results. (i) For a Kerr hole, the sign of superradiant amplification flips at $\omega=m\Omega_H$ and does not depend on input phase: the hole's scattering matrix is diagonal, so phase-controlled ("anti-laser") absorption of a bare hole is impossible. (ii) A mixed read cannot tell a portal from an ordinary relay that has the same complex transfer. (iii) Anti-light supplies zero of a wormhole throat's exotic-energy requirement. The nearby squeezed-vacuum loophole falls short by a factor $6.2\times10^{-71}$ at a 1 m throat (loophole CHECKED). (iv) A lossless reflecting **collar** behind a weak absorber at a quarter-wave spacing raises its absorbed fraction by a factor 3.959. Applied to an earlier BTZ detector model, this predicts a receipt rising from 1.02% to about 4.0%. That prediction is NEW AND PLAUSIBLE, but it was not run on the detector itself.

## Question

Is there a precise, non-exotic meaning of "anti-light" (the field with the opposite sign)? If so, does it change anything measurable for (a) signal recovery from an evaporating black hole, (b) a detector near a BTZ black hole, (c) a rotating (Kerr) black hole, or (d) a portal, either by distinguishing it from a relay or by paying its exotic-energy cost?

## Setup and notation

**Record.** A map $F$ from field amplitudes $E$ (a complex number, a phase-space point, or a vector of optical modes) to numbers. It must be even, $F(-E)=F(E)$, and have a nondegenerate quadratic part. In physical settings it is also nonnegative, $F(E)\ge F(0)\ge0$, with $F(E)-F(0)$ the energy or photon number delivered. Examples: intensity $|E|^2$, photon number $a^\dagger a$, and the absorbed power $a^\dagger(1-S^\dagger S)a$ of a lossy multiport with scattering matrix $S$.

**Reference.** An amplitude $L$ whose records $F(L)$ and $F(0)$ are known from separate calibration (a local oscillator).

**Mixed read (anti-light operator).** $\mathfrak A_L[F](E):=F(E+L)-F(E)-F(L)+F(0)$. The **anti-light** of $E$ is $-E$: it has the same record as $E$ and the opposite mixed read.

**Axioms.** A1 even record; A2 calibrated reference; A3 nonnegative record; A4 (continuum) the parallelogram law $F(E+L)+F(E-L)=2F(E)+2F(L)$ for a lossless combiner.

**Settings.** The field amplitudes live in one of three coefficient rings: the finite ring $\mathbb Z/p^k$, the $p$-adic integers, or $\mathbb C$. The project's base prime is $p=109$. The **golden clock** is the matrix $C=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ acting on phase space $(\mathbb Z/109^k)^2$. It has order 54 mod 109, and its Weyl (quantum) lift is the unitary $U$.

**Black-hole models.**
- *RST*: the Russo–Susskind–Thorlacius evaporating 2D black hole [RST 1992]. Its radiation is modelled as a qubit channel $\mathcal N$ from a "diary" qubit into radiation $R$ plus island $I$. Write $\rho_2:=\tfrac23(1+\operatorname{Tr}J^2/\operatorname{Tr}\rho_B^2)$, with $J$ the channel's Choi state. Then $\rho_2\in[1,2]$, $\rho_2=2$ for a perfectly recoverable channel, and $\rho_2\le4/3$ for an entanglement-breaking channel. $\rho_2$ is a two-copy quantity and is blind to signs. For each Pauli axis $P$, let $B_P$ be the channel's response operator and $d_P=\lVert B_P\rVert_1/2$ its single-copy distinguishability. The *four-copy certificate* bounds the Petz-decoder fidelity using fourth moments. The *single-copy certificate* is the proved bound $F_{\rm Petz}\ge(d_X^2+d_Y^2)/2$.
- *BTZ receiver*: an earlier, separately archived model of a compact detector near a BTZ black hole [BTZ 1992]. Its **receipt** (the probability that a sent signal is registered, with failures flagged) is 1.0183%. That number is an input taken from the earlier unpublished model and is not reproduced here. A **collar** is a lossless reflecting boundary placed a distance $L$ behind the detector.
- *Kerr*: a massless scalar with $l=|m|=1$ on Kerr with spin $a=0.9M$. The horizon angular velocity gives the threshold $m\Omega_H=0.3134/M$, and $Z:=|A_{\rm out}|^2/|A_{\rm in}|^2-1$ is the amplification.

**Portal versus relay.** A *portal* is a hypothetical passage that carries light from one place to another. A *relay* receives and re-emits it. Both are modelled by three-mode transfer matrices with the same end-to-end complex amplitude.

## Method

Each claim is either proved in a few lines (below) or checked by one short NumPy/SciPy script in `src/`, numbered 01–16. Before scripts 09–13 and 14–16 were written, we wrote their predictions to `results/PREREG-portal-and-blackhole.md` (16 predictions) and `results/PREREG-anticatalog.md` (14 predictions). The scores were appended below a line after the runs, and the text above the line was not edited. All script output is in `results/OUTPUT.txt`.

**Proofs (PROVED).**
- *D1, what the read returns.* Expand $F(E+L)$ in even monomials. The pure-$E$ and pure-$L$ terms cancel against $F(E)$ and $F(L)$, and the constant cancels against $F(0)$. The only degree-2 cross term is $2\langle E,L\rangle$, so $\mathfrak A_L[F](E)=2\langle E,L\rangle+H$, where every monomial of $H$ has at least one $E$, one $L$, and degree $\ge4$. For quadratic $F$ the read is exact, and for $|\cdot|^2$ it is $2\operatorname{Re}(E\bar L)$.
- *D2, no negative energy.* Every record in the read, $F(E+L),F(E),F(L),F(0)$, belongs to a prepared amplitude and is $\ge0$ by A3. The read is negative only as a difference. With A4, the two ports of a balanced combiner carry $F(E\pm L)$. Their sum is fixed and their difference is the read, so energy moves between ports and is neither created nor destroyed.
- *D3, sign flip as a rotation.* A quantity of degree $k$ in $a$ (and $0$ in $\bar a$) picks up $e^{ik\theta}$ under a phase rotation, so it changes sign at $\theta=\pi/k$. Records have degree $(1,1)$ and never change. So $-E$ is the half-turn image of $E$ and is invisible to the record, while the degree-1 read sees it with full contrast.
- *Half-turn in the clock.* $\langle C\rangle$ is cyclic, so it contains $-I$ if and only if $\operatorname{ord}(C)$ is even, and then $-I=C^{\operatorname{ord}/2}$. If $C^m\equiv-I\pmod p$, then $C^{mp^{k-1}}\equiv-I\pmod{p^k}$, by $(-I+pB)^p\equiv-I\pmod{p^2}$ and induction. At $p=109$ the half-turn is at tick 27.
- *Kerr structure.* Each $(l,m,\omega)$ channel of a bare hole is a $1\times1$ block with $|R|^2=1+Z$. Coherent perfect absorption needs a zero eigenvalue of a multiport $S$ reached by tuning a relative input phase, and a diagonal $S$ has no relative phase to tune.

## Results

Every number is copied from `results/OUTPUT.txt`. "CHECKED" is the source's label for a numerical toy computation (status: simulation). Closed-form checks are labelled exact.

| # | Setting | Headline | Source label | Status |
| --- | --- | --- | --- | --- |
| 01 | Base-109 digits | Plain record never separates $\pm u$; mixed read differs at digit $e+s+1$ for all six $(e,s)$ tested | PROVED, CHECKED | exact |
| 01 | Homodyne Monte Carlo, $E=-3$ | Sign recovered at every LO amplitude; SNR per shot 0.82, 5.97, 8.37, 8.48 at $\lvert L\rvert=0.3,3,30,300$ | CHECKED | simulation |
| 03 | Weyl lift at 109 | $U^{27}$ = parity, $U^{54}$ = identity (up to phase); cat states give $W(0,0)=\pm0.00917=\pm1/109$ | PROVED, CHECKED | exact |
| 07 | Coherent perfect absorber vs phase | Second/first harmonic $3.0\times10^{-16}$; depth 0.321084 $=\lvert2E_1^\dagger AE_2\rvert$; max absorption 0.999969 at 180° | PROVED, CHECKED | simulation |
| 09 | RST island toy, sign | $\rho_2$ unchanged under $Z\circ\mathcal N$ (difference 0.0); wrong-sign decoder Bell fidelity 0.010 vs 0.985; mixed read $\langle X\rangle=\pm0.980$ | CHECKED | simulation |
| 09 | RST certificate | Single-copy bound $(d_X^2+d_Y^2)/2=0.9994, 0.9604, 0.9216$ at $\rho_2=2.000000, 1.999681, 1.998783$, independent of thermal factor; four-copy bound falls to 0.781660 at $S_2-S_4=0.229$ and to 0.2500 at 10 | CHECKED | simulation |
| 10 | Collar behind thin absorber, $A=0.010183$ | No mirror: absorbed $=A$ for all $L$. Mirror: absorbed in $[0, 0.040318]$, max at $kL=\pi/2$, **ratio 3.959** | CHECKED; NEW AND PLAUSIBLE for the BTZ receiver | simulation |
| 10 | Critical coupling | Total absorption at single-pass $A=4/9$ ($Y=1$); $A=0.5$ gives 0.888889 | CHECKED | simulation |
| 10 | Erasure capacity $\max(0,2p-1)$ | 0 at receipts 1.02%, 4.03%, 39.94%; 0.1198 at 55.99% | CHECKED | exact |
| 11 | Kerr $a=0.9M$, $l=m=1$ | $Z>0$ up to $\omega=0.313/M$, $Z<0$ from $0.33/M$ (threshold 0.3134); max $Z=2.0713\times10^{-3}$ at $\omega=0.28/M$ | CHECKED | simulation |
| 11 | Kerr, $m=-1$ | $Z=-2.83\times10^{-3},-0.509,-0.991$ at $\omega=0.10,0.25,0.40$ | CHECKED | simulation |
| 11 | Kerr phase sweep $m=\pm1$ | Outgoing/incoming flux 0.74639683, spread 0.0 | PROVED (structure), CHECKED | simulation |
| 12 | Portal vs relay | $\lvert t\rvert=0.6136$, power 0.3765 both; fringe difference relay vs portal 0.0 forward and reverse; nonreciprocal portal differs by 1.462 but a relay with an isolator reproduces it (0.0) | CHECKED | simulation |
| 13 | Exotic energy | Anti-light supply 0 (by A3, D2). Squeezed-vacuum (Ford–Roman) available/required: $6.23\times10^{-71}$ at $r_0=1$ m, $6.23\times10^{-51}$ at $10^{-10}$ m, $6.23\times10^{-11}$ at $10^{-30}$ m | PROVED from the axiom; loophole CHECKED | exact (ratio formula) |
| 15 | Rényi-2 dictionary | $H_2(R\vert B)=-\ln(3\rho_2/2-1)$ to $6.7\times10^{-16}$ on 3000 random channels; $\rho_2\le4/3\Leftrightarrow H_2\ge0$ | PROVED, CHECKED | exact |
| 16 | BTZ detector, mass $M=1$, $\Omega=0.1$ | Response peaks at 0.264859 ($T_{\rm KMS}=0.4642$) and falls to 0.262423 at $T_{\rm KMS}=1$ (weak anti-Hawking, ~1%) | CHECKED; NEW AND PLAUSIBLE for the archived detector | simulation |

**Preregistration scores** (from the PREREG files). Black-hole and portal checks: 16 predictions, 13 HIT, 1 HIT with a wrong sub-expectation, 2 MISS on detail. The collar's exact law is $4Y/(1+Y)^2$ with sheet admittance $Y=0.010288$, not the preregistered $4A/(1+A)^2=0.039915$, and critical coupling sits at $A=4/9$, not $0.5$. Catalog models: 14 predictions, 8 HIT, 6 MISS, including the BTZ image-term size and monotonicity (M3c), which came out opposite to the prediction.

## What it does and doesn't show

- **Shows (PROVED):** the anti-light operator is linear and odd in $E$ and built only from nonnegative records. It is the homodyne cross term in the continuum and the coherent-perfect-absorber cross term in a lossy multiport [Yuen and Chan 1983; Chong et al. 2010]. None of this is new physics. The contribution is a definition that states which sign a reference recovers, at which digit, and at what noise cost.
- **Kerr (CHECKED; KNOWN):** the amplification follows the Zel'dovich–Starobinsky condition alone [Brito, Cardoso, Pani 2015]. Phase-controlled absorption of a bare hole is RULED OUT by the diagonal $S$-matrix. A surrounding mirror restores a second port, but that is the known black-hole bomb [Press and Teukolsky 1972].
- **Portal (CHECKED; RULED OUT):** a signed read measures the complex transfer amplitude in each direction and nothing else. It sorts reciprocal from nonreciprocal devices, but it cannot sort a passage from a relay. Telling them apart needs independent geometric evidence such as timing or lensing.
- **Exotic energy (PROVED from the axiom; loophole CHECKED; RULED OUT):** anti-light carries zero negative energy by A3. The squeezed vacuum is the only nearby object with locally negative energy, and the Ford–Roman inequality bounds it [Ford and Roman 1995, 1996]. Against a Morris–Thorne throat requirement [Morris and Thorne 1988] the ratio is $(3/4\pi)(\ell_P/r_0)^2$.
- **BTZ collar (NEW AND PLAUSIBLE, not tested):** the factor 3.959 is a 1D thin-sheet calculation. The 1.02% → about 4.0% receipt for the BTZ detector is an extrapolation of that factor. Testing it means rerunning the archived detector with a reflecting boundary a quarter wavelength behind the collector. The prediction fails if the loaded geometry's timing or band structure spoils the standing wave. Even if it holds, receipt stays below 50%, so the flagged channel's quantum capacity stays zero.
- **RST (KNOWN IN DIFFERENT LANGUAGE):** the single-copy certificate does not depend on the radiation spectrum in the toy. It does not raise recovery fidelity, and computing $d_X,d_Y$ from a replica saddle is no easier than the original problem. The run's straddle model uses dephasing $q=1/4$. The preregistration text says 1/2, so this is a change made after preregistration.
- **Anti-Hawking (NEW AND PLAUSIBLE):** the effect itself is known [Henderson et al. 2020]. The ~1% nonmonotone baseline at $M=1$ is a prediction for the earlier detector model and was not run on it. At $M=1$ the image terms are 7.6–23.9% of the response; the source note rounds this to "8–24%".
- Scripts 02, 04, 05, 06, 08 and 14 are supporting checks (beam-splitter energy bookkeeping, gravitational-wave antiphase, a prime scan of the half-turn, squeezing signs, counting without a reference, and Yang–Mills anti-screening). Their output is in `results/OUTPUT.txt`, and they are not discussed further here. Script 08 records a refuted guess: a flat reference with counting reads the sign only weakly (accuracy 0.69 against the Helstrom bound 0.9977).

## Reproduce

Python 3.10+, NumPy, SciPy, SymPy.

```sh
cd src
for f in [0-9]*.py; do echo "######## $f"; python3 "$f"; echo; done > ../results/OUTPUT.txt
```

Script 07 loads script 02 from the same directory. Re-run locally on 2026-12-01 (macOS, Python 3.10): total about 11 s, and standard output identical to the archived `results/OUTPUT.txt`. Script 16 also prints SciPy overflow and integration warnings to standard error, which are not part of the archived file.

## References

1. H. P. Yuen, V. W. S. Chan, "Noise in homodyne and heterodyne detection," Opt. Lett. 8, 177 (1983), doi:10.1364/OL.8.000177.
2. Y. D. Chong, L. Ge, H. Cao, A. D. Stone, "Coherent perfect absorbers: time-reversed lasers," Phys. Rev. Lett. 105, 053901 (2010), arXiv:1003.4968.
3. W. Wan, Y. Chong, L. Ge, H. Noh, A. D. Stone, H. Cao, "Time-reversed lasing and interferometric control of absorption," Science 331, 889 (2011), doi:10.1126/science.1200735.
4. A. Royer, "Wigner function as the expectation value of a parity operator," Phys. Rev. A 15, 449 (1977), doi:10.1103/PhysRevA.15.449.
5. J. G. Russo, L. Susskind, L. Thorlacius, "The endpoint of Hawking radiation," Phys. Rev. D 46, 3444 (1992), arXiv:hep-th/9206070.
6. M. Bañados, C. Teitelboim, J. Zanelli, "The black hole in three-dimensional space-time," Phys. Rev. Lett. 69, 1849 (1992), arXiv:hep-th/9204099.
7. R. Brito, V. Cardoso, P. Pani, *Superradiance*, Lect. Notes Phys. 971 (2020), arXiv:1501.06570.
8. W. H. Press, S. A. Teukolsky, "Floating orbits, superradiant scattering and the black-hole bomb," Nature 238, 211 (1972), doi:10.1038/238211a0.
9. L. H. Ford, T. A. Roman, "Averaged energy conditions and quantum inequalities," Phys. Rev. D 51, 4277 (1995), arXiv:gr-qc/9410043.
10. L. H. Ford, T. A. Roman, "Quantum field theory constrains traversable wormhole geometries," Phys. Rev. D 53, 5496 (1996), arXiv:gr-qc/9510071.
11. M. S. Morris, K. S. Thorne, "Wormholes in spacetime and their use for interstellar travel," Am. J. Phys. 56, 395 (1988), doi:10.1119/1.15620.
12. L. J. Henderson, R. A. Hennigar, R. B. Mann, A. R. H. Smith, J. Zhang, "Anti-Hawking phenomena," Phys. Lett. B 809, 135732 (2020), arXiv:1911.02977.
13. W. G. Brenna, R. B. Mann, E. Martín-Martínez, "Anti-Unruh phenomena," Phys. Lett. B 757, 307 (2016), arXiv:1504.02468.
14. M. Horodecki, J. Oppenheim, A. Winter, "Partial quantum information," Nature 436, 673 (2005), arXiv:quant-ph/0505062.
