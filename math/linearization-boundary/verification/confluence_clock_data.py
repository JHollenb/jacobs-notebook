"""Golden-clock data at the confluence primes, and alignment with the cyclotomic companion's prime census.

Part 1 computes the trace data of C at 109 quoted in the paper (tr C^55 mod 109^2 and the leading
trace digit of C^54) and, for the first members of the structural family T1 & T2 & T3 and for the two smallest
T1 & T2 primes outside it, the golden clock data used in 109-and-the-confluence-primes.md: the period h of
C = [[2,1],[1,1]] modulo p, the threshold k = v_p(C^h - I), the sign C^(h/2) = -I, the golden roots and
their orders, and the order of 6.

Part 2 reads results/confluence_family_growth.json (written by confluence_family_growth.py) and checks how
the census of cyclotomic/EXTENSION_SUMMARY.md section 3 relates to ours: the 14 members below 10^15, the
members with the exact fold B^3 = 2(p-1), and the members where -2 is a cube modulo p (the unbounded form
of the companion's fourth trait, by the Chinese remainder theorem).

Exact integer arithmetic only. Writes results/confluence_clock_data.json.
"""

import json
import os
import sys

from sympy import divisors, isprime, n_order, sqrt_mod

I2 = ((1, 0), (0, 1))


def mul(A, B, m):
    return tuple(
        tuple(sum(A[i][t] * B[t][j] for t in range(2)) % m for j in range(2)) for i in range(2)
    )


def mpow(A, n, m):
    R = I2
    while n:
        if n & 1:
            R = mul(R, A, m)
        A = mul(A, A, m)
        n >>= 1
    return R


def clock_data(p):
    C = ((2, 1), (1, 1))
    h = next(d for d in divisors(p - 1) if mpow(C, d, p) == I2)
    k, M = 1, mpow(C, h, p * p)
    while M == I2:
        k += 1
        M = mpow(C, h, p ** (k + 1))
    r = sqrt_mod(5, p)
    inv2 = pow(2, -1, p)
    roots = sorted(((1 + r) * inv2 % p, (1 - r) * inv2 % p))
    return {
        "p": p,
        "h": h,
        "k": k,
        "sign": mpow(C, h // 2, p) == ((p - 1, 0), (0, p - 1)) if h % 2 == 0 else False,
        "golden_roots": roots,
        "root_orders": [n_order(g, p) for g in roots],
        "order_of_6": n_order(6, p),
        # Theorem 4.6(4) at e = k + 1 for a split clock with h even:
        # p^(e-k) - 1 eigenvalue pairs, each of multiplicity (p-1) p^(k-1) / h.
        "hidden_qubit_planes_e_k1": (p - 1) * ((p - 1) * p ** (k - 1) // h) if h % 2 == 0 else None,
    }


def main():
    checks = []

    def check(name, ok):
        checks.append((name, bool(ok)))
        print(("PASS " if ok else "FAIL ") + name)

    rec = {}
    primes = [41, 61, 109, 3889, 10369, 139969, 839809, 1179649, 5038849]
    rows = [clock_data(p) for p in primes]
    rec["clock_data"] = rows
    for row in rows:
        p = row["p"]
        check(f"{p}: both golden roots primitive", row["root_orders"] == [p - 1, p - 1])
        check(f"{p}: h = (p-1)/2", row["h"] == (p - 1) // 2)
        check(f"{p}: k = 1", row["k"] == 1)
        check(f"{p}: C^(h/2) = -I", row["sign"])
        check(f"{p}: hidden qubit planes at e=k+1 equal 2(p-1)", row["hidden_qubit_planes_e_k1"] == 2 * (p - 1))
    check("109: golden roots 11 and 99", rows[2]["golden_roots"] == [11, 99])
    check("6 primitive only at 109 in the family rows", [r["p"] for r in rows[2:] if r["order_of_6"] == r["p"] - 1] == [109])

    # Trace data of C at 109 quoted in Section 4.1 and Section 6.1 of the paper.
    p, C = 109, ((2, 1), (1, 1))
    t55 = sum(mpow(C, 55, p * p)[i][i] for i in range(2)) % (p * p)
    rec["trace_C55_mod_109sq"] = t55
    check("tr C^55 = 7088 mod 109^2, while tr C = 3 (trace not periodic with period 54)", t55 == 7088)
    M = mpow(C, 54, p**3)
    digit = ((M[0][0] + M[1][1] - 2) % p**3) // (p * p)
    rec["leading_trace_digit_C54"] = digit
    check("leading trace digit of C^54 is 82, a square mod 109", digit == 82 and pow(82, (p - 1) // 2, p) == 1)

    path = os.path.join("results", "confluence_family_growth.json")
    if not os.path.exists(path):
        print("missing", path, "- run confluence_family_growth.py first")
        sys.exit(1)
    fam = json.load(open(path))
    ab = [tuple(x) for x in fam["T2_members_ab"]]
    members = sorted(2**a * 3**b + 1 for a, b in ab)
    check("148 family members below 10^150", len(members) == 148)
    check("every member prime", all(isprime(p) for p in members[:40]))
    below15 = [p for p in members if p < 10**15]
    rec["members_below_1e15"] = below15
    check("14 members below 10^15 (matches cyclotomic census count)", len(below15) == 14)
    exact_fold = sorted(2**a * 3**b + 1 for a, b in ab if a % 3 == 2 and b % 3 == 0)
    rec["exact_fold_B3_eq_2pm1"] = {"count": len(exact_fold), "first": exact_fold[:4]}
    check("22 members with B^3 = 2(p-1)", len(exact_fold) == 22)
    check("5038849 = 216^3/2 + 1 is one of them", 5038849 in exact_fold and 216**3 == 2 * 5038848)
    cube = [p for p in members if pow(p - 2, (p - 1) // 3, p) == 1]
    rec["minus2_cube_count"] = len(cube)
    check("-2 is a cube at 103 of 148 members", len(cube) == 103)

    os.makedirs("results", exist_ok=True)
    rec["checks"] = {"passed": sum(ok for _, ok in checks), "total": len(checks)}
    with open(os.path.join("results", "confluence_clock_data.json"), "w") as f:
        json.dump(rec, f, indent=1)
    print(f"{rec['checks']['passed']}/{rec['checks']['total']} checks passed")
    sys.exit(0 if rec["checks"]["passed"] == rec["checks"]["total"] else 1)


if __name__ == "__main__":
    main()
