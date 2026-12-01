"""P3: Kerr scalar superradiance and the impossibility of phase-controlled absorption on a diagonal S-matrix.

Massless scalar on Kerr (M=1), mode e^{-i w t + i m phi} S(theta) R(r).  Angular eigenvalue A from the matrix of
L^2 - a^2 w^2 cos^2(theta) in the Y_lm basis.  Radial: d/dr(Delta R') + (K^2/Delta - lambda) R = 0,
K = (r^2+a^2) w - a m, lambda = A + a^2 w^2 - 2 a m w.  Ingoing at the horizon; at large r
R ~ (A_in e^{-i w r*} + A_out e^{i w r*})/r.  Exact Wronskian: |A_in|^2 - |A_out|^2 = K_+/w with K_+ = (r+^2+a^2)(w - m Omega_H).
Sum |A_in|^2 + |A_out|^2 from r^2(|R|^2 + |R'|^2/w^2)/2 at large r.  Z = |A_out|^2/|A_in|^2 - 1.
"""
import numpy as np
from scipy.integrate import solve_ivp

M, a = 1.0, 0.9
rp = M + np.sqrt(M**2 - a**2); rm = M - np.sqrt(M**2 - a**2)
OmH = a / (rp**2 + a**2)

def angular_eig(l, m, aw, Lmax=12):
    ls = np.arange(abs(m), abs(m) + Lmax)
    C = np.zeros((Lmax, Lmax))
    for i, L in enumerate(ls):
        if i + 1 < Lmax:
            Lp = L + 1
            C[i, i+1] = C[i+1, i] = np.sqrt(((Lp**2 - m**2) / ((2*Lp - 1) * (2*Lp + 1))))
    H = np.diag(ls * (ls + 1.0)) - aw**2 * (C @ C)
    w = np.linalg.eigvalsh(H)
    return w[l - abs(m)]

def amplification(w, l, m, r_far=None):
    A = angular_eig(l, m, a * w)
    lam = A + a**2 * w**2 - 2 * a * m * w
    Kp = (rp**2 + a**2) * (w - m * OmH)
    sigma = Kp / (rp - rm)
    x0 = 1e-6
    r0 = rp + x0
    R0 = x0 ** (-1j * sigma); dR0 = -1j * sigma * x0 ** (-1j * sigma - 1)
    def rhs(r, y):
        R, P = y[0] + 1j * y[1], y[2] + 1j * y[3]          # P = Delta R'
        D = r**2 - 2*M*r + a**2
        K = (r**2 + a**2) * w - a * m
        dR = P / D
        dP = -(K**2 / D - lam) * R
        return [dR.real, dR.imag, dP.real, dP.imag]
    D0 = r0**2 - 2*M*r0 + a**2
    y0 = [R0.real, R0.imag, (D0*dR0).real, (D0*dR0).imag]
    rf = r_far or 900.0 / w
    sol = solve_ivp(rhs, (r0, rf), y0, method="DOP853", rtol=1e-10, atol=1e-14)
    r = sol.t[-1]; R = sol.y[0, -1] + 1j * sol.y[1, -1]; P = sol.y[2, -1] + 1j * sol.y[3, -1]
    D = r**2 - 2*M*r + a**2
    dR = P / D
    # leading asymptotics with the 1/r prefactor removed: f = rR ~ A_in e^{-iwr*} + A_out e^{iwr*}, f' ~ iw(...)
    f = r * R; fp = R + r * dR
    drsdr = (r**2 + a**2) / D
    S = (abs(f)**2 + abs(fp / (w * drsdr))**2) / 2          # |A_in|^2 + |A_out|^2 up to O(1/(w r))
    Dw = Kp / w                                             # |A_in|^2 - |A_out|^2, exact
    Ain2, Aout2 = (S + Dw) / 2, (S - Dw) / 2
    return Aout2 / Ain2 - 1, Dw, S

print(f"Kerr a = {a}M: r+ = {rp:.4f}, Omega_H = {OmH:.4f}, superradiant threshold m*Omega_H = {OmH:.4f} for m = 1")
print("== P3a/P3b: l = m = 1 ==")
print("    w/M^-1      Z = |A_out|^2/|A_in|^2 - 1    sign(w - m Omega_H)")
ws = np.array([0.05, 0.10, 0.15, 0.20, 0.25, 0.28, 0.30, 0.3130, 0.33, 0.36, 0.40, 0.50])
Zs = []
for w in ws:
    Z, Dw, S = amplification(w, 1, 1)
    Zs.append(Z)
    print(f"  {w:8.4f}   {Z:+.6e}   {np.sign(w - OmH):+.0f}")
Zs = np.array(Zs)
imax = Zs.argmax()
print(f"max Z = {Zs[imax]:.4e} at w = {ws[imax]} ; Z changes sign between w = {ws[np.where(Zs>0)[0][-1]]} and {ws[np.where(Zs<0)[0][0]]} (threshold {OmH:.4f})")
print("== P3c: m = -1 (counter-rotating) ==")
for w in (0.10, 0.25, 0.40):
    Z, *_ = amplification(w, 1, -1)
    print(f"  w = {w:.2f}: Z = {Z:+.6e}")
print("== P3d: phase sweep between m=+1 and m=-1 components of equal incident flux ==")
Zp, *_ = amplification(0.25, 1, 1); Zm, *_ = amplification(0.25, 1, -1)
tot = []
for phi in np.linspace(0, 2*np.pi, 13):
    c1, c2 = 1/np.sqrt(2), np.exp(1j*phi)/np.sqrt(2)
    out = abs(c1)**2 * (1 + Zp) + abs(c2)**2 * (1 + Zm)        # orthogonal channels: no cross term
    tot.append(out)
tot = np.array(tot)
print(f"  outgoing/incoming flux over the phase sweep: mean {tot.mean():.8f}, spread {tot.max()-tot.min():.1e}")
print("The hole's S-matrix is diagonal in (l,m,w): there is no second coherent port, so no relative phase controls absorption.")
print("Coherent perfect absorption needs a zero eigenvalue of a multi-port S; a Kerr hole supplies 1x1 blocks with |R|^2 = 1 + Z.")
