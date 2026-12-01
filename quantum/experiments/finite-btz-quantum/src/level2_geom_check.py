"""Level-two horizon counts at p = 5, 7, 11 for the full lifted clocks (MM), incl. G=0 orbits for the unipotent clock,
to test the fitted forms outer = (3p-2)(p-1)p^2 (split), (p+1)p^3 (non-split), G0 = (p-1)p^4 (unipotent)."""
import json, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from core import clocks, sl2, fG, cycles_on, inv, order
out = {}
for p in (5, 7, 11):
    t0 = time.time(); n = p * p; X = sl2(p, 2); cl = clocks(p, n); rows = {}
    for typ in ("s", "t", "u1"):
        g = cl[typ]; gR = inv(g, n); f, G = fG(g, gR, X, n); hz = G == 0; outer = hz & (f != 0)
        rows[typ] = {"order": order(g, n), "G0": int(hz.sum()), "G0_orbits": sum(cycles_on(X[:, hz], g, gR, n).values()),
                     "outer": int(outer.sum()), "outer_orbits": sum(cycles_on(X[:, outer], g, gR, n).values()),
                     "formula_outer_split(3p-2)(p-1)p^2": (3*p-2)*(p-1)*p*p, "formula_G0_nonsplit_2(p+1)p^3": 2*(p+1)*p**3,
                     "formula_G0_unip_(p-1)p^4": (p-1)*p**4}
    out[p] = rows; print(p, json.dumps(rows), round(time.time()-t0, 1), flush=True)
json.dump(out, open(Path(__file__).resolve().parent / "level2_geom_check.json", "w"), indent=1)
