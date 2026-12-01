"""Checks for 'Real quadratic fields Q(sqrt p) whose tame kernel has order p - 1'.

Exact rational arithmetic. Runs in well under a second.
  python3 check.py
"""
from fractions import Fraction
from math import pi, sqrt

from sympy import primerange


def jacobi_symbol(a, n):
    """Jacobi symbol (a/n) for odd n > 0."""
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def kronecker_char(D):
    """Primitive real character of conductor D = disc(Q(sqrt d)) as a function on 1..D."""
    def chi(a):
        if a % 2 == 0 and D % 2 == 0:
            return 0
        if D % 4 == 1:  # D = p, chi(a) = (a/p)
            return jacobi_symbol(a, D)
        # D = 4p (p = 3 mod 4) or D = 8: Kronecker symbol (D/a) for odd a
        return jacobi_symbol(D, a) if a % 2 else 0
    return chi


def disc(p):
    if p == 2:
        return 8
    return p if p % 4 == 1 else 4 * p


def bernoulli2(D):
    chi = kronecker_char(D)
    return Fraction(sum(chi(a) * a * a for a in range(1, D + 1)), D)


def w2(p):
    return {2: 48, 5: 120}.get(p, 24)


def k2_order(p):
    D = disc(p)
    v = Fraction(w2(p), 24) * bernoulli2(D)
    assert v.denominator == 1 and v > 0, (p, v)
    return int(v)


def L2(D, terms=20000):
    chi = kronecker_char(D)
    return sum(chi(n) / n**2 for n in range(1, terms))


ok = True
# 1. Table of |K_2| for primes below 250, and the coincidence set below 225.
table = {p: k2_order(p) for p in primerange(2, 250)}
hits = [p for p in primerange(2, 225) if table[p] == p - 1]
print("|K2| for p < 250:", table)
print("primes p < 225 with |K2| = p - 1:", hits)
ok &= hits == [5, 109, 197]

# 2. The analytic lower bound B_{2,chi} >= D^{3/2}/15 and the comparison with p - 1.
for p in primerange(2, 1000):
    D = disc(p)
    B = bernoulli2(D)
    ok &= float(B) >= D**1.5 / 15
    if p >= 225 or p % 4 != 1:
        ok &= D**1.5 / 15 > p - 1
print("B_{2,chi} >= D^{3/2}/15 for all p < 1000, and D^{3/2}/15 > p-1 where claimed:", ok)
ok &= 225**1.5 / 15 > 224 and all(D**1.5 / 15 > p - 1 for p, D in [(2, 8), (3, 12)])

# 3. Spot check of the functional equation B = D^{3/2} L(2,chi)/pi^2 (truncated series).
for p in [5, 13, 109, 197, 3, 7]:
    D = disc(p)
    lhs, rhs = float(bernoulli2(D)), D**1.5 * L2(D) / pi**2
    print(f"p={p} D={D} B={lhs:.6f} D^1.5 L(2)/pi^2={rhs:.6f}")
    ok &= abs(lhs - rhs) < 1e-2 * max(1, lhs)

# 4. Which of 5, 109, 197 have two distinct roots of X^2 - X - 1 mod p.
split = [p for p in hits if p != 5 and jacobi_symbol(5, p) == 1]
print("golden split among the hits:", split)
ok &= split == [109]
print("ALL CHECKS PASSED" if ok else "FAILURE")
