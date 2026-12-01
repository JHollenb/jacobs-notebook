"""Core library for the finite-BTZ quantum tests: arithmetic mod n, SL2(Z/n) enumeration, horizon geometry,
character table of SL2(F_p), Weil representation on C[Z/p^k], multiplicity read-outs. See DESIGN.md."""
import cmath
import math
from functools import lru_cache
from math import gcd, log2

import numpy as np
from sympy import divisors, primitive_root, mobius

I2 = (1, 0, 0, 1)


# ------------------------------------------------------------------ arithmetic on 2x2 tuples mod n
def mul(g, h, n):
    a, b, c, d = g
    e, f, gg, hh = h
    return ((a * e + b * gg) % n, (a * f + b * hh) % n, (c * e + d * gg) % n, (c * f + d * hh) % n)


def inv(g, n):
    a, b, c, d = g
    return (d % n, -b % n, -c % n, a % n)


def mpow(g, k, n):
    if k < 0:
        g, k = inv(g, n), -k
    out, base = I2, g
    while k:
        if k & 1:
            out = mul(out, base, n)
        base, k = mul(base, base, n), k >> 1
    return out


def order(g, n):
    x, t = g, 1
    while x != I2:
        x, t = mul(x, g, n), t + 1
    return t


def legendre(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def nonsq(p):
    return next(e for e in range(2, p) if legendre(e, p) == -1)


def clocks(p, n=None):
    """Generators at prime p, lifted to modulus n = p^k (or n = p). Keys s (split, order (p-1)p^(k-1)),
    t (non-split, order (p+1)p^(k-1)), u1, ue (unipotent, order p^k)."""
    n = n or p
    k = round(math.log(n, p))
    g = 11 if p == 109 else int(primitive_root(p))
    # lift g to a generator of (Z/n)^*
    while k > 1 and pow(g, (p - 1) * p ** (k - 2), n) == 1:
        g += p
    s = (g % n, 0, 0, pow(g, -1, n))
    t = None
    for tau in ([6] if p == 109 else []) + list(range(p)):
        if legendre(tau * tau - 4, p) != -1:
            continue
        for lift in range(0, n, p):
            cand = (0, n - 1, 1, (tau + lift) % n)
            if order(cand, n) == (p + 1) * p ** (k - 1):
                t = cand
                break
        if t:
            break
    e = nonsq(p)
    return {"s": s, "t": t, "u1": (1, 1, 0, 1), "ue": (1, e, 0, 1)}


# ------------------------------------------------------------------ enumeration of SL2(Z/p^k)
def sl2(p, k=1):
    n = p**k
    units = np.array([x for x in range(n) if x % p], dtype=np.int64)
    uinv = np.zeros(n, dtype=np.int64)
    uinv[units] = [pow(int(x), -1, n) for x in units]
    nonu = np.array([x for x in range(n) if x % p == 0], dtype=np.int64)
    # a unit: b, c free, d = (1 + bc) a^-1
    a, b, c = np.meshgrid(units, np.arange(n), np.arange(n), indexing="ij")
    a, b, c = a.ravel(), b.ravel(), c.ravel()
    d = (1 + b * c) % n * uinv[a] % n
    # a non-unit: b unit, d free, c = (ad - 1) b^-1
    a2, b2, d2 = np.meshgrid(nonu, units, np.arange(n), indexing="ij")
    a2, b2, d2 = a2.ravel(), b2.ravel(), d2.ravel()
    c2 = (a2 * d2 - 1) % n * uinv[b2] % n
    X = np.stack([np.concatenate([a, a2]), np.concatenate([b, b2]), np.concatenate([c, c2]), np.concatenate([d, d2])])
    assert X.shape[1] == n**3 * (p - 1) * (p + 1) // p**2 and np.all((X[0] * X[3] - X[1] * X[2]) % n == 1)
    return X


def lmul(g, X, n):
    a, b, c, d = g
    return np.stack([(a * X[0] + b * X[2]) % n, (a * X[1] + b * X[3]) % n, (c * X[0] + d * X[2]) % n, (c * X[1] + d * X[3]) % n])


def rmul(X, g, n):
    a, b, c, d = g
    return np.stack([(X[0] * a + X[1] * c) % n, (X[0] * b + X[1] * d) % n, (X[2] * a + X[3] * c) % n, (X[2] * b + X[3] * d) % n])


def traceless(g, n):
    h = pow(2, -1, n)
    t = (g[0] + g[3]) % n
    return ((g[0] - t * h) % n, g[1] % n, g[2] % n, (g[3] - t * h) % n)


def kappa(g, n):
    t = (g[0] + g[3]) % n
    return (t * t - 4) * pow(4, -1, n) % n


def fG(gL, gR, X, n):
    """f = Q(A - C), G = <A,C>^2 - kL kR with C = X B X^-1 (finite-btz definitions), arrays over X."""
    A, B = traceless(gL, n), traceless(gR, n)
    kL, kR = kappa(gL, n), kappa(gR, n)
    Xi = np.stack([X[3], (-X[1]) % n, (-X[2]) % n, X[0]])
    XB = rmul(X, B, n)
    C = np.stack([(XB[0] * Xi[0] + XB[1] * Xi[2]) % n, (XB[0] * Xi[1] + XB[1] * Xi[3]) % n,
                  (XB[2] * Xi[0] + XB[3] * Xi[2]) % n, (XB[2] * Xi[1] + XB[3] * Xi[3]) % n])
    h = pow(2, -1, n)
    s = (A[0] * C[0] + (A[1] * C[2] + A[2] * C[1]) * h) % n
    f = (kL + kR - 2 * s) % n
    G = (s * s - kL * kR) % n
    return f, G


def codes(X, n):
    return ((X[0] * n + X[1]) * n + X[2]) * n + X[3]


def cycles_on(Xs, gL, gR, n):
    """Cycle-length histogram of X -> gL X gR^-1 on the invariant point set Xs (columns)."""
    m = Xs.shape[1]
    if m == 0:
        return {}
    c0 = codes(Xs, n)
    order_ = np.argsort(c0)
    sc = c0[order_]
    Y = rmul(lmul(gL, Xs, n), inv(gR, n), n)
    pos = np.searchsorted(sc, codes(Y, n))
    assert np.all(sc[np.minimum(pos, m - 1)] == codes(Y, n)), "set not invariant"
    perm = order_[pos]  # perm[i] = index of image of point i
    seen = np.zeros(m, dtype=bool)
    hist = {}
    for i in range(m):
        if seen[i]:
            continue
        L, j = 0, i
        while not seen[j]:
            seen[j] = True
            j = perm[j]
            L += 1
        hist[L] = hist.get(L, 0) + 1
    return hist


def geometry(gL, gR, X, n, H=None):
    """Horizon read-outs of the quotient by <(gL, gR)>. H = optional precomputed G==0 mask."""
    f, G = fG(gL, gR, X, n)
    hz = G == 0
    outer = hz & (f != 0)
    ho = cycles_on(X[:, outer], gL, gR, n)
    hall = cycles_on(X[:, hz], gL, gR, n)
    sing = cycles_on(X[:, f == 0], gL, gR, n)
    return {"G0_points": int(hz.sum()), "G0_orbits": sum(hall.values()), "outer_points": int(outer.sum()),
            "outer_orbits": sum(ho.values()), "outer_orbit_sizes": {int(a): int(b) for a, b in ho.items()},
            "f0_points": int((f == 0).sum()), "f0_orbits": sum(sing.values())}


# ------------------------------------------------------------------ F_p^2 arithmetic (x + y r, r^2 = eps)
class Fp2:
    def __init__(self, p):
        self.p, self.e = p, nonsq(p)

    def m(self, u, v):
        p, e = self.p, self.e
        return ((u[0] * v[0] + e * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)

    def add(self, u, v):
        return ((u[0] + v[0]) % self.p, (u[1] + v[1]) % self.p)

    def sqrt(self, a):
        """square root of a in F_p (as an element of F_p2)"""
        p = self.p
        a %= p
        for y in range(p):
            if y * y % p == a:
                return (y, 0)
        for y in range(p):
            if self.e * y * y % p == a:
                return (0, y)
        raise ValueError


def eigvecs(g, p, F):
    """eigenvalue/eigenvector pairs of g (2x2 over F_p) in F_p2; repeated root -> same vector twice."""
    a, b, c, d = g
    t = (a + d) % p
    disc = (t * t - 4) % p
    sq = F.sqrt(disc)
    h = pow(2, -1, p)
    out = []
    for sg in (1, -1):
        lam = ((t * h) % p, 0)
        lam = F.add(lam, ((sg * sq[0] * h) % p, (sg * sq[1] * h) % p))
        # (g - lam) v = 0: v = (b, lam - a) if b != 0 else (lam - d, c)
        if b % p:
            v = ((b, 0), ((lam[0] - a) % p, lam[1]))
        elif c % p:
            v = (((lam[0] - d) % p, lam[1]), (c, 0))
        else:
            v = ((1, 0), (0, 0)) if sg == 1 else ((0, 0), (1, 0))
        out.append((lam, v))
    return out


def lightcone_product(gL, gR, X, p):
    """prod over eigvecs v of gL, w of gR^T of w^T adj(X) v, as F_p2 arrays."""
    F = Fp2(p)
    a, b, c, d = X
    gRT = (gR[0], gR[2], gR[1], gR[3])
    prod = (np.ones_like(a), np.zeros_like(a))
    for _, v in eigvecs(gL, p, F):
        for _, w in eigvecs(gRT, p, F):
            # adj(X) v = (d v0 - b v1, -c v0 + a v1)
            def lin(coefA, coefB, vv):  # coefA * vv0 + coefB * vv1 with coef arrays in F_p
                return ((coefA * vv[0][0] + coefB * vv[1][0]) % p, (coefA * vv[0][1] + coefB * vv[1][1]) % p)
            y0 = lin(d, -b % p, v)
            y1 = lin(-c % p, a, v)
            l = F.add(F.m(w[0], y0), F.m(w[1], y1))
            prod = F.m(prod, l)
    return prod


# ------------------------------------------------------------------ SL2(F_p) character table
class CharTable:
    """Irreducible characters of SL2(F_p) (Fulton-Harris 5.2), evaluated on group elements."""

    def __init__(self, p, half_sign=1):
        self.p = p
        self.g0 = 11 if p == 109 else int(primitive_root(p))
        self.tmat = clocks(p)["t"]
        self.tau_m1 = legendre(-1, p)
        self.sqrt = math.sqrt(p) if self.tau_m1 == 1 else 1j * math.sqrt(p)
        # trace -> exponent maps
        self.split_tr = {}
        for i in range(1, (p - 1) // 2):
            x = pow(self.g0, i, p)
            self.split_tr[(x + pow(x, -1, p)) % p] = i
        self.ns_tr = {}
        y = self.tmat
        for j in range(1, (p + 1) // 2):
            self.ns_tr[(y[0] + y[3]) % p] = j
            y = mul(y, self.tmat, p)
        self.ns_tr_full = {}
        y = I2
        for j in range(p + 1):
            self.ns_tr_full.setdefault((y[0] + y[3]) % p, j)
            y = mul(y, self.tmat, p)
        self.irreps = self._build(half_sign)

    def cls(self, g):
        p = self.p
        a, b, c, d = (x % p for x in g)
        if (a, b, c, d) == I2:
            return ("e",)
        if (a, b, c, d) == (p - 1, 0, 0, p - 1):
            return ("-e",)
        t = (a + d) % p
        if t in (2, p - 2):
            z = 1 if t == 2 else -1
            na, nb, nc = (a - z) % p, b, c  # N = g - zI
            k = legendre(nb, p) if nb else legendre(-nc, p)
            return ("u", z, k)
        if t in self.split_tr:
            return ("s", self.split_tr[t])
        return ("n", self.ns_tr[t])

    def _build(self, hs):
        p, sq, tm = self.p, self.sqrt, self.tau_m1
        G = p**3 - p
        R = []

        def triv(c):
            return 1

        def stein(c):
            return {"e": p, "-e": p, "u": 0, "s": 1, "n": -1}[c[0]]
        R.append(("1", 1, triv))
        R.append(("St", p, stein))
        for k in range(1, (p - 3) // 2 + 1):
            def W(c, k=k):
                if c[0] == "e":
                    return p + 1
                if c[0] == "-e":
                    return (-1) ** k * (p + 1)
                if c[0] == "u":
                    return 1 if c[1] == 1 else (-1) ** k
                if c[0] == "s":
                    return 2 * math.cos(2 * math.pi * k * c[1] / (p - 1))
                return 0
            R.append((f"W{k}", p + 1, W))
        for k in range(1, (p - 1) // 2 + 1):
            def Xk(c, k=k):
                if c[0] == "e":
                    return p - 1
                if c[0] == "-e":
                    return (-1) ** k * (p - 1)
                if c[0] == "u":
                    return -1 if c[1] == 1 else -((-1) ** k)
                if c[0] == "s":
                    return 0
                return -2 * math.cos(2 * math.pi * k * c[1] / (p + 1))
            R.append((f"X{k}", p - 1, Xk))
        cW = tm                      # central character of W', W''
        cX = (-1) ** ((p + 1) // 2)  # central character of X', X''
        for sgn, nm in ((hs, "W'"), (-hs, "W''")):
            def Wh(c, sgn=sgn):
                if c[0] == "e":
                    return (p + 1) / 2
                if c[0] == "-e":
                    return cW * (p + 1) / 2
                if c[0] == "u":
                    return (1 if c[1] == 1 else cW) * (1 + sgn * c[2] * sq) / 2
                if c[0] == "s":
                    return (-1) ** c[1]
                return 0
            R.append((nm, (p + 1) // 2, Wh))
        for sgn, nm in ((hs, "X'"), (-hs, "X''")):
            def Xh(c, sgn=sgn):
                if c[0] == "e":
                    return (p - 1) / 2
                if c[0] == "-e":
                    return cX * (p - 1) / 2
                if c[0] == "u":
                    return (1 if c[1] == 1 else cX) * (-1 + sgn * c[2] * sq) / 2
                if c[0] == "s":
                    return 0
                return -((-1) ** c[1])
            R.append((nm, (p - 1) // 2, Xh))
        assert len(R) == p + 4 and sum(d * d for _, d, _ in R) == G
        return R

    def values(self, g):
        c = self.cls(g)
        return np.array([complex(f(c)) for _, _, f in self.irreps])

    def centralizer(self, g):
        c = self.cls(g)
        p = self.p
        return {"e": p**3 - p, "-e": p**3 - p, "u": 2 * p, "s": p - 1, "n": p + 1}[c[0]]


# ------------------------------------------------------------------ multiplicities from characters
def mult_from_traces(tr):
    """tr[j] = trace of U^j, j = 0..n-1 (U^n = 1). Returns integer multiplicities of e^{2 pi i r/n}."""
    n = len(tr)
    m = np.fft.fft(np.asarray(tr, dtype=complex)) / n  # m[r] = (1/n) sum_j tr_j e^{-2pi i jr/n}
    mi = np.rint(m.real).astype(np.int64)
    assert np.max(np.abs(m - mi)) < 1e-6, np.max(np.abs(m - mi))
    return mi


def perm_mult_from_fix(fix):
    """Permutation of order n with fix[j] = #fixed points of U^j: multiplicities of e^{2pi i r/n} (= DFT)."""
    return mult_from_traces(fix)


def readouts(m):
    """across / within read-outs of a multiplicity vector over mu_n (index 0 = eigenvalue 1)."""
    m = np.asarray(m, dtype=np.int64)
    D = int(m.sum())
    nz = m[m > 0] / D
    n = len(m)
    rest = m[1:][m[1:] > 0]  # generic charge sector: median nonzero multiplicity at eigenvalue != 1
    mgen = int(np.median(rest)) if len(rest) else int(m[0])
    return {"dim": D, "across": float(-(nz * np.log2(nz)).sum()), "inv": int(m[0]),
            "within_inv": float(log2(m[0])) if m[0] else None,
            "gen": mgen, "within_gen": float(log2(mgen)) if mgen else None,
            "within_mean": float((m[m > 0] / D * np.log2(m[m > 0])).sum()),
            "commutant": int((m * m).sum()), "max_mult": int(m.max())}


def embed(m, N):
    """multiplicity vector over mu_n -> over mu_N (n | N)."""
    n = len(m)
    out = np.zeros(N, dtype=np.int64)
    out[np.arange(n) * (N // n)] = m
    return out


def pair_mult(mL, mR, sR=1):
    """operator U_L (x) U_R^{sR} (sR = +1 or -1: conjugate/invert right eigenvalues). Returns joint multiplicity,
    and left-marginal data of the maximally mixed invariant state."""
    N = len(mL) * len(mR) // gcd(len(mL), len(mR))
    a, b = embed(mL, N), embed(mR, N)
    if sR == -1:
        b = np.roll(b[::-1], 1)  # r -> -r
    joint = np.zeros(N, dtype=np.int64)
    for r in np.nonzero(a)[0]:
        joint += a[r] * np.roll(b, r)
    # invariant: r_L + r_R = 0 -> b index -r_L
    bneg = np.roll(b[::-1], 1)
    inv_pairs = a * bneg  # per left eigenvalue r: m_L(r) m_R(-r)
    D = int(inv_pairs.sum())
    return joint, a, bneg, D


def half_entropy(a, bneg):
    """left marginal entropy of the maximally mixed state on the invariant subspace sum_r E_L(r) (x) E_R(-r);
    and max Schmidt entanglement log2 sum_r min(a, bneg)."""
    D = (a * bneg).sum()
    if D == 0:
        return None, None
    w = bneg[(a > 0) & (bneg > 0)] / D
    mult = a[(a > 0) & (bneg > 0)]
    S = float(-(mult * w * np.log2(w)).sum())
    K = int(np.minimum(a, bneg).sum())
    return S, float(log2(K)) if K else None


# ------------------------------------------------------------------ Weil representation on C[Z/p^k]
def weil(p, k=1):
    """Dense Weil representation of SL2(Z/p^k) on C^(p^k); conventions searched and tested as a homomorphism."""
    n = p**k
    idx = np.arange(n)
    zeta = np.exp(2j * np.pi * idx / n)
    i2 = pow(2, -1, n)
    eye = np.eye(n)
    leg = lambda a: legendre(a, p)
    for sigk in (k, 1):
        for pinv in (False, True):
            for fsgn in (1, -1):
                for ksgn in (1, -1):
                    F1 = zeta[(fsgn * np.outer(idx, idx)) % n] / np.sqrt(n)

                    def H(a, pinv=pinv, sigk=sigk):
                        a %= n
                        aa = pow(a, -1, n) if pinv else a
                        return leg(a) ** sigk * eye[:, aa * idx % n].astype(complex)

                    def Nb(b, ksgn=ksgn):
                        return np.diag(zeta[(ksgn * b * i2 * idx * idx) % n])
                    sm1 = leg(-1) ** sigk
                    for s in ([1, -1] if sm1 == 1 else [1j, -1j]):
                        W = s * F1

                        def rho(g, H=H, W=W, Nb=Nb):
                            a, b, c, d = (x % n for x in g)
                            if c % p:
                                ci = pow(c, -1, n)
                                return Nb(a * ci) @ H(ci) @ W @ Nb(d * ci)
                            wg = ((-c) % n, (-d) % n, a, b)  # w g with w = [[0,-1],[1,0]]
                            return np.linalg.inv(W) @ rho(wg)
                        rng = np.random.default_rng(n)

                        def rnd():
                            while True:
                                a, b, c = (int(x) for x in rng.integers(0, n, 3))
                                if a % p:
                                    return (a, b, c, (1 + b * c) * pow(a, -1, n) % n)
                        err = 0.0
                        for _ in range(12):
                            x, y = rnd(), rnd()
                            err = max(err, float(np.max(np.abs(rho(x) @ rho(y) - rho(mul(x, y, n))))))
                            if err > 1e-8:
                                break
                        if err < 1e-8:
                            return rho, {"sign_power": sigk, "perm_inverse": pinv, "fourier_sign": fsgn,
                                         "chirp_sign": ksgn, "W_scalar": str(s), "hom_err": err}
    raise RuntimeError("no Weil convention")


def spectrum_mult(U, n):
    """multiplicities of e^{2pi i r/n} for a unitary U with U^n = 1."""
    ev = np.linalg.eigvals(U)
    r = np.rint(np.angle(ev) * n / (2 * np.pi)).astype(int) % n
    assert np.max(np.abs(ev - np.exp(2j * np.pi * r / n))) < 1e-6
    return np.bincount(r, minlength=n)


def H2(x):
    x = np.asarray(x, dtype=float)
    x = x[x > 1e-15]
    return float(-(x * np.log2(x)).sum())
