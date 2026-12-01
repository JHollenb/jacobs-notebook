"""Check closed-form formulas in p against results.json for every prime; write results.json['analysis'].

usage: python3 analyze.py   (reads and rewrites results.json; seconds)
"""

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

HERE = Path(__file__).resolve().parent
R = json.loads((HERE / "results.json").read_text())


def chi(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def bern2(x):
    x %= 1
    return x * x - x + Fraction(1, 6)


def chirp_casimir(p, a):
    """Exact antiperiodic loop coefficient for the holonomy diag(e^{2 pi i a x^2 / p})."""
    m = [0] * p
    for x in range(p):
        m[a * x * x % p] += 1
    return sum(mi * bern2(Fraction(1, 2) + Fraction(j, p)) for j, mi in enumerate(m) if mi)


def L2(p):
    with mp.workdps(30):
        return mp.fsum(chi(a, p) * mp.zeta(2, mp.mpf(a) / p) for a in range(1, p)) / p**2


checks = {}
for ps, d in R["primes"].items():
    p = int(ps)
    q, g = d["quotients"], d["gates"]
    S = p**3 - p
    c = {}

    def eq(name, got, want):
        c[name] = {"measured": got, "formula": want, "ok": got == want}

    # nonrotating, MM convention (g, g^-1), full-order generators: effective order n/2 since g^(n/2) = -I
    ns, nn = (p - 1) // 2, (p + 1) // 2
    s = q["nonrot_split_MM(g,g^-1)"]
    eq("split fixed = p-1", s["fixed_points"], p - 1)
    eq("split orbits = (p^3-p + (n-1)(p-1))/n, n=(p-1)/2", s["orbits"], (S + (ns - 1) * (p - 1)) // ns)
    eq("split singular f=0 = (2p-1)(p-1)", s["singular_points_f0"], (2 * p - 1) * (p - 1))
    eq("split horizon G=0 = 2(2p-1)(p-1)", s["G_classes(horizon=zero, trapped=nonsquare)"]["zero"], 2 * (2 * p - 1) * (p - 1))
    eq("split inner horizon level is f=0", "0" in s["horizon_f_levels"], True)
    eq("split outer horizon points = (2p-1)(p-1)", s["outer_horizon_points_(G0,f!=0)"], (2 * p - 1) * (p - 1))
    eq("split outer horizon orbits = 2(2p-1)", s["outer_horizon_orbits"], 2 * (2 * p - 1))
    eq("split horizon levels = {(a+-b)^2}", sorted(int(k) for k in s["horizon_f_levels"]), s["predicted_levels_(a+b)^2,(a-b)^2"])
    e = q["nonrot_nonsplit_MM"]
    eq("nonsplit fixed = p+1", e["fixed_points"], p + 1)
    eq("nonsplit orbits = (p^3-p + (n-1)(p+1))/n, n=(p+1)/2", e["orbits"], (S + (nn - 1) * (p + 1)) // nn)
    eq("nonsplit singular f=0 = p+1 (axis only)", e["singular_points_f0"], p + 1)
    eq("nonsplit horizon G=0 = 2(p+1), all on axis C=+-A", [e["G_classes(horizon=zero, trapped=nonsquare)"]["zero"], e["axis_points_on_horizon"]], [2 * (p + 1), 2 * (p + 1)])
    u = q["nonrot_unipotent_conj"]
    eq("unipotent(conj) fixed = 2p", u["fixed_points"], 2 * p)
    eq("unipotent(conj) orbits = p^2+2p-3", u["orbits"], p * p + 2 * p - 3)
    eq("unipotent horizon == singularity, p(p-1) points", [u["horizon_equals_singularity"], u["singular_points_f0"]], [True, p * (p - 1)])
    um = q["nonrot_unipotent_MM"]
    eq("unipotent(MM) fixed = 2p iff p=1 mod 4 else 0", um["fixed_points"], 2 * p if p % 4 == 1 else 0)
    eq("unipotent f never changes square class (conj)", min(u["f_classes"]["square"], u["f_classes"]["nonsquare"]), 0)
    eq("unipotent f never changes square class (MM)", min(um["f_classes"]["square"], um["f_classes"]["nonsquare"]), 0)
    eq("unipotent no trapped region (G nonsquare = 0)", u["G_classes(horizon=zero, trapped=nonsquare)"]["nonsquare"], 0)
    c["split f nonsquare ('timelike xi') count"] = s["f_classes"]["nonsquare"]
    c["nonsplit f nonsquare ('timelike xi') count (zero over R)"] = e["f_classes"]["nonsquare"]
    c["nonsplit G nonsquare ('trapped') count (zero over R)"] = e["G_classes(horizon=zero, trapped=nonsquare)"]["nonsquare"]
    c["split G nonsquare ('trapped') count"] = s["G_classes(horizon=zero, trapped=nonsquare)"]["nonsquare"]
    # rotating
    if "rot_split_split(distinct kappa)" in q:
        r = q["rot_split_split(distinct kappa)"]
        eq("rot split-split: two horizon levels = {(a+-b)^2}, neither 0", [sorted(int(k) for k in r["horizon_f_levels"]), "0" in r["horizon_f_levels"]], [r["predicted_levels_(a+b)^2,(a-b)^2"], False])
    x = q["rot_split_unipotent(extremal)"]
    eq("extremal: one horizon level f = kappa_split", [int(k) for k in x["horizon_f_levels"]], [x["kappa_L"]])
    eq("overspinning split-nonsplit: no horizon", q["rot_split_nonsplit(overspinning)"]["horizon_f_levels"], {})
    eq("nonsplit-unipotent: no horizon", q["rot_nonsplit_unipotent"]["horizon_f_levels"], {})
    mz = q.get("rot_Mfin_zero(kR=-kL)")
    c["M_fin=0 rotating pair classes"] = [mz["class_L"], mz["class_R"]] if mz else None
    c["M_fin=0 rotating pair has horizon"] = bool(mz and mz["horizon_f_levels"]) if mz else None
    # census over realizable trace pairs (kappa = (t^2-4)/4), PSL2 classes t ~ -t, both kappas nonzero
    i4 = pow(4, -1, p)
    kap = sorted({(t * t - 4) * i4 % p for t in range(p)} - {0})
    same = sum(1 for k in kap if (-k) % p in kap and chi(k, p) == chi(-k, p))
    opp = sum(1 for k in kap if (-k) % p in kap and chi(k, p) != chi(-k, p))
    c["M_fin=0 census over realizable kappa pairs (same class, opposite class)"] = [same, opp]
    eq("M_fin=0 pairs (nonzero kappas): same-class only at p=1 mod 4, opposite-class only at p=3 mod 4",
       [same == 0 or p % 4 == 1, opp == 0 or p % 4 == 3], [True, True])
    # quantum
    gs, gn, gu, gu2 = g["split"], g["nonsplit"], g["unipotent"], g["unipotent_other"]
    eq("commutant split = p+2", gs["commutant_dim(sum m^2)"], p + 2)
    eq("commutant nonsplit = p", gn["commutant_dim(sum m^2)"], p)
    eq("commutant unipotent = 2p-1", gu["commutant_dim(sum m^2)"], 2 * p - 1)
    eq("invariant dims (split, nonsplit, unipotent) = 1", [gs["invariant_subspace_dim(eigenvalue 1)"], gn["invariant_subspace_dim(eigenvalue 1)"], gu["invariant_subspace_dim(eigenvalue 1)"]], [1, 1, 1])
    for name, st, want in (("split", gs, np.log2(p) - 2 / p), ("nonsplit", gn, np.log2(p)), ("unipotent", gu, np.log2(p) - (p - 1) / p)):
        eq(f"sector entropy {name}", round(st["sector_entropy_bits(max mixed)"], 10), round(float(want), 10))
    eq("|Tr rho(g)|^2 = (1, 1, p)", [round(gs["trace_abs_sq_g"]), round(gn["trace_abs_sq_g"]), round(gu["trace_abs_sq_g"])], [1, 1, p])
    eq("Casimir split = p/(6(p-1))", gs["casimir_coeff_antiperiodic"], str(Fraction(p, 6 * (p - 1))))
    eq("Casimir nonsplit = -p/(6(p+1))", gn["casimir_coeff_antiperiodic"], str(Fraction(-p, 6 * (p + 1))))
    E1, E2 = Fraction(gu["casimir_coeff_antiperiodic"]), Fraction(gu2["casimir_coeff_antiperiodic"])
    eq("Casimir unipotent: sum of the two classes = -1/(6p)", str(E1 + E2), str(Fraction(-1, 6 * p)))
    # image-sum closed form: E = +-(sqrt p / pi^2) L(2,chi) (chi(2)/2 - 1) - 1/(12p) for p = 1 mod 4; -1/(12p) for p = 3 mod 4
    if p % 4 == 1:
        amp = float(mp.sqrt(p) / mp.pi**2 * L2(p) * (mp.mpf(chi(2, p)) / 2 - 1))
        c["unipotent image-sum closed form |E + 1/(12p)| vs sqrt(p)/pi^2 L(2,chi)|chi(2)/2-1|"] = {
            "measured": [float(E1 + Fraction(1, 12 * p)), float(E2 + Fraction(1, 12 * p))], "formula_abs": abs(amp),
            "ok": abs(abs(float(E1 + Fraction(1, 12 * p))) - abs(amp)) < 1e-12}
    else:
        eq("unipotent p=3 mod 4: both classes = -1/(12p)", [str(E1), str(E2)], [str(Fraction(-1, 12 * p))] * 2)
    c["Casimir identity (untwisted) = -p/12"] = str(Fraction(-p, 12))
    c["Casimir chirp diag(e^{2pi i a x^2/p}), a=1 and a=nonsquare"] = [str(chirp_casimir(p, 1)), str(chirp_casimir(p, next(t for t in range(2, p) if chi(t, p) == -1)))]
    c["Casimir fractions of untwisted (split, nonsplit, unip, unip_other)"] = [float(Fraction(x["casimir_coeff_antiperiodic"]) / Fraction(-p, 12)) for x in (gs, gn, gu, gu2)]
    # entropy vs finite horizon size
    c["entropy_vs_horizon"] = {"outer_horizon_orbits_split": s["outer_horizon_orbits"], "log2_outer_horizon_orbits": float(np.log2(s["outer_horizon_orbits"])),
                               "H_split": gs["sector_entropy_bits(max mixed)"], "H_nonsplit(no horizon)": gn["sector_entropy_bits(max mixed)"],
                               "H_unipotent(horizon=singularity)": gu["sector_entropy_bits(max mixed)"]}
    c["n_ok"] = sum(1 for v in c.values() if isinstance(v, dict) and v.get("ok") is True)
    c["n_failed"] = [k for k, v in c.items() if isinstance(v, dict) and v.get("ok") is False]
    checks[ps] = c

R["analysis"] = checks
(HERE / "results.json").write_text(json.dumps(R, indent=1, default=str))
for ps, c in checks.items():
    print(ps, "ok", c["n_ok"], "failed", c["n_failed"])
    print("   M0 pair", c["M_fin=0 rotating pair classes"], c["M_fin=0 rotating pair has horizon"], "| chirp cas", c["Casimir chirp diag(e^{2pi i a x^2/p}), a=1 and a=nonsquare"],
          "| frac", [round(x, 4) for x in c["Casimir fractions of untwisted (split, nonsplit, unip, unip_other)"]])
    print("   f/G nonsquare: split", c["split f nonsquare ('timelike xi') count"], c["split G nonsquare ('trapped') count"], "nonsplit", c["nonsplit f nonsquare ('timelike xi') count (zero over R)"], c["nonsplit G nonsquare ('trapped') count (zero over R)"])
    print("   ", c["entropy_vs_horizon"])
