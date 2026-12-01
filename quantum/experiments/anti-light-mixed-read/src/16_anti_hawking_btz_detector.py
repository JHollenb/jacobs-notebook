"""M3: anti-Hawking response of a static detector on BTZ (Henderson et al. arXiv:1911.02977 setup), transparent BC.

ell = 1, r_h = sqrt(M).  Static detector at R.  kappa = r_h / sqrt(R^2 - r_h^2), T_KMS = kappa/(2 pi).
Image-sum Wightman along the worldline (proper time s):
  W(s) = (1/(4 pi sqrt2)) sum_n sigma_n^{-1/2},  sigma_n = (R^2/r_h^2) cosh(2 pi n r_h) - 1 - ((R^2-r_h^2)/r_h^2) cosh(kappa s),
with s -> s - i eps.  n = 0 is the AdS-Rindler term, closed form F0(Omega) = (1/2)/(e^{2 pi Omega/kappa} + 1).
Infinite-time response F(Omega) = int ds e^{-i Omega s} W(s).  Weak anti-Hawking: F decreasing in T_KMS on some range.
"""
import numpy as np
from scipy.integrate import quad

def F0_closed(Om, kappa):
    return 0.5 / (np.exp(2 * np.pi * Om / kappa) + 1)

def F0_numeric(Om, kappa):
    # W0(s) = kappa / (8 pi i sinh(kappa (s - i eps)/2)); split 1/sinh(x) = [1/sinh x - 1/x] + 1/x, x = kappa s/2
    reg = lambda s: (1 / np.sinh(kappa * s / 2) - 2 / (kappa * s)) if abs(s) > 1e-8 else 0.0
    # regular part: int e^{-i Om s} reg(s) ds = -i int sin(Om s) reg(s) ds  (reg is odd)
    I_reg = -1j * quad(reg, 0, np.inf, weight='sin', wvar=Om, limit=400)[0] * 2
    # singular part: 2/kappa * int e^{-i Om s}/(s - i eps) ds = 2/kappa * (PV + i pi delta) = 2/kappa * (-i pi sgn(Om) + i pi)
    I_sing = (2 / kappa) * (-1j * np.pi * np.sign(Om) + 1j * np.pi)
    return np.real((kappa / (8 * np.pi * 1j)) * (I_reg + I_sing))

def image_term(Om, R, rh, n):
    A = (R**2 - rh**2) / rh**2
    kappa = rh / np.sqrt(R**2 - rh**2)
    c = (R**2 / rh**2) * np.cosh(2 * np.pi * n * rh) - 1
    s_n = np.arccosh(c / A) / kappa                     # sigma_n = 0 here
    def sig_inv_sqrt(s):
        sg = c - A * np.cosh(kappa * s)
        if sg == 0:
            return 0.0
        if sg > 0:
            return 1 / np.sqrt(sg)
        return -1j * np.sign(s) / np.sqrt(-sg)
    f_re = lambda s: np.real(np.exp(-1j * Om * s) * sig_inv_sqrt(s))
    f_im = lambda s: np.imag(np.exp(-1j * Om * s) * sig_inv_sqrt(s))
    smax = s_n + 60 / kappa
    tot = 0.0
    for a, b in ((-smax, -s_n), (-s_n, s_n), (s_n, smax)):      # endpoint 1/sqrt singularities, handled by QAGS
        tot += quad(f_re, a, b, limit=400)[0] + 1j * quad(f_im, a, b, limit=400)[0]
    return tot / (4 * np.pi * np.sqrt(2))

def response(Om, R, M, nmax):
    rh = np.sqrt(M)
    kappa = rh / np.sqrt(R**2 - rh**2)
    F0 = F0_closed(Om, kappa)
    Fim = 0.0
    for n in range(1, nmax + 1):
        Fim += 2 * np.real(image_term(Om, R, rh, n))   # n and -n are equal
    return F0, Fim, kappa / (2 * np.pi)

Om = 0.1
print("== M3a: n = 0 closed form vs numeric ==")
for kappa in (0.2, 1.0, 5.0):
    print(f"  kappa = {kappa}: closed {F0_closed(Om, kappa):.6f}, numeric {F0_numeric(Om, kappa):.6f}, monotone in T: dF0/dT > 0 everywhere (Fermi function of Omega/T)")

for M, nmax, label in ((1 / 100, 40, "M = 1/100 (Henderson et al. Fig. 2 regime)"), (1.0, 6, "M = 1 (corpus BTZ receiver mass)")):
    rh = np.sqrt(M)
    print(f"== {label}, Omega = {Om}, zeta = 0 ==")
    print("    T_KMS      F0 (AdS-Rindler)   image sum    F total     image/total")
    Ts, Fs = [], []
    for T in np.geomspace(0.01, 1.0, 13):
        kappa = 2 * np.pi * T
        R = np.sqrt(rh**2 + rh**2 / kappa**2)          # kappa = rh/sqrt(R^2 - rh^2)
        F0, Fim, Tchk = response(Om, R, M, nmax)
        Ts.append(T); Fs.append(F0 + Fim)
        print(f"  {T:8.4f}   {F0:16.6f}   {Fim:+10.6f}   {F0+Fim:9.6f}   {abs(Fim)/(F0+Fim):10.3e}")
    Fs = np.array(Fs); dec = np.where(np.diff(Fs) < 0)[0]
    if dec.size:
        print(f"  weak anti-Hawking: F decreases between T = {Ts[dec[0]]:.4f} and T = {Ts[dec[-1]+1]:.4f}  -> PRESENT")
    else:
        print("  F monotone increasing in T_KMS -> no anti-Hawking in this regime")
