"""Formula-only predictions for the bounded-gaps note (no golden orders, no prime table).

Inputs: only the primes below X = 10^6 (own sieve) and the factorizations of p - 1 and p + 1.
Outputs prereg/predictions.json. Models:
  * Per-prime Kummer model. Inert p: P(max) = prod_{odd l | p+1} (1 - 1/l).
    Split p: P(max) = [1/2 if p = 1 mod 4 else 1] * prod_{odd l | p-1} (1 - 1/l).
  * Artin-type product for a residue class that forces l outside the Kummer set for l <= D0:
    prod_{odd l > D0, l != 5} (1 - 1/(l(l-1))).
  * Hardy-Littlewood pair constant with local Kummer weights (see local_pair_factor) times
    int_2^X dt / log^2 t.
"""
import json
import math
from pathlib import Path

import numpy as np

X = 10 ** 6
LMAX_PRODUCT = 2 * 10 ** 6  # truncation of the infinite products (error ~ 1/LMAX)


def spf_sieve(n):
    spf = np.zeros(n + 1, dtype=np.int64)
    for i in range(2, n + 1):
        if spf[i] == 0:
            spf[i] = i
            if i * i <= n:
                sl = spf[i * i :: i]
                sl[sl == 0] = i
    return spf


def odd_prime_factors(m, spf):
    out = set()
    while m > 1:
        q = int(spf[m])
        out.add(q)
        m //= q
    out.discard(2)
    return out


def leg5(p):
    return 1 if p % 5 in (1, 4) else (-1 if p % 5 in (2, 3) else 0)


def q_max(p, spf):
    """Per-prime model probability that p (>5) is golden-maximal, from p -/+ 1 only."""
    if leg5(p) == -1:
        q = 1.0
        for l in odd_prime_factors(p + 1, spf):
            q *= 1 - 1 / l
        return q
    q = 0.5 if p % 4 == 1 else 1.0
    for l in odd_prime_factors(p - 1, spf):
        q *= 1 - 1 / l
    return q


def primes_list(n):
    s = np.ones(n + 1, bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i :: i] = False
    return np.nonzero(s)[0]


ALLP = primes_list(LMAX_PRODUCT)


def artin_tail(D0):
    out = 1.0
    for l in ALLP:
        l = int(l)
        if l > D0 and l != 5 and l != 2:
            out *= 1 - 1 / (l * (l - 1))
    return out


# ---- class predicates -------------------------------------------------------------------
def cls_T1I(p, D0):
    if p % 30 not in (7, 13):
        return False
    return all(p % l != l - 1 for l in (7, 11, 13, 17, 19, 23, 29, 31) if l <= D0)


def cls_T1S(p, D0):
    if p % 60 != 59:
        return False
    return all(p % l != 1 for l in (7, 11, 13, 17, 19, 23, 29, 31) if l <= D0)


# ---- HL pair constant with Kummer weights ---------------------------------------------------
def kummer_w(t, a, l):
    """Local Kummer weight of residue a mod l (l odd) for a prime of type t ('I' or 'S')."""
    if l == 5:
        return 0.8 if (t == "S" and a % 5 == 1) else 1.0
    eps = -1 if t == "I" else 1
    return 1 - 1 / l if a % l == eps % l else 1.0


def local_pair_factor(l, h, t1, t2, allowed1, allowed2, kummer=True):
    """(l/(l-1))^2 * (1/l) * sum over a mod l with a, a+h allowed of w1(a) w2(a+h).
    For l = 2 the modulus 4 is used (the split 2-adic condition lives mod 4)."""
    if l == 2:
        tot = 0.0
        for a in range(4):
            b = (a + h) % 4
            if a % 2 == 0 or b % 2 == 0 or not allowed1(a, 4) or not allowed2(b, 4):
                continue
            w1 = 0.5 if (kummer and t1 == "S" and a == 1) else 1.0
            w2 = 0.5 if (kummer and t2 == "S" and b == 1) else 1.0
            tot += w1 * w2
        return 4 * tot / 4  # (4/2)^2 * (1/4)
    tot = 0.0
    for a in range(l):
        b = (a + h) % l
        if a == 0 or b == 0 or not allowed1(a, l) or not allowed2(b, l):
            continue
        w1 = kummer_w(t1, a, l) if kummer else 1.0
        w2 = kummer_w(t2, b, l) if kummer else 1.0
        tot += w1 * w2
    return (l / (l - 1)) ** 2 * tot / l


def generic_tail(h, t1, t2, Lstart, kummer=True):
    """Product over odd primes l >= Lstart (l != 5) of local factors with no class constraint,
    computed in closed form."""
    e1 = -1 if t1 == "I" else 1
    e2 = 1 if t2 == "S" else -1
    out = 1.0
    for l in ALLP:
        l = int(l)
        if l < Lstart or l == 5 or l == 2:
            continue
        hl = h % l
        nallowed = l - 1 if hl == 0 else l - 2
        if not kummer:
            out *= (l / (l - 1)) ** 2 * nallowed / l
            continue
        a1 = e1 % l                    # residue where p's Kummer weight applies
        a2 = (e2 - h) % l              # residue a where (a+h)'s Kummer weight applies
        ok = lambda a: a != 0 and (a + h) % l != 0
        s = nallowed
        if ok(a1):
            s -= 1 / l
        if ok(a2):
            s -= 1 / l
        if a1 == a2 and ok(a1):
            s += 1 / l ** 2
        out *= (l / (l - 1)) ** 2 * s / l
    return out


def li2(x, h=0):
    # int_2^x dt / (log t log(t+h)), Simpson on a log grid
    n = 200000
    u = np.linspace(math.log(2), math.log(x), n + 1)
    t = np.exp(u)
    f = t / (np.log(t) * np.log(t + h))
    w = np.ones(n + 1); w[1:-1:2] = 4; w[2:-1:2] = 2
    return float((u[1] - u[0]) / 3 * (w * f).sum())


def pair_constant(h, t1, t2, small_allowed1, small_allowed2, forced_upto, kummer=True):
    """Full HL-Kummer constant. small_allowed*(a, m) encode the class constraints for moduli
    4, 3, 5 and the forced primes 7 <= l <= forced_upto (where the Kummer weight is then 1)."""
    c = 1.0
    for l in (2, 3, 5):
        c *= local_pair_factor(l, h, t1, t2, small_allowed1, small_allowed2, kummer)
    for l in ALLP:
        l = int(l)
        if 7 <= l <= forced_upto:
            c *= local_pair_factor(l, h, t1, t2, small_allowed1, small_allowed2, kummer=False)
    c *= generic_tail(h, t1, t2, max(7, forced_upto + 1), kummer)
    return c


def main():
    spf = spf_sieve(X + 64)
    P = [int(p) for p in primes_list(X + 64) if p >= 7]
    Pset = set(P)
    Pin = [p for p in P if p < X]
    out = {"X": X, "n_primes_ge7": len(Pin), "LMAX_PRODUCT": LMAX_PRODUCT}

    # C1(b): Frobenius = sigma_0 (inert) / identity (split) densities in Gal(M_l/Q)
    c1 = {}
    for l in (3, 7, 11, 13):
        c1[f"inert_sigma0_l{l}"] = len(Pin) / (2 * l * (l - 1))
        c1[f"split_identity_l{l}"] = len(Pin) / (2 * l * (l - 1))
    c1["split_identity_l5"] = len(Pin) / 20
    c1["inert_sigma0_l5"] = 0.0
    c1["note"] = "expected counts among primes 7 <= p < 10^6 (all primes as denominator)"
    out["C1b_expected_counts"] = c1

    # C2: maximal fraction in the tuple classes
    c2 = {}
    for name, pred in (("T1-I", cls_T1I), ("T1-S", cls_T1S)):
        for D0 in (5, 13, 31):
            S = [p for p in Pin if pred(p, D0)]
            qs = [q_max(p, spf) for p in S]
            c2[f"{name}_D0={D0}"] = {
                "n_primes_in_class": len(S),
                "artin_fraction": artin_tail(D0),
                "artin_expected": artin_tail(D0) * len(S),
                "model_expected": float(sum(qs)),
                "model_sd": float(math.sqrt(sum(q * (1 - q) for q in qs))),
            }
    out["C2_class_fraction"] = c2

    # C3: pairs (p, p+h) both maximal
    def ty(p):
        return "I" if leg5(p) == -1 else "S"

    tests = [
        # name, h, t1, t2, extra predicate on (p, q)
        ("IS_twins_h2", 2, "I", "S", lambda p, q: True),
        ("SI_twins_h2", 2, "S", "I", lambda p, q: True),
        ("SS_twins_h2", 2, "S", "S", lambda p, q: True),
        ("T1I_h6", 6, "I", "I", lambda p, q: cls_T1I(p, 5) and cls_T1I(q, 5)),
        ("T1I_h30", 30, "I", "I", lambda p, q: cls_T1I(p, 5) and cls_T1I(q, 5)),
        ("T1I_h36", 36, "I", "I", lambda p, q: cls_T1I(p, 5) and cls_T1I(q, 5)),
    ]
    # local class constraints for the HL constants (moduli 4, 3, 5); forced classes only for T1I
    def allow_type(t, forced):
        def f(a, m):
            if m == 5:
                return (a % 5 in (2, 3)) if t == "I" else (a % 5 in (1, 4))
            if forced and m == 3:
                return a % 3 == 1
            return True
        return f

    c3 = {}
    for name, h, t1, t2, extra in tests:
        forced = name.startswith("T1I")
        pairs = [p for p in Pin if (p + h) in Pset and ty(p) == t1 and ty(p + h) == t2 and extra(p, p + h)]
        qq = [q_max(p, spf) * q_max(p + h, spf) for p in pairs]
        A1, A2 = allow_type(t1, forced), allow_type(t2, forced)
        CK = pair_constant(h, t1, t2, A1, A2, forced_upto=5, kummer=True)
        C0 = pair_constant(h, t1, t2, A1, A2, forced_upto=5, kummer=False)
        I2 = li2(X, h)
        c3[name] = {
            "h": h, "types": t1 + t2, "forced_T1I_classes_mod30": forced,
            "n_prime_pairs": len(pairs),
            "model_expected_both_max": float(sum(qq)),
            "model_sd": float(math.sqrt(sum(v * (1 - v) for v in qq))),
            "HL_const_pairs": C0, "HL_pred_pairs": C0 * I2,
            "HL_const_both_max": CK, "HL_pred_both_max": CK * I2,
            "HL_kummer_ratio": CK / C0,
        }
    out["C3_pairs"] = c3
    Path(__file__).with_name("prereg").mkdir(exist_ok=True)
    Path(__file__).with_name("prereg").joinpath("predictions.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
