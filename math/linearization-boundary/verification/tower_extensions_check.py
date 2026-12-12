#!/usr/bin/env python3
"""Checks for sections 6.9-6.11 and the revised Theorem 6.9 of
../golden-clock-fidelity-and-sl2-generation.md (merged from a draft on 2026-11-30).

Part 1 (Section 6.9): the trace coordinate and the Chebyshev fold.
  Lucas/Dickson identities; the fold of the trace at the centre; the source's
  D_2 fold as the quarter-turn perturbed at depth e; the depth law
  v_p(tr g^n - 2) = 2 s_n + eta; the return test tr g^n = 2 mod p^e detects only level ceil(e/2);
  D_2 never moves depth, D_p moves it one layer; the displaced (signed) read;
  the quantum trace |tr U_G|^2 = #Fix(G) is not folded.
Part 2 (Section 6.10): hidden qubits and digit entanglement.
  Hidden layers commute with the coarse Weyl operators; hidden-qubit planes for
  the diagonal torus at 109^2 (the post's setting), for the golden clock at
  109^2, and for integer split/non-split clocks at small primes; reversor
  existence; the entanglement tent of the diagonal torus; controls showing that
  digit entanglement is not a clock invariant.
Part 3 (Section 6.11): the condition-number ladder of the cyclic Weyl family.
  Line incidences p^v; frame spectrum and condition number p^((e-1)/2) from an
  explicit measurement map; lines through a label = one orbit of a hidden null
  clock; clock-dependent starting-direction counts versus clock-independent
  frame spectrum.

Exact integer arithmetic for every congruence; numpy (FFT or dense, N <= 343
dense) for every quantum statement. Prints ALL CHECKS PASSED only if every
check passes.
"""
import math
import os
import random
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from symmetry_survival_check import (  # noqa: E402
    covariant_unitary, golden_U_apply, legendre, mmul, mpow, order_mod_p, vp, weyl_apply)

OK = True
T0 = time.time()


def check(cond, msg):
    global OK
    if not cond:
        OK = False
        print("  FAIL:", msg)
    return bool(cond)


# ---------------------------------------------------------------- exact helpers

I2 = ((1, 0), (0, 1))
C = ((2, 1), (1, 1))
JINV = ((0, -1), (1, 0))


def tr(A):
    return A[0][0] + A[1][1]


def det(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def minv(A):
    (a, b), (c, d) = A
    return ((d, -b), (-c, a))


def msub(A, B):
    return tuple(tuple(A[i][j] - B[i][j] for j in range(2)) for i in range(2))


def mscale(c, A):
    return tuple(tuple(c * x for x in r) for r in A)


def mred(A, mod):
    return tuple(tuple(x % mod for x in r) for r in A)


def mpowz(A, n, mod=None):
    return mpow(minv(A), -n, mod) if n < 0 else mpow(A, n, mod)


def vmat(A, p):
    return min(vp(x, p) for r in A for x in r)


def vmI(A, p):
    return vmat(msub(A, I2), p)


def lucas_U(t, n):
    """U_0 = 0, U_1 = 1, U_{n+1} = t U_n - U_{n-1}; U_{-n} = -U_n."""
    if n < 0:
        return -lucas_U(t, -n)
    a, b = 0, 1
    if n == 0:
        return 0
    for _ in range(n - 1):
        a, b = b, t * b - a
    return b


def dickson(n, x, mod=None):
    """D_0 = 2, D_1 = x, D_{k+1} = x D_k - D_{k-1}; D_{-n} = D_n."""
    n = abs(n)
    a, b = 2, x
    if n == 0:
        return 2 % mod if mod else 2
    for _ in range(n - 1):
        a, b = b, x * b - a
        if mod:
            b %= mod
    return b % mod if mod else b


def companion(t):
    return ((t, -1), (1, 0))


def hensel_root(f, df, r0, p, K):
    r = r0
    for k in range(1, K):
        mod = p ** (k + 1)
        r = (r - f(r) * pow(df(r), -1, mod)) % mod
    return r


def clock_data(g, p):
    """h, k, sigma (k0), eta (delta), Delta, U_h for an infinite-order g in SL_2(Z)."""
    h = order_mod_p(g, p, 4 * p * p)
    t = tr(g)
    Delta = t * t - 4
    W2 = ((2 * g[0][0] - t, 2 * g[0][1]), (2 * g[1][0], 2 * g[1][1] - t))  # 2(g - t/2 I)
    k0 = vmat(W2, p)
    delta = math.inf if Delta == 0 else vp(Delta, p) - 2 * k0
    k = vmI(mpow(g, h), p)
    return h, k, k0, delta, Delta, lucas_U(t, h)


# ---------------------------------------------------------------- Part 1

def part1():
    print("== Part 1: the trace coordinate and the Chebyshev fold (Section 6.9)")
    gams = [C, companion(4), companion(6), ((5, 2), (2, 1)), ((1, 1), (0, 1)), ((3, 1), (2, 1)),
            ((1, 1), (7, 8)), ((-1, 1), (0, -1))]
    # 1a Lucas / Dickson identities (Lemma 6.10)
    bad = 0
    for g in gams:
        t, D = tr(g), tr(g) ** 2 - 4
        for n in range(-25, 26):
            Un, Un1 = lucas_U(t, n), lucas_U(t, n - 1)
            gn = mpowz(g, n)
            lhs = msub(mscale(Un, g), mscale(Un1, I2))
            bad += gn != lhs
            bad += tr(gn) != dickson(n, t)
            bad += dickson(n, t) ** 2 - 4 != D * Un * Un
    for m in range(1, 7):
        for n in range(1, 7):
            for x in range(-20, 21):
                bad += dickson(m, dickson(n, x)) != dickson(m * n, x)
    check(bad == 0, "Lucas/Dickson identities")
    print(f"  Lemma 6.10: g^n = U_n g - U_(n-1) I, tr g^n = D_n(t), D_n^2 - 4 = Delta U_n^2 for 8 matrices, |n| <= 25;"
          f" D_m(D_n(x)) = D_mn(x) for m,n <= 6 at 41 points: {bad} failures")

    # 1b fold at the centre (Theorem 6.11(a))
    rng = random.Random(11)
    S, T, Ti = ((0, -1), (1, 0)), ((1, 1), (0, 1)), ((1, -1), (0, 1))
    n_eq = n_nil = n_lin = n_all = 0
    bad = 0
    for p in (3, 5, 109):
        for m in (1, 2, 3):
            for _ in range(120):
                M = I2
                for _ in range(3):
                    M = mmul(M, ((1, p ** m * rng.randint(-4, 4)), (0, 1)))
                    M = mmul(M, ((1, 0), (p ** m * rng.randint(-4, 4), 1)))
                g = I2
                for _ in range(6):
                    g = mmul(g, rng.choice([S, T, Ti]))
                M = mmul(mmul(g, M), minv(g))
                X = tuple(tuple((M[i][j] - (i == j)) // p ** m for j in range(2)) for i in range(2))
                bad += mscale(p ** m, X) != msub(M, I2)
                for eps in (1, -1):
                    Me = mscale(eps, M)
                    lhs = tr(Me) - 2 * eps
                    bad += lhs != -eps * p ** (2 * m) * det(X)
                    bad += tr(X) != -p ** m * det(X)
                    v = vp(lhs, p)
                    nil = det(X) % p == 0
                    n_all += 1
                    if not nil:
                        n_eq += 1
                        bad += v != 2 * m
                    else:
                        n_nil += 1
                        bad += not v > 2 * m
                    n_lin += v == m
    check(bad == 0 and n_lin == 0 and n_eq > 0 and n_nil > 0, "fold at the centre")
    print(f"  Thm 6.11(a): {n_all} elements eps(I + p^m X), p in (3,5,109), m <= 3: tr - 2eps = -eps p^2m det X exactly;"
          f" valuation 2m in {n_eq} non-nilpotent cases, > 2m in {n_nil} nilpotent cases; failures {bad};"
          f" control 'valuation m' matched {n_lin}")

    # 1c the source's D_2 fold is the quarter-turn perturbed at depth e (Theorem 6.11(b))
    bad = 0
    for p in (101, 107, 109, 113, 269):
        for e in (1, 2, 3):
            for u in (1, 2, 3, -1, 54):
                x = p ** e * u
                gx = companion(x)
                g2 = mpow(gx, 2)
                bad += g2 != msub(mscale(x, gx), I2)
                bad += dickson(2, x) - dickson(2, 0) != p ** (2 * e) * u * u
                bad += mred(msub(gx, JINV), p ** e) != ((0, 0), (0, 0)) or vmat(msub(gx, JINV), p) != e
                bad += order_mod_p(gx, p, 10) != 4
                bad += vmI(mpow(gx, 4), p) != e
                bad += mred(mscale(-1, g2), p ** e) != I2
                mod = p ** (2 * e + 4)
                y, ref = x % mod, 0
                for r in range(1, 13):
                    y, ref = (y * y - 2) % mod, ref * ref - 2
                    bad += vp((y - ref) % mod, p) != 2 * e
    check(bad == 0, "source fold")
    fib = {}
    for p, Ks in ((3, range(1, 9)), (5, range(1, 7)), (109, range(1, 4))):
        for K in Ks:
            yy = np.arange(p ** K, dtype=np.int64)
            cnt = int(np.sum((yy * yy) % p ** K == 0))
            bad += cnt != p ** (K // 2)
            fib[(p, K)] = cnt
    check(bad == 0, "fiber of D_2(0)")
    print(f"  Thm 6.11(b): x = p^e u at p in (101,107,109,113,269), e <= 3, 5 values of u: g_x^2 = -I + x g_x,"
          f" D_2(x)-D_2(0) = p^2e u^2, g_x = J^-1 mod p^e exactly, h = 4, k = e, g_x^2 = -I mod p^e,"
          f" and v_p(D_2^r(x) - ref_r) = 2e for r = 1..12: {bad} failures")
    print(f"  fiber of D_2(0) at output depth K has p^floor(K/2) points: 109: {[fib[(109, K)] for K in (1, 2, 3)]},"
          f" 3: {[fib[(3, K)] for K in range(1, 9)]}")

    # 1d depth law v_p(tr g^n - 2) = 2 s_n + eta (Theorem 6.11(c)) and the leading digit
    cases = [("C", C, 109), ("C", C, 5), ("C", C, 7), ("C", C, 13), ("C", C, 29),
             ("split [[4,-1],[1,0]]", companion(4), 109), ("non-split [[6,-1],[1,0]]", companion(6), 109),
             ("[[5,2],[2,1]] (k=2)", ((5, 2), (2, 1)), 13),
             ("null [[1,1],[p,1+p]]", None, 109), ("null [[1,1],[p,1+p]]", None, 7), ("null [[1,1],[p,1+p]]", None, 3),
             ("unipotent T", ((1, 1), (0, 1)), 109), ("-T", ((-1, -1), (0, -1)), 7),
             ("null scalar [[1+p^4,p^2],[p^2,1]]", None, 3), ("null scalar [[1+p^4,p^2],[p^2,1]]", None, 5)]
    tot = bad = lin_ok = lin_tot = two_s_ok = two_s_tot = 0
    for name, g, p in cases:
        if g is None:
            g = ((1, 1), (p, 1 + p)) if name.startswith("null [[1,1]") else ((1 + p ** 4, p ** 2), (p ** 2, 1))
        h, k, k0, delta, Delta, Uh = clock_data(g, p)
        dfin = 0 if delta == math.inf else delta
        K = 2 * (k + 5) + dfin + 2
        mod = p ** K
        ms = list(range(1, 31)) + [-1, -2, -p] + [p ** v * u for v in (1, 2, 3) for u in (1, 2, p - 1)]
        leads = set()
        for m in ms:
            n = h * m
            G = mpowz(g, n, mod)
            s = vmI(G, p)
            check(s < K, f"{name} p={p}: s saturated")
            vt = vp((tr(G) - 2) % mod, p)
            pred = 2 * s + delta
            tot += 1
            if pred >= K:
                bad += vt != math.inf
            else:
                bad += vt != pred
            if delta == 0:
                lin_tot += 1
                lin_ok += vt == s
            elif delta != math.inf:
                two_s_tot += 1
                two_s_ok += vt == 2 * s
            if delta == 0 and k0 == 0:
                lead = ((tr(G) - 2) % mod) // p ** (2 * s) % p
                u = (m // p ** vp(m, p)) % p
                c = (Uh // p ** k) % p
                bad += lead != (u * u * c * c * Delta * pow(4, -1, p)) % p
                bad += legendre(lead, p) != legendre(Delta, p)
        extra = ""
        if delta == 0 and k0 == 0 and p == 109:
            for u in range(1, p):  # leading digits of the p-1 returns n = h*u at depth k
                G = mpow(g, h * u, mod)
                leads.add(((tr(G) - 2) % mod) // p ** (2 * k) % p)
            lead54 = ((tr(mpow(g, h, mod)) - 2) % mod) // p ** (2 * k) % p
            extra = f", leading trace digit at n=h: {lead54}, square class {legendre(lead54, p):+d}, distinct leading digits for n=h*u (u<p): {len(leads)}"
            bad += len(leads) != (p - 1) // 2
        print(f"  {name} p={p}: h={h} k={k} sigma={k0} Delta={Delta} eta={delta}{extra}")
    check(bad == 0, "depth law")
    check(lin_ok == 0 and two_s_ok == 0, "depth-law controls")
    print(f"  Thm 6.11(c): v_p(tr g^n - 2) = 2 s_n + eta for {tot} (clock, n) pairs: {bad} failures;"
          f" control 'valuation s_n' matched {lin_ok}/{lin_tot} eta=0 cases;"
          f" control 'valuation 2 s_n' matched {two_s_ok}/{two_s_tot} null cases with 0 < eta < inf")

    # 1e the trace observer hides K_ceil(e/2) (Theorem 6.11(d))
    bad = 0
    p = 109
    rows = []
    for name, g, emax in (("C", C, 6), ("split", companion(4), 4), ("non-split", companion(6), 4)):
        h, k, *_ = clock_data(g, p)
        t = tr(g)
        for e in range(1, emax + 1):
            mod = p ** e
            Nh = h * p ** max(0, (e + 1) // 2 - k)
            B = 2 * Nh + 7
            a, b = 2 % mod, t % mod
            hits = []
            for n in range(1, B + 1):
                if b == 2 % mod:
                    hits.append(n)
                a, b = b, (t * b - a) % mod
            pred = list(range(Nh, B + 1, Nh))
            bad += hits != pred
            for n in (1, 54, Nh, Nh + 1, B):
                bad += dickson(n, t, mod) != tr(mpow(g, n, mod)) % mod
            rows.append(f"{name} e={e}: {len(hits)} hits, period {Nh}")
    gnull = ((1, 1), (p, 1 + p))
    a, b, cnt = 2, tr(gnull) % p, 0
    for n in range(1, 501):
        cnt += b == 2
        a, b = b, (tr(gnull) * b - a) % p
    check(bad == 0 and cnt == 500, "trace observer")
    print("  Thm 6.11(d) at 109: {n : tr g^n = 2 mod p^e} = N_ceil(e/2) Z on [1, 2N+7]: " + "; ".join(rows))
    print(f"  null control [[1,1],[109,110]] (h=109): tr g^n = 2 mod 109 for {cnt}/500 n, so the trace misses the first digit")
    # sign fold: returns n = N_s u, u = 1..p-1, give (p-1)/2 trace values at precision p^(2s+1)
    for s in (1, 2):
        mod = p ** (2 * s + 1)
        Ns = 54 * p ** (s - 1)
        vals = {tr(mpow(C, Ns * u, mod)) % mod for u in range(1, p)}
        check(len(vals) == (p - 1) // 2, "sign fold count")
        print(f"  C, depth s={s}: the 108 returns 54*109^{s - 1}*u give {len(vals)} distinct traces mod 109^{2 * s + 1} (u and -u identified)")

    # 1f D_2 never moves depth; D_p moves it one layer (Theorem 6.11(e))
    mod = p ** 12
    x = tr(mpow(C, 54, mod)) % mod
    vals = []
    y = x
    for r in range(0, 13):
        vals.append(vp((y - 2) % mod, p))
        y = (y * y - 2) % mod
    vD109 = vp((dickson(109, x, mod) - 2) % mod, p)
    vD109b = vp((tr(mpow(C, 54 * 109, mod)) - 2) % mod, p)
    vD3 = [vp((dickson(m, x, mod) - 2) % mod, p) for m in (3, 5, 7, 218, 109 ** 2)]
    check(vals == [2] * 13 and vD109 == 4 == vD109b and vD3 == [2, 2, 2, 4, 6], "D_n depth")
    print(f"  Thm 6.11(e): v_109(D_2^r(tr C^54) - 2) for r = 0..12: {vals}; D_109: {vD109} (= tr C^5886: {vD109b});"
          f" D_3, D_5, D_7, D_218, D_109^2: {vD3}")

    # 1g displaced read (Theorem 6.11(f))
    mod = p ** 14
    G54 = mpow(C, 54, mod)
    A = ((13, 26), (26, -13))
    trA2 = (A[0][0] ** 2 + 2 * A[0][1] * A[1][0] + A[1][1] ** 2) % p
    bad = 0
    out = []
    for v in (0, 1, 2):
        for u in (1, 2, 5):
            n = 54 * p ** v * u
            s = 1 + v
            Bp = (tr(mpow(C, n + 54, mod)) - tr(mpow(C, n, mod)) - tr(G54) + 2) % mod
            Bm = (tr(mpowz(C, -n + 54, mod)) - tr(mpowz(C, -n, mod)) - tr(G54) + 2) % mod
            bad += vp(Bp, p) != s + 1
            bad += (Bp // p ** (s + 1)) % p != (u * trA2) % p
            bad += (Bp + Bm) % p ** (s + 2) != 0
            unsigned = (tr(mpow(C, n, mod)) - 2) % mod
            bad += unsigned != (tr(mpowz(C, -n, mod)) - 2) % mod
            if u == 1:
                out.append(f"s={s}: trace defect at digit {vp(unsigned, p) + 1}, signed read at digit {vp(Bp, p) + 1}")
    check(bad == 0, "displaced read")
    print(f"  Thm 6.11(f): B(n) = tr C^(n+54) - tr C^n - tr C^54 + 2 has valuation s+1, digit u*tr(A^2) (tr A^2 = {trA2}),"
          f" B(-n) = -B(n): {bad} failures; " + "; ".join(out))

    # 1h the quantum trace is not folded (Proposition 6.12)
    def fixed_vector(b, d, N):
        if b % N == 0:
            v = np.zeros(N, complex)
            v[0] = 1
            return v, 1
        g = math.gcd(b, N)
        L = N // g
        inv2 = (N + 1) // 2
        Z = (np.arange(g, dtype=np.int64)[:, None] + b * np.arange(L, dtype=np.int64)[None, :]) % N
        E = (d * ((Z + (b * inv2) % N) % N)) % N
        cs = np.cumsum(E, axis=1) % N
        ok_orb = cs[:, -1] == 0
        v = np.zeros(N, complex)
        for o in np.nonzero(ok_orb)[0]:
            ph = np.concatenate([[0], cs[o, :-1]])
            v[Z[o]] = np.exp(2j * np.pi * ph / N)
        return v / np.linalg.norm(v), int(ok_orb.sum())

    def trace_U(G, N):
        (a, b), (c, d) = mred(G, N)
        phi0, norb = fixed_vector(b, d, N)
        inv2 = (N + 1) // 2
        z = np.arange(N, dtype=np.int64)
        za = (z * a) % N
        ex = ((z * c) % N) * ((z - (za * inv2) % N) % N) % N
        return np.sum(np.exp(2j * np.pi * ex / N) * phi0[(z - za) % N]), norb

    def fix_count(G, N):
        (a, b), (c, d) = mred(G, N)
        q = np.arange(N, dtype=np.int64)[:, None]
        m = np.arange(N, dtype=np.int64)[None, :]
        return int(np.sum(((a * q + b * m - q) % N == 0) & ((c * q + d * m - m) % N == 0)))

    def pred_trace2(Gexact, p, e):
        s = vmI(Gexact, p)
        if s >= e:
            return p ** (2 * e)
        X = tuple(tuple((Gexact[i][j] - (i == j)) // p ** s for j in range(2)) for i in range(2))
        dl = vp(det(X), p)
        return p ** (s + min(e, s + dl))

    bad = 0
    nsm = 0
    errd = 0.0
    for p, e in ((3, 4), (5, 3), (7, 3)):
        N = p ** e
        for g in (C, companion(4), companion(6), ((1, 1), (0, 1)), ((1, 1), (p, 1 + p)), ((5, 2), (2, 1))):
            h = order_mod_p(g, p, 4 * p * p)
            for n in (1, 2, h, 2 * h, h * p, h * p * p, h + 1):
                Gx = mpow(g, n, p ** (3 * e + 6))
                G = mred(Gx, N)
                U, cov, unit = covariant_unitary(G, N)
                t_dense = abs(np.trace(U)) ** 2
                t_fast = abs(trace_U(G, N)[0]) ** 2
                fc = fix_count(G, N)
                pr = pred_trace2(Gx, p, e)
                errd = max(errd, abs(t_dense - t_fast), cov)
                bad += round(t_dense) != fc or fc != pr
                nsm += 1
    check(bad == 0 and errd < 1e-8, "quantum trace small N")
    print(f"  Prop 6.12: |tr U_G|^2 = #Fix(G) = p^min(e+s, 2s+v_p(det X)) for {nsm} cases at (3,4),(5,3),(7,3)"
          f" (dense U vs O(N) trace vs label count; max float error {errd:.1e}): {bad} failures")
    rows = []
    p = 109
    n_blind = 0
    for e in (2, 3):
        N = p ** e
        for n in (1, 54, 108, 54 * 109, 2 * 54 * 109, 54 * 109 ** 2):
            Gx = mpow(C, n, p ** (3 * e + 4))
            t2, norb = trace_U(mred(Gx, N), N)
            t2 = abs(t2) ** 2
            pr = pred_trace2(Gx, p, e)
            bad += norb != 1 or abs(t2 - pr) > 1e-6 * pr
            s = min(e, vmI(Gx, p))
            cl_blind = (tr(Gx) - 2) % N == 0  # classical trace mod p^e equals that of I
            n_blind += cl_blind and s < e
            rows.append(f"e={e} n={n}: s={s} |tr U|^2={t2:.8g} (pred {pr}; tr G = 2 mod p^e: {cl_blind})")
    check(bad == 0 and n_blind > 0, "quantum trace 109")
    print("  Prop 6.12 at 109 (golden C, O(N) trace): " + "; ".join(rows))
    return OK


# ---------------------------------------------------------------- Part 2 helpers

def prime_factors(n):
    f, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            f.add(d)
            n //= d
        d += 1
    if n > 1:
        f.add(n)
    return f


def primitive_root_p2(p):
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in prime_factors(p - 1)) and pow(g, p - 1, p * p) != 1:
            return g


def unit_index(g, N, phi):
    ind = np.full(N, -1, dtype=np.int64)
    pw = np.empty(phi, dtype=np.int64)
    x = 1
    for i in range(phi):
        pw[i] = x
        x = x * g % N
    ind[pw] = np.arange(phi, dtype=np.int64)
    return ind, pw


def char_state(r, ind, phi):
    psi = np.zeros(len(ind), complex)
    u = ind >= 0
    psi[u] = np.exp(2j * np.pi * ((r * ind[u]) % phi) / phi)
    return psi / math.sqrt(phi)


def perm(a, v):
    N = len(v)
    out = np.empty_like(v)
    out[(a * np.arange(N, dtype=np.int64)) % N] = v
    return out


def fourier(v):
    return np.fft.fft(v) / math.sqrt(len(v))


def U_unit_b(G, N):
    """U_G for G = [[a,b],[c,d]] with b a unit: kernel N^-1/2 w^((d z^2 - 2 z x + a x^2)/(2b))."""
    (a, b), (c, d) = mred(G, N)
    binv = pow(b, -1, N)
    inv2 = (N + 1) // 2
    z = np.arange(N, dtype=np.int64)
    q = (z * z) % N
    cin = np.exp(2j * np.pi * (((a * binv % N) * inv2 % N) * q % N) / N)
    cout = np.exp(2j * np.pi * (((d * binv % N) * inv2 % N) * q % N) / N)
    idx = (z * binv) % N

    def apply(v):
        return cout * np.fft.fft(cin * v)[idx] / math.sqrt(N)
    return apply


def ent(psi, p, e, m):
    M = psi.reshape(p ** (e - m), p ** m)
    s = np.linalg.svd(M, compute_uv=False)
    w = s ** 2
    w = w[w > 1e-12 * w.max()]
    w = w / w.sum()
    return float(-(w * np.log2(w)).sum()), len(w), float(w.max() / w.min())


def twirl_prob(seq_overlaps):
    return float(np.mean(np.abs(np.asarray(seq_overlaps)) ** 2))


# ---------------------------------------------------------------- Part 2

def part2():
    print("== Part 2: hidden qubits and digit entanglement (Section 6.10)")
    rng = np.random.default_rng(5)

    # 2a Lemma 6.13: a hidden layer commutes with the coarse Weyl operators
    p, e = 5, 3
    N = p ** e
    h = order_mod_p(C, p, 100)
    worst_in, best_out = 0.0, 1e9
    for m, n_in, n_out in ((1, h, 1), (2, h * p, h)):
        Uin = covariant_unitary(mred(mpow(C, n_in), N), N)[0]
        Uout = covariant_unitary(mred(mpow(C, n_out), N), N)[0]
        x = rng.standard_normal(N) + 1j * rng.standard_normal(N)
        mx_out = 0.0
        for q in range(p ** m):
            for mm in range(p ** m):
                Dq = lambda v: weyl_apply(N, p ** (e - m) * q % N, p ** (e - m) * mm % N, v)
                worst_in = max(worst_in, np.linalg.norm(Uin @ Dq(x) - Dq(Uin @ x)) / np.linalg.norm(x))
                mx_out = max(mx_out, np.linalg.norm(Uout @ Dq(x) - Dq(Uout @ x)) / np.linalg.norm(x))
        best_out = min(best_out, mx_out)
    check(worst_in < 1e-9 and best_out > 0.1, "Lemma 6.13")
    print(f"  Lemma 6.13 at (5,3): U_(C^n) for C^n in K_m commutes with all D(p^(e-m) w), m=1,2: max error {worst_in:.1e};"
          f" control C^n in K_(m-1) \\ K_m: some commutator has norm >= {best_out:.2f}")

    # 2b the diagonal torus at 109^2 (the post's setting)
    p, e = 109, 2
    N, phi = p * p, (p - 1) * p
    g = primitive_root_p2(p)
    ind, pw = unit_index(g, N, phi)
    gp = pow(g, p, N)  # first-level clock generator, order p-1
    r_planes = [r for r in range(phi) if r % (p - 1) in (0, (p - 1) // 2) and r % p != 0 and r < (phi - r) % phi]
    leak, lv, hv = 0.0, 0.0, 1.0
    for r in r_planes:
        a = char_state(r, ind, phi)
        b = fourier(a)
        abar = char_state((-r) % phi, ind, phi)
        cpl = np.vdot(abar, b)
        leak = max(leak, np.linalg.norm(b - cpl * abar))
        Fb = fourier(b)  # F^2 = parity, a scalar on |chi>: F is antidiagonal on the plane
        leak = max(leak, np.linalg.norm(Fb - np.vdot(a, Fb) * a))
        lv = max(lv, abs(np.vdot(a, perm(gp, a)) - np.vdot(b, perm(gp, b))))
        hv = min(hv, abs(np.vdot(a, perm(1 + p, a)) - np.vdot(b, perm(1 + p, b))))
    check(len(r_planes) == 108 and leak < 1e-10 and lv < 1e-10 and hv > 1e-2, "torus planes")
    print(f"  diagonal torus, 109^2 (primitive root {g}): {len(r_planes)} planes {{chi, chi-bar}} with c in {{0,54}}, j != 0;"
          f" Fourier maps chi into C chi-bar and chi-bar into C chi with leakage <= {leak:.1e}; first-level eigenvalue equal on both states to {lv:.1e};"
          f" hidden-clock eigenvalues differ by >= {hv:.3f}")
    # instruments on three planes, including c = 54 with charges 53/56 if present
    probs = []
    for r in r_planes[:2] + [r_planes[-1]]:
        a = char_state(r, ind, phi)
        b = fourier(a)
        plus = (a + b) / math.sqrt(2)
        minus = (a - b) / math.sqrt(2)
        res = []
        for gen, order in ((gp, p - 1), (1 + p, p), (g, phi)):
            v = plus.copy()
            ov = []
            for _ in range(order):
                ov.append(np.vdot(plus, v))
                v = perm(gen, v)
            res.append(twirl_prob(ov))
        dig_p = np.bincount(np.arange(N) % p, weights=np.abs(plus) ** 2, minlength=p)
        dig_m = np.bincount(np.arange(N) % p, weights=np.abs(minus) ** 2, minlength=p)
        full_diff = 0.5 * np.sum(np.abs(np.abs(plus) ** 2 - np.abs(minus) ** 2))  # total variation
        # logical X against all coarse Weyl operators D(p w)
        xmax = 0.0
        for qq in range(p):
            f = np.conj(np.roll(plus, -p * qq)) * plus - np.conj(np.roll(minus, -p * qq)) * minus
            fz = np.bincount(np.arange(N) % p, weights=f.real, minlength=p) + 1j * np.bincount(np.arange(N) % p, weights=f.imag, minlength=p)
            vals = np.fft.ifft(fz) * p  # sum_z f(z) zeta^(m z)
            xmax = max(xmax, np.max(np.abs(vals)))
        probs.append((r % (p - 1), res, float(np.max(np.abs(dig_p - dig_m))), float(full_diff), float(xmax)))
    bad = 0
    for c, (pl, ph, pf), dd, fd, xm in probs:
        bad += not (abs(pl - 1) < 1e-10 and abs(ph - 0.5) < 1e-10 and abs(pf - 0.5) < 1e-10 and dd < 1e-12 and xm < 1e-10 and fd > 0.1)
    check(bad == 0, "torus instruments")
    for c, (pl, ph, pf), dd, fd, xm in probs:
        print(f"    plane c={c}: P(+X) after first-level clock {pl:.12f}, hidden clock D(1+109) {ph:.12f}, full clock {pf:.12f};"
              f" first-digit distributions of +X/-X differ by {dd:.1e}; max |<D(p w)>_+ - <D(p w)>_-| = {xm:.1e};"
              f" control: total variation between full position distributions {fd:.4f}")

    # 2b' level three of the diagonal torus at 109^3: structure only
    e3 = 3
    N3, phi3 = p ** 3, (p - 1) * p * p
    ind3, _ = unit_index(g, N3, phi3)
    rr = np.arange(phi3)
    new_planes = int(np.sum(np.isin(rr % (p - 1), [0, (p - 1) // 2]) & (rr % p != 0))) // 2
    leak3 = 0.0
    tent3 = []
    for r in (1 + 108 * 7, 54 + 108 * 11, 109 * 3, 109 * 54 + 108 * 109 * 2, 109 * 109 * 5, 0):
        a = char_state(r, ind3, phi3)
        if r % (p - 1) in (0, 54) and r % p != 0:
            b = fourier(a)
            abar = char_state((-r) % phi3, ind3, phi3)
            leak3 = max(leak3, np.linalg.norm(b - np.vdot(abar, b) * abar))
        f = 3 if r % p else (2 if r % (p * p) else (1 if r % (p - 1) else 0))
        S1, S2 = ent(a, p, e3, 1)[0], ent(a, p, e3, 2)[0]
        pred = lambda m: math.log2((p - 1) * p ** (min(m, f - m) - 1)) if m < f else 0.0
        check(abs(S1 - pred(1)) < 1e-8 and abs(S2 - pred(2)) < 1e-8, "tent 109^3")
        tent3.append(f"f={f}: ({S1:.4f}, {S2:.4f})")
    check(new_planes == (p - 1) * p and leak3 < 1e-9, "level three planes")
    print(f"  109^3: new planes at level 3 = {new_planes} (= 108*109); Fourier leakage {leak3:.1e};"
          f" cut entropies (m=1, m=2) by conductor: " + ", ".join(tent3))

    # 2c reversors modulo p^e (Theorem 6.14(a)): companion reversors [[a,b],[ta+b,-a]], det -(a^2+tab+b^2)
    rows = []
    bad = 0
    for p_, e_ in ((5, 1), (5, 2), (7, 1), (7, 2), (11, 1), (11, 2), (13, 1), (13, 2), (109, 1)):
        mod = p_ ** e_
        aa = np.arange(mod, dtype=np.int64)[:, None]
        bb = np.arange(mod, dtype=np.int64)[None, :]
        found = {}
        for kind in ("split", "nonsplit"):
            t = next(t for t in range(3, 50 * p_) if legendre(t * t - 4, p_) == (1 if kind == "split" else -1))
            sol = np.argwhere((aa * aa + t * aa * bb + bb * bb + 1) % mod == 0)
            a0, b0 = map(int, sol[0])
            rho = ((a0, b0), (t * a0 + b0, -a0))
            g_ = companion(t)
            bad += mred(mmul(mmul(rho, g_), minv(rho)), mod) != mred(minv(g_), mod) or det(rho) % mod != 1
            found[kind] = len(sol)
        # null: T = [[1,1],[0,1]]; reversors [[a,b],[0,-a]], det -a^2
        nullsol = int(np.sum((aa[:, 0] ** 2 + 1) % mod == 0))
        bad += (nullsol > 0) != (p_ % 4 == 1)
        bad += found["split"] == 0 or found["nonsplit"] == 0
        rows.append(f"{p_}^{e_}: split {found['split']}, non-split {found['nonsplit']}, null {'yes' if nullsol else 'no'}")
    bad += mmul(mmul(((0, 1), (-1, 0)), C), ((0, -1), (1, 0))) != minv(C)
    check(bad == 0, "reversors")
    print("  Thm 6.14(a): reversors in SL_2 (number of (a,b) with det 1): " + "; ".join(rows) + "; J C J^-1 = C^-1")

    # 2d general clocks at small primes: dense U, eigen-decomposition by group averaging
    rows = []
    bad = 0
    for p_, e_, kind in ((7, 2, "split"), (7, 2, "nonsplit"), (5, 3, "split"), (5, 3, "nonsplit"), (13, 2, "split")):
        N_ = p_ ** e_
        t = next(t for t in range(3, 50 * p_) if legendre(t * t - 4, p_) == (1 if kind == "split" else -1)
                 and order_mod_p(companion(t), p_, 4 * p_) == (p_ - 1 if kind == "split" else p_ + 1))
        g_ = companion(t)
        h_, k_, *_ = clock_data(g_, p_)
        mod = N_
        aa = np.arange(mod, dtype=np.int64)[:, None]
        bb = np.arange(mod, dtype=np.int64)[None, :]
        a0, b0 = map(int, np.argwhere((aa * aa + t * aa * bb + bb * bb + 1) % mod == 0)[0])
        rho = ((a0, b0), (t * a0 + b0, -a0))
        U = covariant_unitary(mred(g_, N_), N_)[0]
        Ur = covariant_unitary(mred(rho, N_), N_)[0]
        Ne = h_ * p_ ** (e_ - k_)
        pows = [np.eye(N_, dtype=complex)]
        for _ in range(Ne):
            pows.append(U @ pows[-1])
        scal = pows[Ne][0, 0]
        check(np.max(np.abs(pows[Ne] - scal * np.eye(N_))) < 1e-8, "U^Ne scalar")
        mu0 = scal ** (1 / Ne)
        v0 = rng.standard_normal(N_) + 1j * rng.standard_normal(N_)
        V = np.array([P @ v0 for P in pows[:Ne]])  # (Ne, N)
        nplanes = nonzero = fixed_l = fixed_both = 0
        worst, xfull = 0.0, 1e9
        for rI in range(Ne):
            mu = mu0 * np.exp(2j * np.pi * rI / Ne)
            a = (mu ** (-np.arange(Ne)))[:, None] * V
            a = a.sum(axis=0) / Ne
            if np.linalg.norm(a) < 1e-8:
                continue
            nonzero += 1
            a /= np.linalg.norm(a)
            b = Ur @ a
            mub = np.vdot(b, U @ b)
            if np.linalg.norm(U @ b - mub * b) > 1e-8:
                bad += 1
                continue
            la, lb = mu ** (p_ ** (e_ - k_)), mub ** (p_ ** (e_ - k_))
            ea, eb = mu ** h_, mub ** h_
            fixed_l += abs(la - lb) < 1e-8
            fixed_both += abs(la - lb) < 1e-8 and abs(ea - eb) < 1e-8
            if abs(la - lb) < 1e-8 and abs(ea - eb) > 1e-6:
                nplanes += 1
                plus = (a + b) / math.sqrt(2)
                minus = (a - b) / math.sqrt(2)
                ov = [np.vdot(plus, P @ plus) for P in pows[:Ne]]
                PL = twirl_prob(ov[:: p_ ** (e_ - k_)][:h_])
                PH = twirl_prob(ov[::h_][: p_ ** (e_ - k_)])
                xm = 0.0
                for q in range(p_ ** k_):
                    for mm in range(p_ ** k_):
                        D = lambda v: weyl_apply(N_, p_ ** (e_ - k_) * q, p_ ** (e_ - k_) * mm, v)
                        xm = max(xm, abs(np.vdot(plus, D(plus)) - np.vdot(minus, D(minus))))
                # control: Weyl operators at full precision do see the X coordinate
                xf = 0.0
                for _ in range(12):
                    q, mm = (int(z) for z in rng.integers(0, N_, 2))
                    D = lambda v: weyl_apply(N_, q, mm, v)
                    xf = max(xf, abs(np.vdot(plus, D(plus)) - np.vdot(minus, D(minus))))
                xfull = min(xfull, xf)
                # U_rho^2 = phase * Pi is a power of U (h even), so U_rho is antidiagonal on span{a, b}
                Urb = Ur @ b
                anti = np.linalg.norm(Urb - np.vdot(a, Urb) * a) if h_ % 2 == 0 else 0.0
                worst = max(worst, abs(PL - 1), abs(PH - 0.5), xm, anti)
        bad += nplanes == 0 or worst > 1e-8 or nplanes != fixed_l - fixed_both or xfull < 1e-3
        rows.append(f"{kind} t={t} at {p_}^{e_} (h={h_}, k={k_}, N_e={Ne}): {nonzero} nonzero eigenspaces, {fixed_l} with"
                    f" first-level eigenvalue fixed by the reversor, {fixed_both} of them charge 0, {nplanes} carrying a qubit plane;"
                    f" max deviation from (P_L, P_H, X-invisibility, U_rho antidiagonal) = (1, 1/2, 0, 0): {worst:.1e};"
                    f" control: some full-precision D(w) separates +X/-X on every plane by >= {xfull:.3f}")
    check(bad == 0, "general clocks qubits")
    print("  Thm 6.14 with dense U and reversor [[a,b],[ta+b,-a]]: " + "; ".join(rows))

    # 2e golden clock at 109^2: eigenvectors U_g|chi>, qubit test, and digit entanglement
    p, e = 109, 2
    N = p * p
    lam = hensel_root(lambda x: x * x - 3 * x + 1, lambda x: 2 * x - 3, 12, p, 2)
    mu = pow(lam, -1, N)
    s_ = pow((mu - lam) % N, -1, N)
    gC = ((1, s_), ((lam - 2) % N, (s_ * (mu - 2)) % N))
    check(mred(mmul(mmul(minv(gC), C), gC), N) == ((lam, 0), (0, mu)), "golden diagonalization")
    Ug = U_unit_b(gC, N)
    Uginv = U_unit_b(minv(gC), N)  # realizes g^-1, equal to U_g^-1 up to a phase
    # covariance check of the closed-form U_g, with a control kernel
    x = rng.standard_normal(N) + 1j * rng.standard_normal(N)
    (a_, b_), (c_, d_) = gC
    cov = max(np.linalg.norm(Ug(weyl_apply(N, 1, 0, x)) - weyl_apply(N, a_, c_, Ug(x))),
              np.linalg.norm(Ug(weyl_apply(N, 0, 1, x)) - weyl_apply(N, b_, d_, Ug(x)))) / np.linalg.norm(x)
    Ubad = U_unit_b(((d_, b_), (c_, a_)), N)
    covbad = np.linalg.norm(Ubad(weyl_apply(N, 1, 0, x)) - weyl_apply(N, a_, c_, Ubad(x))) / np.linalg.norm(x)
    check(cov < 1e-9 and covbad > 0.1, "U_g covariance")
    Ugold = golden_U_apply(N)
    ind, _ = unit_index(g, N, phi)
    out = []
    bad = 0
    for cval, j0 in ((0, 5), (54, 7), (27, 3), (0, 0), (27, 0)):
        r = next(r for r in range(phi) if r % (p - 1) == cval and r % p == j0)
        chi = char_state(r, ind, phi)
        a = Ug(chi)
        res_a = np.linalg.norm(Ugold(a) - np.vdot(a, Ugold(a)) * a)
        b = fourier(a)
        res_b = np.linalg.norm(Ugold(b) - np.vdot(b, Ugold(b)) * b)
        bad += res_a > 1e-9 or res_b > 1e-9
        Sa = ent(a, p, e, 1)
        if j0 != 0:
            plus = (a + b) / math.sqrt(2)
            ov = []
            v = plus.copy()
            for n in range(54 * 109):
                ov.append(np.vdot(plus, v))
                v = Ugold(v)
            PH = twirl_prob(ov[::54])
            PL = twirl_prob(ov[::109])
            # first-level clock of the full split torus through C, U_g P_(g^p) U_g^-1 (phases drop out)
            w = Uginv(plus)
            ovT, vv = [], w.copy()
            for _ in range(p - 1):
                ovT.append(np.vdot(w, vv))
                vv = perm(gp, vv)
            PLT = twirl_prob(ovT)
            out.append((cval, j0, PL, PH, PLT, Sa[0], Sa[1], res_a, res_b))
        else:
            out.append((cval, j0, None, None, None, Sa[0], Sa[1], res_a, res_b))
    for cval, j0, PL, PH, PLT, S, rk, ra, rb in out:
        if PL is not None:
            bad += abs(PL - 1) > 1e-9 or abs(PH - 0.5) > 1e-9
            bad += abs(PLT - (1 if cval in (0, 54) else 0.5)) > 1e-9
            print(f"    golden C plane from torus label c={cval}, j={j0}: eigen-residuals {ra:.1e}/{rb:.1e};"
                  f" P(+X) after U^109 (first level of C) {PL:.12f}, after U^54 (hidden) {PH:.12f},"
                  f" after the first level of the full torus {PLT:.12f}; digit entropy of the eigenvector {S:.4f} bits (Schmidt rank {rk})")
        else:
            print(f"    golden C eigenvector, torus label c={cval}, charge 0: digit entropy {S:.4f} bits (Schmidt rank {rk})")
    check(bad == 0, "golden qubits")

    # 2f digit entanglement of the diagonal torus: the tent (Proposition 6.15)
    bad = 0
    ncase = 0
    for p_, e_ in ((3, 5), (5, 4), (7, 3)):
        N_ = p_ ** e_
        phi_ = (p_ - 1) * p_ ** (e_ - 1)
        g_ = primitive_root_p2(p_)
        ind_, _ = unit_index(g_, N_, phi_)
        for r in range(phi_):
            chi = char_state(r, ind_, phi_)
            vr = vp(r, p_) if r else math.inf
            f = 0 if (r == 0) else (e_ - min(vr, e_ - 1) if r % p_ ** (e_ - 1) else (1 if r % (p_ - 1) else 0))
            for m in range(1, e_):
                S, rk, flat = ent(chi, p_, e_, m)
                pr = math.log2((p_ - 1) * p_ ** (min(m, f - m) - 1)) if m < f else 0.0
                bad += abs(S - pr) > 1e-8 or flat > 1 + 1e-8
                ncase += 1
    # at 109^2: all 218 characters with c in {0,54}, plus 150 random characters
    p, e = 109, 2
    vals = {}
    rs = [r for r in range(phi) if r % (p - 1) in (0, 54)] + list(np.random.default_rng(3).integers(0, phi, 150))
    for r in rs:
        S, rk, flat = ent(char_state(int(r), ind, phi), p, e, 1)
        key = (round(S, 6), int(r) % p != 0)
        vals[key] = vals.get(key, 0) + 1
        bad += flat > 1 + 1e-8
    check(bad == 0 and set(vals) == {(0.0, False), (round(math.log2(108), 6), True)}, "tent")
    print(f"  Prop 6.15: tent S_m = log2 phi(p^min(m,f-m)) (m<f), 0 (m>=f), flat spectrum, for every character at (3,5),(5,4),(7,3):"
          f" {ncase} (character, cut) cases, {bad} failures; at 109^2 over {len(rs)} characters: {dict(sorted(vals.items()))}"
          f" (keys: entropy, charge != 0)")

    # 2g digit entanglement is not a clock invariant (Proposition 6.16)
    inv2 = (N + 1) // 2
    z = np.arange(N, dtype=np.int64)
    chirp = np.exp(2j * np.pi * (((z * z) % N) * inv2 % N) / N)
    bad = 0
    stats = {}
    ind_1p = int(ind[1 + p])
    for r in [r for r in range(phi) if r % (p - 1) == 0] + [r for r in range(phi) if r % (p - 1) == 17]:
        chi = char_state(r, ind, phi)
        S, rk, _ = ent(chirp * chi, p, e, 1)
        jprime = (r * ind_1p // (p - 1)) % p  # chi(1 + p y) = zeta^(j' y)
        x0 = np.arange(1, p)
        fr = (x0 + jprime * np.array([pow(int(t), -1, p) for t in x0])) % p
        _, cnts = np.unique(fr, return_counts=True)
        w = cnts / cnts.sum()
        Spred = float(-(w * np.log2(w)).sum())
        rk_pred = (p - 1) if jprime == 0 else (p + legendre(jprime, p)) // 2
        bad += abs(S - Spred) > 1e-8 or rk != rk_pred or len(cnts) != rk_pred
        key = "j'=0" if jprime == 0 else ("j' square" if legendre(jprime, p) == 1 else "j' non-square")
        stats.setdefault(key, set()).add((round(S, 4), rk))
    # hidden clock eigenvectors that are product states
    prod_res = 0.0
    for x0, kk in ((1, 3), (5, 0), (77, 100)):
        v = np.zeros(N, complex)
        v[x0 + p * np.arange(p)] = np.exp(2j * np.pi * kk * np.arange(p) / p) / math.sqrt(p)
        Hv = perm(1 + p, v)
        prod_res = max(prod_res, np.linalg.norm(Hv - np.vdot(v, Hv) * v), ent(v, p, e, 1)[0])
    # position-start orbit of Theorem 3.2 at 109^2
    U = golden_U_apply(N)
    s0 = np.zeros(N, complex)
    s0[1] = 1
    f_ = s0.copy()
    for _ in range(54):
        f_ = U(f_)
    bwd = f_.copy()
    for _ in range(54 * 107):
        bwd = U(bwd)  # U^(54*108) = U^-54 up to a phase
    Sf, rkf, _ = ent(f_, p, e, 1)
    Fid = abs(np.vdot(f_, bwd)) ** 2
    # integer split clock [[4,-1],[1,0]]: eigenvectors U_g|chi>
    lam4 = hensel_root(lambda x: x * x - 4 * x + 1, lambda x: 2 * x - 4, next(x for x in range(p) if (x * x - 4 * x + 1) % p == 0), p, 2)
    mu4 = pow(lam4, -1, N)
    s4 = pow((lam4 - mu4) % N, -1, N)
    g4 = ((lam4, (s4 * mu4) % N), (1, s4))
    check(mred(mmul(mmul(minv(g4), companion(4)), g4), N) == ((lam4, 0), (0, mu4)), "split diagonalization")
    Ug4 = U_unit_b(g4, N)
    U4 = U_unit_b(companion(4), N)
    st4 = {}
    res4 = 0.0
    for r in [r for r in range(phi) if r % (p - 1) in (0, 54)][:60] + [5, 77, 1000, 4321]:
        a = Ug4(char_state(r, ind, phi))
        res4 = max(res4, np.linalg.norm(U4(a) - np.vdot(a, U4(a)) * a))
        S, rk, _ = ent(a, p, e, 1)
        st4.setdefault("charge 0" if r % p == 0 else "charge != 0", set()).add((round(S, 3), rk))
    check(bad == 0 and prod_res < 1e-10 and Sf < 1e-10 and abs(Fid - 1 / p) < 1e-10 and res4 < 1e-9, "non-invariance")
    print(f"  Prop 6.16(a) chirp-conjugated torus at 109^2, (entropy, rank) by charge: { {k: sorted(v) for k, v in stats.items()} };"
          f" fiber-count prediction failures {bad}")
    print(f"  Prop 6.16(b) hidden-clock eigenvectors |x0> (x) |f_k>: residual and entropy <= {prod_res:.1e}")
    print(f"  Prop 6.16(c) U^54|1> at 109^2: digit entropy {Sf:.1e} (Schmidt rank {rkf}), fidelity with U^-54|1> = {Fid:.12f} (1/109 = {1 / 109:.12f})")
    print(f"  Prop 6.16(d) split clock [[4,-1],[1,0]] eigenvectors U_g|chi> (eigen-residual {res4:.1e}), (entropy, rank): "
          f"{ {k: sorted(v) for k, v in st4.items()} }")
    return OK


# ---------------------------------------------------------------- Part 3

def lines(p, e):
    N = p ** e
    return [(1, s) for s in range(N)] + [(p * t, 1) for t in range(p ** (e - 1))]


def part2_multiplicity():
    """Theorem 6.14(d), added after the 2026-11-30 audit: at e = k+1 every eigenvalue of a split clock whose hidden
    charge is nontrivial has multiplicity (p-1) p^(k-1) / h, so each eigenvalue pair carries that many orthogonal
    qubit planes. Checked on the dense covariant unitary (built independently of the orbit proof)."""
    print("== Part 2b: multiplicity of charged eigenvalues (Theorem 6.14(d))")
    for p, t in ((13, 14), (7, 6), (7, 8)):
        g = ((t, -1), (1, 0))
        e = 2
        N = p ** e
        h = order_mod_p(g, p, 4 * p * p)
        k = vp(min(abs(x) for x in (mpow(g, h)[0][0] - 1, mpow(g, h)[0][1], mpow(g, h)[1][0], mpow(g, h)[1][1] - 1) if x), p)
        Ne = h * p ** max(0, e - k)
        U, cov, unit = covariant_unitary(g, N)
        W = np.linalg.matrix_power(U, Ne)
        s0 = W[0, 0]
        U = U * np.exp(-1j * np.angle(s0) / Ne)
        ev = np.linalg.eigvals(U)
        r = np.round(np.angle(ev) / (2 * np.pi / Ne)).astype(int) % Ne
        err = float(np.max(np.abs(ev - np.exp(2j * np.pi * r / Ne))))
        counts = np.bincount(r, minlength=Ne)
        # U is fixed only up to an N_e-th root of unity, which shifts every label r by a constant; so look for the
        # shift class c mod p for which the charged labels (r - c not divisible by p) all have multiplicity m_pred.
        m_pred = (p - 1) * p ** (k - 1) // h
        good_c = [c for c in range(p) if all(counts[x] == m_pred for x in range(Ne) if (x - c) % p)
                  and all(counts[x] > m_pred for x in range(Ne) if (x - c) % p == 0)]
        charged = [x for x in range(Ne) if good_c and (x - good_c[0]) % p]
        mults = sorted(set(int(counts[x]) for x in range(Ne)))
        pairs = (p ** (e - k) - 1) if h % 2 == 0 else (p ** (e - k) - 1) // 2
        check(k == 1 and err < 1e-8 and len(good_c) == 1 and len(charged) == Ne - Ne // p,
              f"multiplicity at p={p} t={t}: histogram {mults}, shift classes {good_c}")
        print(f"  p={p}^2 t={t}: h={h} k={k} N_e={Ne}; charged eigenvalues {len(charged)} all of multiplicity {m_pred} "
              f"(pred (p-1)p^(k-1)/h; full histogram {mults}); eigenvalue pairs {pairs} -> qubit planes {pairs * m_pred}; root error {err:.1e}")
    print(f"  golden C at 109^2: h=54, k=1 -> multiplicity 108/54 = 2, so 108 pairs carry 216 qubit planes (formula; not simulated)")
    return OK


def part3():
    print("== Part 3: the condition-number ladder (Section 6.11)")
    bad = 0
    # 3a incidences n(w) = p^v(w)
    rows = []
    for p, e in ((3, 2), (3, 3), (5, 2), (5, 3), (7, 2), (7, 3)):
        N = p ** e
        cnt = np.zeros((N, N), np.int64)
        tt = np.arange(N, dtype=np.int64)
        L = lines(p, e)
        for (x, y) in L:
            cnt[(tt * x) % N, (tt * y) % N] += 1
        q = np.arange(N)[:, None]
        m = np.arange(N)[None, :]
        val = np.full((N, N), e)
        for v in range(e - 1, -1, -1):
            val[(q % p ** v == 0) & (m % p ** v == 0) & ~((q % p ** (v + 1) == 0) & (m % p ** (v + 1) == 0))] = v
        pred = p ** val
        pred[0, 0] = len(L)
        bad += not np.array_equal(cnt, pred)
        rows.append(f"({p},{e}): {len(L)} lines")
    check(bad == 0, "incidences")
    print("  Thm 6.17(b): every nonzero label of valuation v lies on exactly p^v primitive lines, all labels checked at " + ", ".join(rows))

    # 3b frame spectrum from an explicit measurement map
    rows = []
    for p, e in ((3, 2), (3, 3), (5, 2), (7, 2)):
        N = p ** e
        L = lines(p, e)
        Ms = []
        for (x, y) in L:
            D = np.zeros((N, N), complex)
            for zz in range(N):
                ev = np.zeros(N, complex)
                ev[zz] = 1
                D[:, zz] = weyl_apply(N, x, y, ev)
            _, Vv = np.linalg.eig(D)
            Vv, _ = np.linalg.qr(Vv)
            for kk in range(N):
                Ms.append(np.outer(Vv[:, kk], Vv[:, kk].conj()).reshape(-1).conj())
        M = np.array(Ms)
        Iv = np.eye(N).reshape(-1) / math.sqrt(N)
        Q = np.eye(N * N) - np.outer(Iv, Iv.conj())

        def spec(wts):
            Fm = (M.conj().T * np.repeat(wts, N)) @ M
            ev_ = np.linalg.eigvalsh(Q @ Fm @ Q)
            return np.sort(ev_)[1:]  # drop the identity direction
        ev = spec(np.ones(len(L)))
        expect = np.sort(np.concatenate([np.full(p ** (2 * (e - v)) - p ** (2 * (e - v - 1)), float(p ** v)) for v in range(e)]))
        err = np.max(np.abs(ev - expect))
        kappa = math.sqrt(ev[-1] / ev[0])
        wr = np.random.default_rng(1).uniform(0.5, 1.5, len(L))
        evr = spec(wr)
        kr = math.sqrt(evr[-1] / evr[0])
        bad += err > 1e-8 or abs(kappa - p ** ((e - 1) / 2)) > 1e-8 or kr <= kappa
        rows.append(f"({p},{e}): spectrum error {err:.1e}, kappa {kappa:.6f} (p^((e-1)/2) = {p ** ((e - 1) / 2):.6f}), random weights {kr:.3f}")
    check(bad == 0, "frame spectrum")
    print("  Thm 6.17(c) measurement map built from eigenbases of D(u): " + "; ".join(rows))

    # 3c lines through a label = one orbit of the hidden part of a null clock
    p = 109
    rng = random.Random(4)
    nlab = 0
    for e in (2, 3):
        N = p ** e
        sarr = np.arange(N, dtype=np.int64)
        tarr = np.arange(p ** (e - 1), dtype=np.int64)

        def line_idx(x, y):
            x, y = x % N, y % N
            if x % p:
                return (y * pow(x, -1, N)) % N
            return N + ((x * pow(y, -1, N)) % N) // p
        for v in range(0, e):
            for _ in range(6):
                while True:
                    u = (rng.randrange(N), rng.randrange(N))
                    if u[0] % p or u[1] % p:
                        break
                w = ((p ** v * u[0]) % N, (p ** v * u[1]) % N)
                through = set(np.nonzero((w[0] * sarr - w[1]) % N == 0)[0].tolist())
                through |= set((N + np.nonzero((w[1] * p * tarr - w[0]) % N == 0)[0]).tolist())
                if u[0] % p:
                    ge2 = (0, pow(u[0], -1, N))
                else:
                    ge2 = (-pow(u[1], -1, N), 0)
                orbit = {line_idx(u[0] + n * p ** (e - v) * ge2[0], u[1] + n * p ** (e - v) * ge2[1]) for n in range(p ** v)}
                bad += through != orbit or len(orbit) != p ** v
                nlab += 1
    check(bad == 0, "null-clock orbit")
    print(f"  Thm 6.17(b) at 109^2 and 109^3: for {nlab} labels of every valuation, the lines through the label are exactly"
          f" the orbit of one line under the hidden part <nu^(p^(e-v))> of a null clock (size p^v): {bad} failures")

    # 3d clock-dependent starting directions, clock-independent frame
    rows = []
    for e in (1, 2, 3):
        N = p ** e
        phi = (p - 1) * p ** (e - 1)
        gr = primitive_root_p2(p)
        _, pw = unit_index(gr, N, phi)
        inv = np.zeros(N, dtype=np.int64)
        inv[pw] = pw[(-np.arange(phi)) % phi]
        s = np.arange(N, dtype=np.int64)
        t = np.arange(p ** (e - 1), dtype=np.int64)
        for name, g in (("C", C), ("split [[4,-1],[1,0]]", companion(4)), ("non-split [[6,-1],[1,0]]", companion(6))):
            (a, b), (c, d) = mred(g, N)
            X = np.concatenate([(a + b * s) % N, (a * ((p * t) % N) + b) % N])
            Y = np.concatenate([(c + d * s) % N, (c * ((p * t) % N) + d) % N])
            unit = X % p != 0
            idx = np.empty(len(X), dtype=np.int64)
            idx[unit] = (Y[unit] * inv[X[unit]]) % N
            idx[~unit] = N + ((X[~unit] * inv[Y[~unit]]) % N) // p
            check(len(np.unique(idx)) == len(idx), "line permutation")
            lab = np.arange(len(idx))
            P = idx.copy()
            for _ in range(22):
                lab = np.minimum(lab, lab[P])
                P = P[P]
            norb = len(np.unique(lab))
            h = order_mod_p(g, p, 4 * p)
            if name.startswith("non-split"):
                pred = 2 * (p + 1) // h
            else:
                lam = next(x for x in range(1, p) if (x * x - tr(g) * x + 1) % p == 0)
                hp = next(o for o in range(1, p) if pow(lam * lam, o, p) == 1)  # order of the eigenvalue ratio
                pred = 2 + (2 * e - 1) * (p - 1) // hp
            bad += norb != pred
            rows.append(f"{name} e={e}: {norb} (pred {pred})")
    check(bad == 0, "starting directions")
    print("  Thm 6.17(f) number of <g>-orbits on primitive lines at 109: " + "; ".join(rows))
    for name, g, p_ in (("C", C, 109), ("[[5,2],[2,1]]", ((5, 2), (2, 1)), 13)):
        h, k, *_ = clock_data(g, p_)
        print(f"  {name} at p={p_}: k={k}; hidden return-time digits at e=4: e-k = {4 - k}; frame ladder rungs at e=4: e-1 = 3;"
              f" N_4/N_1 = {p_ ** max(0, 4 - k)} vs kappa^2 = {p_ ** 3}")
    return OK


if __name__ == "__main__":
    r1 = part1()
    t1 = time.time()
    print(f"  [part 1: {t1 - T0:.1f} s]")
    r2 = part2()
    part2_multiplicity()
    t2 = time.time()
    print(f"  [part 2: {t2 - t1:.1f} s]")
    r3 = part3()
    print(f"  [part 3: {time.time() - t2:.1f} s; total {time.time() - T0:.1f} s]")
    print("ALL CHECKS PASSED" if OK else "SOME CHECK FAILED")
    sys.exit(0 if OK else 1)
