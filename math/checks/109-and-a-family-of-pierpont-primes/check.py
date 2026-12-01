"""Checks for 'The prime 109 and a family of Pierpont primes'.

Exact integer arithmetic. Runs in a few seconds.
  python3 check.py
"""
from sympy import isprime, primerange

ok = True


def golden_roots(p):
    return [r for r in range(p) if (r * r - r - 1) % p == 0] if p < 10**6 else None


def is_primitive(g, p, qs):
    return all(pow(g, (p - 1) // q, p) != 1 for q in qs)


def sqrt_mod(a, p):
    """Tonelli-Shanks; p odd prime, a a square."""
    a %= p
    if a == 0:
        return 0
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    return r


def pierpont(bound):
    out = []
    a = 2
    while 2**a < bound:
        b = 1
        while 2**a * 3**b + 1 < bound:
            p = 2**a * 3**b + 1
            if isprime(p):
                out.append((p, a, b))
            b += 1
        a += 1
    return sorted(out)


def traits(p, a, b):
    t1 = p % 4 == 1
    t2 = False
    if p % 5 in (1, 4):
        r = sqrt_mod(5, p) * pow(2, -1, p) % p
        g1, g2 = (pow(2, -1, p) + r) % p, (pow(2, -1, p) - r) % p
        assert (g1 * g1 - g1 - 1) % p == 0 and (g2 * g2 - g2 - 1) % p == 0
        t2 = is_primitive(g1, p, (2, 3)) and is_primitive(g2, p, (2, 3))
    j = max(a, b)
    six_prim = is_primitive(6, p, (2, 3))
    t4 = six_prim and 6**j % (p - 1) == 0 and 6**j // (p - 1) <= 3
    return t1, t2, t4, six_prim


# 1. Smallest member: every prime p < 110 with p-1 = 2^a 3^b (a>=2, b>=1), and T2 there.
small = [(p, a, b) for p, a, b in pierpont(110)]
print("T3 primes below 110:", [p for p, _, _ in small], " residues mod 5:", [p % 5 for p, _, _ in small])
fam_small = [p for p, a, b in small if all(traits(p, a, b)[:2])]
ok &= [p for p, _, _ in small] == [13, 37, 73, 97, 109] and fam_small == [109]
ok &= golden_roots(109) == [11, 99] and all(is_primitive(g, 109, (2, 3)) for g in (11, 99))

# 2. Family below 10^30, and the base-6 trait on all T3 primes below 10^60.
P30 = pierpont(10**30)
family = [p for p, a, b in P30 if all(traits(p, a, b)[:2])]
print("structural family below 10^30:", len(family), "members; first ten:", family[:10])
ok &= family[:7] == [109, 3889, 10369, 139969, 839809, 1179649, 5038849]
P60 = pierpont(10**60)
t4_all = [p for p, a, b in P60 if traits(p, a, b)[2]]
six_prim = [p for p, a, b in P60 if traits(p, a, b)[3]]
print("Pierpont primes (a>=2,b>=1) below 10^60:", len(P60), "; with T4:", t4_all, "; with 6 primitive:", six_prim)
ok &= t4_all == [13, 109]
fam60 = [(p, a, b) for p, a, b in P60 if all(traits(p, a, b)[:2])]
# Lucas certificate: a golden root g with g^(p-1) = 1 and g^((p-1)/q) != 1 for q = 2, 3 proves p prime.
cert = 0
for p, a, b in fam60:
    r = sqrt_mod(5, p) * pow(2, -1, p) % p
    g = (pow(2, -1, p) + r) % p
    cert += pow(g, p - 1, p) == 1 and pow(g, (p - 1) // 2, p) != 1 and pow(g, (p - 1) // 3, p) != 1
print("structural family below 10^60:", len(fam60), "members; Lucas-certified:", cert)
ok &= cert == len(fam60)
print("T1 & T2 & T3 & T4 below 10^60:", [p for p, a, b in P60 if all(traits(p, a, b)[:3])])
ok &= [p for p, a, b in P60 if all(traits(p, a, b)[:3])] == [109]

# 3. Lemma: golden roots exist on a Pierpont prime iff a + 3b = 3 mod 4; never p = 1 mod 5.
for p, a, b in P60:
    ok &= p % 5 != 1 and ((p % 5 == 4) == ((a + 3 * b) % 4 == 3))
print("golden-splitting criterion on all", len(P60), "primes:", ok)

# 4. Shanks: for p = 1 mod 4 with golden roots, both roots are primitive or neither (p < 20000).
for p in primerange(7, 20000):
    if p % 4 == 1 and p % 5 in (1, 4):
        qs = [q for q in primerange(2, p) if (p - 1) % q == 0]
        g1, g2 = golden_roots(p)
        ok &= is_primitive(g1, p, qs) == is_primitive(g2, p, qs)
print("Shanks pairing below 20000:", ok)

# 5. Theorem case analysis: p = 4*3^b + 1 with c = 2^(j-2) 3^(j-b) <= 3.
cands = [4 * 3**b + 1 for b in range(1, 6) if (2 ** (max(2, b) - 2) * 3 ** (max(2, b) - b)) <= 3]
print("case-analysis candidates:", cands)
ok &= cands == [13, 37, 109]
print("ALL CHECKS PASSED" if ok else "FAILURE")
