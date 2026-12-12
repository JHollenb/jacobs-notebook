#!/usr/bin/env python3
"""Checks Section 8 of 109-and-the-confluence-primes.md (what trait T1 buys).

For p = 5, 13, 29, 109 (all p = 1 mod 4) it checks
  * Lemma 8.1   splitting p = J Jbar in Z[i], and the inert contrast at p = 3, 7, 107;
  * Theorem 8.2 the shell m^2 + n^2 = p^k has exactly the 4(k+1) modes u J^a Jbar^(k-a),
                by brute-force enumeration for k = 0..4;
  * Lemma 8.3   the p-adic evaluation phi(i) = iota, with v(phi(J)) = 1 and phi(Jbar) a unit;
  * Theorem 8.4 the one-line and two-line nullities, from the incidence matrices of the
                bin maps (k = 0..6, e = 1..4) and from the actual p^e-point Fourier
                sampling matrices along the lines j(1, +-iota)/p^e (small k and e);
  * Lemma 8.5   J = sum chi(u) chi(1-u): J Jbar = p, phi(J) = 0 mod p for iota = g^((p-1)/4),
                and J(chi, eta) = eta(2) J;
  * Theorem 8.6 sum_x eta(x^3 - 9x) = 2 eta(6) Re J, against brute-force point counts of
                y^2 = x^3 - 9x;
  * Corollary 8.7 the overlap <v, u> = J/(p-1);
  * the worked numbers at 109 quoted in the note.
Exit status 0 and "ALL PASS" if every check holds.  Needs numpy and sympy.
"""
import sys
import time
from math import isqrt

import numpy as np
from sympy import primitive_root

T0 = time.time()
RESULTS = []


def check(name, ok):
    RESULTS.append((name, bool(ok)))
    print(("PASS  " if ok else "FAIL  ") + name)


# ---- Gaussian integers as pairs (m, n) = m + n i ---------------------------------------
def gmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def gconj(x):
    return (x[0], -x[1])


def gpow(x, k):
    r = (1, 0)
    for _ in range(k):
        r = gmul(r, x)
    return r


UNITS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def two_squares(p):
    """Return (a, b) with a^2 + b^2 = p, 0 < a < b, by search."""
    for a in range(1, isqrt(p) + 1):
        b2 = p - a * a
        b = isqrt(b2)
        if b * b == b2:
            return a, b
    raise ValueError(p)


def brute_shell(n):
    """All (m, n) in Z^2 with m^2 + n^2 = N, N given."""
    out = set()
    r = isqrt(n)
    for m in range(-r, r + 1):
        t = n - m * m
        s = isqrt(t)
        if s * s == t:
            out.add((m, s))
            out.add((m, -s))
    return out


def shell_modes(J, p, k):
    Jb = gconj(J)
    modes = []
    for a in range(k + 1):
        w = gmul(gpow(J, a), gpow(Jb, k - a))
        for u in UNITS:
            modes.append((a, gmul(u, w)))
    return modes  # list of (a, (m, n))


# ---- p-adic square root of -1 mod p^E ---------------------------------------------------
def sqrt_minus1(p, E, base):
    """Lift base (base^2 = -1 mod p) to a root of x^2 + 1 mod p^E by Newton iteration."""
    mod = p ** E
    x = base % p
    prec = p
    while prec < mod:
        prec = min(prec * prec, mod)
        x = (x - (x * x + 1) * pow(2 * x, -1, prec)) % prec
    assert (x * x + 1) % mod == 0
    return x


def phi_val(z, iota, mod):
    return (z[0] + z[1] * iota) % mod


def vp(x, p, cap):
    if x == 0:
        return cap
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


# ---- quartic character and Jacobi sums --------------------------------------------------
def quartic_tables(p, g):
    chi = [None] * p  # chi[u] in Z[i] as pair; chi[0] = (0,0)
    chi[0] = (0, 0)
    x = 1
    vals = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    for s in range(p - 1):
        chi[x] = vals[s % 4]
        x = x * g % p
    return chi


def jacobi(chi_a, chi_b, p):
    re = im = 0
    for u in range(p):
        a = chi_a[u]
        b = chi_b[(1 - u) % p]
        z = gmul(a, b)
        re += z[0]
        im += z[1]
    return (re, im)


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


# ======================================================================================
PRIMES = [5, 13, 29, 109]

# ---- Lemma 8.1 -------------------------------------------------------------------------
for p in PRIMES:
    a, b = two_squares(p)
    J = (a, b)
    Jb = gconj(J)
    ok = gmul(J, Jb) == (p, 0)
    # J and Jbar are not associate
    ok = ok and all(gmul(u, J) != Jb for u in UNITS)
    # J is prime of norm p: no factor of norm strictly between 1 and p; norm p prime suffices
    check(f"Lemma 8.1 p={p}: p = J Jbar, J={a}+{b}i, non-associate", ok)
for p in (3, 7, 107):
    ok = True
    for k in range(0, 5):
        if p ** k > 2 * 10 ** 6:
            continue
        sh = brute_shell(p ** k)
        want = 4 if k % 2 == 0 else 0
        axial = {(u[0] * p ** (k // 2), u[1] * p ** (k // 2)) for u in UNITS} if k % 2 == 0 else set()
        ok = ok and len(sh) == want and sh == axial
    check(f"Lemma 8.1(b) inert p={p}: shell has 4 axial modes for k even, 0 for k odd", ok)

# ---- Theorem 8.2 -----------------------------------------------------------------------
for p in PRIMES:
    a, b = two_squares(p)
    J = (a, b)
    ok = True
    for k in range(0, 5):
        sh = brute_shell(p ** k)
        mods = shell_modes(J, p, k)
        mset = {z for _, z in mods}
        ok = ok and len(sh) == 4 * (k + 1) and len(mods) == len(mset) and mset == sh
    check(f"Theorem 8.2 p={p}: shell = {{u J^a Jbar^(k-a)}}, size 4(k+1), k=0..4", ok)

# ---- Lemma 8.3 and Theorem 8.4 ----------------------------------------------------------
E_MAX = 4


def nullities_from_bins(p, k, e, J, iota_E):
    """Return (one-line nullity, two-line nullity) from the incidence matrices."""
    mod = p ** e
    modes = shell_modes(J, p, k)
    n = len(modes)
    b1 = [phi_val(z, iota_E, mod) for _, z in modes]
    b2 = [phi_val(gconj(z), iota_E, mod) for _, z in modes]
    rows1 = sorted(set(b1))
    rows2 = sorted(set(b2))
    A1 = np.zeros((len(rows1), n))
    for c, v in enumerate(b1):
        A1[rows1.index(v), c] = 1
    A2 = np.zeros((len(rows2), n))
    for c, v in enumerate(b2):
        A2[rows2.index(v), c] = 1
    r1 = np.linalg.matrix_rank(A1)
    r12 = np.linalg.matrix_rank(np.vstack([A1, A2]))
    return n - r1, n - r12


def formula1(k, e):
    return max(4 * max(k - e + 1, 0) - 1, 0)


def formula2(k, e):
    return max(4 * max(k - 2 * e + 1, 0) - 1, 0)


ADAPTED = {}
for p in PRIMES:
    a, b = two_squares(p)
    J = (a, b)
    g = primitive_root(p)
    base = pow(g, (p - 1) // 4, p)
    iota = sqrt_minus1(p, E_MAX, base)
    # choose the sign so that phi(J) is divisible by p
    mod = p ** E_MAX
    if phi_val(J, iota, p) != 0:
        iota = (-iota) % mod
    ADAPTED[p] = (J, iota)
    ok = phi_val(J, iota, p) == 0
    ok = ok and vp(phi_val(J, iota, mod), p, E_MAX) == 1
    ok = ok and phi_val(gconj(J), iota, p) != 0
    # exactly one of the two evaluations kills J mod p
    ok = ok and (phi_val(J, -iota, p) != 0)
    check(f"Lemma 8.3 p={p}: v(phi(J)) = 1, phi(Jbar) unit, exactly one sign of iota", ok)

for p in PRIMES:
    J, iota = ADAPTED[p]
    ok1 = ok2 = True
    for k in range(0, 7):
        for e in range(1, E_MAX + 1):
            n1, n2 = nullities_from_bins(p, k, e, J, iota)
            ok1 = ok1 and n1 == formula1(k, e)
            ok2 = ok2 and n2 == formula2(k, e)
    check(f"Theorem 8.4 p={p}: one-line nullity formula, k=0..6, e=1..4 (incidence matrices)", ok1)
    check(f"Theorem 8.4 p={p}: two-line nullity formula, k=0..6, e=1..4 (incidence matrices)", ok2)


def dft_nullities(p, k, e, J, iota_E):
    """Nullities from the p^e-point Fourier sampling along the lines j(1, +-iota)/p^e,
    with the phase j*(m + n*iota) mod p^e computed exactly."""
    mod = p ** e
    modes = shell_modes(J, p, k)
    n = len(modes)
    j = np.arange(mod, dtype=np.int64)[:, None]
    m = np.array([z[0] for _, z in modes], dtype=np.int64)[None, :]
    nn = np.array([z[1] for _, z in modes], dtype=np.int64)[None, :]
    io = iota_E % mod
    ph1 = (j * ((m + nn * io) % mod)) % mod
    ph2 = (j * ((m - nn * io) % mod)) % mod
    A1 = np.exp(2j * np.pi * ph1 / mod)
    A2 = np.exp(2j * np.pi * ph2 / mod)
    r1 = np.linalg.matrix_rank(A1, tol=1e-8)
    r12 = np.linalg.matrix_rank(np.vstack([A1, A2]), tol=1e-8)
    return n - r1, n - r12


for p, ecap, kcap in [(5, 3, 5), (13, 3, 4), (29, 2, 4), (109, 2, 3)]:
    J, iota = ADAPTED[p]
    ok = True
    for k in range(0, kcap + 1):
        for e in range(1, ecap + 1):
            n1, n2 = dft_nullities(p, k, e, J, iota)
            ok = ok and n1 == formula1(k, e) and n2 == formula2(k, e)
    check(f"Theorem 8.4 p={p}: nullities of the actual Fourier sampling matrices, k<={kcap}, e<={ecap}", ok)

# ---- Lemma 8.5, Theorem 8.6, Corollary 8.7 -----------------------------------------------
GEN = {5: primitive_root(5), 13: primitive_root(13), 29: primitive_root(29), 109: 11}
for p in PRIMES:
    g = GEN[p]
    chi = quartic_tables(p, g)
    chib = [(z[0], -z[1]) for z in chi]
    eta = [legendre(u, p) for u in range(p)]
    J = jacobi(chi, chi, p)
    Jb = gconj(J)
    ok = gmul(J, Jb) == (p, 0)
    check(f"Lemma 8.5(a) p={p}: J = {J[0]}{J[1]:+d}i, J Jbar = p", ok)
    iota = pow(g, (p - 1) // 4, p)
    check(f"Lemma 8.5(b) p={p}: J maps to 0 under i -> g^((p-1)/4) = {iota} mod p",
          (J[0] + J[1] * iota) % p == 0)
    # J(chi, eta) = eta(2) J
    etaZ = [(eta[u], 0) for u in range(p)]
    Jce = jacobi(chi, etaZ, p)
    check(f"Lemma 8.5(c) p={p}: J(chi, eta) = eta(2) J", Jce == (eta[2 % p] * J[0], eta[2 % p] * J[1]))
    # trace
    S = sum(legendre(x ** 3 - 9 * x, p) for x in range(p))
    ok = S == 2 * legendre(6, p) * J[0]
    npts = 1 + sum(1 + legendre(x ** 3 - 9 * x, p) for x in range(p))  # affine + infinity
    ok = ok and (p + 1 - npts) == -S
    check(f"Theorem 8.6 p={p}: sum eta(x^3-9x) = {S} = 2 eta(6) Re J; #E(F_p) = {npts}", ok)
    # overlap
    u = np.array([complex(*chi[a]) for a in range(p)]) / np.sqrt(p - 1)
    v = np.array([complex(*chib[(1 - a) % p]) for a in range(p)]) / np.sqrt(p - 1)
    ov = np.vdot(v, u)  # sum conj(v) u
    ok = abs(np.linalg.norm(u) - 1) < 1e-12 and abs(np.linalg.norm(v) - 1) < 1e-12
    ok = ok and abs(ov - complex(*J) / (p - 1)) < 1e-12 and abs(abs(ov) - np.sqrt(p) / (p - 1)) < 1e-12
    check(f"Corollary 8.7 p={p}: <v,u> = J/(p-1), modulus sqrt(p)/(p-1)", ok)


# ---- primary associate (classical; quoted in the note after Lemma 8.5) -------------------------
ok = True
for p in (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109):
    g = primitive_root(p)
    chi = quartic_tables(p, g)
    J = jacobi(chi, chi, p)
    sgn = -(chi[p - 1][0])  # -chi(-1), chi(-1) = +-1
    a, b = sgn * J[0], sgn * J[1]
    ok = ok and b % 2 == 0 and a % 2 == 1 and (a + b) % 4 == 1
check("-chi(-1) J_chi is primary (b even, a + b = 1 mod 4) for 13 primes p = 1 mod 4", ok)

# ---- worked numbers at 109 ---------------------------------------------------------------
p = 109
chi = quartic_tables(p, 11)
J = jacobi(chi, chi, p)
check("109: chi(11) = i gives J = 3+10i", J == (3, 10))
check("109: 3^2 + 10^2 = 109", 3 * 3 + 10 * 10 == 109)
check("109: iota = 11^27 = 76 and 3 + 10*76 = 763 = 7*109", pow(11, 27, 109) == 76 and 3 + 10 * 76 == 7 * 109)
check("109: under i -> 33 (= -76), J -> 6 and Jbar -> 0 mod 109",
      (3 + 10 * 33) % 109 == 6 and (3 - 10 * 33) % 109 == 0)
check("109: eta(2) = -1, eta(3) = +1, eta(6) = -1", (legendre(2, 109), legendre(3, 109), legendre(6, 109)) == (-1, 1, -1))
S = sum(legendre(x ** 3 - 9 * x, 109) for x in range(109))
check("109: sum eta(x^3-9x) = -6, a_109 = 6, #E = 104", S == -6 and 110 + S == 104 and 110 - (110 + S) == 6)
J1 = shell_modes((3, 10), 109, 1)
check("109 shell k=1: the 8 points (+-3,+-10), (+-10,+-3)",
      {z for _, z in J1} == {(s * 3, t * 10) for s in (1, -1) for t in (1, -1)} | {(s * 10, t * 3) for s in (1, -1) for t in (1, -1)})
J2 = {z for _, z in shell_modes((3, 10), 109, 2)}
want2 = ({(s * 91, t * 60) for s in (1, -1) for t in (1, -1)} | {(s * 60, t * 91) for s in (1, -1) for t in (1, -1)}
         | {(109, 0), (-109, 0), (0, 109), (0, -109)})
check("109 shell k=2: the 12 points (+-91,+-60), (+-60,+-91), (+-109,0), (0,+-109); J^2 = -91+60i",
      J2 == want2 and gpow((3, 10), 2) == (-91, 60))
Jad, iota109 = ADAPTED[109]
rk1 = [12 - nullities_from_bins(109, 2, e, Jad, iota109)[0] for e in (1, 2, 3)]
rk2 = [12 - nullities_from_bins(109, 2, e, Jad, iota109)[1] for e in (1, 2, 3)]
check("109 k=2 ranks at e=1,2,3: one line 5,9,12; two lines 9,12,12", rk1 == [5, 9, 12] and rk2 == [9, 12, 12])
# resolution thresholds
ok = True
for k in range(0, 9):
    for e in range(1, 6):
        ok = ok and ((formula1(k, e) == 0) == (e >= k + 1)) and ((formula2(k, e) == 0) == (2 * e >= k + 1))
check("full resolution thresholds: one line iff e >= k+1; two lines iff 2e >= k+1", ok)

# ---- summary --------------------------------------------------------------------------------
bad = [n for n, ok in RESULTS if not ok]
print(f"\n{len(RESULTS) - len(bad)}/{len(RESULTS)} checks passed in {time.time() - T0:.1f} s")
print("ALL PASS" if not bad else "FAIL: " + "; ".join(bad))
sys.exit(1 if bad else 0)
