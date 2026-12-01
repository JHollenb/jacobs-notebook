"""Fits and grid analysis for results.json (items 2, 3, 9 and the combined grid). usage: python3 analyze.py"""
import json
from collections import defaultdict
from math import log2
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
R = json.loads((HERE / "results.json").read_text())
L2G = json.loads((HERE / "level2_geom_check.json").read_text())
A = {}
READ = ("across", "within_inv", "within_gen", "swapped", "half")


def fit(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    if len(set(x.tolist())) < 2:
        return None
    a, b = np.polyfit(x, y, 1)
    res = y - (a * x + b)
    tot = ((y - y.mean()) ** 2).sum()
    return {"slope": round(float(a), 6), "intercept": round(float(b), 6),
            "r2": round(float(1 - (res ** 2).sum() / tot), 6) if tot > 0 else None, "max_resid": round(float(np.abs(res).max()), 6), "n": len(x)}


# ------------------------------------------------------------------ item 2: families at each prime
fam = {}
for p, P in R["primes"].items():
    p = int(p)
    rows = [r for r in P["families"] if r["conv"] == "MM"]
    out = {}
    for typ in ("s", "t"):
        rr = [r for r in rows if r["type"] == typ]
        tab = []
        for r in rr:
            tab.append({"d": r["d"], "A_hor": r["A_hor"], "outer_orbits_raw": r["outer_orbits"],
                        "W_across": r["W"]["across"], "W_gen": r["W"]["gen"], "W_inv": r["W"]["inv"],
                        "REG_across": r["REG"]["across"], "REG_gen": r["REG"]["gen"], "REG_inv": r["REG"]["inv"],
                        "BDY_inv": r["BDY"]["inv"], "W2_inv": r["W2"]["inv"]})
        out[typ] = tab
    s = [t for t in out["s"]]
    fits_ = {}
    for q in ("W_across", "W_gen", "W_inv", "REG_across", "REG_gen", "REG_inv", "BDY_inv", "W2_inv"):
        ys = [t[q] if "across" in q else log2(t[q]) for t in s]
        xs = [t["A_hor"] for t in s]
        fits_[q] = {"vs_log2A": fit(np.log2(xs), ys), "vs_A": fit(xs, ys)}
    # exact relations
    G = p**3 - p
    exact = {
        "REG_gen*(2p-1)/(p^2+p-1) == A_hor (all d)": all(abs(t["REG_gen"] * (2 * p - 1) / (p * p + p - 1) - t["A_hor"]) < 1e-9 for t in s),
        "W_gen == A_hor/(2(2p-1)) (d even) or A_hor/(2p-1) (d odd)": all(
            abs(t["W_gen"] - t["A_hor"] / ((2 if t["d"] % 2 == 0 else 1) * (2 * p - 1))) < 1e-9 for t in s),
        "W_across + log2 A_hor spread (max-min)": float(np.ptp([t["W_across"] + log2(t["A_hor"]) for t in s])),
        "REG_across + log2 A_hor spread": float(np.ptp([t["REG_across"] + log2(t["A_hor"]) for t in s])),
        "REG_across + log2 A_hor values": sorted({round(t["REG_across"] + log2(t["A_hor"]), 6) for t in s}),
        "constant_REG c=(2p-1)/(p^2+p-1)": (2 * p - 1) / (p * p + p - 1),
    }
    # the same law applied to the non-split family: implied 'horizon' where none exists
    exact["nonsplit_implied_A_from_REG_law (actual A_hor = 0)"] = [
        {"d": t["d"], "implied": round(t["REG_gen"] * (2 * p - 1) / (p * p + p - 1), 2), "actual": t["A_hor"]} for t in out["t"]]
    exact["nonsplit_REG_gen == (|G|-(p+1))/n_eff"] = all(
        t["REG_gen"] == (G - (p + 1)) // (t["d"] // 2 if t["d"] % 2 == 0 else t["d"]) for t in out["t"])
    fam[p] = {"tables": out, "fits_split_family": fits_, "exact": exact}
A["item2_families"] = fam

# ------------------------------------------------------------------ combined grid
cells = []
for p in ("109", "13"):
    for c in R["primes"][p]["grid"]:
        cells.append(c)
# single-sided Weil cells (space W) from families, with MM/conj polarity
for p, P in R["primes"].items():
    for r in P["families"]:
        for var, key in (("rho", "W"), ("eps", "W_eps")):
            w = r[key]
            cells.append({"p": int(p), "types": {"s": "108|108", "t": "110|110"}.get(r["type"], "109|109"),
                          "L": r["type"], "R": r["type"], "dL": r["d"], "dR": r["d"],
                          "polarity": "inverse" if r["conv"] == "MM" else "same", "weil_R": var, "space": "W1",
                          "across": w["across"], "within_inv": w["within_inv"], "within_gen": w["within_gen"],
                          "swapped": w["swapped"], "swapped_count": w["swapped_count"], "half": None,
                          "inv": w["inv"], "gen": w["gen"], "A_hor": r["A_hor"], "outer_orbits": r["outer_orbits"],
                          "bdy_fixed_pairs": r["bdy_fixed_pairs"]})
# level-two cells (p = 5, 7): single-sided lifted Weil, MM geometry
for p in ("5", "7"):
    L = R["level_two"][p]
    geo = {(t, g["d"]): g for t, rows in L["geometry"].items() for g in rows if g["conv"] == "MM"}
    for t, rows in L["single"].items():
        for r in rows:
            g = geo.get((t, r["d"]))
            if g is None:
                continue
            if t in ("u1", "ue"):
                Ahor = L2G[p]["u1"]["G0_orbits"] if r["d"] == int(p) ** 2 else None
            elif t == "t":
                Ahor = 0
            else:
                Ahor = g["outer_orbits_mod_p2"]
            if Ahor is None:
                continue
            cells.append({"p": int(p), "types": {"s": "108|108", "t": "110|110"}.get(t, "109|109"), "L": t, "R": t,
                          "dL": r["d"], "dR": r["d"], "polarity": "inverse", "weil_R": "rho", "space": "L2",
                          "across": r["across"], "within_inv": r["within_inv"], "within_gen": r["within_gen"],
                          "swapped": log2(r["swapped_count"]), "swapped_count": r["swapped_count"],
                          "half": r["half_x0_inv"], "half_sector_mean": r["half_x0_sector_mean"],
                          "inv": r["inv"], "gen": r["gen"], "A_hor": Ahor, "outer_orbits": g["outer_orbits_mod_p2"],
                          "bdy_fixed_pairs": None})
A["grid_cell_count"] = len(cells)
A["grid_cells_by_space_and_p"] = {f"{s}@{p}": n for (s, p), n in sorted(
    {(c["space"], c["p"]): 0 for c in cells}.items())}
cnt = defaultdict(int)
for c in cells:
    cnt[(c["space"], c["p"])] += 1
A["grid_cells_by_space_and_p"] = {f"{s}@p={p}": n for (s, p), n in sorted(cnt.items())}

# global fits per (p, space, read-out) over cells with A > 0, and horizon specificity
glob = {}
spec = {}
for (sp, p) in sorted(cnt):
    sub = [c for c in cells if c["space"] == sp and c["p"] == p]
    for rd in READ:
        pts = [(c["A_hor"], c[rd]) for c in sub if c.get(rd) is not None and c["A_hor"]]
        if len(pts) >= 3:
            glob[f"{sp}@{p}:{rd}"] = {"vs_log2A": fit([log2(a) for a, _ in pts], [y for _, y in pts]),
                                      "vs_A": fit([a for a, _ in pts], [y for _, y in pts])}
        # specificity: does the read-out separate A = 0 cells from A > 0 cells?
        pos = [c[rd] for c in sub if c.get(rd) is not None and c["A_hor"]]
        neg = [c[rd] for c in sub if c["A_hor"] == 0]
        negv = [x for x in neg if x is not None]
        if pos and neg:
            sep = (min(pos) > max(negv)) if negv else True
            sep2 = (max(pos) < min(negv)) if negv else True
            # determines: equal read-out never with different A (rounded)
            seen = {}
            collide = 0
            for c in sub:
                v = c.get(rd)
                key = None if v is None else round(v, 9)
                if key in seen and seen[key] != c["A_hor"]:
                    collide += 1
                seen.setdefault(key, c["A_hor"])
            spec[f"{sp}@{p}:{rd}"] = {"n_pos": len(pos), "n_neg": len(neg), "neg_undefined(None)": len(neg) - len(negv),
                                      "separates_by_threshold": bool(sep or sep2), "collisions_value_to_A": collide}
A["grid_global_fits"] = glob
A["grid_horizon_specificity"] = spec

# exact sub-relations: groups fixed in every factor except the family member
groups = defaultdict(list)
for c in cells:
    k = (c["p"], c["space"], c["types"], c["L"], c["R"], c["polarity"], c["weil_R"])
    groups[k].append(c)
exact_rel = []
for k, g in groups.items():
    for rd in READ:
        pts = [(c["A_hor"], c[rd], c["dL"], c["dR"]) for c in g if c["A_hor"] and c.get(rd) is not None]
        if len({a for a, *_ in pts}) < 3:
            continue
        diff = [y - log2(a) for a, y, *_ in pts]
        summ = [y + log2(a) for a, y, *_ in pts]
        rec = {"p": k[0], "space": k[1], "types": k[2], "L": k[3], "R": k[4], "polarity": k[5], "weil_R": k[6], "readout": rd,
               "n": len(pts)}
        if np.ptp(diff) < 1e-9:
            rec.update(form="S = log2(A/c)", c=2 ** (-diff[0]))
            exact_rel.append(rec)
        elif np.ptp(summ) < 1e-9:
            rec.update(form="S + log2 A = const", const=summ[0])
            exact_rel.append(rec)
A["grid_exact_relations"] = exact_rel
# near-exact: S - log2 A within 0.1 bit over >= 3 members
near = []
for k, g in groups.items():
    for rd in READ:
        pts = [(c["A_hor"], c[rd]) for c in g if c["A_hor"] and c.get(rd) is not None]
        if len({a for a, _ in pts}) < 3:
            continue
        diff = [y - log2(a) for a, y in pts]
        summ = [y + log2(a) for a, y in pts]
        if np.ptp(diff) < 0.1 and np.ptp(diff) >= 1e-9:
            near.append({"key": [str(x) for x in k], "readout": rd, "form": "S - log2 A", "spread": float(np.ptp(diff)), "mean": float(np.mean(diff))})
        if np.ptp(summ) < 0.1 and np.ptp(summ) >= 1e-9:
            near.append({"key": [str(x) for x in k], "readout": rd, "form": "S + log2 A", "spread": float(np.ptp(summ)), "mean": float(np.mean(summ))})
A["grid_near_exact_0.1bit"] = near

# within_gen as count (not log): the regular-rep exact law, tested across the whole grid
law = []
for c in cells:
    if c["space"] == "REG" and c["A_hor"] and c.get("gen"):
        p = c["p"]
        law.append(c["gen"] * (2 * p - 1) / (p * p + p - 1) / c["A_hor"])
A["REG_gen_law_ratio_over_grid(1 = law holds)"] = {"n": len(law), "min": min(law), "max": max(law),
                                                     "fraction_exact": float(np.mean([abs(x - 1) < 1e-9 for x in law]))}

# pairwise factor coverage at 109 / 13
factors = ("space", "types", "polarity", "weil_R", "L", "R", "dL")
cov = {}
for i, f1 in enumerate(factors):
    for f2 in factors[i + 1:]:
        cov[f"{f1} x {f2}"] = len({(c[f1], c[f2]) for c in cells if c["p"] == 109})
A["pairwise_coverage_109_distinct_level_pairs"] = cov

(HERE / "analysis.json").write_text(json.dumps(A, indent=1, default=str))
R["analysis"] = A
(HERE / "results.json").write_text(json.dumps(R, indent=1, default=str))

# ---- print summary
for p in ("109", "107", "113"):
    print(p, json.dumps(fam[int(p)]["exact"], default=str)[:900])
    for q, v in fam[int(p)]["fits_split_family"].items():
        print("   ", q, v["vs_log2A"], v["vs_A"]["r2"] if v["vs_A"] else None)
print("cells", len(cells), A["grid_cells_by_space_and_p"])
for k, v in glob.items():
    print("fit", k, v["vs_log2A"])
for k, v in spec.items():
    print("spec", k, v)
print("exact relations", len(exact_rel))
for e in exact_rel:
    print("  ", e)
print("near", len(near))
for e in near[:40]:
    print("  ", e)
print(A["REG_gen_law_ratio_over_grid(1 = law holds)"])
print(cov)

# ------------------------------------------------------------------ combined (stacked) relation: boundary swapped x regular within
# A_pred = Z_out * REG_gen / (p+1), Z_out = F_p boundary fixed pairs whose light cones lie off the singular set:
# Z/2 for nonrotating split pairs (inner cones = singularity), Z otherwise.
comb = []
for c in cells:
    if c["space"] != "REG":
        continue
    p = c["p"]
    Z = c["swapped_count"] if False else None
    bd = next((b for b in cells if b["space"] == "BDY" and b["p"] == p and b["types"] == c["types"] and b["L"] == c["L"]
               and b["R"] == c["R"] and b["dL"] == c["dL"] and b["dR"] == c["dR"] and b["polarity"] == c["polarity"]), None)
    Zb = bd["swapped_count"]
    nonrot_split = c["types"] == "108|108" and c["dL"] == c["dR"]
    Zout = Zb // 2 if nonrot_split else Zb
    pred = Zout * c["gen"] / (p + 1)
    comb.append({"p": p, "types": c["types"], "dL": c["dL"], "dR": c["dR"], "polarity": c["polarity"], "Z_bdy": Zb,
                 "A_hor": c["A_hor"], "A_pred": pred, "ratio": (c["A_hor"] / pred) if pred else (None if c["A_hor"] else "both 0")})
ok_zero = all((x["A_hor"] == 0) == (x["A_pred"] == 0) for x in comb)
rat = [x["ratio"] for x in comb if isinstance(x["ratio"], float)]
by = defaultdict(list)
for x in comb:
    if isinstance(x["ratio"], float):
        by[(x["p"], x["types"])].append(x["ratio"])
A["combined_relation"] = {"formula": "A_hor = Z_out * REG_gen / (p+1)", "zero_iff_zero": ok_zero, "n": len(comb),
                          "ratio_min": min(rat), "ratio_max": max(rat),
                          "by_p_types": {f"{k[0]} {k[1]}": [round(min(v), 6), round(max(v), 6), len(v)] for k, v in by.items()},
                          "cells": comb}
(HERE / "analysis.json").write_text(json.dumps(A, indent=1, default=str))
R["analysis"] = A
(HERE / "results.json").write_text(json.dumps(R, indent=1, default=str))
print("combined", ok_zero, min(rat), max(rat), A["combined_relation"]["by_p_types"])
