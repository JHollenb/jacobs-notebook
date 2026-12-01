"""Quadratic fold and signed recovery: p-adic digits (Prop. 4) and the optical homodyne analogue.

Part A (exact integers): F(x)=C0+C2 x^2+C4 x^4 at p=109.  Reads of x=+p^e u and x=-p^e u agree.
The mixed read B_h(x)=F(x+h)-F(x)-F(h)+F(0) with h=p^s b differs at digit e+s+1 (1-indexed).

Part B (floats + Poisson shot noise): intensity |E|^2 forgets the sign of E.  Mixing with a
local oscillator of a different scale recovers sign(E) through the cross term 2 Re(E L*).
Balanced detection subtracts the two quadratic baselines exactly as B_h does.
"""
import numpy as np

p = 109
C0, C2, C4 = 7, 79, 31           # C2 = 79 is the ++++ helicity coefficient from the corpus


def F(x):
    return C0 + C2 * x**2 + C4 * x**4


def digits(n, k):
    """Lowest k base-p digits of n (nonnegative representative), least significant first."""
    n %= p**k
    out = []
    for _ in range(k):
        out.append(n % p)
        n //= p
    return out


def first_diff_digit(a, b, k=12):
    da, db = digits(a, k), digits(b, k)
    for i, (x, y) in enumerate(zip(da, db)):
        if x != y:
            return i + 1
    return None


print("== Part A: exact base-109 digits ==")
print("e  s | unshifted read differs for +u vs -u at digit | mixed read differs at digit | predicted e+s+1")
for e in (1, 2, 3):
    for s in (1, 2):
        u, b = 5, 2
        xp, xm, h = p**e * u, -(p**e) * u, p**s * b
        unsh = first_diff_digit(F(xp), F(xm))
        Bp = F(xp + h) - F(xp) - F(h) + F(0)
        Bm = F(xm + h) - F(xm) - F(h) + F(0)
        mixed = first_diff_digit(Bp, Bm)
        # the leading signed term 2*C2*b*u*p^(e+s) must match (3) of Prop. 4
        lead = (Bp // p**(e + s)) % p
        assert lead == (2 * C2 * b * u) % p, (lead, (2 * C2 * b * u) % p)
        print(f"{e}  {s} | {str(unsh):>44} | {mixed:>27} | {e+s+1}")
# For the unshifted read, F(+x)=F(-x) exactly, so it never differs.  Depth of the raw change is 2e+1.
for e in (1, 2, 3):
    assert first_diff_digit(F(p**e * 5), F(0)) == 2 * e + 1

print()
print("== Part B: homodyne, shot-noise Monte Carlo ==")
rng = np.random.default_rng(1)
alpha = 3.0                      # |E| in sqrt(photons) per shot; sign unknown
for sign in (+1, -1):
    E = sign * alpha
    print(f"E = {E:+.1f}: intensity read |E|^2 = {E**2:.1f}  (sign lost)")
print("LO amplitude |L|   mean(N+ - N-)/(4|L|)   est. sign   SNR per shot   notes")
for L in (0.3, 3.0, 30.0, 300.0):
    E = -alpha
    n_plus = rng.poisson((E + L) ** 2, 4000)   # port 1 of a 50:50 splitter (with 2x rescale)
    n_minus = rng.poisson((E - L) ** 2, 4000)  # port 2
    d = n_plus - n_minus                       # balanced read: 4 E L exactly, baselines cancel
    est = d.mean() / (4 * L)
    snr = abs(d.mean()) / d.std()
    print(f"{L:14.1f}   {est:+22.3f}   {np.sign(est):+9.0f}   {snr:12.2f}   cross term 4EL={4*E*L:+.0f}, baselines {E**2+L**2:.0f}")
print("Scale separation: cross term ~ |E||L| sits between |E|^2 and |L|^2, as digit e+s sits between 2e and 2s.")
print("Energy: (E+L)^2 + (E-L)^2 = 2E^2 + 2L^2 exactly; the sign is read from the difference, nothing is lost or created.")
