#!/usr/bin/env python3
"""Growth of the structural confluence family T1 & T2 & T3 among Pierpont primes.

Every member has p - 1 = 2^a 3^b (a >= 2, b >= 1), so the family is a subset of the Pierpont primes, and
proving it infinite would prove that there are infinitely many Pierpont primes, which is open. This script
measures what can be measured: how the family grows up to 10^DIGITS, and whether T2 is a stable fraction of
the Pierpont primes, split into its three conditions.

For p = 2^a 3^b + 1 with a >= 2, b >= 1 (so p = 1 mod 4 and p = 1 mod 3):
  golden split   <=> p = +-1 mod 5 <=> 2^a 3^b = 3 mod 5 <=> a + 3b = 3 mod 4   (p = 1 mod 5 is impossible)
                     and the class a + 3b = 2 mod 4 gives 5 | p, so only three of four classes contain primes;
  phi primitive  <=> phi is a quadratic non-residue and a cubic non-residue (p - 1 has no other prime factor);
  T2             <=> golden split and phi primitive (both roots then primitive because p = 1 mod 4).
Naive heuristic: P(split) = 1/3, P(QNR) = 1/2, P(non-cube) = 2/3, so T2 is about 1/9 of Pierpont primes.
Members are certified prime by a Lucas certificate (phi has order p - 1 and p - 1 is fully factored).
"""
import json
import math
import time

from sympy import isprime, sqrt_mod

DIGITS = 150


def main():
    t0 = time.time()
    bound = 10 ** DIGITS
    rows = []
    a = 2
    while 2 ** a * 3 < bound:
        b = 1
        while 2 ** a * 3 ** b + 1 < bound:
            p = 2 ** a * 3 ** b + 1
            if isprime(p):
                rows.append((a, b, p))
            b += 1
        a += 1
    rows.sort(key=lambda r: r[2])
    cls = {0: 0, 1: 0, 2: 0, 3: 0}
    split = qnr = noncube = t2 = 0
    members, certified = [], True
    qnr_table = {}
    bins = {}
    for a, b, p in rows:
        r = (a + 3 * b) % 4
        cls[r] += 1
        is_split = p % 5 in (1, 4)
        assert is_split == (r == 3)
        d = len(str(p))
        key = (d - 1) // 25
        bins.setdefault(key, [0, 0])
        bins[key][0] += 1
        if not is_split:
            continue
        split += 1
        s = sqrt_mod(5, p)
        phi = (1 + s) * ((p + 1) // 2) % p
        assert (phi * phi - phi - 1) % p == 0
        q = pow(phi, (p - 1) // 2, p) != 1
        c = pow(phi, (p - 1) // 3, p) != 1
        qnr += q
        noncube += c
        k = (a % 4, b % 4)
        qnr_table.setdefault(k, [0, 0])
        qnr_table[k][0] += 1
        qnr_table[k][1] += q
        if q and c:
            t2 += 1
            bins[key][1] += 1
            members.append((a, b))
            certified &= pow(phi, p - 1, p) == 1
    n = len(rows)
    print(f"Pierpont primes 2^a 3^b + 1 (a >= 2, b >= 1) below 10^{DIGITS}: {n}")
    print(f"  by class (a + 3b) mod 4: {cls}   (class 2 has 5 | p, so it holds only p = 5's analogues: none)")
    print(f"  golden split: {split} ({split / n:.3f}; heuristic 1/3 = 0.333)")
    print(f"  phi a quadratic non-residue, among split: {qnr}/{split} = {qnr / split:.3f} (heuristic 0.5)")
    print(f"  phi a cubic non-residue, among split: {noncube}/{split} = {noncube / split:.3f} (heuristic 0.667)")
    print(f"  T2 (both golden roots primitive): {t2} ({t2 / n:.3f} of Pierpont primes; heuristic 1/9 = 0.111)")
    print(f"  QNR rate by (a mod 4, b mod 4) among split [count, QNR]: {dict(sorted(qnr_table.items()))}")
    print(f"  all T2 members Lucas-certified: {certified}")
    print("  counts per 25-digit band (Pierpont, T2):")
    for k in sorted(bins):
        print(f"    {25 * k + 1:>3}-{25 * k + 25:<3} digits: {bins[k][0]:4d} {bins[k][1]:4d}")
    # growth: the standard heuristic predicts Pierpont primes up to N grow linearly in log N
    ln = [math.log(p) for _, _, p in rows]
    half = [x for x in ln if x < math.log(bound) / 2]
    print(f"  Pierpont primes below 10^{DIGITS // 2}: {len(half)}, below 10^{DIGITS}: {n} (linear growth in log N predicts ratio 2)")
    first = [2 ** a * 3 ** b + 1 for a, b in members[:8]]
    print(f"  first T2 members: {first}")
    print(f"  elapsed {time.time() - t0:.1f} s")
    out = dict(digits=DIGITS, pierpont=n, classes=cls, split=split, qnr=qnr, noncube=noncube, T2=t2,
               qnr_by_ab_mod4={f"{k}": v for k, v in qnr_table.items()},
               bands={f"{25 * k + 1}-{25 * k + 25}": v for k, v in sorted(bins.items())},
               pierpont_below_half=len(half), T2_members_ab=members, certified=certified)
    with open("results/confluence_family_growth.json", "w") as f:
        json.dump(out, f, indent=1)
    print("  wrote results/confluence_family_growth.json")


if __name__ == "__main__":
    main()
