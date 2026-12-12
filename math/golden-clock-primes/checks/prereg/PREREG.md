# Preregistration: numerical checks for the bounded-gaps note

Written 2026-12-02 (UTC) before any golden order was read for these tests. The predictions are in `predictions.json`, produced by `../predict.py`, which uses only an own prime sieve to \(10^6\) and the factorizations of \(p\pm1\); it never reads the prime table or computes an order. Hashes and the UTC time are in `SHA256.txt`. Measurement will be done by `../measure.py` against `prime-spf-exploration/2026-12-01/prime-atlas/primes_1e6.csv.gz` (column `ord_C`) and, for C1a, an independent computation in \(\mathbb F_{p^2}\).

Notation: \(\varphi=(1+\sqrt5)/2\), \(K=\mathbb Q(\sqrt5)\), \(C=\begin{pmatrix}2&1\\1&1\end{pmatrix}\), \(A(p)=p+1\) (inert) or \((p-1)/2\) (split), golden-maximal means \(\operatorname{ord}_pC=A(p)\). \(M_\ell=\mathbb Q(\zeta_\ell,\varphi^{1/\ell})\). Range: primes \(7\le p<10^6\).

## Blindness

- The count 835 of inert–split twins with both clocks maximal below \(10^6\) was seen before this preregistration (109 Atlas page 11). Test C3 `IS_twins_h2` is therefore not blind for its number, only for its formula.
- The overall maximal densities (inert 0.787, split 0.531) were seen; they are not tested here.
- Everything else below was not looked at before hashing.

## C1. The Kummer description of maximality

- **C1a (exact).** For every prime \(7\le p<10^6\), maximality computed from the Frobenius description of the note equals the table: inert \(p\) is maximal iff there is no odd prime \(\ell\mid p+1\) with \(\varphi^{(p^2-1)/\ell}=1\) in \(\mathbb F_{p^2}\); split \(p\) is maximal iff (\(p\equiv3\bmod4\) or \(r^{(p-1)/2}=-1\)) and there is no odd prime \(\ell\mid p-1\) with \(r^{(p-1)/\ell}=1\), where \(r\) is a root of \(x^2-x-1\) mod \(p\). Pass: zero mismatches.
- **C1b (Chebotarev counts).** The number of primes whose Frobenius in \(M_\ell\) is the central element \(\sigma_0\) (inert, \(p\equiv-1\bmod\ell\), \(\varphi\) an \(\ell\)-th power in \(\mathbb F_{p^2}\)) is \(\pi/(2\ell(\ell-1))\) for \(\ell=3,7,11,13\), and 0 for \(\ell=5\). The number with Frobenius 1 (split, \(p\equiv1\bmod\ell\), \(r\) an \(\ell\)-th power) is \(\pi/(2\ell(\ell-1))\) for \(\ell=3,7,11,13\) and \(\pi/20\) for \(\ell=5\). Expected counts are in `predictions.json` (C1b). Pass: each \(|z|\le3\) (binomial).
- **C1c (linear disjointness).** Among inert \(p\equiv2\bmod3\), the fraction with \(\varphi\) a cube in \(\mathbb F_{p^2}\) is \(1/3\) and does not depend on the class of \(p\) modulo 8, 5 and 7 (48 cells). Same for split \(p\equiv1\bmod3\) with \(r\) a cube. Pass: pooled fraction within \(3\sigma\) of \(1/3\) and homogeneity \(\chi^2\) \(p\)-value above 0.001, for both.

## C2. Maximal density in the residue classes the tuples use

The inert tuple forces \(p\equiv7,13\pmod{30}\) and \(p\not\equiv-1\pmod\ell\) for \(7\le\ell\le D_0\); the split tuple forces \(p\equiv59\pmod{60}\) and \(p\not\equiv1\pmod\ell\) for \(7\le\ell\le D_0\). Predicted maximal fraction \(\prod_{\ell>D_0,\ \ell\ne5}(1-1/(\ell(\ell-1)))\) for both: 0.94473 (\(D_0=5\)), 0.98295 (\(D_0=13\)), 0.99372 (\(D_0=31\)). The per-prime model (inert: \(\prod_{\ell\mid p+1\text{ odd}}(1-1/\ell)\); split: the same over \(p-1\), times \(1/2\) if \(p\equiv1\bmod4\)) gives the expected counts and standard deviations in `predictions.json` (C2). Pass: \(|z|\le3\) against the per-prime model and against the Artin fraction, for all six cells.

## C3. Pairs \((p,p+h)\), both maximal

Six pair classes: inert–split twins (\(h=2\)), split–inert twins, split–split twins, and inert–inert pairs in the inert tuple's classes mod 30 with \(h=6,30,36\) (differences that occur in the 54-tuple). For each, `predictions.json` (C3) gives:
- `model_expected_both_max`, `model_sd`: the sum over the actual prime pairs of the product of the two per-prime probabilities (Kummer conditions of the two primes independent);
- `HL_pred_both_max`: the Hardy–Littlewood constant with local Kummer weights times \(\int_2^X dt/(\log t\log(t+h))\);
- `HL_kummer_ratio`: the predicted fraction of the prime pairs that are both maximal.

Pass: \(|z|\le3\) against the per-prime model; \(|\text{measured}/\text{HL}-1|\le3/\sqrt{\text{HL}}+0.03\) (the 0.03 allows for the known excess of the \(\int dt/\log^2t\) form at \(10^6\)); measured fraction within \(3\sigma\) (binomial) of `HL_kummer_ratio`.

Predicted headline: inert–split twins with both clocks maximal (the golden twin certificate) 804.0 ± 23.1 (per-prime model) and 810.5 (HL–Kummer, constant 0.129765) below \(10^6\).
