"""Independent certificate for the tuples in results/tuple_*.json.

For each tuple H, builds by the Chinese remainder theorem an explicit shift v modulo
W = 4 * prod_{3 <= l <= L} l (L = 2k+3 for the golden patterns, k+3 for T0) and checks directly that
every form v + h satisfies the congruence conditions of its pattern for every prime l <= L:
  T0-I : v+h odd, not 0 mod 3, = 2,3 mod 5, not 0 mod l (l >= 7)
  T0-S : v+h odd, not 0 mod 3, = 1,4 mod 5, not 0 mod l (l >= 7)
  T1-I : v+h odd, = 1 mod 3, = 2,3 mod 5, not 0 and not -1 mod l (l >= 7)
  T1-S : v+h = 3 mod 4, = 2 mod 3, = 4 mod 5, not 0 and not +1 mod l (l >= 7)
Primes l > L are automatic (fewer forbidden classes than l). Writes results/tuple_certificates.json.
"""
import json
from pathlib import Path


def primes(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def good(r, l, pat):
    if pat == "T1-S":
        if l == 4:
            return r % 4 == 3
        if l == 3:
            return r % 3 == 2
        if l == 5:
            return r % 5 == 4
        return r % l not in (0, 1)
    if l == 4:
        return r % 2 == 1
    if l == 3:
        return r % 3 == 1 if pat == "T1-I" else r % 3 != 0
    if l == 5:
        return r % 5 in ((2, 3) if pat in ("T0-I", "T1-I") else (1, 4))
    if pat == "T1-I":
        return r % l not in (0, l - 1)
    return r % l != 0


def certify(H, pat):
    k = len(H)
    L = 2 * k + 3 if pat.startswith("T1") else k + 3
    mods = [4] + [l for l in primes(L) if l >= 3]
    v, W = 0, 1
    for m in mods:
        cands = [c for c in range(m) if all(good(c + h, m, pat) for h in H)]
        if not cands:
            return None
        c = cands[0]
        # combine v mod W with c mod m
        t = ((c - v) * pow(W, -1, m)) % m
        v, W = v + W * t, W * m
    assert all(good(v + h, m, pat) for h in H for m in mods)
    return {"L": L, "W": str(W), "v": str(v)}


if __name__ == "__main__":
    out = {}
    for f in sorted(Path(__file__).with_name("results").glob("tuple_*.json")):
        if f.stem == "tuple_certificates":
            continue
        d = json.loads(f.read_text())
        cert = certify(d["tuple_h"], d["pattern"])
        out[f.stem] = {"pattern": d["pattern"], "k": d["k"], "diameter": d["diameter"],
                       "certified": cert is not None, "certificate": cert}
        print(f.stem, d["diameter"], "certified" if cert else "FAILED")
    Path(__file__).with_name("results").joinpath("tuple_certificates.json").write_text(json.dumps(out, indent=1))
