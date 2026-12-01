"""Lemma 3.1 and Proposition 5.5 of the document: elementary facts about the profile q_a.

q_a(x) = cos(6 pi x) + cos(8 pi x) + sin(10 pi x) + sin^2(pi x) F_a(x),
F_a(x) = sum_n a_n sinc^2(x - n),   sinc(z) = sin(pi z)/(pi z).
"""
import sympy as sp

ok = True
x = sp.Symbol("x", real=True)
n = sp.Symbol("n", integer=True)
sinc2 = lambda u: (sp.sin(sp.pi * u) / (sp.pi * u))**2

# (a) sinc^2(m) = delta_{m0}; (sinc^2)'(m) = 0 for every integer m (double zeros off 0, evenness at 0)
vals = [sp.limit(sinc2(x), x, m) for m in range(-3, 4)]
ders = [sp.limit(sp.diff(sinc2(x), x), x, m) for m in range(-3, 4)]
print("(a) sinc^2(m), m=-3..3:", vals, "; derivative:", ders)
ok &= vals == [0, 0, 0, 1, 0, 0, 0] and all(d == 0 for d in ders)

# (b) for any smooth F: (sin^2(pi x) F)'''(0) = 6 pi^2 F'(0); (sin^2(pi x) F)(m) = 0 at integers
F = sp.Function("F")
G = sp.sin(sp.pi * x)**2 * F(x)
g3 = sp.simplify(sp.diff(G, x, 3).subs(x, 0).doit())
print("(b) (sin^2(pi x) F)'''(0) =", g3)
ok &= sp.simplify(g3 - 6 * sp.pi**2 * sp.Subs(sp.diff(F(x), x), x, 0).doit()) == 0

# (c) reference waves: value, first and third derivatives at 0
R = sp.cos(6 * sp.pi * x) + sp.cos(8 * sp.pi * x) + sp.sin(10 * sp.pi * x)
r1, r3 = sp.diff(R, x).subs(x, 0), sp.diff(R, x, 3).subs(x, 0)
print("(c) reference waves at 0: R(0) =", R.subs(x, 0), " R'(0) =", r1, " R'''(0) =", r3)
ok &= sp.simplify(r3 + (10 * sp.pi)**3) == 0
print("    hence q_a'''(0) = -(10 pi)^3 for every a (using F_a'(0) = 0 from (a))")

# (d) Fourier content: sin^2(pi x) = (1 - cos 2 pi x)/2 (frequencies 0, +-1); R has frequencies +-3, +-4, +-5
d = sp.simplify(sp.sin(sp.pi * x)**2 - (1 - sp.cos(2 * sp.pi * x)) / 2) == 0
print("(d) sin^2(pi x) = (1 - cos 2 pi x)/2:", d)
ok &= d
Rexp = sp.expand(R.rewrite(sp.exp))
freq = lambda term: sp.simplify(term.as_independent(x)[1].args[0] / (2 * sp.pi * sp.I * x))
freqs = sorted({freq(term) for term in Rexp.args})
print("    frequencies of reference waves (cycles per unit x):", freqs)
ok &= freqs == [-5, -4, -3, 3, 4, 5]

# (e) all reference waves and sin^2(pi x) are 1-periodic, so shifting the bits translates q_a
per = all(sp.simplify(e.subs(x, x + 1) - e) == 0 for e in [R, sp.sin(sp.pi * x)**2])
print("(e) 1-periodicity of reference waves and sin^2(pi x):", per)
ok &= per

# (f) Fourier coefficients at +3, +4, +5 of the reference waves composed with x -> eta x + d
dd = sp.Symbol("d", real=True)
for eta in (1, -1):
    Rc = sp.expand((sp.cos(6 * sp.pi * (eta * x + dd)) + sp.cos(8 * sp.pi * (eta * x + dd))
                    + sp.sin(10 * sp.pi * (eta * x + dd))).rewrite(sp.exp))
    co = {}
    for k in (3, 4, 5):
        co[k] = sp.simplify(sum(term.as_independent(x)[0] for term in Rc.args
                                if freq(term) == k))
    print(f"(f) eta={eta:+d}: coefficients of e^(2 pi i k x), k=3,4,5:", co)
    # with d an integer the +5 coefficient is eta/(2i)
    c5 = sp.simplify(co[5].subs(dd, 0))
    ok &= sp.simplify(c5 - eta / (2 * sp.I)) == 0
    ok &= sp.simplify(co[3] - sp.exp(6 * sp.pi * sp.I * eta * dd) / 2) == 0
    ok &= sp.simplify(co[4] - sp.exp(8 * sp.pi * sp.I * eta * dd) / 2) == 0

# (g) partition of unity sum_n sinc^2(x - n) = 1 (proved by Parseval); numerical spot check
import math
def s2(u):
    return 1.0 if u == 0 else (math.sin(math.pi * u) / (math.pi * u))**2
worst = 0.0
for x0 in (0.1, 0.37, 0.5, 2.9):
    tot = sum(s2(x0 - m) for m in range(-200000, 200001))
    worst = max(worst, abs(tot - 1))
print("(g) max |sum_{|n|<=2e5} sinc^2(x-n) - 1| at 4 sample points:", f"{worst:.2e}", "(tail bound ~ 2/(pi^2 * 2e5) = 1.0e-06)")
ok &= worst < 2e-6

# (h) Gronwall constant: int_0^inf (1 + r) e^{-2r} dr = 3/4
r = sp.Symbol("r", positive=True)
gi = sp.integrate((1 + r) * sp.exp(-2 * r), (r, 0, sp.oo))
print("(h) int_0^oo (1+r) e^{-2r} dr =", gi)
ok &= gi == sp.Rational(3, 4)
print("PASS" if ok else "FAIL")
