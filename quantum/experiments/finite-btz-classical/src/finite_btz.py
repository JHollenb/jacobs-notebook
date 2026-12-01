"""Finite BTZ: quotients of SL2(F_p) by <(gL, gR)>, X -> gL X gR^-1, and the Weil gates of the generators.

usage: python3 finite_btz.py [p ...]   (default 5 7 11 13 107 109 113) -> results.json
Definitions are in DESIGN.md. Q(Y) = -det Y; A, B traceless parts of gL, gR; C = X B X^-1;
f = Q(A - C) (norm of the finite Killing vector); s = <A, C>; G = s^2 - kL kR (horizon function).
"""

import json
import sys
import time
from fractions import Fraction
from math import gcd, log2
from pathlib import Path

import mpmath as mp
import numpy as np
from sympy import divisors, primitive_root

HERE = Path(__file__).resolve().parent
T0 = time.time()


# ------------------------------------------------------------------ arithmetic
def chi(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def mul(g, h, p):
    a, b, c, d = g
    e, f, gg, hh = h
    return ((a * e + b * gg) % p, (a * f + b * hh) % p, (c * e + d * gg) % p, (c * f + d * hh) % p)


def inv(g, p):
    a, b, c, d = g
    return (d % p, -b % p, -c % p, a % p)


def mpow(g, k, p):
    out, base = (1, 0, 0, 1), g
    if k < 0:
        g, k = inv(g, p), -k
    while k:
        if k & 1:
            out = mul(out, base, p)
        base, k = mul(base, base, p), k >> 1
    return out


def order(g, p):
    x, t = g, 1
    while x != (1, 0, 0, 1):
        x, t = mul(x, g, p), t + 1
    return t


def kappa(g, p):
    t = (g[0] + g[3]) % p
    return (t * t - 4) * pow(4, -1, p) % p


def cls(g, p):
    k = kappa(g, p)
    return {1: "split", -1: "nonsplit", 0: "unipotent"}[chi(k, p)] if k or g not in ((1, 0, 0, 1), (p - 1, 0, 0, p - 1)) else "central"


def generators(p):
    r = 11 if p == 109 else int(primitive_root(p))
    split = (r, 0, 0, pow(r, -1, p))
    ns = None
    for t in ([6] if p == 109 else []) + list(range(p)):
        g = (0, p - 1, 1, t)
        if chi(t * t - 4, p) == -1 and order(g, p) == p + 1:
            ns = g
            break
    eps = next(e for e in range(2, p) if chi(e, p) == -1)
    return {"split": split, "nonsplit": ns, "unipotent": (1, 1, 0, 1), "unipotent_other": (1, eps, 0, 1)}


# ------------------------------------------------------------------ enumeration of SL2(F_p)
def sl2(p):
    a, b, c = np.meshgrid(np.arange(1, p), np.arange(p), np.arange(p), indexing="ij")
    a, b, c = a.ravel(), b.ravel(), c.ravel()
    ainv = np.array([0] + [pow(int(x), -1, p) for x in range(1, p)])[a]
    d = (1 + b * c) * ainv % p
    b2 = np.repeat(np.arange(1, p), p)
    c2 = np.array([(-pow(int(x), -1, p)) % p for x in range(1, p)]).repeat(p)
    d2 = np.tile(np.arange(p), p - 1)
    X = np.stack([np.concatenate([a, np.zeros_like(b2)]), np.concatenate([b, b2]),
                  np.concatenate([c, c2]), np.concatenate([d, d2])]).astype(np.int64)
    assert X.shape[1] == p**3 - p and np.all((X[0] * X[3] - X[1] * X[2]) % p == 1)
    return X


def lmul(g, X, p):  # g X
    a, b, c, d = g
    return np.stack([(a * X[0] + b * X[2]) % p, (a * X[1] + b * X[3]) % p,
                     (c * X[0] + d * X[2]) % p, (c * X[1] + d * X[3]) % p])


def rmul(X, g, p):  # X g
    a, b, c, d = g
    return np.stack([(X[0] * a + X[1] * c) % p, (X[0] * b + X[1] * d) % p,
                     (X[2] * a + X[3] * c) % p, (X[2] * b + X[3] * d) % p])


def chi_arr(v, p):
    table = np.array([chi(x, p) for x in range(p)])
    return table[v % p]


def classes3(v, p):
    c = chi_arr(v, p)
    return {"zero": int(np.sum(c == 0)), "square": int(np.sum(c == 1)), "nonsquare": int(np.sum(c == -1))}


def traceless(g, p):
    h = pow(2, -1, p)
    t = (g[0] + g[3]) % p
    return ((g[0] - t * h) % p, g[1], g[2], (g[3] - t * h) % p)


def sqrt_mod(x, p):
    x %= p
    for y in range(p):
        if y * y % p == x:
            return y
    return None


def quotient(gL, gR, X, p):
    """All finite-quotient counts for one generator pair."""
    A, B = traceless(gL, p), traceless(gR, p)
    kL, kR = kappa(gL, p), kappa(gR, p)
    Xi = np.stack([X[3], (-X[1]) % p, (-X[2]) % p, X[0]])
    XB = rmul(X, B, p)
    C = np.stack([(XB[0] * Xi[0] + XB[1] * Xi[2]) % p, (XB[0] * Xi[1] + XB[1] * Xi[3]) % p,
                  (XB[2] * Xi[0] + XB[3] * Xi[2]) % p, (XB[2] * Xi[1] + XB[3] * Xi[3]) % p])
    h = pow(2, -1, p)
    s = (A[0] * C[0] + (A[1] * C[2] + A[2] * C[1]) * h) % p          # <A, C> = tr(AC)/2 for traceless
    DmC = [(A[i] - C[i]) % p for i in range(4)]
    f = (-(DmC[0] * DmC[3] - DmC[1] * DmC[2])) % p
    assert np.all(f == (kL + kR - 2 * s) % p)
    G = (s * s - kL * kR) % p
    # finite difference D(X) = gL X gR^-1 - X
    Y = rmul(lmul(gL, X, p), inv(gR, p), p)
    Dd = (Y - X) % p
    qD = (-(Dd[0] * Dd[3] - Dd[1] * Dd[2])) % p
    fixed = np.all(Y == X, axis=0)
    # orbit sizes
    n = order(gL, p) * order(gR, p) // gcd(order(gL, p), order(gR, p))
    size = np.zeros(X.shape[1], dtype=np.int64)
    for k in divisors(n):
        Yk = rmul(lmul(mpow(gL, k, p), X, p), inv(mpow(gR, k, p), p), p)
        hit = (size == 0) & np.all(Yk == X, axis=0)
        size[hit] = k
    assert np.all(size > 0)
    w = 1.0 / size
    out = {
        "gL": gL, "gR": gR, "class_L": cls(gL, p), "class_R": cls(gR, p),
        "trace_L": (gL[0] + gL[3]) % p, "trace_R": (gR[0] + gR[3]) % p,
        "kappa_L": kL, "kappa_R": kR, "chi_kappa_L": chi(kL, p), "chi_kappa_R": chi(kR, p),
        "M_fin": (kL + kR) % p, "J_fin": (kL - kR) % p,
        "order_of_action_pair": n,
        "orbits": int(round(w.sum())),
        "orbit_size_histogram": {int(k): int(v) for k, v in zip(*np.unique(size, return_counts=True))},
        "fixed_points": int(fixed.sum()),
        "f_at_fixed_points_all_zero": bool(np.all(f[fixed] == 0)),
        "f_classes": classes3(f, p),
        "finite_difference_norm_classes": classes3(qD, p),
        "G_classes(horizon=zero, trapped=nonsquare)": classes3(G, p),
    }
    hz = G == 0
    fvals, fcnt = np.unique(f[hz], return_counts=True)
    out["horizon_f_levels"] = {int(a): int(b) for a, b in zip(fvals, fcnt)}
    out["horizon_orbits_by_f_level"] = {int(a): int(round(w[hz & (f == a)].sum())) for a in fvals}
    a_, b_ = sqrt_mod(kL, p), sqrt_mod(kR, p)
    if a_ is not None and b_ is not None:
        out["predicted_levels_(a+b)^2,(a-b)^2"] = sorted({(a_ + b_) ** 2 % p, (a_ - b_) ** 2 % p})
    # axis: C proportional to A  <=>  A x C = 0 (all 2x2 minors of the coordinate vectors vanish)
    av = np.array([A[0], A[1], A[2]])
    cv = np.stack([C[0], C[1], C[2]])
    cross = [(av[i] * cv[j] - av[j] * cv[i]) % p for i, j in ((0, 1), (0, 2), (1, 2))]
    axis = (cross[0] == 0) & (cross[1] == 0) & (cross[2] == 0)
    out["axis_points_on_horizon"] = int(np.sum(hz & axis))
    out["singular_points_f0"] = int(np.sum(f == 0))
    out["singular_orbits_f0"] = int(round(w[f == 0].sum()))
    out["horizon_equals_singularity"] = bool(np.array_equal(hz, f == 0))
    out["outer_horizon_points_(G0,f!=0)"] = int(np.sum(hz & (f != 0)))
    out["outer_horizon_orbits"] = int(round(w[hz & (f != 0)].sum()))
    out["f_value_counts"] = np.bincount(f, minlength=p).tolist()
    return out


# ------------------------------------------------------------------ Weil representation on C^p
def weil(p):
    zeta = np.exp(2j * np.pi * np.arange(p) / p)
    idx = np.arange(p)
    i2 = pow(2, -1, p)
    tried = []
    for pinv in (False, True):
        for fsgn in (1, -1):
            for ksgn in (1, -1):
                def perm(a, pinv=pinv):
                    a = pow(a, -1, p) if pinv else a
                    return np.eye(p)[:, a * idx % p].astype(complex)

                def H(a, perm=perm):
                    return chi(a, p) * perm(a % p)
                F1 = zeta[(fsgn * np.outer(idx, idx)) % p] / np.sqrt(p)

                def N0(b, ksgn=ksgn):
                    return np.diag(zeta[(ksgn * b * i2 * idx * idx) % p])
                M = np.linalg.matrix_power(F1 @ N0(1), 3)
                par = perm(p - 1)
                lam = np.vdot(par, M) / p
                if np.max(np.abs(M - lam * par)) > 1e-8:
                    tried.append((pinv, fsgn, ksgn, "cube not prop. to parity"))
                    continue
                for s in ([1, -1] if chi(-1, p) == 1 else [1j, -1j]):
                    target = chi(-1, p) / (lam * s**3)       # = c^3, need c^p = 1
                    m3 = np.angle(target) * p / (2 * np.pi)
                    if abs(m3 - round(m3)) > 1e-6 or abs(abs(target) - 1) > 1e-8:
                        continue
                    m = int(round(m3)) * pow(3, -1, p) % p
                    W = s * F1

                    def Nb(b, m=m, N0=N0):
                        return zeta[m * b % p] * N0(b)

                    def rho(g, H=H, W=W, Nb=Nb):
                        a, b, c, d = (x % p for x in g)
                        if c == 0:
                            return H(a) @ Nb(b * pow(a, -1, p))
                        ci = pow(c, -1, p)
                        return Nb(a * ci) @ H(ci) @ W @ Nb(d * ci)
                    rng = np.random.default_rng(p)
                    def rnd():
                        while True:
                            a, b, c = (int(x) for x in rng.integers(0, p, 3))
                            if a:
                                return (a, b, c, (1 + b * c) * pow(a, -1, p) % p)
                    err = max(np.max(np.abs(rho(x) @ rho(y) - rho(mul(x, y, p))))
                              for x, y in ((rnd(), rnd()) for _ in range(20)))
                    if err < 1e-9:
                        return rho, {"perm_inverse": pinv, "fourier_sign": fsgn, "chirp_sign": ksgn,
                                     "W_scalar": str(s), "N_phase_exponent": m, "homomorphism_err_20_pairs": float(err)}
                    tried.append((pinv, fsgn, ksgn, s, err))
    raise RuntimeError(f"no Weil convention passed: {tried}")


def bern2(x):
    x %= 1
    return x * x - x + Fraction(1, 6)


def gate_stats(rho, g, p):
    n = order(g, p)
    R = rho(g)
    ev = np.linalg.eigvals(R)
    k = np.rint(np.angle(ev) * n / (2 * np.pi)).astype(int) % n
    off = float(np.max(np.abs(ev - np.exp(2j * np.pi * k / n))))
    assert off < 1e-7, off
    m = np.bincount(k, minlength=n)
    nz = m[m > 0] / p
    # Weil character check: |Tr rho(g^j)|^2 = #fixed points of g^j on F_p^2 = p^{dim ker(g^j - I)}
    chk = 0.0
    for j in range(1, min(n, 40)):
        gj = mpow(g, j, p)
        dk = 2 if gj == (1, 0, 0, 1) else (1 if ((gj[0] - 1) * (gj[3] - 1) - gj[1] * gj[2]) % p == 0 else 0)
        chk = max(chk, abs(abs(np.sum(ev ** j)) ** 2 - p**dk))
    cas = sum(int(mi) * bern2(Fraction(1, 2) + Fraction(int(j), n)) for j, mi in enumerate(m) if mi)
    # image-sum form: E = (1/pi^2) sum_{k>=1} (-1)^k Re Tr W^k / k^2, periodic with L = lcm(2, n)
    L = n * 2 // gcd(n, 2)
    tr = [complex(np.sum(ev ** r)).real for r in range(L)]
    img = mp.mpf(0)
    for r in range(L):
        z = mp.zeta(2) / L**2 if r == 0 else mp.zeta(2, mp.mpf(r) / L) / L**2
        img += (-1) ** r * tr[r] * z
    img /= mp.pi**2
    return {
        "element": g, "class": cls(g, p), "order": n, "trace": (g[0] + g[3]) % p,
        "eigenphase_off_grid": off,
        "multiplicity_histogram": {int(a): int(b) for a, b in zip(*np.unique(m, return_counts=True))},
        "invariant_subspace_dim(eigenvalue 1)": int(m[0]),
        "eigenvalue_minus1_mult": int(m[n // 2]) if n % 2 == 0 else None,
        "distinct_eigenvalues(center dim)": int(np.sum(m > 0)),
        "missing_characters": int(np.sum(m == 0)),
        "commutant_dim(sum m^2)": int(np.sum(m.astype(np.int64) ** 2)),
        "commutant_fraction_of_p^2": float(np.sum(m.astype(np.int64) ** 2) / p**2),
        "sector_entropy_bits(max mixed)": float(-(nz * np.log2(nz)).sum()),
        "log2_invariant_dim": float(log2(m[0])) if m[0] else None,
        "log2_p": log2(p),
        "trace_fixedpoint_check_max_err": float(chk),
        "trace_abs_sq_g": float(abs(np.sum(ev)) ** 2),
        "casimir_coeff_antiperiodic": str(cas), "casimir_coeff_float": float(cas),
        "casimir_image_sum_err": float(abs(img - mp.mpf(cas.numerator) / cas.denominator)),
        "multiplicities": m.tolist(),
    }


def two_sided_invariant_dim(mL, mR):
    """dim of invariants of rho(gL) (x) conj(rho(gR)) on C^p (x) C^p: matched eigenvalues."""
    nL, nR = len(mL), len(mR)
    L = nL * nR // gcd(nL, nR)
    a = np.zeros(L, dtype=np.int64)
    b = np.zeros(L, dtype=np.int64)
    for j, x in enumerate(mL):
        a[j * (L // nL)] += x
    for j, x in enumerate(mR):
        b[j * (L // nR)] += x
    return int(np.dot(a, b))


# ------------------------------------------------------------------ driver
def run(p):
    t0 = time.time()
    gens = generators(p)
    X = sl2(p)
    gs, gn, gu, gu2 = gens["split"], gens["nonsplit"], gens["unipotent"], gens["unipotent_other"]
    def other(g):  # a non-central power of g with a different kappa (a different PSL2 class), or None
        for j in range(2, order(g, p)):
            h = mpow(g, j, p)
            if cls(h, p) == cls(g, p) and kappa(h, p) != kappa(g, p):
                return h
        return None
    gs2, gn2 = other(gs), other(gn)
    pairs = {
        "nonrot_split_MM(g,g^-1)": (gs, inv(gs, p)),
        "nonrot_nonsplit_MM": (gn, inv(gn, p)),
        "nonrot_unipotent_MM": (gu, inv(gu, p)),
        "nonrot_split_conj(g,g)": (gs, gs),
        "nonrot_nonsplit_conj": (gn, gn),
        "nonrot_unipotent_conj": (gu, gu),
        "rot_split_split(distinct kappa)": (gs, gs2),
        "rot_nonsplit_nonsplit(distinct kappa)": (gn, gn2),
        "rot_split_unipotent(extremal)": (gs, gu),
        "rot_nonsplit_unipotent": (gn, gu),
        "rot_split_nonsplit(overspinning)": (gs, gn),
        "rot_unipotent_unipotent_other_class": (gu, gu2),
    }
    # an M_fin = 0 rotating pair: kL = -kR with both nonzero
    kS = kappa(gs, p)
    want = (-kS) % p
    for t in range(p):
        if (t * t - 4) * pow(4, -1, p) % p == want:
            g2 = (0, p - 1, 1, t)
            pairs["rot_Mfin_zero(kR=-kL)"] = (gs, g2)
            break
    pairs = {k: v for k, v in pairs.items() if v[1] is not None}
    Q = {name: quotient(gL, gR, X, p) for name, (gL, gR) in pairs.items()}
    rho, conv = weil(p)
    gates = {name: gate_stats(rho, g, p) for name, g in
             {"split": gs, "nonsplit": gn, "unipotent": gu, "unipotent_other": gu2,
              "split_other": gs2 or gs, "nonsplit_other": gn2 or gn, "minus_unipotent": (p - 1, p - 1, 0, p - 1)}.items()}
    two = {}
    for name, (gL, gR) in pairs.items():
        try:
            two[name] = two_sided_invariant_dim(gate_stats(rho, gL, p)["multiplicities"],
                                                gate_stats(rho, gR, p)["multiplicities"])
        except AssertionError:
            two[name] = None
    res = {"p": p, "p_mod_4": p % 4, "p_mod_8": p % 8, "chi(-1)": chi(-1, p), "chi(2)": chi(2, p),
           "group_order": p**3 - p, "generators": gens, "weil_convention": conv,
           "quotients": Q, "gates": gates, "two_sided_weil_invariant_dim": two}
    # trace census (experiment 2)
    res["trace_census"] = {"split_traces": sum(1 for t in range(p) if chi(t * t - 4, p) == 1),
                           "nonsplit_traces": sum(1 for t in range(p) if chi(t * t - 4, p) == -1),
                           "threshold_traces": [t for t in range(p) if (t * t - 4) % p == 0]}
    # M_fin = 0 census among rotating pairs of nonzero kappa: (#same-class solutions, #opposite-class)
    same = opp = 0
    for kL in range(1, p):
        kR = (-kL) % p
        if chi(kL, p) == chi(kR, p):
            same += 1
        else:
            opp += 1
    res["Mfin_zero_kappa_pairs"] = {"same_class": same, "opposite_class": opp}
    res["seconds"] = time.time() - t0
    return res


def family_109(rho_cache=None):
    """Subgroup lattice of the two tori at 109: quotients by g^(n/d) for each divisor d."""
    p = 109
    gens = generators(p)
    rho, _ = weil(p)
    G = p**3 - p
    out = {}
    for name, g, n, cent in (("split", gens["split"], p - 1, p - 1), ("nonsplit", gens["nonsplit"], p + 1, p + 1)):
        rows = []
        for d in divisors(n):
            h = mpow(g, n // d, p)
            # Burnside for X -> h X h (MM convention); h^k conjugate to h^-k always for tori
            # fixed points of h^k: |centralizer| unless h^k = +-I (then all of SL2 since (+-I) X (+-I) = X)
            eff = d if d % 2 or mpow(h, d // 2, p) != (p - 1, 0, 0, p - 1) else d // 2
            tot = 0
            for k in range(eff):
                hk = mpow(h, k, p)
                tot += G if hk in ((1, 0, 0, 1), (p - 1, 0, 0, p - 1)) else cent
            st = gate_stats(rho, h, p) if d > 2 else None
            rows.append({"d": d, "effective_order_on_SL2": eff, "orbits": tot // eff, "burnside_exact": tot % eff == 0,
                         "weil_commutant_dim": st["commutant_dim(sum m^2)"] if st else None,
                         "weil_sector_entropy_bits": st["sector_entropy_bits(max mixed)"] if st else None,
                         "weil_invariant_dim": st["invariant_subspace_dim(eigenvalue 1)"] if st else None,
                         "casimir_coeff": st["casimir_coeff_antiperiodic"] if st else None})
        out[name] = rows
    return out


if __name__ == "__main__":
    ps = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 107, 109, 113]
    results = {"design": "DESIGN.md", "primes": {}}
    for p in ps:
        results["primes"][str(p)] = run(p)
        print(p, "done", round(results["primes"][str(p)]["seconds"], 1), "s", flush=True)
    if 109 in ps:
        results["family_109"] = family_109()
    results["total_seconds"] = time.time() - T0
    out = HERE / ("results.json" if len(sys.argv) == 1 else f"results_{'_'.join(map(str, ps))}.json")
    out.write_text(json.dumps(results, indent=1, default=str))
    print("wrote", out, round(results["total_seconds"], 1), "s")
