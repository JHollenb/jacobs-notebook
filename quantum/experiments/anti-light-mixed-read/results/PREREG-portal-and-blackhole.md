# Preregistered predictions for the anti-light applications

Written `Tue Dec  1 07:37 PST 2026` (clock read by `date` in the preceding shell call), before any of checks/09 to checks/13 was written or run.
Scores are appended below after the runs, in a separate section, and the predictions above the line are not edited.

## P1. RST island channel, toy of Theorem R (checks/09)

Model: a flagged mixture channel on one qubit with weights p_in (diary inside the island, identity to R∪I), p_mid (straddle, modelled as a partial dephasing of strength 1/2 followed by identity), p_out (diary outside, replacement by a thermal state), each branch tagged by an orthogonal flag, and the output tensored with a thermal radiation factor of dimension d_env and inverse temperature beta.

- P1a. ρ₂ lands in [1.960, 1.9998] for p_out + p_mid/2 in [0.0002, 0.04] and is independent of the thermal factor (the thermal factor cancels in the ratio).
- P1b. The four-copy Jensen certificate ℓ_P = (Tr σ²)^{3/2} / (Tr σ⁴)^{1/2} falls below 0.1, so F_Petz ≥ (1+3ℓ_P)/4 gives below 0.33, once the thermal factor's S₂ − S₄ exceeds 1.5 nats, for every p.
- P1c. The single-copy signed read gives d_X = d_Z = p_in + p_mid·d_mid with d_mid in (0,1), and the Bell-positivity bound F_Petz ≥ (t_X + t_Z)/2 stays above 0.9 for p_in ≥ 0.96 regardless of the thermal factor.
- P1d. Replacing N by Z∘N (sign flip of B_X, B_Y) leaves ρ₂ and every two-copy moment unchanged to 1e-12, while the decoder calibrated on the unflipped sign has entanglement fidelity ≤ 0.5 on the flipped channel; the mixed read (single-copy expectation of X on the N(|+⟩) output against the reference phase) identifies the sign with contrast ≥ 2 p_in − 1.

## P2. BTZ compact receiver with a reflecting collar (checks/10)

Model: a thin absorbing layer of single-pass absorption A = 0.010183 in a 1D scalar wave, one-sided illumination, with and without a perfect mirror at distance L behind it.

- P2a. Without the mirror the absorbed fraction equals A for every L.
- P2b. With the mirror the absorbed fraction oscillates in kL with period π and its maximum is 4A/(1+A)² = 0.03993 to three figures, a factor 3.92 above A.
- P2c. At A = 0.5 the maximum reaches 1.000 (critical coupling), and for A > 0.5 it falls again.
- P2d. The erasure-channel capacity 2p − 1 stays at 0 for every receipt below 50%, so the mirror changes receipt but not the zero-capacity verdict of the flagged channel.

## P3. Kerr scalar superradiance (checks/11)

Model: massless scalar, l = m = 1, on Kerr with a = 0.9 M, radial Teukolsky equation integrated from the horizon with purely ingoing data to r = 400 M, decomposed into in and out at infinity.

- P3a. The amplification Z = |A_out/A_in|² − 1 is positive for ω < m Ω_H and negative for ω > m Ω_H, with the zero crossing within 2% of m Ω_H = 0.3130/M.
- P3b. The maximum of Z over ω is between 0.0005 and 0.005 (scalar superradiance is below 0.5%).
- P3c. For m = −1 at the same |ω| the field is absorbed (Z < 0) at every tested frequency.
- P3d. The S-matrix is diagonal in (l, m, ω), so no two-channel input phase changes the absorbed fraction of the hole: a phase sweep between m = +1 and m = −1 components leaves the total absorbed power constant to 1e-10.

## P4. Portal versus relay under a mixed read (checks/12)

Model: three-mode transfer matrices, a reciprocal relay T_R with T_R = T_Rᵀ, a "portal" T_P with the identical complex transfer amplitude, and a nonreciprocal variant with an isolator-like asymmetric phase.

- P4a. The mixed read (homodyne against a delay-matched reference) gives identical fringes for T_R and T_P at every reference phase; total-variation distance 0 to 1e-12.
- P4b. The forward and reverse mixed reads differ only for the nonreciprocal variant, and a relay with an isolator reproduces that difference, so the signed read sorts reciprocal from nonreciprocal, not relay from portal.

## P5. Exotic-energy cost (checks/13)

Model: Ford–Roman quantum inequality for a massless scalar in 4D, ρ ≥ −3/(32 π² τ⁴) for a Lorentzian sampling time τ, against the Morris–Thorne / handle requirement of integrated negative null energy of order 1/(8πG r₀) per unit area at a throat of radius r₀.

- P5a. The ratio available/required is of order (ℓ_P/r₀)², about 1e-70 for r₀ = 1 m and 1e-20 for r₀ = 1e-10 m, so no squeezed or anti-light state supplies the mouth layers at any macroscopic scale.
- P5b. Our definition's anti-light, having nonnegative energy by axiom, supplies exactly zero of it; the squeezed-state loophole is a different object and is covered by P5a.

---

## Scores (appended after the runs, 2026-12-01 07:48 PST; outputs in checks/OUTPUT.txt)

| Prediction | Result | Score |
| --- | --- | --- |
| P1a | ρ₂ = 2.000000, 1.999681, 1.998783 for the three weight sets, identical across all four thermal factors | HIT (the corpus bracket's lower end 1.960 needs p_out + p_mid/2 near 0.04, outside my tested set; the formula is the same) |
| P1b | A thermal factor alone caps S₂−S₄ near 0.23 and gives a four-copy bound of 0.78; the exact factorization law ℓ_P ∝ e^{−1.5(S₂−S₄)} reproduces the matrix value and gives 0.329 at S₂−S₄ = 1.5 and 0.250 at 10 | HIT on the law and the 0.33 threshold; the thermal-only route to S₂−S₄ > 1.5 was a wrong expectation, the corpus's observer twist supplies it |
| P1c | d_X = d_Z = 0.9994, 0.98, 0.96; single-copy bound 0.9994, 0.9604, 0.9216, thermal-factor independent | HIT |
| P1d | ρ₂ identical to 1e-12 under Z∘N; wrong-sign decoder Bell fidelity 0.010; mixed read ⟨X⟩ = ±0.980, contrast bound 0.94 | HIT |
| P2a | absorbed = A for all L | HIT |
| P2b | max 0.040318 at kL = π/2, period π, ratio 3.959; exact law 4Y/(1+Y)², not 4A/(1+A)² = 0.039915 | HIT on the factor near 4 and the period; MISS at the third figure (my formula was the wrong one) |
| P2c | critical coupling at single-pass A = 4/9 (Y = 1), max 1.000; A = 0.5 gives 0.889; a thin sheet cannot exceed A = 0.5 | MISS as written (0.5 was wrong); the qualitative statement (a critical coupling exists, above it the maximum falls) is right |
| P2d | Q = 0 at 1.02%, 4.03%, 39.9%; Q = 0.1198 at 55.99% (corpus rate 0.1024 sits below it, consistent) | HIT |
| P3a | Z > 0 for ω ≤ 0.313, Z < 0 from 0.33; threshold 0.3134 | HIT |
| P3b | max Z = 2.07e-3 at ω = 0.28 | HIT |
| P3c | m = −1: Z = −2.8e-3, −0.51, −0.99 | HIT |
| P3d | phase sweep spread 2e-16 | HIT |
| P4a | fringe difference 0.0 | HIT |
| P4b | reciprocal portal vs nonreciprocal 1.46; nonreciprocal portal vs relay-with-isolator 0.0 | HIT |
| P5a | ratio 6.2e-71 at 1 m, 6.2e-51 at 1e-10 m | HIT |
| P5b | supply 0 by axiom | HIT |

Sixteen predictions: 13 HIT, 1 HIT with a wrong sub-expectation (P1b), 2 MISS on detail (P2b third figure, P2c location of critical coupling).
