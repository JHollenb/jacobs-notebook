#!/usr/bin/env python3
"""Confluence-prime search: which primes meet the traits that single out 109?

Each trait is written in a form that makes sense at every prime p:
  T1  p = 1 mod 4                      (a native fourth root of unity; the quarter-turn J is split mod p)
  T2  X^2 - X - 1 splits mod p and BOTH roots are primitive roots mod p
  T3  p - 1 = 2^a 3^b with a >= 2, b >= 1  (a Pierpont prime with both clock factors present)
  T4  6 is a primitive root mod p, and the base-6 fold is short: with j = max(a, b) the least
      exponent with (p-1) | 6^j, the fold multiplier c = 6^j/(p-1) is at most 3, so 6^j = -c mod p
  T5  |K_2(O_{Q(sqrt p)})| = p - 1    (tame kernel balances the residue field; Birch-Tate)

At 109: 108 = 2^2 3^3, both golden roots 11, 99 primitive, 6^3 = 216 = 2*108 so c = 2 and
6^3 = -2 mod 109, and |K_2| = 108 (research/papers/hidden-information-109/paper.md, Cor. 5.3).

Part 1 scans every prime below LIMIT for T1, T2, T4-primitive, T3.
Part 2 scans Pierpont primes 2^a 3^b + 1 up to 10^PIERPONT_DIGITS for T1-T4; members are
certified prime by a Lucas certificate (a primitive root with p-1 fully factored).
Part 3 settles T5 for ALL primes. Birch-Tate (a theorem for real abelian fields: odd part by
Wiles 1990 (Mazur-Wiles 1984 for abelian fields), 2-part by Kolster's Appendix A to Rognes-Weibel,
JAMS 13 (2000)) gives
|K_2(O_K)| = w_2 zeta_K(-1) = (w_2/24) B_{2,chi_D} with w_2 >= 24 and D the discriminant of K.
For p = 1 mod 4, D = p and B_{2,chi} = p^{3/2} L(2,chi)/pi^2 >= p^{3/2}/15 > p - 1 once p >= 225,
so only p < 225 can balance; those are enumerated exactly. For p = 2 and p = 3 mod 4, D = 4p or 8
and the same bound gives |K_2| >= D^{3/2}/15 > p - 1 for every p; checked exactly below 20,000.
The bound and the identity are checked numerically.
"""
import json
import math
import sys
import time
from fractions import Fraction

import numpy as np
from sympy import factorint, isprime, primerange, sqrt_mod

LIMIT = 10 ** 6
PIERPONT_DIGITS = 60


def is_primitive(g, p, primes_of_pm1):
    g %= p
    if g == 0:
        return False
    return all(pow(g, (p - 1) // q, p) != 1 for q in primes_of_pm1)


def golden_roots(p):
    if p == 5:
        return [3]  # double root
    r = sqrt_mod(5, p, all_roots=True)
    if not r:
        return []
    inv2 = (p + 1) // 2
    return sorted({((1 + s) * inv2) % p for s in r})


def smooth23(n):
    a = b = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    while n % 3 == 0:
        n //= 3
        b += 1
    return (a, b) if n == 1 else None


def fold(a, b):
    j = max(a, b)
    return j, 2 ** (j - a) * 3 ** (j - b)


def traits(p, fac):
    qs = list(fac)
    t = {}
    t["T1"] = p % 4 == 1
    roots = golden_roots(p)
    t["golden_split"] = len(roots) == 2
    t["T2"] = len(roots) == 2 and all(is_primitive(r, p, qs) for r in roots)
    ab = smooth23(p - 1)
    t["T3"] = ab is not None and ab[0] >= 2 and ab[1] >= 1
    t["six_primitive"] = is_primitive(6, p, qs)
    if ab is not None:
        j, c = fold(*ab)
        t["fold"] = (j, c)
        t["T4"] = t["six_primitive"] and c <= 3
    else:
        t["fold"] = None
        t["T4"] = False
    return t, roots


def b2chi(p):
    """B_{2,chi_p} for p = 1 mod 4: (1/p) sum_{a=1}^{p-1} (a/p) a^2, exactly."""
    sq = np.zeros(p, dtype=bool)
    sq[(np.arange(1, p, dtype=np.int64) ** 2) % p] = True
    a = np.arange(1, p, dtype=np.int64)
    chi = np.where(sq[1:], 1, -1)
    S = int(np.sum(chi * a * a))
    return Fraction(S, p)


def b2chi_D(p):
    """B_{2,chi_D} = (1/D) sum_{a=1}^{D} chi_D(a) a^2 for K = Q(sqrt p), p = 2 or p = 3 mod 4 (D = 8 or 4p)."""
    if p == 2:
        D = 8
        chi = lambda a: 0 if a % 2 == 0 else (1 if a % 8 in (1, 7) else -1)
    else:
        D = 4 * p
        chi = lambda a: 0 if a % 2 == 0 or a % p == 0 else (1 if a % 4 == 1 else -1) * (1 if pow(a, (p - 1) // 2, p) == 1 else -1)
    return D, Fraction(sum(chi(a) * a * a for a in range(1, D)), D), chi


def tame_kernel_order_other(p):
    """|K_2(O_{Q(sqrt p)})| for p = 2 (w_2 = 48) and p = 3 mod 4 (w_2 = 24)."""
    w2 = 48 if p == 2 else 24
    return Fraction(w2, 24) * b2chi_D(p)[1]


def tame_kernel_order(p):
    """|K_2(O_{Q(sqrt p)})| for p = 1 mod 4 via Birch-Tate: w_2 |zeta_K(-1)| = (w_2/24) B_{2,chi}."""
    w2 = 120 if p == 5 else 24
    return Fraction(w2, 24) * b2chi(p)


def L2(p, cutoff=200000):
    prod = 1.0
    for q in primerange(2, cutoff):
        if q == p:
            continue
        chi = 1 if pow(q, (p - 1) // 2, p) == 1 else -1
        prod *= 1.0 / (1.0 - chi / q ** 2)
    return prod


def main():
    t0 = time.time()
    out = {}

    # ---------- Part 1: every prime below LIMIT ----------
    counts = dict(primes=0, T1=0, golden_split=0, T2=0, T3=0, six_primitive=0, T4=0,
                  T1_T2=0, T2_T3=0, T2_T3_T4=0)
    lists = dict(T2_below_400=[], T2_T3=[], T3=[], T2_T3_T4=[], T3_T4=[])
    for p in primerange(7, LIMIT):
        fac = factorint(p - 1)
        t, roots = traits(p, fac)
        counts["primes"] += 1
        for key in ("T1", "golden_split", "T2", "T3", "six_primitive", "T4"):
            counts[key] += t[key]
        counts["T1_T2"] += t["T1"] and t["T2"]
        if t["T2"] and p < 400:
            lists["T2_below_400"].append(p)
        if t["T3"]:
            lists["T3"].append(p)
        if t["T3"] and t["T4"]:
            lists["T3_T4"].append(p)
        if t["T2"] and t["T3"]:
            counts["T2_T3"] += 1
            lists["T2_T3"].append(p)
        if t["T2"] and t["T3"] and t["T4"]:
            counts["T2_T3_T4"] += 1
            lists["T2_T3_T4"].append(p)
        # T2 => T1 (proved in the post): check it
        assert not (t["T2"] and not t["T1"]), p
    out["part1"] = dict(limit=LIMIT, counts=counts, lists=lists)
    print(f"== Part 1: all primes 7 <= p < {LIMIT:,} ({counts['primes']:,} primes)")
    for k, v in counts.items():
        print(f"  {k:>14}: {v:,}")
    print(f"  T2 below 400: {lists['T2_below_400']}")
    print(f"  T3 (Pierpont, 4|p-1, 3|p-1) below {LIMIT:,}: {len(lists['T3'])} primes; first: {lists['T3'][:14]}")
    print(f"  T3 & T4 (short base-6 fold, 6 primitive): {lists['T3_T4']}")
    print(f"  T2 & T3: {lists['T2_T3']}")
    print(f"  T2 & T3 & T4: {lists['T2_T3_T4']}")
    print("  check: T2 implies T1 for every prime scanned")

    # ---------- Part 2: Pierpont primes up to 10^PIERPONT_DIGITS ----------
    bound = 10 ** PIERPONT_DIGITS
    rows = []
    a = 2
    while 2 ** a < bound:
        b = 1
        while 2 ** a * 3 ** b + 1 < bound:
            p = 2 ** a * 3 ** b + 1
            if isprime(p):
                fac = {2: a, 3: b}
                t, roots = traits(p, fac)
                cert = None
                if t["T2"]:
                    # Lucas certificate: root r has r^(p-1) = 1 and r^((p-1)/q) != 1 for q in {2,3}
                    r = roots[0]
                    assert (r * r - r - 1) % p == 0 and pow(r, p - 1, p) == 1
                    cert = all(pow(r, (p - 1) // q, p) != 1 for q in (2, 3))
                rows.append(dict(p=str(p), a=a, b=b, digits=len(str(p)), T1=t["T1"], T2=t["T2"],
                                 golden_split=t["golden_split"], six_primitive=t["six_primitive"],
                                 fold_j=t["fold"][0], fold_c=t["fold"][1], T4=t["T4"], lucas=cert))
            b += 1
        a += 1
    t2 = [r for r in rows if r["T2"]]
    t24 = [r for r in t2 if r["T4"]]
    short = [r for r in rows if r["fold_c"] <= 3]
    out["part2"] = dict(bound_digits=PIERPONT_DIGITS, pierpont_primes_a2_b1=len(rows),
                        T2=[(r["p"] if r["digits"] < 25 else f"2^{r['a']}*3^{r['b']}+1") for r in t2],
                        T2_T4=[(r["p"] if r["digits"] < 25 else f"2^{r['a']}*3^{r['b']}+1") for r in t24],
                        short_fold=[(r["p"], r["fold_c"], r["six_primitive"], r["T2"]) for r in short],
                        all_T2_certified=all(r["lucas"] for r in t2))
    print(f"== Part 2: Pierpont primes 2^a 3^b + 1 (a>=2, b>=1) below 10^{PIERPONT_DIGITS}: {len(rows)}")
    print(f"  T2 (both golden roots primitive): {len(t2)}: " +
          ", ".join(r["p"] if r["digits"] < 25 else f"2^{r['a']}*3^{r['b']}+1" for r in t2))
    print(f"  all T2 members Lucas-certified prime: {out['part2']['all_T2_certified']}")
    print(f"  short base-6 fold (c <= 3), any golden status: " +
          ", ".join(f"{r['p']}(c={r['fold_c']},6prim={r['six_primitive']},T2={r['T2']})" for r in short))
    print(f"  T2 & T4: " + (", ".join(r["p"] for r in t24) if t24 else "none"))

    # ---------- Part 3: T5 for all primes ----------
    print("== Part 3: tame-kernel balance |K_2(O_Q(sqrt p))| = p - 1, all primes")
    k2_check = {}
    for p in (5, 13, 109, 197):
        k2_check[p] = str(tame_kernel_order(p))
    print(f"  |K_2| at 5, 13, 109, 197: {k2_check}  (paper: 108 at 109)")
    assert tame_kernel_order(109) == 108
    small = [p for p in primerange(5, 226) if p % 4 == 1 and tame_kernel_order(p) == p - 1]
    print(f"  exhaustive p < 226 with |K_2| = p-1: {small}")
    census = [p for p in primerange(5, 20000) if p % 4 == 1 and tame_kernel_order(p) == p - 1]
    print(f"  census p < 20,000 (independent rerun of the 109 paper's census): {census}")
    # bound: B_{2,chi} >= p^{3/2}/15, checked for every p = 1 mod 4 below 20,000
    worst = min((float(b2chi(p)) / p ** 1.5, p) for p in primerange(13, 20000) if p % 4 == 1)
    print(f"  min over 13 <= p < 20,000 of B_2chi / p^1.5 = {worst[0]:.5f} at p = {worst[1]}  (proved lower bound 1/15 = {1/15:.5f})")
    ident = []
    for p in (13, 109, 197, 1009):
        lhs = str(b2chi(p))
        rhs = p ** 1.5 * L2(p) / math.pi ** 2
        ident.append((p, lhs, round(rhs, 4)))
    print(f"  identity B_2chi = p^1.5 L(2,chi)/pi^2 (Euler product to 2e5): {ident}")
    # p = 2 and p = 3 mod 4: conductor D = 8 or 4p
    other = {p: str(tame_kernel_order_other(p)) for p in (2, 3, 7, 11)}
    other_bal = [p for p in primerange(2, 20000) if (p == 2 or p % 4 == 3) and tame_kernel_order_other(p) == p - 1]
    worst3 = min((float(b2chi_D(p)[1]) / b2chi_D(p)[0] ** 1.5, p) for p in primerange(2, 20000) if p == 2 or p % 4 == 3)
    ident3 = []
    for p in (2, 3, 7, 103):
        D, B, chi = b2chi_D(p)
        L = 1.0
        for q in primerange(2, 200000):
            L *= 1.0 / (1.0 - chi(q) / q ** 2)
        ident3.append((p, str(B), round(D ** 1.5 * L / math.pi ** 2, 4)))
    print(f"  p = 2, 3 mod 4: |K_2| at 2, 3, 7, 11: {other}; balanced below 20,000: {other_bal}")
    print(f"  min B_2chi / D^1.5 = {worst3[0]:.5f} at p = {worst3[1]} (bound 1/15; then |K_2| >= D^1.5/15 > p - 1 for every p)")
    print(f"  identity B_2chi = D^1.5 L(2,chi)/pi^2: {ident3}")
    assert not other_bal and worst3[0] >= 1 / 15
    out["part3"] = dict(K2=k2_check, balanced_below_226=small, census_below_20000=census,
                        min_ratio=worst, identity=ident, K2_other=other, balanced_other_below_20000=other_bal,
                        min_ratio_other=worst3, identity_other=ident3)

    # ---------- Part 4: the two uniqueness arguments, checked ----------
    # (i) T1 & T3 & (6 primitive) forces p = 5 mod 8, i.e. a = 2: (3/p) = (p/3) = 1 when p = 1 mod 4 and
    #     3 | p-1, so 6 primitive needs (2/p) = -1. With a short fold (c <= 3) then b <= 3: p in {13, 37, 109}.
    six_prim = []
    a = 2
    while 2 ** a < bound:
        b = 1
        while 2 ** a * 3 ** b + 1 < bound:
            p = 2 ** a * 3 ** b + 1
            if isprime(p) and pow(6, (p - 1) // 2, p) != 1 and pow(6, (p - 1) // 3, p) != 1:
                six_prim.append((a, b))
            b += 1
        a += 1
    forced = [2 ** 2 * 3 ** b + 1 for b in (1, 2, 3)]
    print("== Part 4: uniqueness arguments")
    print(f"  Pierpont primes (a>=2, b>=1, < 10^{PIERPONT_DIGITS}) with 6 primitive: (a,b) = {six_prim}; all a = 2: {all(x == 2 for x, _ in six_prim)}")
    print(f"  short fold with a = 2 forces b <= 3: candidates {forced}; golden split at each: "
          f"{[(p, len(golden_roots(p)) == 2) for p in forced if isprime(p)]}")
    out["part4"] = dict(six_primitive_pierpont=six_prim, forced=forced)

    # ---------- Part 5: the orbit half of the original trait 5, written for any prime ----------
    # 109 paper Section 6.1: the 36 roots of Phi_108 mod 109 are exactly the 36 primitive roots of F_109.
    # For any prime p the analogous statement uses conductor p - 1, and it holds at every prime, because
    # the roots of Phi_{p-1} in F_p are the elements of exact order p - 1. With the conductor fixed at 108,
    # only q - 1 = 108 works. Both are checked here.
    from sympy import Poly, cyclotomic_poly, symbols, totient
    x = symbols("x")
    bad, checked = [], 0
    for p in primerange(3, 400):
        coeffs = [int(c) % p for c in Poly(cyclotomic_poly(p - 1, x), x).all_coeffs()]
        roots = set()
        for v in range(1, p):
            acc = 0
            for c in coeffs:
                acc = (acc * v + c) % p
            if acc == 0:
                roots.add(v)
        prim = {g for g in range(1, p) if is_primitive(g, p, list(factorint(p - 1)))}
        checked += 1
        if roots != prim or len(roots) != totient(p - 1):
            bad.append(p)
    fixed = []
    for q in primerange(109, 200000):
        if (q - 1) % 108:
            continue
        g = next(g for g in range(2, q) if is_primitive(g, q, list(factorint(q - 1))))
        z = pow(g, (q - 1) // 108, q)
        orbit = {pow(z, j, q) for j in range(1, 109) if math.gcd(j, 108) == 1}
        if all(is_primitive(r, q, list(factorint(q - 1))) for r in orbit):
            fixed.append(q)
    print("== Part 5: orbit half of trait 5")
    print(f"  roots of Phi_(p-1) mod p = primitive roots of F_p, all {checked} primes 3 <= p < 400: mismatches {bad}")
    print(f"  conductor fixed at 108: primes q = 1 mod 108 below 200,000 whose Phi_108 roots are primitive roots of F_q: {fixed}")
    out["part5"] = dict(primes_checked=checked, mismatches=bad, fixed_conductor_108=fixed)

    # ---------- summary ----------
    golden109 = [p for p in small if golden_roots(p) and len(golden_roots(p)) == 2]
    print("== Conjunctions")
    print(f"  T5 holds exactly at {small} among all primes (bound + exhaustion)")
    print(f"  T5 & golden split: {golden109}")
    print(f"  T2 & T3 & T5: {[p for p in lists['T2_T3'] if p in small]}")
    print(f"  elapsed {time.time() - t0:.1f} s")
    with open("results/confluence_prime_search.json", "w") as f:
        json.dump(out, f, indent=1, default=str)
    print("  wrote results/confluence_prime_search.json")


if __name__ == "__main__":
    main()
