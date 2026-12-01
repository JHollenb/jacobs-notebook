# Preregistered predictions for the three anti-* models

Written `Tue Dec 1 08:13 PST 2026` (clock read by `date` in the preceding shell call), before checks/14, 15, 16 were written or run.
Scores are appended below the line after the runs; the text above the line is not edited.

## M1. Anti-screening against the Yang–Mills strong-coupling bound (checks/14)

Model: SU(2) Wilson, β = 4/g². Three curves in lattice units: (a) the PROVED Theorem A′ gap bound m_A′(β) = ln λ′(β) with λ′ = ((w+√(w²−4))/2)², w = √(1/(βL_*) − 9) − 1, L_* = 0.354988, valid for β < β₁ = 0.1565; (b) the leading nonrigorous strong-coupling glueball estimate a·m₀₊₊ ≈ −4 ln(β/4) (one-plaquette excitation, four links); (c) the two-loop asymptotic-freedom scaling a√σ(β) = (√σ/Λ_L)(b₀g²)^{−b₁/(2b₀²)} e^{−1/(2b₀g²)}, b₀ = 22/(48π²), b₁ = 68/(48π²)², calibrated to a√σ = 0.266 at β = 2.4 (Teper), with a·m₂₊₊ = 5.5·a√σ.

- M1a. m_A′(β) → 0 as β → β₁ (the proved gap bound closes at the Dobrushin wall even though the true gap there is of order 10 in lattice units); at β = 1/109 it equals 5.5703 (the note's number), and at β = 0.10 it is below 2.
- M1b. The strong-coupling estimate at β₁ is a·m₀₊₊ ≈ 13; the AF extrapolation to β₁ gives a√σ > 50 and a·m₂ > 250, so the AF curve is meaningless there (lattice spacing far larger than the correlation length); the AF curve and the proved curve do not intersect anywhere in (0, β₁).
- M1c. The β at which the AF-extrapolated a·m₂₊₊ equals 2 ln φ = 0.9624 (the one-tick golden threshold) lies in [2.50, 2.56], consistent with the note's measured crossover between 2.5 and 2.6.
- M1d. Sign inversion: with b₀ → −b₀ (a screening theory) the "continuum" β → 0 lies inside the proved region, which is the structural reason anti-screening and the rigorous tools live at opposite ends; stated, not scored.

## M2. Negative conditional entropy against the RST ρ₂ bracket (checks/15)

Model: random qubit→qubit⊗environment Stinespring channels; the flagged island channel of checks/09; for each, ρ₂ (Pauli form), the Choi state's Rényi-2 conditional entropy H₂(R|B) = ln Tr ρ_B² − ln Tr ρ_RB², the von Neumann coherent information I_c = −S(R|B), and the erasure-model relation.

- M2a. Exact identity: H₂(R|B) = −ln(3ρ₂/2 − 1) for every channel (PROVED from Theorem B's Choi identity ρ₂ = (2/3)(1 + Tr J²/T) with T = Tr ρ_B²); so ρ₂ = 4/3 is exactly H₂(R|B) = 0, and the corpus bracket [1.960, 1.9998] is H₂(R|B) ∈ [−0.956, −0.9998] bits.
- M2b. On 3000 random channels, I_c ≤ −H₂(R|B) (coherent information never exceeds the Rényi-2 "anti-information") with no violation beyond 1e-9.
- M2c. The lower envelope: among random channels with ρ₂ ≥ 1.96, the minimum I_c exceeds 0.7 bits; among channels with ρ₂ ∈ [1.34, 1.40], some have I_c < 0 (so ρ₂ > 4/3 does not certify positive coherent information).
- M2d. For the flagged island channel of checks/09 with (p_out, p_mid) = (0.01, 0.02), I_c is within 0.05 bits of 2p_in − 1 + p_mid·(1 − h₂(q))... stated loosely: I_c ∈ [0.90, 0.99] bits, and the state-merging reading is that the diary can be merged into the island algebra with that many ebits gained per use.

## M3. Anti-Unruh / anti-Hawking against the BTZ detector (checks/16)

Model: static Unruh–DeWitt detector at radius R in BTZ (ℓ = 1), conformally coupled massless scalar, transparent boundary condition ζ = 0, infinite interaction time, response ℱ(Ω) = ∫ ds e^{−iΩs} W(s) with the image-sum Wightman function of Henderson et al. (arXiv:1911.02977), σ_n = (R²/r_h²)cosh(2πn r_h) − 1 − ((R²−r_h²)/r_h²)cosh(κ s), κ = r_h/√(R²−r_h²), T_KMS = κ/2π; the n = 0 term is the AdS-Rindler piece with the closed form ℱ₀ = (1/2)/(e^{2πΩ/κ} + 1).

- M3a. The closed form ℱ₀ agrees with direct numerical integration of the n = 0 term to 1e-6, and ℱ₀ is monotone increasing in T_KMS (no anti-Hawking from the acceleration horizon alone at ζ = 0), consistent with Garay et al.
- M3b. At M = 1/100 and Ω = 0.1, the full ℱ(T_KMS) has a decreasing range (weak anti-Hawking), as in Henderson et al. Fig. 2.
- M3c. At M = 1 (the corpus BTZ receiver's unit mass), the image terms contribute less than 1 percent of ℱ at every T_KMS in [0.01, 1], and ℱ is monotone increasing: no anti-Hawking in the corpus regime.
- M3d. The decreasing range at M = 1/100 lies at T_KMS below 0.1 (below the gap); stated with low confidence.

---

## Scores (appended after the runs, 2026-12-01 about 08:25 PST; outputs in checks/OUTPUT.txt)

| Prediction | Result | Score |
| --- | --- | --- |
| M1a | m_A′(1/109) = 5.5703 (note's value); m_A′(0.10) = 2.2306; m_A′ → 0.027 at β = 0.15649 | HIT on the wall and the 1/109 value; MISS on "below 2 at β = 0.10" (2.23) |
| M1b | strong-coupling estimate at β₁ = 12.96; AF a√σ(β₁) = 35.3, a·m₂ = 194; proved − AF has 0 sign changes in (0, β₁) | HIT (except a√σ is 35, not "> 50"; the point stands) |
| M1c | AF crossing of 2 ln φ at β = 2.566 | MISS by 0.006 outside [2.50, 2.56]; consistent with the measured crossover between 2.5 and 2.6 |
| M1d | stated, not scored | — |
| M2a | identity holds to 6.7e-16 on 3000 channels; bracket maps to [−0.956, −0.9998] bits | HIT |
| M2b | min(−H₂ − I_c) = −0.254 nats: I_c can exceed the Rényi-2 anti-information | MISS (no ordering between the collision conditional entropy and the von Neumann one) |
| M2c | random channels with ρ₂ ≥ 1.96 all have I_c = 1.000 bits; ρ₂ ∈ [1.333, 1.40) has 23% with I_c < 0; the erasure family shows the true envelope is lower, I_c = 0.771 at ρ₂ = 1.963 | HIT as stated, with the caveat that random sampling misses the erasure envelope |
| M2d | I_c = 0.9638 bits for the island toy | HIT |
| M3a | closed form agrees to 1e-6 at κ = 0.2, 1, 5; monotone | HIT (after fixing a truncated 1/s tail in my numeric integral) |
| M3b | M = 1/100: ℱ rises to 2.11 at T = 0.215 then falls to 1.36 at T = 1: weak anti-Hawking present | HIT |
| M3c | M = 1: image terms are 8–24% of ℱ, and ℱ falls from 0.2649 (T = 0.46) to 0.2624 (T = 1): weak anti-Hawking present at the 1% level | MISS on both the size of the image terms and the monotonicity |
| M3d | decreasing range at M = 1/100 is T > 0.215, above the gap 0.1 | MISS |

Fourteen scored predictions: 8 HIT, 6 MISS (M1a detail, M1c by 0.006, M2b, M3c, M3d, and M1b's "> 50" wording).
