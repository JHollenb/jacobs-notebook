"""Finite BTZ, quantum side: items 1-9 of DESIGN.md plus the combined grid. usage: python3 btzq.py -> results.json"""
import cmath
import json
import math
import sys
import time
from itertools import product
from math import gcd, log2
from pathlib import Path

import numpy as np
from sympy import divisors

sys.path.insert(0, str(Path(__file__).resolve().parent))
from core import (CharTable, Fp2, I2, clocks, cycles_on, fG, geometry, half_entropy, inv, legendre, lightcone_product,
                  mpow, mul, mult_from_traces, nonsq, order, pair_mult, readouts, sl2, spectrum_mult, weil, embed, H2)

HERE = Path(__file__).resolve().parent
T0 = time.time()
R = {"design": "DESIGN.md"}


def log(*a):
    print(f"[{time.time() - T0:6.1f}s]", *a, flush=True)


# ------------------------------------------------------------------ Weil character (level one), from formulas
class WeilChar:
    """Character of the Weil representation rho_psi (psi conventions of core.weil: chirp e^{-2 pi i b x^2/(2p)}).
    variant: 'rho', 'eps' (other Weil rep = rho(delta g delta^-1)), 'dual' (complex conjugate)."""

    def __init__(self, p, ct):
        self.p, self.ct = p, ct
        x = np.arange(p)
        i2 = pow(2, -1, p)
        e = nonsq(p)
        self.gauss = {1: np.exp(-2j * np.pi * ((i2 * x * x) % p) / p).sum(),
                      -1: np.exp(-2j * np.pi * ((e * i2 * x * x) % p) / p).sum()}

    def __call__(self, g, variant="rho"):
        p = self.p
        c = self.ct.cls(g)
        if c[0] == "e":
            v = p
        elif c[0] == "-e":
            v = legendre(-1, p)
        elif c[0] == "s":
            v = (-1) ** c[1]
        elif c[0] == "n":
            v = -((-1) ** c[1])
        else:
            cl = c[2] * (-1 if variant == "eps" else 1)
            v = self.gauss[cl] if c[1] == 1 else legendre(-1, p)
        return complex(v).conjugate() if variant == "dual" else complex(v)


def side_mult_weil(wc, g, p, variant="rho"):
    n = order(g, p)
    return mult_from_traces([wc(mpow(g, j, p), variant) for j in range(n)])


def side_mult_P1(ct, g, p):
    n = order(g, p)
    fix = []
    for j in range(n):
        h = mpow(g, j, p)
        c = ct.cls(h)
        fix.append(p + 1 if c[0] in ("e", "-e") else 1 + {"s": 1, "n": -1, "u": 0}[c[0]])
    return mult_from_traces(fix)


def regular_pair(ct, gL, gR, p):
    """L^2(SL2) with X -> gL X gR^-1: fixed counts by character theory, joint multiplicities, per-irrep side
    multiplicities for the left-marginal (half) entropy."""
    nL, nR = order(gL, p), order(gR, p)
    N = nL * nR // gcd(nL, nR)
    VL = np.array([ct.values(mpow(gL, j, p)) for j in range(nL)])  # nL x irreps
    VR = np.array([ct.values(mpow(gR, j, p)) for j in range(nR)])
    fix = np.array([(VL[j % nL] * VR[j % nR].conj()).sum().real for j in range(N)])
    m = mult_from_traces(fix)
    # per irrep side multiplicities over mu_N
    S_num, D = [], 0
    ents = []
    for k, (nm, d, _) in enumerate(ct.irreps):
        a = embed(mult_from_traces(VL[:, k]), N)
        b = embed(mult_from_traces(VR[:, k]), N)
        # block End(V_pi): A -> pi(gR) A pi(gL)^-1, invariant iff eigenvalues match: a(r) * b(r)
        ents.append((a, b))
        D += int((a * b).sum())
    S = 0.0
    for a, b in ents:
        msk = (a > 0) & (b > 0)
        w = b[msk] / D
        S -= float((a[msk] * w * np.log2(w)).sum())
    return {"fix": fix, "mult": m, "half": S if D else None, "inv_from_blocks": D}


def P1_fix(ct, g, p):
    c = ct.cls(g)
    return p + 1 if c[0] in ("e", "-e") else 1 + {"s": 1, "n": -1, "u": 0}[c[0]]


# ------------------------------------------------------------------ item 3 check: brute force at small p
def brute_regular(gL, gR, X, p):
    hist = cycles_on(X, gL, gR, p)
    n = order(gL, p) * order(gR, p) // gcd(order(gL, p), order(gR, p))
    m = np.zeros(n, dtype=np.int64)
    for L, c in hist.items():
        m[np.arange(0, n, n // L)] += c  # an L-cycle carries each L-th root once
    return m


# ------------------------------------------------------------------ setup per prime
def family(p, typ, cl):
    """members (d, element) of the clock family of type typ ('s','t','u1','ue'), d >= 3."""
    g = cl[typ]
    n = order(g, p)
    return [(d, mpow(g, n // d, p)) for d in divisors(n) if d >= 3]


def cell_quantum(ctx, gL, gR, rvar):
    """all quantum read-outs for the pair (gL, gR) with right Weil variant rvar, level one."""
    p, ct, wc = ctx["p"], ctx["ct"], ctx["wc"]
    out = {}
    # two-sided Weil rho(gL) (x) rho'(gR): invariants r_L + r_R = 0
    mL = side_mult_weil(wc, gL, p, "rho")
    mR = side_mult_weil(wc, gR, p, rvar)
    joint, a, bneg, D = pair_mult(mL, mR)
    ro = readouts(joint)
    hS, hK = half_entropy(a, bneg)
    trL = abs(wc(gL)) ** 2
    trR = abs(wc(gR, rvar)) ** 2
    out["W2"] = {**ro, "half": hS, "maxent_pure": hK, "swapped_count": round(trL * trR), "swapped": log2(round(trL * trR))}
    if rvar != "rho":
        return out
    # regular
    rg = regular_pair(ct, gL, gR, p)
    ro = readouts(rg["mult"])
    assert rg["inv_from_blocks"] == ro["inv"], (rg["inv_from_blocks"], ro["inv"])
    fx = int(round(rg["fix"][1])) if len(rg["fix"]) > 1 else int(round(rg["fix"][0]))
    out["REG"] = {**ro, "half": rg["half"], "swapped_count": fx, "swapped": log2(fx) if fx else None}
    # boundary P1 x P1: v w^T -> (gL v)(w^T gR^-1); side R permutation is that of gR^-T ~ gR
    bL, bR = side_mult_P1(ct, gL, p), side_mult_P1(ct, gR, p)
    joint, a, bneg, D = pair_mult(bL, bR, sR=-1)  # right acts by gR^-1 on row vectors: eigenvalues inverted
    # invariant pairs for U_L (x) U_R^-1: r_L - r_R = 0; pair_mult with sR=-1 already flips b
    ro = readouts(joint)
    hS, hK = half_entropy(a, bneg)
    fb = P1_fix(ct, gL, p) * P1_fix(ct, gR, p)
    out["BDY"] = {**ro, "half": hS, "maxent_pure": hK, "swapped_count": fb, "swapped": log2(fb) if fb else None}
    return out


def single_quantum(ctx, g, var="rho"):
    p, wc = ctx["p"], ctx["wc"]
    m = side_mult_weil(wc, g, p, var)
    tr2 = round(abs(wc(g, var)) ** 2)
    return {**readouts(m), "swapped_count": tr2, "swapped": log2(tr2)}


def setup(p):
    ct = CharTable(p)
    ctx = {"p": p, "ct": ct, "wc": WeilChar(p, ct), "cl": clocks(p), "X": sl2(p)}
    return ctx


TYPEPAIRS = {"108|108": ("s", "s"), "110|110": ("t", "t"), "109|109": ("u", "u"), "108|110": ("s", "t"),
             "108|109": ("s", "u"), "110|109": ("t", "u")}


def geom_cache(ctx):
    ctx.setdefault("gcache", {})
    return ctx["gcache"]


def geom(ctx, gL, gR):
    key = (gL, gR)
    gc = geom_cache(ctx)
    if key not in gc:
        p, X = ctx["p"], ctx["X"]
        f, G = fG(gL, gR, X, p)
        hz = G == 0
        if not np.any(G):
            gc[key] = None
        else:
            outer = hz & (f != 0)
            ho = cycles_on(X[:, outer], gL, gR, p)
            h0 = cycles_on(X[:, hz], gL, gR, p)
            # horizon proper requires an F_p-rational boundary fixed pair (light cones over F_p);
            # A_hor = outer-horizon orbits, or G=0 orbits when the horizon coincides with the singularity (unipotent)
            nb = P1_fix(ctx["ct"], gL, p) * P1_fix(ctx["ct"], gR, p)
            A = sum(ho.values()) if outer.any() else sum(h0.values())
            gc[key] = {"G0_points": int(hz.sum()), "G0_orbits": sum(h0.values()), "outer_points": int(outer.sum()),
                       "outer_orbits": sum(ho.values()), "bdy_fixed_pairs": nb, "A_hor": A if nb else 0}
    return gc[key]


def run_grid(ctx, full_product):
    """combined grid on level one. full_product: all member pairs for mixed types (small p only)."""
    p, cl = ctx["p"], ctx["cl"]
    cells = []
    fams = {t: family(p, t, cl) for t in ("s", "t", "u1", "ue")}
    idx2 = {"s": (p - 1) // 2, "t": (p + 1) // 2}
    for tp, (lt, rt) in TYPEPAIRS.items():
        lts = ["u1", "ue"] if lt == "u" else [lt]
        rts = ["u1", "ue"] if rt == "u" else [rt]
        for lcls, rcls in product(lts, rts):
            if lt == rt and lt != "u" and lcls != rcls:
                continue
            members = []
            FL, FR = fams[lcls], fams[rcls]
            if full_product:
                members = [(dl, gl, dr, gr) for (dl, gl), (dr, gr) in product(FL, FR)]
            else:
                if lt == rt:  # nonrotating family (equal d) plus full|index-two rotating
                    members = [(dl, gl, dl, gl) for dl, gl in FL]
                    if lt != "u":
                        full = FL[-1]
                        half = next(x for x in FL if x[0] == idx2[lt])
                        members += [(full[0], full[1], half[0], half[1]), (half[0], half[1], full[0], full[1])]
                    elif lcls != rcls:
                        members = [(FL[-1][0], FL[-1][1], FR[-1][0], FR[-1][1])]
                else:
                    fl, fr = FL[-1], FR[-1]
                    members = [(d, g, fr[0], fr[1]) for d, g in FL] + [(fl[0], fl[1], d, g) for d, g in FR if d != fr[0]]
                    if lt != "u" and rt != "u":
                        hl = next(x for x in FL if x[0] == idx2[lt])
                        hr = next(x for x in FR if x[0] == idx2[rt])
                        members.append((hl[0], hl[1], hr[0], hr[1]))
            for dl, gl, dr, gr in members:
                for pol in ("same", "inverse"):
                    gR = gr if pol == "same" else inv(gr, p)
                    gm = geom(ctx, gl, gR)
                    if gm is None:
                        continue
                    for rvar in ("rho", "eps", "dual"):
                        q = cell_quantum(ctx, gl, gR, rvar)
                        for space, v in q.items():
                            if space != "W2" and rvar != "rho":
                                continue  # REG and BDY do not depend on the Weil variant
                            cells.append({"p": p, "types": tp, "L": lcls, "R": rcls, "dL": dl, "dR": dr, "polarity": pol,
                                          "weil_R": rvar, "space": space, **{k: v[k] for k in
                                          ("dim", "across", "inv", "within_inv", "gen", "within_gen", "within_mean",
                                           "commutant", "half", "swapped", "swapped_count")},
                                          **gm})
    return cells


# ------------------------------------------------------------------ items
def item1():
    out = {"log2_109": log2(109), "log2_434": log2(434), "log2_23436": log2(23436), "log2_11772": log2(11772),
           "log2_324": log2(324),
           "gap_log2A_minus_log2p": {p: log2(2 * (2 * p - 1)) - log2(p) for p in (5, 7, 11, 13, 107, 109, 113)},
           "max_entropy_on_Weil_bits": log2(109),
           "verdict": "no state or eigen-distribution on C^109 can carry 8.762 bits; the ceiling is 6.768"}
    return out


def item2_families(ctx):
    """item 2/3: single-sided Weil (rho, eps) and nonrotating MM/conj on REG/BDY/W2 per divisor."""
    p, cl, ct = ctx["p"], ctx["cl"], ctx["ct"]
    rows = []
    for typ in ("s", "t", "u1", "ue"):
        for d, g in family(p, typ, cl):
            for conv in ("MM", "conj"):
                gR = inv(g, p) if conv == "MM" else g
                gm = geom(ctx, g, gR)
                if gm is None:
                    continue
                q = cell_quantum(ctx, g, gR, "rho")
                row = {"type": typ, "d": d, "conv": conv, **gm, "W": single_quantum(ctx, g, "rho"),
                       "W_eps": single_quantum(ctx, g, "eps"), **q}
                rows.append(row)
    return rows


def fits(rows_xy):
    """least-squares S = a x + b for x = log2 A and x = A; returns slope, intercept, r2 for each."""
    out = {}
    xs = np.array([r[0] for r in rows_xy], dtype=float)
    ys = np.array([r[1] for r in rows_xy], dtype=float)
    for nm, x in (("log2A", np.log2(xs)), ("A", xs)):
        if len(set(x)) < 2:
            out[nm] = None
            continue
        a, b = np.polyfit(x, ys, 1)
        res = ys - (a * x + b)
        r2 = 1 - (res ** 2).sum() / ((ys - ys.mean()) ** 2).sum() if ys.std() > 0 else None
        out[nm] = {"slope": float(a), "intercept": float(b), "r2": None if r2 is None else float(r2),
                   "max_abs_resid": float(np.abs(res).max())}
    return out


def polarity_facts(p):
    cl = clocks(p)
    ct = CharTable(p)
    u = cl["u1"]
    return {"p": p, "p_mod_4": p % 4,
            "u_inverse_conjugate_to_u": ct.cls(inv(u, p)) == ct.cls(u),
            "s_inverse_conjugate": ct.cls(inv(cl["s"], p)) == ct.cls(cl["s"]),
            "t_inverse_conjugate": ct.cls(inv(cl["t"], p)) == ct.cls(cl["t"])}


def weil_duality(p, rho):
    """compare characters: rho* vs rho, rho* vs rho_eps on all classes (via sample elements)."""
    e = nonsq(p)
    delta = lambda g: (g[0], e * g[1] % p, g[2] * pow(e, -1, p) % p, g[3])
    rng = np.random.default_rng(1)
    d_self = d_eps = 0.0
    tor = 0.0
    cl = clocks(p)
    for _ in range(40):
        a, b, c = (int(x) for x in rng.integers(0, p, 3))
        if a == 0:
            continue
        g = (a, b, c, (1 + b * c) * pow(a, -1, p) % p)
        t_r = np.trace(rho(g))
        t_e = np.trace(rho(delta(g)))
        d_self = max(d_self, abs(t_r.conjugate() - t_r))
        d_eps = max(d_eps, abs(t_r.conjugate() - t_e))
    for k in ("s", "t"):
        for j in range(1, 6):
            g = mpow(cl[k], j, p)
            tor = max(tor, abs(np.trace(rho(g)) - np.trace(rho(delta(g)))))
    us = abs(np.trace(rho(cl["u1"])) - np.trace(rho(delta(cl["ue"]))))
    return {"max|chi* - chi|": float(d_self), "max|chi* - chi_eps|": float(d_eps), "self_dual": d_self < 1e-6,
            "dual_is_eps": d_eps < 1e-6, "max|chi - chi_eps| on tori": float(tor),
            "|chi(u1) - chi_eps(u_eps)| (Weil swap = class swap)": float(us)}


def polarity_visibility(p, rho, wcx):
    """item 4: overlaps of invariant subspaces of rho(gL) (x) rho'(gR) for different polarities / Weil reps.
    Computed with p x p spectral projectors: Tr(P_A P_B) = sum_r Tr(P^L_r P'^L_r) Tr(P^R_-r Q^R_-r') ..."""
    cl = clocks(p)
    e = nonsq(p)
    delta = lambda g: (g[0], e * g[1] % p, g[2] * pow(e, -1, p) % p, g[3])

    def projs(U, n):
        ev, V = np.linalg.eig(U)
        r = np.rint(np.angle(ev) * n / (2 * np.pi)).astype(int) % n
        P = {}
        for k in set(r.tolist()):
            Q, _ = np.linalg.qr(V[:, r == k])
            P[k] = Q @ Q.conj().T
        return P

    def mats(g, var):
        if var == "rho":
            return rho(g)
        if var == "eps":
            return rho(delta(g))
        if var == "dual":
            return rho(g).conj()
        if var == "inverse":
            return rho(inv(g, p))
    out = {}
    for nm, (gl, gr) in {"108|108": (cl["s"], cl["s"]), "110|110": (cl["t"], cl["t"]), "109|109": (cl["u1"], cl["u1"]),
                         "108|110": (cl["s"], cl["t"]), "108|109": (cl["s"], cl["u1"]), "110|109": (cl["t"], cl["u1"])}.items():
        nL, nR = order(gl, p), order(gr, p)
        N = nL * nR // gcd(nL, nR)
        PL = projs(rho(gl), N)
        variants = {v: projs(mats(gr, v), N) for v in ("rho", "inverse", "eps", "dual")}
        dims = {v: int(round(sum(np.trace(PL[r]).real * np.trace(Pv.get((-r) % N, 0 * PL[r])).real for r in PL)))
                for v, Pv in variants.items()}
        ov = {}
        for v1, v2 in (("rho", "inverse"), ("rho", "eps"), ("rho", "dual"), ("inverse", "eps")):
            s = 0.0
            for r in PL:
                A = variants[v1].get((-r) % N)
                B = variants[v2].get((-r) % N)
                if A is not None and B is not None:
                    s += np.trace(PL[r]).real * np.trace(A @ B).real
            ov[f"{v1}~{v2}"] = round(float(s), 6)
        # entanglement of the invariant states: maximal Schmidt rank sum_r min(dim L_r, dim R_-r)
        ent = {}
        for v, Pv in variants.items():
            K = sum(min(round(np.trace(PL[r]).real), round(np.trace(Pv[(-r) % N]).real)) for r in PL if (-r) % N in Pv)
            ent[v] = {"inv_dim": dims[v], "max_pure_entanglement_bits": log2(K) if K else None}
        out[nm] = {"invariant_dims": dims, "overlap_Tr(PA PB)": ov, "entanglement": ent}
    return out


def orbifold(ctx):
    """item 6: permutation orbifold Z(a,b) = |Omega^a cap Omega^b| for a, b in <pair>, bulk and boundary; swap check."""
    p, ct, cl, X = ctx["p"], ctx["ct"], ctx["cl"], ctx["X"]
    out = {}
    for nm, g in (("108", cl["s"]), ("110", cl["t"]), ("109_u1", cl["u1"]), ("109_ue", cl["ue"])):
        for conv in ("MM", "conj"):
            gR = inv(g, p) if conv == "MM" else g
            n = order(g, p)
            # bulk fixed counts of the power k via characters: fix(k) = sum_pi chi(g^k) conj chi(gR^k)
            def fixk(k):
                return int(round((ct.values(mpow(g, k, p)) * ct.values(mpow(gR, k, p)).conj()).sum().real))
            fk = [fixk(k) for k in range(n)]
            # Z(a,b) with a = pair^i, b = pair^j: points fixed by both = fixed by pair^gcd(i,j,n)
            Z = lambda i, j: fk[gcd(gcd(i, j), n) % n]
            sym = all(Z(i, j) == Z(j, (-i) % n) for i in range(0, n, max(1, n // 12)) for j in range(0, n, max(1, n // 12)))
            sectors = {"untwisted_states(orbits)": sum(Z(0, j) for j in range(n)) // n,
                       "twisted_by_clock_dim(Z(g,1))": Z(1, 0), "thermal_trace(Z(1,g))": Z(0, 1),
                       "orbifold_total(1/n sum_{a,b} Z)": sum(Z(i, j) for i in range(n) for j in range(n)) // n}
            bf = [P1_fix(ct, mpow(g, k, p), p) * P1_fix(ct, mpow(gR, k, p), p) for k in range(n)]
            Zb = lambda i, j: bf[gcd(gcd(i, j), n) % n]
            out[f"{nm}_{conv}"] = {"bulk": sectors, "swap_symmetric": sym,
                                   "boundary": {"twisted_by_clock_dim": Zb(1, 0), "thermal_trace": Zb(0, 1),
                                                "untwisted_states": sum(Zb(0, j) for j in range(n)) // n},
                                   "DW_SL2_sector_states_|Irr C(a)|": ct.centralizer(g)}
    return out


# ------------------------------------------------------------------ level two
def level_two(p, dense=True, geo=True):
    out = {"p": p}
    n = p * p
    cl2 = clocks(p, n)
    out["clock_orders"] = {k: order(v, n) for k, v in cl2.items()}
    rho2 = None
    if dense:
        rho2, conv = weil(p, 2)
        out["weil_convention"] = conv
    single = {}
    for typ in ("s", "t", "u1", "ue"):
        g = cl2[typ]
        N = order(g, n)
        rows = []
        for d in divisors(N):
            if d < 3:
                continue
            h = mpow(g, N // d, n)
            row = {"d": d}
            if dense:
                U = rho2(h)
                m = spectrum_mult(U, d)
                row.update(readouts(m))
                row["swapped_count"] = int(round(abs(np.trace(U)) ** 2))
                # fold: maximally mixed invariant state reduced to first digit x0 (x = x0 + p x1)
                ev, V = np.linalg.eig(U)
                r = np.rint(np.angle(ev) * d / (2 * np.pi)).astype(int) % d
                Q, _ = np.linalg.qr(V[:, r == 0])
                k = Q.shape[1]
                T = Q.reshape(p, p, k)  # index x = x1 * p + x0 -> reshape (x1, x0)
                rho_x0 = np.einsum("ajk,ajk->", T, T.conj())  # trace check
                red = np.einsum("aik,ajk->ij", T, T.conj()) / k  # over x1 -> x0 marginal
                row["half_x0_inv"] = H2(np.linalg.eigvalsh(red))
                red1 = np.einsum("iak,jak->ij", T, T.conj()) / k
                row["half_x1_inv"] = H2(np.linalg.eigvalsh(red1))
                # generic sectors: mean x0-entropy of the normalised sector projector
                hs = []
                for kk in sorted(set(r.tolist())):
                    Q, _ = np.linalg.qr(V[:, r == kk])
                    T = Q.reshape(p, p, Q.shape[1])
                    red = np.einsum("aik,ajk->ij", T, T.conj()) / Q.shape[1]
                    hs.append(H2(np.linalg.eigvalsh(red)))
                row["half_x0_sector_mean"] = float(np.mean(hs))
                row["half_x0_sector_max"] = float(np.max(hs))
            rows.append(row)
        single[typ] = rows
    out["single"] = single
    if geo:
        X = sl2(p, 2)
        gg = {}
        for typ in ("s", "t", "u1", "ue"):
            g = cl2[typ]
            N = order(g, n)
            rows = []
            for d in divisors(N):
                if d < 3:
                    continue
                h = mpow(g, N // d, n)
                for conv in ("MM", "conj"):
                    gR = inv(h, n) if conv == "MM" else h
                    f, G = fG(h, gR, X, n)
                    if not np.any(G):
                        continue
                    hz = G == 0
                    outer = hz & (f != 0)
                    ho = cycles_on(X[:, outer], h, gR, n)
                    allo = cycles_on(X, h, gR, n) if X.shape[1] < 200000 else None
                    rows.append({"d": d, "conv": conv, "G0_mod_p2": int(hz.sum()), "outer_mod_p2": int(outer.sum()),
                                 "outer_orbits_mod_p2": sum(ho.values()),
                                 "outer_orbit_sizes": {int(a): int(b) for a, b in ho.items()},
                                 "G0_mod_p": int((G % p == 0).sum()),
                                 "total_orbits": sum(allo.values()) if allo else None})
            gg[typ] = rows
        out["geometry"] = gg
    return out


def level_two_109():
    """level-two read-outs at p = 109 by formula and operator application (no dense matrices)."""
    p = 109
    n = p * p
    x = np.arange(n)
    out = {}
    # split lifted: permutation x -> a^-1 x (sign^2 = 1): units one cycle p(p-1), pU one cycle p-1, 0 fixed
    N = p * (p - 1)
    m = np.ones(N, dtype=np.int64)
    m[np.arange(0, N, p)] += 1
    m[0] += 1
    out["s_lifted"] = {**readouts(m), "pattern": "m(1)=3, m=2 on mu_(p-1)\\{1}, 1 elsewhere"}
    # invariant vectors: delta_0, 1_{pU}, 1_U  -> first-digit marginal
    v0 = (x == 0).astype(float)
    v1 = ((x % p == 0) & (x != 0)).astype(float)
    v2 = (x % p != 0).astype(float)
    red = np.zeros((p, p))
    for v in (v0, v1, v2):
        v = v / np.linalg.norm(v)
        T = v.reshape(p, p)  # (x1, x0)
        red += T.T @ T / 3
    out["s_lifted"]["half_x0_inv"] = H2(np.linalg.eigvalsh(red))
    # unipotent lifted: eigenvalue on delta_x set by x^2 mod p^2
    from collections import Counter
    sq = Counter(((x * x) % n).tolist())
    out["u_lifted"] = {"invariant_dim(x^2=0)": sq[0], "eigenspace_size_histogram": {int(a): int(b) for a, b in Counter(sq.values()).items()},
                       "half_x0_inv": 0.0, "half_x1_inv": log2(p)}
    # non-split lifted: check the trivial line (supported on pZ, constant) is fixed by T = W N(tau) at 109
    rho_conv = {"fourier_sign": 1, "chirp_sign": -1}
    cl2 = clocks(p, n)
    t = cl2["t"]
    tau = t[3]
    i2 = pow(2, -1, n)
    chirp = np.exp(-2j * np.pi * ((tau * i2 * x * x) % n) / n)
    vt = (x % p == 0).astype(complex)
    vt /= np.linalg.norm(vt)
    Fv = np.fft.ifft(chirp * vt) * np.sqrt(n)  # sum_x e^{+2pi i xy/n}: fourier_sign +1
    out["t_lifted"] = {"order": order(t, n), "|<v|T v>| for trivial line": float(abs(np.vdot(vt, Fv))),
                       "gpuhost_spectrum_consistent": "all 11,881 multiplicities 1, 109 missing phases equally spaced by 109 (earlier level-two spectrum run on the GPU host, not included)"}
    return out


# ------------------------------------------------------------------ item 8: Z/111 by CRT
def z111():
    out = {}
    X3, X37 = sl2(3), sl2(37)
    c3, c37 = clocks(3), clocks(37)
    # combine by CRT: element mod 111 = (x mod 3, x mod 37)
    def crt(a, b):
        return (a * 37 * pow(37, -1, 3) + b * 3 * pow(3, -1, 37)) % 111
    for nm, (g3, g37) in {"u|u (order 111)": (c3["u1"], c37["u1"]), "u|s(37)": (c3["u1"], c37["s"]),
                          "t(3)|s(37)": (c3["t"], c37["s"]), "t(3)|u(37)": (c3["t"], c37["u1"])}.items():
        g = tuple(int(crt(a, b)) for a, b in zip(g3, g37))
        f3, G3 = fG(g3, inv(g3, 3), X3, 3)
        f37, G37 = fG(g37, inv(g37, 37), X37, 37)
        # direct mod-111 evaluation on the CRT product set (sampled: all of X3 x 2000 of X37)
        idx = np.random.default_rng(0).choice(X37.shape[1], 3000, replace=False)
        A3 = np.repeat(X3, len(idx), axis=1)
        A37 = np.tile(X37[:, idx], X3.shape[1])
        X111 = crt(A3, A37)
        f, G = fG(g, inv(g, 111), X111, 111)
        Gp = (np.repeat(G3, 1)[np.repeat(np.arange(X3.shape[1]), len(idx))] == 0) & (G37[idx][np.tile(np.arange(len(idx)), X3.shape[1])] == 0)
        out[nm] = {"order": order(g, 111), "G0_count_3": int((G3 == 0).sum()), "G0_count_37": int((G37 == 0).sum()),
                   "G0_count_111_by_CRT_product": int((G3 == 0).sum()) * int((G37 == 0).sum()),
                   "CRT_pointwise_check_on_sample": bool(np.array_equal(G == 0, Gp)), "sample_size": int(X111.shape[1])}
    orders3 = {order(tuple(int(v) for v in X3[:, i]), 3) for i in range(X3.shape[1])}
    orders37 = {order(tuple(int(v) for v in X37[:, i]), 37) for i in range(0, X37.shape[1], 7)}
    out["element_orders_SL2(F3)"] = sorted(orders3)
    out["element_orders_SL2(F37)_sampled"] = sorted(orders37)
    out["107_divides_some_order"] = any((a * b // gcd(a, b)) % 107 == 0 for a in orders3 for b in orders37)
    # Weil(111) = rho3 (x) rho37: invariant dimension of a u|u clock multiplies
    ct3, ct37 = CharTable(3), CharTable(37)
    w3, w37 = WeilChar(3, ct3), WeilChar(37, ct37)
    m3 = side_mult_weil(w3, c3["u1"], 3)
    m37 = side_mult_weil(w37, c37["u1"], 37)
    joint, a, bneg, D = pair_mult(m3, m37, sR=-1)
    out["Weil111_u|u_clock"] = {"m3": m3.tolist(), "readouts": readouts(joint),
                                "inv_dim = product": int(m3[0]) * int(m37[0])}
    return out


def main():
    R["item1_diagnosis"] = item1()
    log("item 1 done")
    # ---- verification of character theory vs brute force (item 3)
    ver = {}
    for p in (5, 7, 11):
        ctx = setup(p)
        cl = ctx["cl"]
        errs = []
        for gL, gR in ((cl["s"], inv(cl["s"], p)), (cl["t"], inv(cl["t"], p)), (cl["u1"], inv(cl["u1"], p)),
                       (cl["s"], cl["t"]), (cl["s"], cl["u1"]), (cl["t"], cl["ue"]), (cl["u1"], cl["ue"]),
                       (mpow(cl["s"], 2, p), cl["s"]), (cl["t"], mpow(cl["t"], 3, p))):
            mb = brute_regular(gL, gR, ctx["X"], p)
            mc = regular_pair(ctx["ct"], gL, gR, p)["mult"]
            errs.append(int(np.abs(mb - mc).max()))
            # boundary brute force: enumerate P1 x P1 orbits
        rho, conv = weil(p)
        werr = 0.0
        for g in list(cl.values()) + [mpow(cl["s"], 2, p), mpow(cl["t"], 2, p)]:
            n = order(g, p)
            mw = spectrum_mult(rho(g), n)
            mc = side_mult_weil(ctx["wc"], g, p)
            werr = max(werr, float(np.abs(mw - mc).max()))
            e = nonsq(p)
            ge = (g[0], e * g[1] % p, g[2] * pow(e, -1, p) % p, g[3])
            werr = max(werr, float(np.abs(spectrum_mult(rho(ge), n) - side_mult_weil(ctx["wc"], g, p, "eps")).max()))
            werr = max(werr, float(np.abs(spectrum_mult(rho(g).conj(), n) - side_mult_weil(ctx["wc"], g, p, "dual")).max()))
        ver[p] = {"regular_brute_vs_character_max_diff": max(errs), "weil_dense_vs_character_max_diff": werr}
    R["item3_verification"] = ver
    log("verification", ver)
    # ---- light-cone factorisation (P6) at all primes
    lc = {}
    for p in (5, 7, 11, 13, 107, 109, 113):
        cl = clocks(p)
        X = sl2(p)
        rows = {}
        for nm, (gL, gR) in {"108 MM": (cl["s"], inv(cl["s"], p)), "110 MM": (cl["t"], inv(cl["t"], p)),
                             "109 MM": (cl["u1"], inv(cl["u1"], p)), "108 conj": (cl["s"], cl["s"]),
                             "109e conj": (cl["ue"], cl["ue"]), "108|110": (cl["s"], cl["t"]),
                             "108|109": (cl["s"], cl["u1"]), "110|109": (cl["t"], cl["ue"]),
                             "108|108^3": (cl["s"], mpow(cl["s"], 3, p)), "110|110^3": (cl["t"], mpow(cl["t"], 3, p)),
                             "109|109e": (cl["u1"], cl["ue"])}.items():
            f, G = fG(gL, gR, X, p)
            if not np.any(G):
                rows[nm] = "G identically 0"
                continue
            P = lightcone_product(gL, gR, X, p)
            i = int(np.nonzero(G)[0][0])
            gi = pow(int(G[i]), -1, p)
            c = (int(P[0][i]) * gi % p, int(P[1][i]) * gi % p)
            ok = bool(np.all((P[0] - c[0] * G) % p == 0) and np.all((P[1] - c[1] * G) % p == 0))
            ct = CharTable(p)
            nb = P1_fix(ct, gL, p) * P1_fix(ct, gR, p)
            rows[nm] = {"G_equals_c_times_lightcone_product": ok, "c": c, "G0_points": int((G == 0).sum()),
                        "Fp_boundary_fixed_pairs": nb,
                        "union_of_Fp_lightcones_equals_G0": bool(np.array_equal(G == 0, (P[0] == 0) & (P[1] == 0)))}
        lc[p] = rows
        log("lightcone", p, all(isinstance(v, str) or v["G_equals_c_times_lightcone_product"] for v in rows.values()))
    R["item_P6_lightcone_factorisation"] = lc
    # ---- p = 109 families, polarity, orbifold, grid
    for p in (109, 13, 107, 113):
        ctx = setup(p)
        log("setup", p)
        key = str(p)
        R.setdefault("primes", {})[key] = {}
        RP = R["primes"][key]
        RP["families"] = item2_families(ctx)
        log("families", p, len(RP["families"]))
        RP["polarity_facts"] = polarity_facts(p)
        rho, _ = weil(p)
        RP["weil_duality"] = weil_duality(p, rho)
        RP["polarity_visibility"] = polarity_visibility(p, rho, ctx["wc"])
        log("polarity", p)
        RP["orbifold"] = orbifold(ctx)
        log("orbifold", p)
        if p in (109, 13):
            RP["grid"] = run_grid(ctx, full_product=(p == 13))
            log("grid", p, len(RP["grid"]))
        del ctx
    # ---- level two
    L2 = {}
    for p in (5, 7):
        L2[str(p)] = level_two(p, dense=True, geo=True)
        log("level two", p)
    for p in (11, 13):
        L2[str(p)] = level_two(p, dense=True, geo=False)
        log("level two (no geometry)", p)
    L2["109"] = level_two_109()
    R["level_two"] = L2
    log("level two 109")
    # level three geometry at p = 5 (lifted split clock only)
    p, n = 5, 125
    X3 = sl2(5, 3)
    cl3 = clocks(5, 125)
    rows = []
    for typ in ("s", "t", "u1"):
        g = cl3[typ]
        N = order(g, n)
        f, G = fG(g, inv(g, n), X3, n)
        hz = G == 0
        outer = hz & (f != 0)
        ho = cycles_on(X3[:, outer], g, inv(g, n), n)
        rows.append({"type": typ, "order": N, "G0_mod_p3": int(hz.sum()), "outer_mod_p3": int(outer.sum()),
                     "outer_orbits": sum(ho.values()), "orbit_sizes": {int(a): int(b) for a, b in ho.items()}})
    R["level_three_p5"] = rows
    log("level three")
    R["item8_z111"] = z111()
    log("z111")
    R["seconds"] = time.time() - T0
    (HERE / "results.json").write_text(json.dumps(R, indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o)))
    log("wrote results.json")


if __name__ == "__main__":
    main()
