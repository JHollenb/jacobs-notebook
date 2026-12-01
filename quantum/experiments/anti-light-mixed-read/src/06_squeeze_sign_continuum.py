"""Continuum version: squeezed vacuum S(r)|0> vs anti-squeezed S(-r)|0>.

Photon counting (quadratic record) cannot tell r from -r: identical number distributions.
A quarter-turn phase shift exp(i pi n/2) maps one to the other (sign flip of a degree-2 object = rotation by pi/2).
Mixing with a coherent displacement beta (the linear reference at another scale) recovers sign(r) through
the number variance: Var(n) = |beta|^2 e^{-2r} + 2 sinh^2 r cosh^2 r for real beta and real r.
Golden squeeze s0 = 2 ln(phi): vacuum overlap |<0|S(s0)|0>|^2 = sech(s0) = 2/3 (continuum analogue of the return tick).
"""
import numpy as np
from scipy.linalg import expm

M = 80
n = np.arange(M)
a = np.diag(np.sqrt(n[1:]), 1)
ad = a.conj().T
vac = np.zeros(M, complex); vac[0] = 1

def S(r):
    return expm(0.5 * r * (a @ a - ad @ ad))       # S(r) = exp(r/2 (a^2 - a^dag^2)), real r

def Disp(beta):
    return expm(beta * ad - np.conj(beta) * a)

r = 2 * np.log((1 + np.sqrt(5)) / 2)                 # golden squeeze s0 = 2 ln phi
psi_p, psi_m = S(r) @ vac, S(-r) @ vac
Pp, Pm = abs(psi_p)**2, abs(psi_m)**2
print(f"golden squeeze s0 = {r:.6f}; truncation leakage {1-Pp.sum():.1e}")
print(f"number distributions of S(+s0)|0> and S(-s0)|0> identical: {np.allclose(Pp, Pm, atol=1e-12)}; P(0)={Pp[0]:.5f}, P(2)={Pp[2]:.5f}, P(odd)={Pp[1::2].sum():.1e}")
print(f"|<0|S(s0)|0>|^2 = {abs(vac @ psi_p)**2:.6f};  sech(s0) = {1/np.cosh(r):.6f};  2/3 = {2/3:.6f}")
rot = np.diag(np.exp(1j * np.pi / 2 * n))            # quarter-turn phase shift
ov = abs(psi_m.conj() @ rot @ psi_p)**2
print(f"|<S(-s0)0| e^{{i pi n/2}} |S(+s0)0>|^2 = {ov:.6f}  (quarter turn = sign flip of the squeeze)")
half = np.diag(np.exp(1j * np.pi * n))               # half-turn = parity
print(f"parity on S(+s0)|0>: eigenvalue {np.real(psi_p.conj() @ half @ psi_p):+.6f} (even state; the half-turn is invisible, the quarter-turn flips the sign)")
print()
print("mixed read: displace by real beta, then count photons")
print(" beta   Var(n) for +s0   Var(n) for -s0   predicted |b|^2 e^{-2s0}+2sh^2ch^2   predicted |b|^2 e^{+2s0}+2sh^2ch^2")
sh, ch = np.sinh(r), np.cosh(r)
for beta in (0.0, 0.5, 1.0, 2.0):
    out = []
    for psi in (psi_p, psi_m):
        phi = Disp(beta) @ psi
        P = abs(phi)**2
        mean = (P * n).sum(); var = (P * n * n).sum() - mean**2
        out.append(var)
    print(f"{beta:5.1f}   {out[0]:14.4f}   {out[1]:14.4f}   {beta**2*np.exp(-2*r)+2*sh**2*ch**2:28.4f}   {beta**2*np.exp(2*r)+2*sh**2*ch**2:28.4f}")
print("The mean photon number |beta|^2 + sinh^2 r is the same for both signs; the sign appears in the cross term with the reference.")
