"""Checks for golden-sampling-and-recovery.md.

Every numbered result of the note is checked here, numerically (numpy, float64) or in exact arithmetic
(integers modulo powers of 109, sympy). The exact-recovery results use the solver port in
golden_bridge_solver.py. Run from verification/. Prints one PASS/FAIL line per check and exits nonzero
if any check fails.
"""

import functools
import math
import random
import sys
import time
from decimal import Decimal, getcontext
from fractions import Fraction as Q
from itertools import combinations, product

import numpy as np
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.matrices import DomainMatrix

import golden_bridge_solver as gb

P = 109
PHI = (1 + 5**0.5) / 2
RHO = 1 / PHI
TAU = RHO**2
FAILS = []
COUNT = [0]


def check(name, ok, detail=""):
    COUNT[0] += 1
    print(("PASS" if ok else "FAIL") + "  " + name + (f"  [{detail}]" if detail else ""))
    if not ok:
        FAILS.append(name)


def vp(n, p=P):
    return gb.v_p(n, p)


def rank_mod_p(rows, p=P):
    return DomainMatrix.from_Matrix(sp.Matrix(rows)).convert_to(sp.GF(p)).rank()


def kernel_order(rows, m):
    """Number of x in (Z/m)^c with A x = 0, from the Smith form of an integer lift of A."""
    snf = smith_normal_form(sp.Matrix(rows), domain=sp.ZZ)
    r, c = snf.shape
    order = 1
    for i in range(c):
        d = int(snf[i, i]) if i < r else 0
        order *= m if d == 0 else math.gcd(d, m)
    return order


def smith_valuations(rows, p=P):
    snf = smith_normal_form(sp.Matrix(rows), domain=sp.ZZ)
    return [vp(int(snf[i, i]), p) for i in range(min(snf.shape))]


def split_primes(limit):
    return [p for p in sp.primerange(7, limit) if p % 5 in (1, 4)]


def matmul2(A, B, m):
    return tuple(tuple(sum(A[i][t] * B[t][j] for t in range(2)) % m for j in range(2)) for i in range(2))


def matpow2(A, n, m):
    R = ((1, 0), (0, 1))
    while n:
        if n & 1:
            R = matmul2(R, A, m)
        A = matmul2(A, A, m)
        n >>= 1
    return R


def period_data(p):
    """h_p = order of C = [[2,1],[1,1]] mod p and k_p = v_p(C^h - I)."""
    C = ((2, 1), (1, 1))
    I2 = ((1, 0), (0, 1))
    h = next(d for d in sp.divisors(p * p - 1) if matpow2(C, d, p) == I2)
    M = matpow2(C, h, p**6)
    k = min(vp((M[i][j] - (i == j)) % p**6, p) for i in range(2) for j in range(2))
    return h, k


# ---------------------------------------------------------------------------------------------
def section2():
    print("\n== Section 2: the golden unit at a split prime ==")
    roots1 = sorted(x for x in range(P) if (x * x - x - 1) % P == 0)
    check("L2.1 golden roots mod 109 are 11 and 99", roots1 == [11, 99])
    ok = True
    for e in range(1, 11):
        m = P**e
        g, gb_ = gb.golden_roots(P, e)
        ok &= all((r * r - r - 1) % m == 0 for r in (g, gb_))
        ok &= (g + gb_) % m == 1 and (g * gb_) % m == m - 1 and ((2 * g - 1) ** 2 - 5) % m == 0
        ok &= g % P in (11, 99) and gb_ % P in (11, 99) and g % P != gb_ % P
    check("L2.1(1) Hensel lifts to 109^e (e<=10): g+gbar=1, g*gbar=-1, (2g-1)^2=5", ok)

    rng = random.Random(1)
    e = 5
    m = P**e
    ring = gb.GoldenRing(m)
    roots = gb.golden_roots(P, e)
    ok = True
    for _ in range(300):
        x = (rng.randrange(m), rng.randrange(m))
        y = (rng.randrange(m), rng.randrange(m))
        for r in roots:
            ok &= gb.evaluate(ring.mul(x, y), r, m) == gb.evaluate(x, r, m) * gb.evaluate(y, r, m) % m
            ok &= gb.evaluate(ring.add(x, y), r, m) == (gb.evaluate(x, r, m) + gb.evaluate(y, r, m)) % m
        agree = gb.evaluate(x, roots[0], m) == gb.evaluate(x, roots[1], m)
        ok &= agree == (x[1] == 0)
    ok &= math.gcd(roots[1] - roots[0], P) == 1
    check("L2.1(1) branch maps are ring homomorphisms, jointly bijective; branches agree iff scalar", ok)

    rho_vals = sorted(pow(g, -1, P) for g in (11, 99))
    q_vals = sorted(pow(g, -2, P) for g in (11, 99))
    ok = rho_vals == [10, 98] and q_vals == [12, 100]
    ok &= all(sp.n_order(g, P) == 108 for g in (11, 99)) and all(pow(r, 54, P) == P - 1 for r in (10, 98))
    ok &= all(sp.n_order(q, P) == 54 for q in (12, 100))
    h, k = period_data(P)
    ok &= (h, k) == (54, 1)
    check("L2.1(2) at 109: rho = 10, 98 of order 108 with rho^54 = -1; q = 100, 12 of order 54 = h; k = 1", ok,
          f"h={h}, k={k}")

    ok = True
    tested = 0
    for p in split_primes(400):
        h, k = period_data(p)
        e = k + 3
        m = p**e
        qs = [pow(g, -2, m) for g in gb.golden_roots(p, e)]
        ok &= (qs[0] * qs[1]) % m == 1
        for q in qs:
            ok &= sp.n_order(q % p, p) == h
            ok &= vp((pow(q, h, m) - 1) % m, p) == k
            for t in list(range(1, 3 * h + 1)) + [h * p, -h * p, 2 * h * p * p, -7]:
                expect = 0 if t % h else k + vp(abs(t) // h, p)
                ok &= min(e, vp((pow(q, t, m) - 1) % m, p)) == min(e, expect)
        tested += 1
    check("L2.1(2,3) every split p<400: ord_p(q)=h_p, v_p(q^h-1)=k_p, v_p(q^t-1)=k_p+v_p(t/h_p) if h|t, else 0, "
          "two branches give q and q^-1", ok, f"{tested} primes")

    e = 8
    m = P**e
    ok = True
    rng = random.Random(2)
    ts = [54 * j for j in range(1, 401)] + [54 * P, -54 * P, 54 * P * P * 5, 54 * P**3] + \
        [rng.randrange(-5000, 5000) for _ in range(500)]
    for g in gb.golden_roots(P, e):
        q = pow(g, -2, m)
        for t in ts:
            if t == 0:
                continue
            expect = 0 if t % 54 else 1 + vp(abs(t) // 54)
            ok &= min(e, vp((pow(q, t, m) - 1) % m)) == min(e, expect)
    check("L2.1(3) at 109, precision 109^8: v(q^t - 1) = 1 + v_109(t/54) if 54|t, else 0", ok, f"{len(ts)} steps")

    digits = []
    for g in gb.golden_roots(P, 2):
        q = pow(g, -2, P * P)
        digits.append(((pow(q, 54, P * P) - 1) % (P * P)) // P)
    roots_order = [g % P for g in gb.golden_roots(P, 2)]
    by_root = dict(zip(roots_order, digits))
    ok = by_root == {11: 54, 99: 55}
    for p in split_primes(400):
        h, k = period_data(p)
        if k != 1:
            ok = False
            continue
        d = [((pow(pow(g, -2, p * p), h, p * p) - 1) % (p * p)) // p for g in gb.golden_roots(p, 2)]
        ok &= d[0] != 0 and (d[0] + d[1]) % p == 0
    check("L2.1(4) first digit of (q^54-1)/109 is 54 (root 11) and 55 (root 99); at every split p<400 the two "
          "digits are nonzero and sum to p", ok, f"digits {by_root}")

    ok = True
    for e in range(1, 7):
        m = P**e
        for g in gb.golden_roots(P, e):
            u = pow(g, P ** (e - 1), m)
            ok &= u % P == g % P and pow(u, 108, m) == 1
            ok &= all(pow(u, 108 // ell, m) != 1 for ell in (2, 3))
            for d in range(1, 108):
                ok &= math.gcd(1 - pow(u, d, m), P) == 1
                ok &= sum(pow(u, j * d, m) for j in range(108)) % m == 0
    check("L2.2 Teichmuller root u = g^(109^(e-1)) has order 108 mod 109^e (e<=6), 1-u^d units, "
          "sum_j u^(jd) = 0 for d != 0 mod 108", ok)


# ---------------------------------------------------------------------------------------------
def section3():
    print("\n== Section 3: the golden sampling kernel ==")
    n = 5
    r = sp.symbols("r1:5", positive=True)
    K = sp.zeros(n, n)
    for i in range(n):
        for j in range(n):
            lo, hi = min(i, j), max(i, j)
            K[i, j] = sp.prod(r[lo:hi]) if hi > lo else 1
    D = sp.eye(n)
    for i in range(1, n):
        D[i, i - 1] = -r[i - 1]
    Lam = sp.diag(1, *[1 - x**2 for x in r])
    ok = sp.expand(D * K * D.T - Lam) == sp.zeros(n, n)
    Kinv = D.T * Lam.inv() * D
    ok &= sp.simplify(K * Kinv - sp.eye(n)) == sp.zeros(n, n)
    rr = [0, *r, 0]
    tri = sp.zeros(n, n)
    for i in range(n):
        tri[i, i] = 1 / (1 - rr[i] ** 2) + rr[i + 1] ** 2 / (1 - rr[i + 1] ** 2)
        if i + 1 < n:
            tri[i, i + 1] = tri[i + 1, i] = -rr[i + 1] / (1 - rr[i + 1] ** 2)
    ok &= sp.simplify(Kinv - tri) == sp.zeros(n, n)
    check("T3.1 symbolic (n=5): D K D^T = diag(1, 1-r_i^2), K^-1 = D^T Lambda^-1 D with the stated tridiagonal "
          "entries", ok)

    rng = random.Random(3)
    ok = True
    for modulus, rho in ((P**4, None), (2**5 * 3**3 * 7, 11), (1729, 5)):
        for _ in range(20):
            gaps = [rng.choice([1, 2, 3, 27, 54, 55, 108, rng.randrange(1, 300)]) for _ in range(rng.randrange(1, 7))]
            pos = [0]
            for g in gaps:
                pos.append(pos[-1] + g)
            if rho is None:
                ring = gb.GoldenRing(modulus)
                Kd = gb.dense_kernel(ring, pos)
                rat = gb.kernel_ratios(ring, pos)
                cols = [gb.difference(ring, rat, list(col)) for col in zip(*Kd)]
                full = [gb.difference(ring, rat, list(row)) for row in zip(*cols)]
                piv = gb.pivots(ring, rat)
                ok &= full == [[piv[i] if i == j else gb.ZERO for j in range(len(pos))] for i in range(len(pos))]
                x = [(rng.randrange(modulus), rng.randrange(modulus)) for _ in pos]
                ok &= gb.apply_kernel(ring, rat, x) == gb.dense_apply(ring, Kd, x)
            else:
                nn = len(pos)
                Km = sp.Matrix(nn, nn, lambda i, j: pow(rho, abs(pos[i] - pos[j]), modulus))
                Dm = sp.eye(nn)
                for i in range(1, nn):
                    Dm[i, i - 1] = -pow(rho, pos[i] - pos[i - 1], modulus)
                prodm = (Dm * Km * Dm.T).applyfunc(lambda v: v % modulus)
                expect = sp.diag(1, *[(1 - pow(rho, 2 * (pos[i] - pos[i - 1]), modulus)) % modulus
                                      for i in range(1, nn)])
                ok &= prodm == expect.applyfunc(lambda v: v % modulus)
    check("T3.1 over Z[phi]/109^4, Z/6048 and Z/1729 (non-golden rho): D K D^T = Lambda; two-sweep K x = dense K x",
          ok)

    # Corollary 3.2: kernel orders modulo 109^e from Smith forms, one branch at a time.
    gaps = [1, 54, 108, 54 * P, 27, 55, 54 * P * P]
    nu = [0, 1, 1, 2, 0, 0, 3]
    pos = [0]
    for g in gaps:
        pos.append(pos[-1] + g)
    ok = True
    detail = []
    for e in (1, 2, 3, 4):
        m = P**e
        for g in gb.golden_roots(P, e):
            rho = pow(g, -1, m)
            rows = [[pow(rho, abs(a - b), m) for b in pos] for a in pos]
            got = kernel_order(rows, m)
            want = P ** sum(min(e, v) for v in nu)
            ok &= got == want
        detail.append(f"e={e}: 109^{sum(min(e, v) for v in nu)}")
    check("C3.2 kernel of K over Z/109^e has 109^(sum min(e, nu_i)) elements, nu = 1 + v_109(gap/54) on gaps "
          "divisible by 54 (Smith form, both branches)", ok, "; ".join(detail))

    ring = gb.GoldenRing(P**4)
    roots = gb.golden_roots(P, 4)
    rat = gb.kernel_ratios(ring, pos)
    Kd = gb.dense_kernel(ring, pos)
    ok = True
    for _ in range(5):
        x = [(rng.randrange(P**4), rng.randrange(P**4)) for _ in pos]
        y = gb.dense_apply(ring, Kd, x)
        sol, cnt = gb.kernel_solve(ring, rat, y, roots)
        ok &= gb.dense_apply(ring, Kd, sol) == y and cnt == P ** (2 * sum(min(4, v) for v in nu))
    bad = [gb.ZERO] * len(pos)
    bad[2] = gb.ONE
    ok &= gb.kernel_solve(ring, rat, bad, roots) == (None, 0)
    check("C3.2 over Z[phi]/109^4: solution sets of consistent K x = y have 109^(2 sum nu_i) elements; an "
          "inconsistent right side is rejected", ok)

    ok = True
    for g in (11, 99):
        rho = pow(g, -1, P)
        rows = [[pow(rho, abs(a - b), P) for b in pos] for a in pos]
        nullity = len(pos) - rank_mod_p(rows)
        ok &= nullity == sum(1 for x in gaps if x % 54 == 0)
        for i, x in enumerate(gaps, start=1):
            if x % 54 == 0:
                vec = [0] * len(pos)
                vec[i] = 1
                vec[i - 1] = -pow(rho, x, P)
                ok &= all(sum(a * b for a, b in zip(row, vec)) % P == 0 for row in rows)
    for pos3, want in (([0, 54], P), ([0, 54, 108], P * P), ([0, 27, 54], 1), ([0, 1, 55], P)):
        for g in (11, 99):
            rho = pow(g, -1, P)
            A = np.array([[pow(rho, abs(a - b), P) for b in pos3] for a in pos3], dtype=np.int64)
            grid = np.array(list(product(range(P), repeat=len(pos3))), dtype=np.int64)
            cnt = int(np.sum(np.all((grid @ A.T) % P == 0, axis=1)))
            ok &= cnt == want
    check("C3.2 over F_109: nullity = number of adjacent gaps divisible by 54, kernel vectors e_i - r_i e_(i-1); "
          "exhaustive counts for positions (0,54), (0,54,108), (0,27,54), (0,1,55)", ok)

    # Theorem 3.4: extremal conditioning.
    def kern(p_):
        p_ = np.asarray(p_, float)
        return RHO ** np.abs(p_[:, None] - p_[None, :])

    nrng = np.random.default_rng(4)
    ok = True
    worst = 0.0
    for g in (0.5, 1.0, 2.0):
        rs = RHO**g
        lo, hi = (1 - rs) / (1 + rs), (1 + rs) / (1 - rs)
        for n in range(2, 13):
            wu = np.linalg.eigvalsh(kern(g * np.arange(n)))
            for _ in range(60):
                gaps_ = g + nrng.exponential(1.0, n - 1) * (nrng.random(n - 1) < 0.7)
                w = np.linalg.eigvalsh(kern(np.concatenate([[0], np.cumsum(gaps_)])))
                ok &= w[0] >= wu[0] - 1e-12 and w[-1] <= wu[-1] + 1e-12
                ok &= lo - 1e-12 <= w[0] and w[-1] <= hi + 1e-12
                worst = max(worst, wu[0] - w[0])
    check("T3.4(1,2) random schedules (gaps >= g, n <= 12): bounds hold, uniform gaps minimize lambda_min and "
          "maximize lambda_max", ok)

    ok = True
    for _ in range(200):
        n = nrng.integers(2, 9)
        rvals = nrng.uniform(0.05, 0.95, n - 1)

        def signed_inverse(rv):
            rr_ = np.concatenate([[0], rv, [0]])
            T = np.zeros((n, n))
            for i in range(n):
                T[i, i] = 1 / (1 - rr_[i] ** 2) + rr_[i + 1] ** 2 / (1 - rr_[i + 1] ** 2)
                if i + 1 < n:
                    T[i, i + 1] = T[i + 1, i] = rr_[i + 1] / (1 - rr_[i + 1] ** 2)
            return T

        Tm = signed_inverse(rvals)
        pos_ = np.concatenate([[0], np.cumsum(-np.log(rvals) / np.log(PHI))])
        S = np.diag((-1.0) ** np.arange(n))
        ok &= np.allclose(S @ np.linalg.inv(kern(pos_)) @ S, Tm, atol=1e-8) and np.all(Tm >= 0)
        j = nrng.integers(0, n - 1)
        bumped = rvals.copy()
        bumped[j] = min(0.99, bumped[j] + 0.01)
        ok &= np.all(signed_inverse(bumped) >= Tm - 1e-12)
    check("T3.4 proof: S K^-1 S is nonnegative, tridiagonal as stated, and entrywise nondecreasing in each r_i",
          ok)

    ok = True
    for g in (1.0, 2.0):
        rs = RHO**g
        N = 10**6
        mm = np.arange(1, N)
        const = 1 + 2 * np.sum((N - mm) * rs**mm) / N
        alt = 1 + 2 * np.sum((N - mm) * (-rs) ** mm) / N
        ok &= abs(const - (1 + rs) / (1 - rs)) < 1e-5 and abs(alt - (1 - rs) / (1 + rs)) < 1e-5
        w = np.linalg.eigvalsh(kern(g * np.arange(1500)))
        ok &= abs(w[0] - (1 - rs) / (1 + rs)) < 1e-4 and abs(w[-1] - (1 + rs) / (1 - rs)) < 1e-4
    check("T3.4(3) sharpness: Rayleigh quotients of constant/alternating vectors (n=10^6) and eigenvalues "
          "(n=1500) reach the bounds", ok)

    phi = sp.GoldenRatio
    ok = sp.simplify((1 + 1 / phi) / (1 - 1 / phi) - phi**3) == 0
    ok &= sp.simplify(phi**6 - (9 + 4 * sp.sqrt(5))) == 0 and sp.simplify(phi**3 - (2 + sp.sqrt(5))) == 0
    kmax = 0.0
    for _ in range(300):
        n = nrng.integers(2, 25)
        pos_ = np.concatenate([[0], np.cumsum(nrng.integers(1, 5, n - 1))])
        Kx = kern(pos_)
        kmax = max(kmax, np.linalg.cond(Kx))
        ok &= np.abs(np.linalg.inv(Kx)).sum(axis=1).max() <= PHI**3 + 1e-9
    ok &= kmax <= PHI**6 + 1e-9
    unif = np.abs(np.linalg.inv(kern(np.arange(7)))).sum(axis=1)
    ok &= abs(unif.max() - PHI**3) < 1e-12 and abs(unif[3] - (2 + 5**0.5)) < 1e-12
    check("T3.4(4) integer gaps: kappa_2(K) <= phi^6 = 9+4 sqrt5, ||K^-1||_inf <= phi^3 = 2+sqrt5 with equality "
          "on interior rows for unit gaps", ok, f"largest kappa seen {kmax:.4f}, phi^6 = {PHI**6:.4f}")

    ok = True
    for _ in range(100):
        n = nrng.integers(2, 12)
        pos_ = np.concatenate([[0], np.cumsum(nrng.uniform(0.3, 3, n - 1))])
        Kx = kern(pos_)
        ell = nrng.normal(size=n)
        w = np.linalg.solve(Kx, ell)
        eta = 1e-3
        bound = eta * np.abs(w).sum()
        attained = abs(ell @ np.linalg.solve(Kx, eta * np.sign(w)))
        ok &= abs(attained - bound) < 1e-12 * max(1, bound)
        noise = nrng.uniform(-eta, eta, (500, n))
        ok &= np.all(np.abs(noise @ w) <= bound + 1e-15)
        ok &= np.abs(w).sum() <= np.abs(np.linalg.inv(Kx)).sum(axis=1).max() * np.abs(ell).sum() + 1e-9
    check("P3.5 decoder through K: worst error eta*||K^-1 l||_1 is attained by eta*sign(w) and never exceeded",
          ok)

    # Theorem 3.6: one additional sample in a blind gap.
    u_, v_, z_ = sp.symbols("u v z")
    w_ = u_ * v_
    K3m = sp.Matrix([[0, u_, w_], [u_, 0, v_], [w_, v_, 0]])
    ok = sp.expand((z_ * sp.eye(3) - K3m).det() - (z_**3 - (u_**2 + v_**2 + w_**2) * z_ - 2 * w_**2)) == 0
    M = sp.Matrix([[1, w_], [u_, v_], [w_, 1]])
    G = M.T * M
    lam = 1 + w_**2 + (u_**2 + v_**2 - sp.sqrt((u_**2 + v_**2) ** 2 + 32 * w_**2)) / 2
    for uu, vv in ((sp.Rational(1, 3), sp.Rational(2, 7)), (sp.Rational(1, 2), sp.Rational(1, 5)),
                   (sp.Rational(3, 4), sp.Rational(3, 4))):
        ev = min(G.subs({u_: uu, v_: vv}).eigenvals().keys(), key=lambda x: float(x))
        ok &= abs(float(ev - lam.subs({u_: uu, v_: vv}))) < 1e-14
    check("T3.6 proof identities: det(z - (K3 - I)) = z^3 - (a + w^2) z - 2 w^2; smallest Gram eigenvalue of the "
          "3x2 design = 1 + w^2 + (a - sqrt(a^2 + 32 w^2))/2", ok)

    ok = True
    for g in (54, 108, 162):
        for t in range(1, g):
            for e in (1, 3):
                m = P**e
                for root in gb.golden_roots(P, e):
                    rho = pow(root, -1, m)
                    pos3 = [0, t, g]
                    K3 = [[pow(rho, abs(a - b), m) for b in pos3] for a in pos3]
                    inv3 = math.gcd(int(sp.Matrix(K3).det()) % m, P) == 1
                    ok &= inv3 == (t % 54 != 0)
                    w = pow(rho, g, m)
                    M32 = [[1, w], [pow(rho, t, m), pow(rho, g - t, m)], [w, 1]]
                    minors = [M32[i][0] * M32[j][1] - M32[i][1] * M32[j][0] for i, j in ((0, 1), (0, 2), (1, 2))]
                    ok &= any(math.gcd(x % m, P) == 1 for x in minors) == (t % 54 != 0)
        for t in (54, 27):
            m = P**3
            root = gb.golden_roots(P, 3)[0]
            rho = pow(root, -1, m)
            M32 = [[1, pow(rho, g, m)], [pow(rho, t, m), pow(rho, g - t, m)], [pow(rho, g, m), 1]]
            if t % 54 == 0 and t < g:
                ok &= kernel_order(M32, m) > 1
            elif t < g:
                ok &= kernel_order(M32, m) == 1
    check("T3.6(1) gaps 54, 108, 162, both branches, 109 and 109^3: K3 invertible and the 3x2 design injective "
          "iff 54 does not divide the interior position", ok)

    getcontext().prec = 80
    rho_d = (Decimal(5).sqrt() - 1) / 2
    ok = True
    report = {}
    for g in (54, 108, 162, 10, 11, 20):
        lmins, kaps, sig2 = {}, {}, {}
        for t in range(1, g):
            if t % 54 == 0:
                continue
            uu, vv = rho_d**t, rho_d ** (g - t)
            ww = uu * vv
            B = uu * uu + vv * vv + ww * ww
            c = 2 * ww * ww
            disc = 4 * B**3 - 27 * c * c
            ok &= disc > 0
            # Extreme roots of z^3 - B z - c by Newton's method from outside: f is convex for z > 0 and concave
            # for z < 0, so the iterates approach the largest root from above and the smallest from below.
            def newton(z0):
                z = z0
                for _ in range(200):
                    step = (z**3 - B * z - c) / (3 * z * z - B)
                    z -= step
                    if abs(step) < Decimal(10) ** -75:
                        break
                return z

            span = 2 * (B / 3).sqrt() + 1
            z_hi, z_lo = newton(span), newton(-span)
            ok &= z_hi > 0 > z_lo
            ok &= abs(z_hi**3 - B * z_hi - c) < Decimal(10) ** -70 and abs(z_lo**3 - B * z_lo - c) < Decimal(10) ** -70
            lmins[t] = 1 + z_lo
            kaps[t] = (1 + z_hi) / (1 + z_lo)
            aa = uu * uu + vv * vv
            sig2[t] = 1 + ww * ww + (aa - (aa * aa + 32 * ww * ww).sqrt()) / 2
        admissible = sorted(lmins)
        dist = {t: abs(g - 2 * t) for t in admissible}
        best = min(dist.values())
        nearest = {t for t in admissible if dist[t] == best}
        top = max(lmins.values())
        ok &= {t for t in admissible if lmins[t] == top} == nearest
        topk = min(kaps.values())
        ok &= {t for t in admissible if kaps[t] == topk} == nearest
        order = sorted(admissible, key=lambda t: dist[t])
        ok &= all(lmins[a] >= lmins[b] for a, b in zip(order, order[1:]) if dist[a] < dist[b])
        topsig = max(sig2.values())
        ok &= {t for t in admissible if sig2[t] == topsig} == {1, g - 1}
        report[g] = (sorted(nearest), float(kaps[min(nearest)]), float(kaps[1]))
    check("T3.6(2,3) 80-digit arithmetic: three unknowns -> best lambda_min and kappa at admissible position(s) "
          "nearest g/2; two unknowns -> best sigma_min at 1 and g-1", ok,
          f"g=54: {report[54][0]} kappa {report[54][1]:.8f}, kappa(t=1) {report[54][2]:.5f}; "
          f"g=108: {report[108][0]}")


# ---------------------------------------------------------------------------------------------
def section4():
    print("\n== Section 4: exact recovery modulo 109^e ==")
    x = sp.symbols("x1:5")
    V = sp.Matrix(4, 4, lambda i, k: x[i] ** k)
    ok = sp.expand(V.det() - sp.prod([x[j] - x[i] for i in range(4) for j in range(i + 1, 4)])) == 0
    rng = random.Random(5)
    for _ in range(20):
        n = rng.randrange(2, 7)
        e = rng.randrange(1, 6)
        m = P**e
        res = rng.sample(range(P), n)
        nodes = [(r + P * rng.randrange(P ** (e - 1))) % m for r in res]
        rows = gb.vandermonde(nodes, n, m)
        a = [rng.randrange(m) for _ in range(n)]
        y = [sum(c * v for c, v in zip(row, a)) % m for row in rows]
        ok &= gb.solve_mod_prime_power(rows, y, P, e) == a
        inv = sp.Matrix(rows).inv_mod(m)
        ok &= [int(v) % m for v in inv * sp.Matrix(y)] == a
    try:
        gb.solve_mod_prime_power(gb.vandermonde([1, 1 + P, 3], 3, P**3), [0, 0, 0], P, 3)
        ok = False
    except ArithmeticError:
        pass
    check("L4.1(1,2) det V = prod(x_j - x_i); nodes distinct mod 109 -> digit lifting solves V a = y mod 109^e "
          "and agrees with the inverse modulo 109^e; a collision mod 109 is refused", ok)

    ok = True
    detail = []
    for nu in (1, 2, 3):
        base = [5, 17, 40, 77]
        nodes = [base[0] + P**nu * 3, *base]
        rows = [[x_**k for k in range(len(nodes))] for x_ in nodes]
        val = smith_valuations(rows)
        ok &= sorted(val) == [0] * (len(nodes) - 1) + [nu]
        for e in range(1, 6):
            ok &= kernel_order(rows, P**e) == P ** min(e, nu)
        detail.append(f"nu={nu}: Smith valuations {sorted(val)}")
    for p, e, nodes, want in ((5, 2, [1, 6, 2], 5), (5, 2, [1, 26, 2], 25), (7, 2, [3, 10, 4], 7),
                              (5, 3, [1, 6, 2], 5), (5, 3, [1, 26, 2], 25)):
        m = p**e
        A = np.array([[pow(x_, k, m) for k in range(3)] for x_ in nodes], dtype=np.int64)
        grid = np.array(list(product(range(m), repeat=3)), dtype=np.int64)
        img = (grid @ A.T) % m
        ker = grid[np.all(img == 0, axis=1)]
        nu_ = min(e, vp(nodes[1] - nodes[0], p))
        ok &= len(ker) == want and np.all(ker % p ** (e - nu_) == 0)
        image_size = len({tuple(r) for r in img.tolist()})
        ok &= m**3 // image_size == want
    check("L4.1(3) one collision of valuation nu: Smith form diag(1,..,1,p^nu); kernel and cokernel of order "
          "p^min(e,nu), kernel inside p^(e-min(e,nu)); exhaustive at p = 5, 7", ok, "; ".join(detail))


def section4b():
    rng = random.Random(6)
    e = 4
    m = P**e
    ring = gb.GoldenRing(m)
    roots = gb.golden_roots(P, e)
    coeffs = [Q(5, 4), Q(53, 192), Q(-24299, 32256), Q(-6829219, 5160960)]
    s = Q(1, 100)
    expected = {(0, 1, 2, 3): (65389900, 35978450), (1, 2, 3): (50809310, 120597542),
                (1, 2, 3, 4): (65389900, 35978450), (2, 3, 4): (50809310, 120597542),
                (2, 3, 4, 5): (65389900, 35978450), (3, 4, 5): (50809310, 120597542),
                (4, 5, 7): (50809310, 120597542)}
    ok = True
    for steps, held in expected.items():
        n = len(steps)
        nodes = gb.taylor_nodes(ring, s, steps)
        recs = [gb.taylor_record(ring, coeffs[:n], u) for u in nodes]
        mixed = gb.apply_kernel(ring, gb.kernel_ratios(ring, list(steps)), recs)
        got_recs, branches = gb.recover_taylor(P, e, s, steps, mixed)
        ok &= got_recs == recs
        ok &= all(b == [gb.reduce_fraction(c, m) for c in coeffs[:n]] for b in branches)
        ok &= branches[0][0] == 105868622
        u13 = gb.taylor_nodes(ring, s, [13])[0]
        preds = tuple(sum(c * pow(gb.evaluate(u13, r, m), k, m) for k, c in enumerate(b)) % m
                      for r, b in zip(roots, branches))
        ok &= preds == held
    check("T4.2 / C4.3 solver port reproduces the source report: c_0 = 5/4 = 105868622 mod 109^4 in both branches "
          "and the step-13 predictions for all seven step sets", ok)

    ok = True
    agree = 0
    for _ in range(300):
        steps = sorted(rng.sample(range(-120, 240), 4))
        distinct = len({t % 54 for t in steps}) == 4
        for r in gb.golden_roots(P, 1):
            q = pow(r, -2, P)
            nodes = [(37 * pow(q, t, P)) % P for t in steps]
            full = rank_mod_p(gb.vandermonde(nodes, 4, P)) == 4
            ok &= full == distinct
        agree += distinct
    for _ in range(30):
        while True:
            steps = sorted(rng.sample(range(-100, 200), 5))
            if len({t % 54 for t in steps}) == 5:
                break
        c = [Q(rng.randrange(-50, 50), rng.randrange(1, 50)) for _ in range(5)]
        sc = Q(rng.randrange(1, 108), rng.randrange(1, 108))
        nodes = gb.taylor_nodes(ring, sc, steps)
        recs = [gb.taylor_record(ring, c, u) for u in nodes]
        mixed = gb.apply_kernel(ring, gb.kernel_ratios(ring, steps), recs)
        _, branches = gb.recover_taylor(P, e, sc, steps, mixed)
        ok &= all(b == [gb.reduce_fraction(x, m) for x in c] for b in branches)
    q0 = pow(roots[0], -2, m)
    rows = gb.vandermonde([(P * 3 * pow(q0, t, m)) % m for t in (0, 1, 2)], 3, m)
    ok &= rank_mod_p(rows) < 3
    check("T4.2(1) random step sets: Vandermonde at s*q^t invertible mod 109 iff steps distinct mod 54; round "
          "trips through K and both branches at 109^4; a non-unit scale s is singular", ok,
          f"{agree}/300 sets distinct mod 54")

    ok = True
    detail = []
    for steps, nu in (((0, 54, 1, 2), 1), ((0, 54 * P, 1, 2), 2), ((0, -54, 5, 7), 1), ((3, 3 + 54 * 2, 4, 9), 1),
                      ((0, 54 * P * P, 1, 2), 3)):
        for ee in (1, 2, 3, 4):
            mm = P**ee
            for r in gb.golden_roots(P, ee):
                q = pow(r, -2, mm)
                nodes = [(7 * pow(q, t, mm)) % mm for t in steps]
                ok &= kernel_order(gb.vandermonde(nodes, 4, mm), mm) == P ** min(ee, nu)
        detail.append(f"{steps}: {nu}")
    three = {}
    for ee in (1, 2, 3, 4):
        mm = P**ee
        r = gb.golden_roots(P, ee)[0]
        q = pow(r, -2, mm)
        nodes = [pow(q, t, mm) for t in (0, 54, 108, 1)]
        three[ee] = round(math.log(kernel_order(gb.vandermonde(nodes, 4, mm), mm), P))
    ok &= three == {1: 2, 2: 3, 3: 3, 4: 3}
    check("T4.2(2) one collision t2 - t1 = 54 m loses min(e, 1 + v_109(m)) digits (Smith form, e <= 4, both "
          "branches)", ok, "; ".join(detail) + f"; three steps 0,54,108 in one class: lost digits {three}")

    # Corollary 4.3(3): branch solutions agree iff the coefficients are scalars.
    steps = [0, 1, 2, 3]
    nodes = gb.taylor_nodes(ring, s, steps)
    cz = [(gb.reduce_fraction(Q(5, 4), m), 0), (3, 7), (gb.reduce_fraction(Q(-1, 9), m), 0), (11, 0)]
    recs = []
    for u in nodes:
        acc, pw = gb.ZERO, gb.ONE
        for c in cz:
            acc = ring.add(acc, ring.mul(c, pw))
            pw = ring.mul(pw, u)
        recs.append(acc)
    mixed = gb.apply_kernel(ring, gb.kernel_ratios(ring, steps), recs)
    _, branches = gb.recover_taylor(P, e, s, steps, mixed)
    sig = [[gb.evaluate(c, r, m) for c in cz] for r in roots]
    ok = branches == sig and branches[0][1] != branches[1][1] and branches[0][0] == branches[1][0]
    check("C4.3(3) a non-scalar coefficient (3 + 7 phi) gives different branch solutions, the scalar ones agree",
          ok)

    # Theorem 4.4 and Corollary 4.5.
    r11 = 11
    ok = [pow(r11, 27 * k, P) for k in (5, 7, 9)] == [76, 33, 76]
    ok &= pow(r11, 18, P) == 46 and (pow(r11, 90, P) + 1) % P == 65 and (76 - 33) % P == 43
    ranks = {}
    for K in ((5, 7, 9), (5, 7, 9, 11)):
        for d in (6, 18, 27, 54):
            rows = [[pow(r11, n * d * k, P) for k in K] for n in range(len(K) + 2)]
            L = 108 // math.gcd(108, d)
            ranks[(K, d)] = rank_mod_p(rows)
            ok &= ranks[(K, d)] == len({k % L for k in K})
    rows27 = [[pow(r11, n * 27 * k, P) for k in (5, 7, 9)] for n in range(4)]
    ok &= all((row[0] - row[2]) % P == 0 for row in rows27)
    a5, a7, a9 = 17, 40, 93
    y = {n: (a5 * pow(r11, 5 * n, P) + a7 * pow(r11, 7 * n, P) + a9 * pow(r11, 9 * n, P)) % P for n in (0, 18, 27)}
    b = (76 * y[0] - y[27]) * pow(43, -1, P) % P
    xs = (y[0] - b) % P
    a = (y[18] - 46 * b + xs) * pow(65, -1, P) % P
    ok &= (a, b, (xs - a) % P) == (a5, a7, a9)
    check("C4.5(1) stride example K = {5,7,9}(,11): ranks at strides 6, 18, 27, 54 equal the class counts; phases "
          "76, 33, 76 at stride 27; kernel (1,0,-1); repair formulas with 46, 65, 43", ok,
          ", ".join(f"{len(K)} labels d={d}: {v}" for (K, d), v in ranks.items()))

    ok = True
    for _ in range(200):
        K = rng.sample(range(0, 300), rng.randrange(2, 8))
        d = rng.randrange(1, 109)
        mrows = rng.randrange(1, 10)
        L = 108 // math.gcd(108, d)
        rows = [[pow(r11, n * d * k, P) for k in K] for n in range(mrows)]
        ok &= rank_mod_p(rows) == min(mrows, len({k % L for k in K}))
    for ee in (2, 3):
        mm = P**ee
        g = gb.golden_roots(P, ee)[0]
        u = pow(g, P ** (ee - 1), mm)
        for K, d, nu in (((0, 2), 54, 1), ((0, 2 * P), 54, 2), ((1, 109), 1, 1)):
            rows = [[pow(g, n * d * k, mm) for k in K] for n in range(2)]
            ok &= kernel_order(rows, mm) == P ** min(ee, nu)
            rows_u = [[pow(u, n * d * k, mm) for k in K] for n in range(2)]
            ok &= kernel_order(rows_u, mm) == mm
    check("T4.4 / C4.5 random strides: rank = min(m, number of classes mod 108/gcd(108,d)); a collision with the "
          "lifted golden root loses 1 + v_109(.) digits, with the Teichmuller root it loses all e", ok)

    B = list(product(range(4), repeat=3))
    ok = True
    for weights, D in (((1, 1, 1), 10), ((1, 4, 16), 64)):
        Ls = [sum(w * x for w, x in zip(weights, bb)) for bb in B]
        ok &= len(set(Ls)) == D and len({x % 108 for x in Ls}) == D
        if D == 10:
            R = np.array([[RHO ** (n * L) for L in Ls] for n in range(D)])
            ok &= np.linalg.matrix_rank(R) == 10 and np.linalg.matrix_rank(R[:9]) == 9
            ok &= 64 - np.linalg.matrix_rank(R) == 54
            nrng = np.random.default_rng(7)
            cls = nrng.normal(size=D)
            mu_good = np.array([cls[sorted(set(Ls)).index(L)] for L in Ls])
            sol, *_ = np.linalg.lstsq(R.T, mu_good, rcond=None)
            ok &= np.linalg.norm(R.T @ sol - mu_good) < 1e-5
            mu_bad = mu_good.copy()
            mu_bad[Ls.index(1)] += 1.0
            sol, *_ = np.linalg.lstsq(R.T, mu_bad, rcond=None)
            ok &= np.linalg.norm(R.T @ sol - mu_bad) > 0.5
            # The same statement in exact arithmetic over F_109 (rho -> 10), where the 10 labels stay distinct.
            Rp = [[pow(10, n * L, P) for L in Ls] for n in range(10)]
            cls_p = [random.Random(11).randrange(P) for _ in range(D)]
            good_p = [cls_p[sorted(set(Ls)).index(L)] for L in Ls]
            bad_p = list(good_p)
            bad_p[Ls.index(1)] = (bad_p[Ls.index(1)] + 1) % P
            ok &= rank_mod_p(Rp) == 10 and rank_mod_p(Rp + [good_p]) == 10 and rank_mod_p(Rp + [bad_p]) == 11
        else:
            for ee in (1, 4):
                mm = P**ee
                for g in gb.golden_roots(P, ee):
                    rho = pow(g, -1, mm)
                    rows = [[pow(rho, n * L, mm) for L in Ls] for n in range(64)]
                    coef = [rng.randrange(mm) for _ in range(64)]
                    yy = [sum(a_ * b_ for a_, b_ in zip(row, coef)) % mm for row in rows]
                    ok &= gb.solve_mod_prime_power(rows, yy, P, ee) == coef
    V1 = np.array([[RHO ** (n * b_) for b_ in range(4)] for n in range(4)])
    ok &= np.linalg.matrix_rank(np.kron(np.kron(V1, V1), V1)) == 64
    check("C4.5(2,3) linked labels on {0..3}^3: L = b1+b2+b3 gives 10 classes, kernel 54, targets determined iff "
          "constant on classes; L = b1+4b2+16b3 gives 64 labels distinct mod 108, 64 steps recover all 64 "
          "coefficients mod 109 and 109^4 in both branches; product sampling has rank 64", ok)


# ---------------------------------------------------------------------------------------------
def section5():
    print("\n== Section 5: sample times on the cyclic group of order 108 ==")
    N, n = 108, 64
    A = list(range(n))
    diffs = {(a - b) % N for a in A for b in A}
    ok = diffs == set(range(N))
    zeta = np.exp(2j * np.pi / N)
    Mw = np.array([[zeta ** (j * d) for j in range(N)] for d in range(1, N)])
    sv = np.linalg.svd(Mw, compute_uv=False)
    ok &= sv[-1] > 1e-6
    _, _, vh = np.linalg.svd(np.vstack([Mw, np.zeros((1, N))]))
    null = vh[-1]
    ok &= np.allclose(null / null[0], 1)
    A54 = list(range(54))
    w = 1.0 + (-1.0) ** np.arange(N)
    Phi54 = np.array([[zeta ** (j * L) for L in A54] for j in range(N)]) / np.sqrt(N)
    G54 = Phi54.conj().T @ np.diag(w) @ Phi54
    ok &= np.allclose(G54, np.eye(54)) and set(range(N)) - {(a - b) % N for a in A54 for b in A54} == {54}
    check("T5.1(1) A = {0..63}: A - A = Z/108 and the only tight weights are constant; for A = {0..53} the "
          "nonconstant weights 1 + (-1)^j are tight", ok)

    Phi = np.array([[zeta ** (j * L) for L in A] for j in range(N)]) / np.sqrt(N)
    ok = np.allclose(Phi.conj().T @ Phi, np.eye(n))

    def kappa(rows_deleted, F=Phi, NN=N):
        keep = [j for j in range(NN) if j not in set(rows_deleted)]
        if len(keep) < F.shape[1]:
            return math.inf
        s_ = np.linalg.svd(F[keep], compute_uv=False)
        return s_[0] / s_[-1]

    bound = math.sqrt(N / (N - n))
    quartets = [[a, a + 27, a + 54, a + 81] for a in range(27)]
    ok &= all(abs(kappa(qq) - bound) < 1e-10 for qq in quartets)
    k0123 = kappa([0, 1, 2, 3])
    ok &= abs(k0123 - 20.0702) < 5e-5
    nrng = np.random.default_rng(8)
    seen = 0
    for _ in range(400):
        E = sorted(nrng.choice(N, 4, replace=False).tolist())
        is_coset = len({x % 27 for x in E}) == 1
        kk = kappa(E)
        ok &= (abs(kk - bound) < 1e-9) if is_coset else (kk > bound + 1e-9)
        seen += 1
    orth = [abs(sum(zeta ** (d * L) for L in A)) < 1e-9 for d in range(1, N)]
    ok &= orth == [d % 27 == 0 for d in range(1, N)]
    check("T5.1(2,3) N=108, n=64: the 27 quartets {a, a+27, a+54, a+81} reach kappa = sqrt(108/44); 400 random "
          "quartets do not; deleted rows orthogonal iff 27 | d", ok,
          f"sqrt(108/44) = {bound:.6f}, kappa(0,1,2,3) = {k0123:.4f}")

    ok = True
    detail = []
    for NN, nn, mmax in ((12, 8, 5), (30, 18, 3), (20, 12, 5)):
        z = np.exp(2j * np.pi / NN)
        F = np.array([[z ** (j * L) for L in range(nn)] for j in range(NN)]) / np.sqrt(NN)
        G = math.gcd(NN, nn)
        b_ = math.sqrt(NN / (NN - nn))
        for msz in range(1, mmax + 1):
            optimal = []
            for E in combinations(range(NN), msz):
                kk = kappa(E, F, NN)
                ok &= kk >= b_ - 1e-9
                if abs(kk - b_) < 1e-9:
                    optimal.append(E)
            expect = [E for E in combinations(range(NN), msz) if len({x % (NN // G) for x in E}) == 1]
            ok &= optimal == expect and (len(optimal) > 0) == (msz <= min(G, NN - nn))
        detail.append(f"N={NN}, n={nn}: gcd {G}")
    check("T5.1(2) exhaustive erasures for (N, n) = (12, 8), (30, 18), (20, 12): optimal sets are the m-subsets of "
          "cosets of (N/gcd) Z/N, none when m > gcd", ok, "; ".join(detail))

    ok = True
    rng = random.Random(9)
    for e in (1, 2, 3, 4):
        m = P**e
        for g in gb.golden_roots(P, e):
            u = pow(g, P ** (e - 1), m)
            for d in range(1, 108):
                ssum = sum(pow(u, d * L, m) for L in range(64)) % m
                ok &= (ssum == 0) == (d % 27 == 0)
            coef = [rng.randrange(m) for _ in range(64)]
            yy = [sum(c * pow(u, j * L, m) for L, c in enumerate(coef)) % m for j in range(108)]
            inv108 = pow(108, -1, m)
            rec = [inv108 * sum(pow(u, -j * L, m) * yy[j] for j in range(108)) % m for L in range(108)]
            ok &= rec[:64] == coef and all(v == 0 for v in rec[64:])
            if e == 1:
                for _ in range(3):
                    rows = rng.sample(range(108), 64)
                    ok &= rank_mod_p([[pow(u, j * L, P) for L in range(64)] for j in rows]) == 64
            if e >= 2:
                ok &= vp(sum(pow(g, j, m) for j in range(108)) % m) == 1
                for d in (27, 54, 81):
                    ok &= vp(sum(pow(g, d * L, m) for L in range(64)) % m) == 1
    check("P5.2 modulo 109^e (e<=4), Teichmuller root: Fourier inversion recovers 64 coefficients and zeros on the "
          "44 unused labels; sum_L u^(dL) = 0 iff 27 | d; 64 random sample times invertible; with the golden root "
          "itself sum_j g^j and sum_(L<64) g^(dL) (d = 27, 54, 81) have valuation 1", ok)


# ---------------------------------------------------------------------------------------------
def section6():
    print("\n== Section 6: golden extrapolation stencils ==")
    x = sp.Symbol("x")
    nsym = sp.Symbol("n", integer=True)
    ok = True
    patterns = [((sp.Symbol("l1"), 2), (sp.Symbol("l2"), 1), (sp.Symbol("l3"), 3)),
                ((sp.Symbol("l1"), 1), (sp.Symbol("l2"), 2)), ((sp.Symbol("l1"), 3),)]
    for pat in patterns:
        Ntot = sum(mm for _, mm in pat)
        cs = {(lam, j): sp.Symbol(f"c_{lam}_{j}") for lam, mm in pat for j in range(mm)}
        F = [sum(cs[(lam, j)] * k**j * lam**k for lam, mm in pat for j in range(mm)) for k in range(Ntot)]
        for mu, mm in pat:
            Qp = sp.Poly((x - mu) ** (mm - 1) * sp.prod([(x - lam) ** ml for lam, ml in pat if lam != mu]), x)
            qcoef = list(reversed(Qp.all_coeffs()))
            val = sum(qc * Fk for qc, Fk in zip(qcoef, F))
            norm = sp.factorial(mm - 1) * mu ** (mm - 1) * sp.prod([(mu - lam) ** ml for lam, ml in pat if lam != mu])
            ok &= sp.expand(val - norm * cs[(mu, mm - 1)]) == 0
        Vc = sp.Matrix(Ntot, Ntot, lambda k, col: [k**j * lam**k for lam, mm in pat for j in range(mm)][col])
        subs = {lam: sp.Rational(v, 7) for (lam, _), v in zip(pat, (3, 5, 11))}
        ok &= Vc.subs(subs).det() != 0
    check("L6.1 symbolic: sum_i q_i F_i = c_(mu,m-1) (m-1)! mu^(m-1) prod (mu - lambda)^(m_lambda) for three "
          "multiplicity patterns; confluent Vandermonde nonsingular", ok)

    phi = (1 + sp.sqrt(5)) / 2
    tau = phi**-2
    rho = 1 / phi
    Pq = sp.Poly(sp.expand((x - tau) ** 2 / (1 - tau) ** 2), x)
    wts = [sp.nsimplify(sp.simplify(c)) for c in reversed(Pq.all_coeffs())]
    ok = sp.simplify(wts[0] - tau) == 0 and sp.simplify(wts[1] + 2) == 0 and sp.simplify(wts[2] - 1 / tau) == 0
    ok &= sp.simplify(1 - tau - rho) == 0 and sp.simplify(sum(abs(sp.N(w_, 50)) for w_ in wts) - 5) < 1e-40
    ok &= sp.simplify(tau + 2 + 1 / tau - 5) == 0
    ok &= sp.simplify((1 + tau) / (1 - tau) - sp.sqrt(5)) == 0
    Cc, aa, bb, ell = sp.symbols("C a b ell", positive=True)
    s = sp.Symbol("s", positive=True)

    def Fm(z):
        return Cc + z**2 * (aa * sp.log(z / ell) + bb)

    stencil = tau * Fm(s) - 2 * Fm(rho * s) + Fm(rho**2 * s) / tau
    ok &= sp.simplify(sp.expand_log(stencil - Cc, force=True)) == 0
    Vc = sp.Matrix(3, 3, lambda k, col: [1, tau**k, k * tau**k][col])
    ok &= sp.simplify(Vc.det() - tau * (1 - tau) ** 2) == 0 and sp.simplify(tau * (1 - tau) ** 2 - tau**2) == 0
    det_res = sorted(pow(pow(g, -2, P), 2, P) for g in (11, 99))
    ok &= det_res == [35, 81]
    check("C6.2 exact: weights (tau, -2, 1/tau), sum |w| = 5 = ((1+tau)/(1-tau))^2, stencil returns C on C + s^2(a ln(s/l) + b); "
          "determinant tau(1-tau)^2 = tau^2 = 81, 35 mod 109", ok)

    errs = []
    Mc = 1.0
    ok = True
    for s0 in (0.2, 0.1, 0.05, 0.025):
        def Fn(z):
            return 1.25 + z**2 * (0.7 * math.log(z / 0.3) - 0.4) + Mc * z**4 * (1 + abs(math.log(z / 0.3))) * \
                math.cos(40 * z)
        est = TAU * Fn(s0) - 2 * Fn(RHO * s0) + Fn(RHO**2 * s0) / TAU
        err = abs(est - 1.25)
        bnd = Mc * s0**4 * (5 * TAU**2 * (1 + abs(math.log(s0 / 0.3))) + 2 * 5**0.5 * RHO**5 * math.log(PHI))
        ok &= err <= bnd + 1e-15
        errs.append(err)
        worst = Mc * s0**4 * sum(abs(w_) * RHO ** (4 * j) * (1 + abs(math.log(RHO**j * s0 / 0.3)))
                                 for j, w_ in enumerate((TAU, -2, 1 / TAU)))
        ok &= worst <= bnd + 1e-18
    ok &= abs(5 * TAU**2 - RHO**2 * (1 + RHO**2) ** 2) < 1e-15
    check("C6.2 numeric remainder: |C_hat - C| <= M s^4 [5 tau^2 (1 + |ln(s/l)|) + 2 sqrt5 rho^5 ln phi] for "
          "s = 0.2 ... 0.025", ok, "errors " + ", ".join(f"{v:.2e}" for v in errs))

    ok = True
    for e in (1, 2, 3, 4):
        m = P**e
        rr = random.Random(10 + e)
        for g in gb.golden_roots(P, e):
            q = pow(g, -2, m)
            for _ in range(20):
                C0, al, be = (rr.randrange(m) for _ in range(3))
                Fs = [(C0 + pow(q, k, m) * (al + be * k)) % m for k in range(3)]
                ok &= (q * Fs[0] - 2 * Fs[1] + pow(q, -1, m) * Fs[2]) % m == C0
            Vm = [[1, pow(q, k, m), k * pow(q, k, m) % m] for k in range(3)]
            ok &= math.gcd(int(sp.Matrix(Vm).det()) % m, P) == 1
    check("C6.2(4) both branches modulo 109^e (e<=4): the stencil returns C on C + q^n(alpha + beta n) and the "
          "3x3 confluent matrix is invertible", ok)

    Qs = sp.Poly(sp.expand(-phi * (x - 1) * (x - phi**2) * (x - 1 / phi)), x)
    w4 = [sp.simplify(c) for c in reversed(Qs.all_coeffs())]
    ok = all(sp.simplify(a_ - b_) == 0 for a_, b_ in zip(w4, (phi**2, -3 * phi**2, 2 * phi**2 + phi, -phi)))
    ok &= sp.simplify(sum(sp.Abs(sp.nsimplify(w_)) for w_ in w4) - (8 * phi + 6)) == 0
    A_, B_, c_, D_, d0 = sp.symbols("A B c D delta0", positive=True)
    seq = [A_ * (d0 * phi**-k) ** -2 + B_ + c_ * sp.log(1 / (d0 * phi**-k)) + D_ * d0 * phi**-k for k in range(4)]
    val = sum(w_ * s_ for w_, s_ in zip(w4, seq))
    ok &= sp.simplify(sp.expand_log(val - c_ * sp.log(phi), force=True)) == 0
    ok &= sp.simplify((1 - phi**2) * (1 - 1 / phi) + 1 / phi) == 0
    w4f = [PHI**2, -3 * PHI**2, 2 * PHI**2 + PHI, -PHI]
    const = 6 + RHO + RHO**5
    ok &= abs(sum(abs(w_) * PHI ** (-2 * k) for k, w_ in enumerate(w4f)) - const) < 1e-12
    for d0 in (0.2, 0.1, 0.05):
        def Fd(dl):
            return 0.3 / dl**2 - 1.1 + 0.8 * math.log(1 / dl) + 2.5 * dl + dl**2 * math.sin(30 * dl)
        est = sum(w_ * Fd(d0 * PHI**-k) for k, w_ in enumerate(w4f)) / math.log(PHI)
        ok &= abs(est - 0.8) <= const * d0**2 / math.log(PHI) + 1e-9
    check("C6.3 exact: four-sample weights (phi^2, -3 phi^2, 2 phi^2 + phi, -phi) return c ln(phi) on "
          "A delta^-2 + B + c ln(1/delta) + D delta; sum |w| = 8 phi + 6; normalizer -1/phi; remainder <= "
          "(6 + 1/phi + phi^-5) M delta0^2 / ln phi", ok)

    # Uniqueness of the four-scale stencil: confluent determinant -2 phi^-2, and failure modulo 2.
    phi = (1 + sp.sqrt(5)) / 2
    Mx = sp.Matrix([[phi ** (2 * n), 1, n, phi ** (-n)] for n in range(4)])
    detM = sp.simplify(sp.expand(Mx.det()))
    ok = sp.simplify(detM + 2 * phi ** -2) == 0 and sp.simplify(detM - (sp.sqrt(5) - 3)) == 0
    ok &= sp.simplify((-3 + sp.sqrt(5)) * (-3 - sp.sqrt(5))) == 4  # norm 4
    # Z[phi]/2 = F_4 = {a + b phi}, phi^2 = phi + 1; elements are pairs (a, b) mod 2.
    def f4mul(x, y):
        a, b = x
        c, d = y
        return ((a * c + b * d) % 2, (a * d + b * c + b * d) % 2)

    def f4add(x, y):
        return ((x[0] + y[0]) % 2, (x[1] + y[1]) % 2)

    def f4pow(x, k):
        r = (1, 0)
        for _ in range(k):
            r = f4mul(r, x)
        return r

    ph = (0, 1)
    phinv = (1, 1)  # phi * (phi + 1) = phi^2 + phi = 1 mod 2
    ok &= f4mul(ph, phinv) == (1, 0)
    cols = [[f4pow(ph, 2 * n) for n in range(4)], [(1, 0)] * 4,
            [(n % 2, 0) for n in range(4)], [f4pow(phinv, n) for n in range(4)]]
    elems = [(a, b) for a in range(2) for b in range(2)]
    sols = 0
    for w in product(elems, repeat=4):
        if any(x != (0, 0) for x in w) and all(
            all(s == (0, 0) for s in [functools.reduce(f4add, [f4mul(w[n], col[n]) for n in range(4)])])
            for col in cols
        ):
            sols += 1
    ok &= sols == 3
    check("C6.3 uniqueness: confluent determinant of columns phi^(2n), 1, n, phi^-n (n = 0..3) is -2 phi^-2 = "
          "-3 + sqrt5 of norm 4; modulo 2 (the field F_4) exactly 3 nonzero stencils annihilate all four columns",
          ok, f"det = {detM}, annihilating nonzero stencils mod 2: {sols}")

    ok = True
    vals = {}
    for nn in range(2, 13):
        nodes = [TAU**j for j in range(nn)]
        w = [math.prod(nodes[k] / (nodes[k] - nodes[j]) for k in range(nn) if k != j) for j in range(nn)]
        gain = sum(abs(v) for v in w)
        prodf = math.prod((1 + TAU**k) / (1 - TAU**k) for k in range(1, nn))
        fl = math.prod((5**0.5 * sp.fibonacci(k) / sp.lucas(k)) if k % 2 else (sp.lucas(k) / (5**0.5 * sp.fibonacci(k)))
                       for k in range(1, nn))
        ok &= abs(gain - prodf) < 1e-9 * prodf and abs(float(fl) - prodf) < 1e-9 * prodf
        ok &= all(w[j] * w[j + 1] < 0 for j in range(nn - 1)) and np.sign(w[0]) == (-1) ** (nn - 1)
        vals[nn] = gain
    exact = {2: sp.sqrt(5), 3: sp.Integer(3), 4: 3 * sp.sqrt(5) / 2, 5: sp.Rational(7, 2)}
    for nn, v in exact.items():
        expr = sp.prod([(phi**k + phi**-k) / (phi**k - phi**-k) for k in range(1, nn)])
        ok &= sp.simplify(expr - v) == 0
    limit = math.prod((1 + TAU**k) / (1 - TAU**k) for k in range(1, 400))
    ok &= all(vals[k] < vals[k + 1] < limit for k in range(2, 12)) and abs(limit - 3.5933) < 1e-4
    check("P6.4 golden Richardson weights alternate in sign; sum |w| = prod (phi^k + phi^-k)/(phi^k - phi^-k) = "
          "sqrt5, 3, 3 sqrt5/2, 7/2, ... increasing to 3.5933", ok, f"limit {limit:.6f}")


def main():
    start = time.time()
    section2()
    section3()
    section4()
    section4b()
    section5()
    section6()
    elapsed = time.time() - start
    print(f"\n{COUNT[0] - len(FAILS)} of {COUNT[0]} checks passed in {elapsed:.1f} s")
    if FAILS:
        print("FAILED: " + "; ".join(FAILS))
        sys.exit(1)


if __name__ == "__main__":
    main()
