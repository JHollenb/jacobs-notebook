# Finite BTZ: design and predictions (written 2026-11-26 04:51 PST, before any run)

This file is frozen once `finite_btz.py` is first run. Outcomes go to `FINITE-BTZ-FINDINGS.md`.

## Question

Does the finite-field quotient SL2(F_p) / <(gL, gR)> reproduce the real BTZ trichotomy (hyperbolic = black hole with horizon, elliptic = conical point particle, parabolic = massless or extremal threshold), with the 108 / 110 / 109 clocks of SL2(F_109) as the three classes, and does the Weil-representation hidden-information structure match the quotient's causal structure?

## Standard facts used (cited)

- BTZ = AdS3 / discrete subgroup of SO(2,2) (Bañados, Henneaux, Teitelboim, Zanelli, PRD 48 (1993) 1506, gr-qc/9302012).
- AdS3 = SL2(R), isometries SL2 x SL2 acting by g -> gL g gR^-1. Nonrotating BTZ is g ~ h g h with h = exp(pi r+ sigma3); with spin the exponents become pi(r+ -+ r-). Elliptic elements give conical defects; a parabolic element gives the extremal (M l = J) hole (Martinec and McElgin, hep-th/0206175, section 5.1, eq. 29). Both parabolic is the massless hole (BHTZ 1993, M = 0 limit).
- Matter fields on BTZ are built from AdS3 fields by the method of images (Lifschytz and Ortiz, gr-qc/9310008).

## Finite definitions

- Space: S = SL2(F_p) = {X : det X = 1}, |S| = p^3 - p. Quadratic form on M2: Q(Y) = -det Y; on traceless matrices Q(a,b,c) = a^2 + bc.
- Generator pair (gL, gR) acts by X -> gL X gR^-1. Nonrotating means tr gL = tr gR; primary convention gR = gL^-1 (the Martinec-McElgin g ~ h g h); secondary gR = gL (conjugation).
- Finite Killing vector: A = gL - (tL/2) I and B = gR - (tR/2) I (traceless parts; over R these are sinh(theta) times the Lie generator). xi(X) = A X - X B. kappa = Q(A) = (t^2 - 4)/4. Class: kappa nonzero square = split (hyperbolic, order | p-1), nonsquare = non-split (elliptic, order | p+1), 0 = unipotent (parabolic).
- f(X) = Q(xi(X)) = Q(A - C) with C = X B X^-1. Over R, f = r^2 (norm of the angular Killing vector d/dphi), the singularity is f = 0 and f < 0 is excised.
- Horizon function G(X) = <A, C>^2 - kappa_L kappa_R, where <,> is the polarization of Q. Over R, G = 0 exactly at f = (a +- b)^2 = r+-^2, and G < 0 between the horizons (trapped region). Over F_p I use G = 0 for "horizon" and G nonsquare for "trapped".
- Mass and spin analogues: M_fin = kappa_L + kappa_R, J_fin = kappa_L - kappa_R (over R, M ~ r+^2 + r-^2 ~ 2(a^2 + b^2), J ~ r+ r- ~ a^2 - b^2 with a, b the left/right rapidities; kappa = sinh^2 replaces a^2).
- Also the finite difference D(X) = gL X gR^-1 - X and Q(D(X)), as asked.

## Predictions (numbered; derived on paper before the run)

P1. Fixed points of the nonrotating action (gL = gR = g, conjugation) number |centralizer(g)|: p - 1 (split), p + 1 (non-split), 2p (unipotent, g != +-I). In the MM convention (gR = g^-1) the fixed set has the same size when g is conjugate to g^-1, which holds for split and non-split always and for unipotent iff p = 1 mod 4. Orbit count of the nonrotating quotient follows from Burnside and is exact.

P2. Elliptic (non-split) nonrotating: f = 0 only on the fixed axis (p + 1 points); no other singular points; horizon set G = 0 consists only of C = +-A (2(p+1) points, the axis and its antipode). This is the conical point and no horizon, matching the real case. Reason: A-perp is an anisotropic plane when kappa is a nonsquare.

P3. Hyperbolic (split) nonrotating: singular set f = 0 has (2p - 1)(p - 1) points and contains the p - 1 fixed points; horizon set G = 0 has 2(2p - 1)(p - 1) points, half of which (inner horizon, f = (a - b)^2 = 0) coincide with the singular set, as in the real nonrotating hole (r- = 0). Outer horizon count (2p - 1)(p - 1). Reason: A-perp is a hyperbolic plane when kappa is a nonzero square.

P4. Parabolic (unipotent) nonrotating: horizon and singularity coincide (G = 0 iff f = 0), as in the real M = 0 hole where r+ = r- = 0. Count p(p - 1) in the conjugation convention.

P5. Rotating split-split with distinct traces: two distinct horizon levels f = (a +- b)^2, both away from f = 0. Split with unipotent (one side parabolic): a single horizon level f = kappa_split (extremal analogue). Split with non-split (kappa_L kappa_R nonsquare): G is never 0, no horizon (analogue of the real over-spinning |J| > M case).

P6. What fails relative to R: f takes nonsquare ("timelike") values in every class, including elliptic, because F_p has no order. So "excised region" has no class-distinguishing analogue by square class alone. Prediction: the counts of f nonsquare are of order p^3/2 in all three classes.

P7. Mass threshold: M_fin = 0 for a nonrotating pair iff the class is unipotent (every p). In the rotating sector M_fin = 0 means kappa_L = -kappa_R; at p = 3 mod 4 (where -1 is a nonsquare, as over R) this forces opposite classes, as over R; at p = 1 mod 4 (109 included) it allows two split generators, so "M_fin = 0 is the threshold" fails at 109 in the rotating sector.

P8. Quantum side, Weil representation on C^p, for the full-order generator of each class: commutant dimension sum m_i^2 equals p + 2 (split, V: 107 singlets + one doublet at 109), p (non-split, T: 109 singlets), 2p - 1 (unipotent, N: 54 doublets + 1 singlet). Sector (Shannon) entropy of the maximally mixed state is close to log2 p for split and non-split and log2 p - (p-1)/p bits for unipotent. The gamma-invariant subspace has dimension 1 or 2 for split and non-split and (p+1)/2 or so for unipotent (depends on lift); measured.

P9. No scaling match between quantum entropies and finite horizon counts: entropies are O(log p), horizon counts are O(p^2), and the elliptic class (no horizon) has entropy at least as large as the split class. Prediction: no finite analogue of "entropy = horizon size" in this construction.

P10. Portal read-out: rerun the golden-holonomy free-fermion loop Casimir coefficient sum_j B2({1/2 + theta_j}) with the Weil gate of each class as the holonomy. Known: V (108) = +109/648, U = V^2 = -25/324. Prediction: T (110, simple spectrum missing -1) and N (109) give other exact fractions, computable by the same Bernoulli sum; whether the threshold class sits between the other two is not predicted. Structural note to check: E = (1/pi^2) sum_k (-1)^k Re Tr W^k / k^2 is an image sum over powers of the generator whose |Tr W^k|^2 counts fixed points of g^k on F_p^2, the same structure as the BTZ method of images.

P11. Controls at p = 5, 7, 11, 13, 107, 113: P1 to P6 and P8 hold with the same formulas in p. P7's p mod 4 split holds (5, 13, 109, 113 are 1 mod 4; 7, 11, 107 are 3 mod 4). Nothing in P1 to P6 uses 108 = 4 * 27 or 110 = 2 * 5 * 11 except the family of quotients by subgroups of the tori, whose orbit counts follow Burnside with the divisor lattice.

## Runs

`finite_btz.py`: one local Python process, numpy enumeration of SL2(F_p) for p in {5, 7, 11, 13, 107, 109, 113}; Weil matrices of size p; exact Bernoulli sums with fractions. Expected runtime a few minutes, memory < 2 GB. No GPU-host job is planned.
