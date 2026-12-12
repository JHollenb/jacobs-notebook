#!/usr/bin/env python3
"""Checks for Section 6 of ../golden-clock-fidelity-and-sl2-generation.md:
which symmetries survive a reading at precision p^m.

Part A (Theorem 6.2): finite lattice automorphism groups meet the congruence
kernel trivially at odd p and at 2^m (m >= 2); at 2 they meet it in an
elementary abelian 2-group.
Part B (Theorem 6.3): an infinite-order integer matrix has order
N_1 * p^max(0, m-k) modulo p^m (odd p), and the analogous law at p = 2.
Part C (Theorem 6.4): for any infinite-order g in SL_2(Z) and odd p, the
return states U_g^{hj}|x> have fidelity p^-(e-s), s = min(e, k + v_p(j'-j)).
The unitary U_g is built from scratch (fixed vector of D(g e2), then
translated by D(z g e1)); it does not use the golden construction of Section 1.
"""
import itertools
import math
import sys

import numpy as np


# ---------- exact small-matrix arithmetic ----------

def mmul(A, B, mod=None):
    n, k, m = len(A), len(B), len(B[0])
    out = []
    for i in range(n):
        row = []
        for j in range(m):
            s = 0
            for t in range(k):
                s += A[i][t] * B[t][j]
            row.append(s % mod if mod else s)
        out.append(tuple(row))
    return tuple(out)


def ident(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def is_id_mod(A, mod):
    n = len(A)
    return all((A[i][j] - (i == j)) % mod == 0 for i in range(n) for j in range(n))


def mpow(A, e, mod=None):
    R = ident(len(A))
    B = tuple(tuple(x % mod for x in r) for r in A) if mod else A
    while e:
        if e & 1:
            R = mmul(R, B, mod)
        B = mmul(B, B, mod)
        e >>= 1
    return R


def vp(x, p):
    if x == 0:
        return math.inf
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def vp_mat_minus_I(A, p):
    n = len(A)
    return min(vp(A[i][j] - (i == j), p) for i in range(n) for j in range(n))


# ---------- Part A: finite automorphism groups of definite lattices ----------

def short_vectors(G, bound):
    """All integer vectors v with 0 < v^T G v <= bound (G positive definite, small rank).
    |v_i| <= sqrt(bound * (G^-1)_ii) is the exact coordinate bound."""
    n = len(G)
    Gi = np.linalg.inv(np.array(G, dtype=float))
    r = [int(math.floor(math.sqrt(bound * Gi[i][i]) + 1e-9)) for i in range(n)]
    out = []
    for v in itertools.product(*[range(-ri, ri + 1) for ri in r]):
        q = sum(v[i] * G[i][j] * v[j] for i in range(n) for j in range(n))
        if 0 < q <= bound:
            out.append(v)
    return out


def automorphisms(G):
    """All M in GL_n(Z) with M^T G M = G, by backtracking over images of basis vectors."""
    n = len(G)
    vecs = short_vectors(G, max(G[i][i] for i in range(n)))
    def ip(u, w):
        return sum(u[i] * G[i][j] * w[j] for i in range(n) for j in range(n))
    cand = [[v for v in vecs if ip(v, v) == G[i][i]] for i in range(n)]
    res = []
    def rec(i, cols):
        if i == n:
            M = tuple(tuple(cols[j][r] for j in range(n)) for r in range(n))
            det = round(np.linalg.det(np.array(M, dtype=float)))
            if abs(det) == 1:
                res.append(M)
            return
        for v in cand[i]:
            if all(ip(v, cols[j]) == G[j][i] for j in range(i)):
                rec(i + 1, cols + [v])
    rec(0, [])
    return res


LATTICES = {
    "Z^4": [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
    "A2": [[2, -1], [-1, 2]],
    "A3": [[2, -1, 0], [-1, 2, -1], [0, -1, 2]],
    "D4 (= BW_4)": [[2, -1, 0, 0], [-1, 2, -1, -1], [0, -1, 2, 0], [0, -1, 0, 2]],
    "E6": [[2, -1, 0, 0, 0, 0], [-1, 2, -1, 0, 0, 0], [0, -1, 2, -1, 0, -1],
           [0, 0, -1, 2, -1, 0], [0, 0, 0, -1, 2, 0], [0, 0, -1, 0, 0, 2]],
}
EXPECTED_ORDER = {"Z^4": 384, "A2": 12, "A3": 48, "D4 (= BW_4)": 1152, "E6": 103680}


def part_a():
    print("== Part A: finite symmetry groups meet the congruence kernel (Theorem 6.2)")
    ok = True
    for name, G in LATTICES.items():
        auts = automorphisms(G)
        n = len(G)
        if len(auts) != EXPECTED_ORDER[name]:
            print(f"  {name}: |Aut| = {len(auts)} but expected {EXPECTED_ORDER[name]}")
            ok = False
            continue
        row = []
        for p in (2, 3, 5, 7):
            for m in (1, 2, 3):
                K = [g for g in auts if is_id_mod(g, p ** m)]
                row.append(f"{p}^{m}:{len(K)}")
                if p == 2 and m == 1:
                    inv = all(is_id_mod(mmul(g, g), 1 << 30) for g in K)
                    comm = all(mmul(a, b) == mmul(b, a) for a in K for b in K)
                    size_ok = len(K) & (len(K) - 1) == 0 and len(K) <= 2 ** n
                    if not (inv and comm and size_ok):
                        ok = False
                        print(f"  {name}: kernel at 2^1 fails exponent-2/abelian/rank check")
                elif len(K) != 1:
                    ok = False
                    print(f"  {name}: nontrivial finite kernel at {p}^{m}: {len(K)}")
        print(f"  {name}: |Aut| = {len(auts)}; |Aut cap Gamma(p^m)| = " + " ".join(row))
    # The hypothesis "finite order" is needed: an infinite-order element can lie in Gamma(p^m).
    T = ((1, 9), (0, 1))
    print(f"  control: infinite-order [[1,9],[0,1]] lies in Gamma(3^2): {is_id_mod(T, 9)}")
    return ok


# ---------- Part B: periods of infinite-order matrices ----------

def companion_plastic():
    return ((0, 0, 1), (1, 0, 1), (0, 1, 0))  # x^3 - x - 1, det 1


def order_mod_p(g, p, cap):
    n = len(g)
    I = ident(n)
    A = tuple(tuple(x % p for x in r) for r in g)
    P = A
    for t in range(1, cap + 1):
        if P == I:
            return t
        P = mmul(P, A, p)
    raise RuntimeError("order cap exceeded")


FALLBACK = []


def true_order_mod(g, mod, base_order, p, pred):
    """Order modulo p^m. Brute force (independent of any formula) when the predicted
    order is small; otherwise the minimal j with g^(base*p^j) = I, which is the order
    because the kernel of reduction mod p (mod 4 at p = 2) is a p-group."""
    if pred <= 200000:
        n = len(g)
        I = ident(n)
        A = tuple(tuple(x % mod for x in r) for r in g)
        P = A
        for t in range(1, 4 * pred + 10):
            if P == I:
                return t
            P = mmul(P, A, mod)
        raise RuntimeError("no return within 4x prediction")
    FALLBACK.append((p, mod))
    for j in range(0, 40):
        if is_id_mod(mpow(g, base_order * p ** j, mod), mod):
            return base_order * p ** j
    raise RuntimeError("no return")


def part_b():
    print("== Part B: infinite-order symmetries survive at every level (Theorem 6.3)")
    ok = True
    mats = {
        "C=[[2,1],[1,1]]": lambda p: ((2, 1), (1, 1)),
        "[[3,1],[2,1]]": lambda p: ((3, 1), (2, 1)),
        "[[5,2],[2,1]]": lambda p: ((5, 2), (2, 1)),
        "T=[[1,1],[0,1]]": lambda p: ((1, 1), (0, 1)),
        "[[1+p^4,p^2],[p^2,1]]": lambda p: ((1 + p ** 4, p ** 2), (p ** 2, 1)),
        "plastic 3x3": lambda p: companion_plastic(),
    }
    for name, mk in mats.items():
        line = []
        for p in (2, 3, 5, 7, 11, 13, 109):
            g = mk(p)
            n = len(g)
            if n == 3 and p > 13:
                continue
            M = 5 if p < 109 else 4
            N1 = order_mod_p(g, p, p ** (n * n))
            if p == 2:
                N2 = true_order_mod(g, 4, 1, 2, 1000)
                base, k, m0 = N2, vp_mat_minus_I(mpow(g, N2), 2), 2
            else:
                base, k, m0 = N1, vp_mat_minus_I(mpow(g, N1), p), 1
            obs = []
            FALLBACK.clear()
            for m in range(m0, M + 1):
                pred = base * p ** max(0, m - k)
                Nm = true_order_mod(g, p ** m, base, p, pred)
                obs.append(Nm)
                if Nm != pred:
                    ok = False
                    print(f"  FAIL {name} p={p} m={m}: order {Nm}, predicted {pred}")
            fb = sorted({round(math.log(md, p)) for (_, md) in FALLBACK})
            line.append(f"p={p}:(N{m0}={base},k={k}" + (f",p-power search at m={fb})" if fb else ")"))
        print(f"  {name}: " + " ".join(line))
    print("  orders mod p^m equal base*p^max(0,m-k) for every listed case" if ok else "  ORDER LAW FAILED")
    return ok


# ---------- Part C: fidelity law for general infinite-order g in SL_2(Z) ----------

def weyl_apply(N, q, m, vec):
    """D(q,m) vec, with D(q,m)|z> = w^{m(z + q/2)} |z+q>."""
    inv2 = (N + 1) // 2
    z = np.arange(N)
    ph = np.exp(2j * np.pi * ((m * ((z + q * inv2) % N)) % N) / N)
    out = np.empty_like(vec)
    out[(z + q) % N] = ph * vec
    return out


def covariant_unitary(g, N, rng=np.random.default_rng(7)):
    """U with U D(v) U^dag = D(g v), built from the fixed vector of D(g e2)."""
    (a, b), (c, d) = [[x % N for x in r] for r in g]
    v = rng.standard_normal(N) + 1j * rng.standard_normal(N)
    acc = np.zeros(N, dtype=complex)
    w = v.copy()
    for t in range(N):  # projector onto the eigenvalue-1 space of D(b,d): (1/N) sum_t D(b,d)^t
        acc += w
        w = weyl_apply(N, b, d, w)
    phi0 = acc / np.linalg.norm(acc)
    U = np.empty((N, N), dtype=complex)
    for z in range(N):
        U[:, z] = weyl_apply(N, (z * a) % N, (z * c) % N, phi0)
    x = rng.standard_normal(N) + 1j * rng.standard_normal(N)
    cov = max(
        np.max(np.abs(U @ weyl_apply(N, 1, 0, x) - weyl_apply(N, a, c, U @ x))),
        np.max(np.abs(U @ weyl_apply(N, 0, 1, x) - weyl_apply(N, b, d, U @ x))),
    ) / np.linalg.norm(x)
    unit = np.max(np.abs(U.conj().T @ U - np.eye(N)))
    return U, cov, unit


def fixed_space_dim(g, N):
    """dim of the eigenvalue-1 space of D(b,d) = tr (1/N) sum_t D(tb,td) = #{t : tb = td = 0 mod N},
    since tr D(q,m) = N if q = m = 0 and 0 otherwise."""
    (a, b), (c, d) = [[x % N for x in r] for r in g]
    return sum(1 for t in range(N) if (t * b) % N == 0 and (t * d) % N == 0)


def fidelity_table(U, h, N, p, e, k, start, J):
    Uh = np.linalg.matrix_power(U, h)
    psi = [start]
    for _ in range(J):
        psi.append(Uh @ psi[-1])
    err, err1 = 0.0, 0.0
    for j in range(J + 1):
        for jj in range(j + 1, J + 1):
            F = abs(np.vdot(psi[j], psi[jj])) ** 2
            s = min(e, k + vp(jj - j, p))
            err = max(err, abs(F - p ** -(e - s)))
            s1 = min(e, 1 + vp(jj - j, p))
            err1 = max(err1, abs(F - p ** -(e - s1)))
    return err, err1


def layer(g, p):
    h = order_mod_p(g, p, p * p)
    G = mpow(g, h)
    k = vp_mat_minus_I(G, p)
    A = [[(G[i][j] - (i == j)) // p ** k % p for j in range(2)] for i in range(2)]
    return h, k, A


def part_c():
    print("== Part C: fidelity law for infinite-order g in SL_2(Z), odd p (Theorem 6.4)")
    ok = True
    cases = [
        ("C", ((2, 1), (1, 1)), 3, 4), ("C", ((2, 1), (1, 1)), 5, 3),
        ("[[3,1],[2,1]]", ((3, 1), (2, 1)), 3, 4), ("[[3,1],[2,1]]", ((3, 1), (2, 1)), 7, 3),
        ("[[5,2],[2,1]]", ((5, 2), (2, 1)), 5, 3), ("[[5,2],[2,1]]", ((5, 2), (2, 1)), 13, 2),
        ("[[5,2],[2,1]]", ((5, 2), (2, 1)), 13, 3),
        ("T", ((1, 1), (0, 1)), 3, 5), ("T", ((1, 1), (0, 1)), 7, 3),
        ("[[82,9],[9,1]]", ((82, 9), (9, 1)), 3, 5),
        ("[[626,25],[25,1]]", ((626, 25), (25, 1)), 5, 3),
    ]
    for name, g, p, e in cases:
        N = p ** e
        U, cov, unit = covariant_unitary(g, N)
        rank = fixed_space_dim(g, N)
        h, k, A = layer(g, p)
        start = np.zeros(N, dtype=complex)
        start[1 % N] = 1
        J = min(3 * p ** (e - 1) + 2, 60)
        err, err1 = fidelity_table(U, h, N, p, e, k, start, J)
        good = cov < 1e-9 and unit < 1e-9 and rank == 1 and err < 1e-9 and A[0][1] != 0
        ok &= good
        nontriv = "k<e" if k < e else "k>=e: law predicts F=1 only"
        extra = f"  (k=1 law error {err1:.3f})" if k > 1 else ""
        print(f"  {name} p={p} e={e}: h={h} k={k} [{nontriv}] A12 mod p={A[0][1]} rank(fix)={rank} "
              f"cov_err {cov:.1e} unit_err {unit:.1e} fid_err {err:.1e} over {J + 1} states{extra}")

    print("  -- A12 = 0 mod p: position start state fails, conjugated start state U_g|x> (Theorem 6.4(iv)) works")
    bad = [("[[1,0],[1,1]]", ((1, 0), (1, 1))), ("[[4,9],[27,61]]", ((4, 9), (27, 61))),
           ("[[1,3],[1,4]]", ((1, 3), (1, 4)))]
    conjugators = [((1, 0), (0, 1)), ((1, 1), (0, 1)), ((1, 0), (1, 1)), ((0, -1), (1, 0)),
                   ((1, 2), (0, 1)), ((2, 1), (1, 1))]
    p, e = 3, 3
    N = p ** e
    for name, g in bad:
        h, k, A = layer(g, p)
        U, cov, unit = covariant_unitary(g, N)
        start = np.zeros(N, dtype=complex)
        start[1] = 1
        err_pos, _ = fidelity_table(U, h, N, p, e, k, start, 20)
        Am = [[A[i][j] for j in range(2)] for i in range(2)]
        chosen = None
        for c in conjugators:
            (c11, c12), (c21, c22) = c
            ci = ((c22, -c12), (-c21, c11))
            Ap = mmul(mmul(ci, Am), c, p)
            if Ap[0][1] % p:
                chosen = c
                break
        Ug, _, _ = covariant_unitary(chosen, N)
        err_conj, _ = fidelity_table(U, h, N, p, e, k, Ug @ start, 20)
        ok &= (A[0][1] == 0 and err_pos > 0.05 and err_conj < 1e-9 and cov < 1e-9)
        print(f"  {name} p={p} e={e}: h={h} k={k} A mod p={A}; position start: law error {err_pos:.3f}; "
              f"start U_g|1> with g={chosen}: law error {err_conj:.1e}")
    return ok


# ---------- Corollary 6.5: definite vs indefinite ----------

def part_d():
    print("== Corollary 6.6: the golden map preserves an indefinite form")
    B = ((2, -1), (-1, -2))
    C = ((2, 1), (1, 1))
    Q = ((1, 1), (1, 0))
    CT = tuple(zip(*C))
    QT = tuple(zip(*Q))
    pres = mmul(mmul(CT, B), C) == B
    anti = mmul(mmul(QT, B), Q) == tuple(tuple(-x for x in r) for r in B)
    det = B[0][0] * B[1][1] - B[0][1] * B[1][0]
    print(f"  C^T B C = B for B = 2(x^2 - xy - y^2): {pres};  Q^T B Q = -B: {anti};  det B = {det}")
    return pres and anti and det < 0



# ---------- Part E: the sign level (Theorem 6.7) ----------

def neg(A):
    return tuple(tuple(-x for x in r) for r in A)


def is_negI_mod(A, mod):
    return is_id_mod(neg(A), mod)


def companion(t):
    return ((t, -1), (1, 0))


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def clock_rep(p, kind):
    """An infinite-order companion matrix [[t,-1],[1,0]] (t >= 3) whose reduction mod p has the
    maximal order of its type: p-1 (split) or p+1 (non-split)."""
    for t in range(3, 50 * p):
        d = legendre(t * t - 4, p)
        if (kind == "split" and d == 1) or (kind == "nonsplit" and d == -1):
            h = order_mod_p(companion(t), p, 4 * p)
            if h == (p - 1 if kind == "split" else p + 1):
                return companion(t), t
    raise RuntimeError


def golden_U_apply(N):
    """v -> U v for U = F^dag L^-1 F L (Section 1.3), by FFT."""
    inv2 = (N + 1) // 2
    z = np.arange(N, dtype=np.int64)
    lens = np.exp(2j * np.pi * ((z * z % N) * inv2 % N) / N)
    def apply(v):
        return np.fft.ifft(np.conj(lens) * np.fft.fft(lens * v))
    return apply


def parity(N, v):
    return v[(-np.arange(N)) % N]


def part_e():
    print("== Part E: the sign level (Theorem 6.7)")
    ok = True
    C = ((2, 1), (1, 1))
    J = ((0, 1), (-1, 0))
    Ji = ((0, -1), (1, 0))
    rev = mmul(mmul(J, C), Ji) == ((1, -1), (-1, 2)) and mmul(J, J) == ((-1, 0), (0, -1))
    print(f"  J C J^-1 = C^-1 and J^2 = -I: {rev}")
    ok &= rev
    # (b) half-period lift, and absence of -I when h is odd
    mats = {"C": lambda p: C, "T": lambda p: ((1, 1), (0, 1)), "-T": lambda p: ((-1, -1), (0, -1)),
            "split max": lambda p: clock_rep(p, "split")[0], "nonsplit max": lambda p: clock_rep(p, "nonsplit")[0],
            "[[3,1],[2,1]]": lambda p: ((3, 1), (2, 1))}
    for name, mk in mats.items():
        line = []
        for p in (5, 7, 13, 29, 109):
            g = mk(p)
            h = order_mod_p(g, p, 4 * p * p)
            has_neg = any(is_negI_mod(mpow(g, n, p), p) for n in range(1, h + 1))
            k = vp_mat_minus_I(mpow(g, h), p)
            good = True
            for m in range(1, 5):
                Nm = h * p ** max(0, m - k)
                if has_neg:
                    good &= (h % 2 == 0) and is_negI_mod(mpow(g, Nm // 2, p ** m), p ** m)
                    # the half-period grows with the level: past k, the previous level's half-period is not -I here
                    if m > k:
                        Nprev = h * p ** max(0, m - 1 - k)
                        good &= not is_negI_mod(mpow(g, Nprev // 2, p ** m), p ** m)
                else:
                    good &= (h % 2 == 1) or not is_negI_mod(mpow(g, h // 2, p), p)
            # h even <=> -I in <g mod p>, for every type
            good &= (h % 2 == 0) == has_neg
            ok &= good
            line.append(f"p={p}:h={h},{'sign' if has_neg else 'no sign'}{'' if good else ' FAIL'}")
        print(f"  {name}: " + " ".join(line))
    # (d) conjugation by the reversor J negates the layer digit; a non-normalizing conjugator does not (p = 109)
    p = 109
    flips = True
    T = ((1, 1), (0, 1))
    Ti = ((1, -1), (0, 1))
    for m in range(1, 4):
        Nm = 54 * p ** (m - 1)
        mod = p ** (m + 1)
        F = mpow(C, Nm, mod)
        digit = lambda M: [[(M[i][j] - (i == j)) % mod // p ** m for j in range(2)] for i in range(2)]
        X = digit(F)
        Z = digit(mmul(mmul(J, F, mod), Ji, mod))
        Zt = digit(mmul(mmul(T, F, mod), Ti, mod))
        neg_ok = all((X[i][j] + Z[i][j]) % p == 0 for i in range(2) for j in range(2)) and any(X[i][j] for i in range(2) for j in range(2))
        ctl = not all((X[i][j] + Zt[i][j]) % p == 0 for i in range(2) for j in range(2))
        flips &= neg_ok and ctl
        if m == 1:
            print(f"  layer digit at 109, m=1: C^54 = I + 109*{X}; J C^54 J^-1 digit {Z}; control T C^54 T^-1 digit {Zt}")
    print(f"  conjugation by J negates the layer digit for m = 1, 2, 3 at 109, and conjugation by T does not: {flips}")
    ok &= flips
    # Theorem 6.9(i): finite-order elements on the sl2(F_p) layer of SL2(Z), and which of them normalize <C>
    basis = (((1, 0), (0, -1)), ((0, 1), (0, 0)), ((0, 0), (1, 0)))
    def coords(M):
        return (M[0][0] % p, M[0][1] % p, M[1][0] % p)
    def inv2(d):
        return ((d[1][1], -d[0][1]), (-d[1][0], d[0][0]))
    line = []
    for name, d in (("-I", ((-1, 0), (0, -1))), ("J", J), ("order 3", ((0, -1), (1, -1))), ("order 6", ((1, -1), (1, 0)))):
        tr = sum(coords(mmul(mmul(d, b), inv2(d)))[i] for i, b in enumerate(basis)) % p
        tr = tr - p if tr > p // 2 else tr
        cc = mmul(mmul(d, C), inv2(d))
        normal = cc == C or cc == ((1, -1), (-1, 2))
        line.append(f"{name}: trace {tr}, normalizes <C>: {normal}")
        ok &= tr == {"-I": 3, "J": -1, "order 3": 0, "order 6": 0}[name]
        ok &= normal == (name in ("-I", "J"))
    print("  action on the sl2(F_109) layer: " + "; ".join(line))
    # (e) quantum: U^(N_e/2) = c * Parity, at p = 109, e = 1 and e = 2 (FFT golden unitary)
    rng = np.random.default_rng(11)
    for e in (1, 2):
        N = 109 ** e
        U = golden_U_apply(N)
        v = rng.standard_normal(N) + 1j * rng.standard_normal(N)
        v /= np.linalg.norm(v)
        w = v.copy()
        half = 27 * 109 ** (e - 1)
        for _ in range(half):
            w = U(w)
        Pv = parity(N, v)
        c = np.vdot(Pv, w)
        err = np.linalg.norm(w - c * Pv)
        # control: one step short of the half-period is far from any multiple of parity
        w2 = v.copy()
        for _ in range(half - 1):
            w2 = U(w2)
        ctl = np.linalg.norm(w2 - np.vdot(Pv, w2) * Pv)
        # parity commutes with U
        comm = np.linalg.norm(U(parity(N, v)) - parity(N, U(v)))
        good = err < 1e-9 and abs(abs(c) - 1) < 1e-9 and ctl > 0.5 and comm < 1e-9
        ok &= good
        print(f"  109^{e}: U^{half} = c*Pi with |c| = {abs(c):.12f}, residual {err:.1e}; "
              f"control U^{half - 1}: residual {ctl:.3f}; |U Pi - Pi U| = {comm:.1e}")
    # parity eigenstates keep W(0,0) = <Pi>/N = +-1/N under evolution (N = 109^2)
    N = 109 ** 2
    U = golden_U_apply(N)
    x = 5
    for sgn in (1, -1):
        v = np.zeros(N, dtype=complex)
        v[x] = 1 / np.sqrt(2)
        v[N - x] = sgn / np.sqrt(2)
        for _ in range(777):
            v = U(v)
        W = np.vdot(v, parity(N, v)).real / N
        ok &= abs(W * N - sgn) < 1e-9
        print(f"  W(0,0) after 777 golden steps, parity {'+' if sgn > 0 else '-'}: N*W = {W * N:+.12f}")
    return ok


# ---------- Part F: three clocks, one law (Theorem 6.8) ----------

def part_f():
    print("== Part F: three clock types (Theorem 6.8)")
    ok = True
    # (a) elliptic traces |t| <= 1 have finite order 3, 4, 6 and are visible at the first digit
    for t, order in ((0, 4), (1, 6), (-1, 3)):
        g = companion(t)
        o = next(n for n in range(1, 13) if mpow(g, n) == ident(2))
        vis = all(order_mod_p(g, p, 20) == o for p in (3, 5, 7, 11, 13, 109))
        ok &= o == order and vis
        print(f"  trace {t:+d}: order {o} over Z, same order mod 3,5,7,11,13,109: {vis}")
    # (b) type constrains h: split h | p-1, non-split h | p+1, null h in {1, 2} if g = +-I mod p, else p (trace 2) or 2p (trace -2)
    viol = 0
    branch = {"split": 0, "nonsplit": 0, "null scalar": 0, "null eps=+1": 0, "null eps=-1": 0}
    mats = set()
    for t in range(-61, 62):
        mats.add(companion(t))
        mats.add(((t, -1 - t), (1, -1)))
    for q in (3, 5, 7, 11, 13, 29, 109):
        for j in range(1, 4):
            for sg in (1, -1):
                mats.add(((sg, sg * q * j), (0, sg)))
                mats.add(((sg * (1 + q * j), sg * q), (-sg * q * j * j, sg * (1 - q * j))))
    mats = sorted(g for g in mats if abs(g[0][0] + g[1][1]) >= 2 and g not in (ident(2), neg(ident(2)))
                  and g[0][0] * g[1][1] - g[0][1] * g[1][0] == 1)
    split_at_3 = 0
    for p in (3, 5, 7, 11, 13, 29, 109):
        for g in mats:
            h = order_mod_p(g, p, 4 * p * p)
            tr = g[0][0] + g[1][1]
            d = legendre(tr * tr - 4, p)
            if d == 1:
                branch["split"] += 1
                split_at_3 += p == 3
                viol += (p - 1) % h != 0
            elif d == -1:
                branch["nonsplit"] += 1
                viol += (p + 1) % h != 0
            else:
                eps = 1 if (tr - 2) % p == 0 else -1
                if is_id_mod(g, p) or is_negI_mod(g, p):
                    branch["null scalar"] += 1
                    viol += h != (1 if eps == 1 else 2)
                else:
                    branch["null eps=+1" if eps == 1 else "null eps=-1"] += 1
                    viol += h != (p if eps == 1 else 2 * p)
    tested = len(mats) * 7
    print(f"  {len(mats)} infinite-order matrices x 7 primes (3..109) = {tested} cases; branches {branch}; "
          f"split cases at p=3: {split_at_3}; violations: {viol}")
    ok &= viol == 0 and split_at_3 == 0 and min(branch.values()) > 0
    # (c) the three clocks at 109 are infinite-order integer matrices obeying Theorem 6.3
    p = 109
    reps = [("split, h = p-1", clock_rep(p, "split")), ("unipotent, h = p", (((1, 1), (0, 1)), 2)),
            ("unipotent with sign, h = 2p", (((-1, -1), (0, -1)), -2)), ("non-split, h = p+1", clock_rep(p, "nonsplit"))]
    for name, (g, t) in reps:
        h = order_mod_p(g, p, 4 * p * p)
        k = vp_mat_minus_I(mpow(g, h), p)
        law = all(is_id_mod(mpow(g, h * p ** (m - k), p ** m), p ** m) and not is_id_mod(mpow(g, h * p ** (m - k - 1), p ** m), p ** m)
                  for m in range(k + 1, 5))
        # arithmetic core of Theorem 6.4: v_p(upper-right of g^(h m)) = k + v_p(m) for m < p^(4-k)
        val = all(vp(mpow(g, h * m, p ** 4)[0][1] % p ** 4, p) == min(4, k + vp(m, p)) for m in list(range(1, 40)) + [109, 218, 109 * 5])
        ok &= law and val and g[0][1] % p != 0
        print(f"  109 {name}: trace {t}, h = {h}, k = {k}; order law m <= 4: {law}; upper-right valuation = k + v_p(m): {val}")
    # (d) quantum fidelity law for all three types at small primes (independent dense U)
    for p, e in ((7, 3), (13, 2)):
        N = p ** e
        for name, g in (("split", clock_rep(p, "split")[0]), ("unipotent", ((1, 1), (0, 1))),
                        ("non-split", clock_rep(p, "nonsplit")[0])):
            U, cov, unit = covariant_unitary(g, N)
            h, k, A = layer(g, p)
            start = np.zeros(N, dtype=complex)
            start[1] = 1
            err, _ = fidelity_table(U, h, N, p, e, k, start, min(3 * p ** (e - 1) + 2, 40))
            ok &= err < 1e-9 and cov < 1e-9
            print(f"  p={p} e={e} {name}: h={h} k={k} cov_err {cov:.1e} fid_err {err:.1e}")
    return ok


if __name__ == "__main__":
    results = [part_a(), part_b(), part_c(), part_d(), part_e(), part_f()]
    print("ALL CHECKS PASSED" if all(results) else "SOME CHECK FAILED")
    sys.exit(0 if all(results) else 1)
