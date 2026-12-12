# Referee audit: bounded-gaps note (9136c14, 819dfc8)

Independent referee, 2026-12-01. **No fatal issues.**

**1. Frobenius description: CONFIRMED.**
- I re-derived Lemmas 3.1–3.5. The degree is 2ℓ(ℓ−1), and 20 at ℓ=5.
- M_ℓ∩Q(ζ_f)=K, using 5|f and ℓ∤f.
- σ₀ is central.
- ℓ=2: Q(i,√φ) is D₄, so it is correct to put split forms at p≡3 mod 4.
- The densities 0.787275 and 2·27A/38 reproduce.
- *Cosmetic:* the disjointness over K is used only in the density check and is unproved. Add one line using the Q(ζ_n,φ^{1/n}) argument. Also add the one line showing split-maximal ⇔ a Fibonacci primitive root exists (r, or −1/r).

**2. Pollack adaptation: CONFIRMED.** I checked it line by line against 1404.4007v3. Every step where g enters is replaced correctly:
- Lemma 3.3 → Lemma 3.8.
- Range 1 uses a fibre product over K with a class of size 1.
- Range 4 uses p | L_{2t}−2 = −N(φ^{2t}−1). This works for norm −1 because φ² has norm 1.
- In the inert torus, ord ≤ (p+1)/ℓ.
- The Thm 4.1 parity step holds.
- *Cosmetic:* make the P_ℓ disjoint, as Pollack does.

**3. Constants: CONFIRMED; citations FIXABLE.**
- Thorner Thm 1.1(2) gives 600q verbatim, so 3000.
- **The Polymath 8b theorem numbers are off by one in arXiv v1–v4.** Correct numbers: simplex = 3.8, M_k = 3.9, ε-simplex = 3.12, M_{50,1/25} = 3.13(i).
- The "any b" reading is literal. Lemma 3.4 quantifies over each admissible b and its proof fixes an arbitrary one. Upgrade it to CITED.
- T0(3): Thorner Rem. 1.9 has no proof. Cite BFTB 1311.7003 Cor. 3 instead (consecutive, ≤ D·C_m).
- All 7 tuples re-certified with my own code.
- *Cosmetic:* re-running `verify_tuples.py` crashes with KeyError, because it globs its own output. Without that file, the output is identical.

**4. Prop. B: CONFIRMED** (elementary). Reading it as a barrier stays ASSERTED.
- *Literature:* I found no bounded-gap result for two different prescribed classes.
- The AIM 2014 "Bounded gaps" problem list has Pollack asking for p<q with q−p≡2 (mod 4) bounded, which is the mod-4 analogue. It also has Maynard calling this parity-related, and Freiberg asking for p_n≡a, p_{n+1}≡b.
- Lau 2409.12819v2 (Jul 2026) says a prescribed non-constant pattern is "beyond the reach".
- Shiu, BFTB, Maynard 1405.2593 and Thorner all prove same-class results.
- *Fix:*
  - The note misquotes Lau. Lau proves that *some* patterns occur.
  - Consecutive mixed pairs at unbounded gaps are trivial, so always say "bounded".
  - "Conditionally or not" should read "under GRH/EH/GEH".
  - Cite the AIM list.

**5. Numerics: CONFIRMED.**
- The hashes match the files and the 9136c14 blobs.
- 9136c14 holds only the preregistration files and predict.py. measure.py first appears in 819dfc8.
- I recounted from the CSV: C1b (ℓ=3,5,7,13), three C2 rows, and C3 (IS 835/2734, SS 659/2697, h36 2516/2752). All are identical.
- ord_C equals a from-scratch order for 5,188 primes.
- Git cannot exclude an earlier look; 835 is disclosed as not blind.

**6. Novelty:** I found no prior T1(a) or T1(b) in Pollack, Baker–Pollack II, Troupe 1503.06634, Moree §6.1.1 and item 24, or the web. ASSERTED, not exhaustive (no MathSciNet). T1 is a correct, routine adaptation.

## Labels
- T0(1) and T0(2): PROVED (cited).
- T0(3): CITED (BFTB).
- T1(a)–(c): PROVED under GRH; unchanged steps cited.
- Prop. B: PROVED.
- T2: NOT PROVED, believed open (ASSERTED, citing AIM and Lau).
- Conjecture G: MEASURED, not blind.

## Evidence appendix
- My script: `/private/tmp/claude-501/-Users-jakeholl-domains/d8375705-943f-4e86-9b16-eb15b705c317/scratchpad/audit_check.py`. It runs in 1.4 s as a single process and imports nothing from `checks/`.
- C_G = 0.1297645.
- Papers read in full text: Pollack v3; Polymath v1–v4; Thorner v5; BFTB v3; Maynard 1405.2593v2 and 1910.13450; Lau v2; Baker–Pollack; Moree v2; the AIM list (Wayback snapshot 2024-11-22).
