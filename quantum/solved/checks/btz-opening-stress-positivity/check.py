"""Numerical checks for btz-opening-stress-positivity.md (runs in well under a minute on one core).

Conventions (see the document): kernels of a dimension-D boundary operator on non-rotating BTZ (r+ = 1),
images unfolded, angular mode n,
  K_n(a) = (sin pi D / pi) P_n(a),   S_n(a) = (Q_n(a) + cos pi D P_n(a)) / pi,   G_n(tau) = K_n(cosh tau),
  P_n(a) = int_0^A cos(n th) (a - cosh th)^-D dth,  Q_n(a) = int_A^inf cos(n th) (cosh th - a)^-D dth,  a = cosh A.
Smearings at a horizon point U:  f = chi e^-t K_n'(a_t),  g = chi e^-t S_n'(a_t),  a_t = U e^-t.
Order-mu^2 coefficient:  e1 = noise + ret,  noise = (1/2pi) int |fhat|^2 Hhat,  ret = 2 int int_{t>s} f(t) G(t-s) g(s).
"""
import time
import numpy as np
from functools import lru_cache
from numpy.polynomial.legendre import leggauss as _leggauss
leggauss = lru_cache(maxsize=None)(_leggauss)
from scipy.special import loggamma, j0, j1, digamma
from scipy.integrate import quad

T0 = time.time()
NQ_P, NQ_Q = 400, 3000
xP, wP = leggauss(NQ_P); vP = (xP + 1) / 2; wP = wP / 2


def kernels(A, D, nmax):
    """Return arrays P[n, i], Q[n, i] for n = 0..nmax at footprints A[i] > 0 (a = cosh A)."""
    A = np.atleast_1d(A).astype(float); p = 1 / (1 - D)
    # P: theta = A (1 - v^p), u = A - theta = A v^p
    u = A[:, None] * vP[None, :] ** p
    th = A[:, None] - u
    base = A[:, None] ** (1 - D) * p * (u / (2 * np.sinh(u / 2) + (u == 0))) ** D * np.sinh(A[:, None] - u / 2) ** (-D)
    base = np.where(u == 0, A[:, None] ** (1 - D) * p * np.sinh(A[:, None]) ** (-D), base) * wP[None, :]
    # Q: theta = A + y, y = v^p, v in [0, vmax]
    ymax = 44.0 / D; vmax = ymax ** (1 - D)
    xQ, wQ = leggauss(600 + 250 * nmax); v = (xQ + 1) / 2 * vmax; wq = wQ / 2 * vmax
    y = v ** p
    l2s = np.where(y < 1e-4, np.log(y) + y * y / 24, y / 2 + np.log1p(-np.exp(-np.maximum(y, 1e-4))))  # log(2 sinh(y/2))
    lyf = D * (np.log(y) - l2s)                               # log (y / 2 sinh(y/2))^D
    ls = (A[:, None] + y[None, :] / 2) + np.log1p(-np.exp(-2 * A[:, None] - y[None, :])) - np.log(2)  # log sinh(A+y/2)
    qb = p * np.exp(lyf[None, :] - D * ls) * wq[None, :]
    thQ = A[:, None] + y[None, :]
    P = np.array([(np.cos(n * th) * base).sum(1) for n in range(nmax + 1)])
    Q = np.array([(np.cos(n * thQ) * qb).sum(1) for n in range(nmax + 1)])
    return P, Q


def KS(a, D, nmax, A=None):
    s, c = np.sin(np.pi * D), np.cos(np.pi * D)
    A = np.arccosh(np.atleast_1d(a).astype(float)) if A is None else np.atleast_1d(A)
    parts = [kernels(A[i:i + 400], D, nmax) for i in range(0, len(A), 400)]
    P = np.concatenate([p[0] for p in parts], 1); Q = np.concatenate([p[1] for p in parts], 1)
    return s / np.pi * P, (Q + c * P) / np.pi


def KS_prime(a, D, nmax, h=1e-6):
    """d/da of K_n and S_n by a central difference in A."""
    A = np.arccosh(a); hA = h * np.maximum(A, 1e-3)
    Kp, Sp = KS(None, D, nmax, A=A + hA); Km, Sm = KS(None, D, nmax, A=A - hA)
    den = 2 * hA * np.sinh(A)
    return (Kp - Km) / den, (Sp - Sm) / den


def Ghat(w, n, D):
    s = np.sin(np.pi * D)
    C = np.pi * 2 ** (D - 2) / (s * np.exp(2 * loggamma(D).real))
    zp, zm = D / 2 - 1j * (w + n) / 2, D / 2 - 1j * (w - n) / 2
    return C * np.exp(loggamma(zp) + loggamma(zm) - loggamma(1 - np.conj(zp)) - loggamma(1 - np.conj(zm)))


def Hhat(w, n, D):
    return 2 / np.tanh(np.pi * w) * Ghat(w, n, D).imag


def bump(t, w, c=0.0):
    x = (t - c + w / 2) / w; out = np.zeros_like(t); m = (x > 0) & (x < 1)
    out[m] = np.exp(4 - 1 / (x[m] * (1 - x[m]))); return out


def e1_modes(U, D, nmax, w=2 * np.log(2), c=0.0, Nt=700, Om=250.0, dw=0.04, chi=None, t0=None, t1=None):
    """Order-mu^2 even coefficient (noise, ret, bound-part) per mode n = 0..nmax at horizon point U."""
    if chi is None:
        t0, t1 = c - w / 2, c + w / 2
        chi = lambda t: bump(t, w, c)
    t = np.linspace(t0, t1, Nt + 2)[1:-1]; dt = t[1] - t[0]
    a = U * np.exp(-t); assert a.min() > 1, "U not post-switch"
    Kp, Sp = KS_prime(a, D, nmax)
    om = np.arange(dw / 2, Om, dw)
    E = np.exp(1j * np.outer(om, t)) * dt
    out = []
    for n in range(nmax + 1):
        f = chi(t) * np.exp(-t) * Kp[n]; g = chi(t) * np.exp(-t) * Sp[n]
        fh, gh = E @ f, E @ g
        G, H = Ghat(om, n, D), Hhat(om, n, D)
        noise = 2 / (2 * np.pi) * np.sum(np.abs(fh) ** 2 * H) * dw
        ret = 2 * 2 / (2 * np.pi) * np.sum((np.conj(fh) * G * gh).real) * dw
        brk = 2 / (2 * np.pi) * np.sum(np.abs(fh) ** 2 * (H + 2 / np.tan(np.pi * D) * G.real)) * dw
        out.append((noise, ret, brk))
    return np.array(out)


def report(name, ok, detail):
    print("%-62s %s  %s  [%.0fs]" % (name, "PASS" if ok else "FAIL", detail, time.time() - T0))


# ---------------------------------------------------------------- 1. closed-form Fourier kernels
xg, wg = leggauss(2500); X = 70 ** 0.25
xs = (xg + 1) / 2 * X; tau = xs ** 4; wt = wg / 2 * X * 4 * xs ** 3          # tau = x^4 removes the tau -> 0 singularity
for D, nlist in ((0.5, (0, 1, 3)), (0.6, (0,)), (2 / 3, (0,)), (0.4, (0,))):
    Kt, St = KS(None, D, max(nlist), A=tau)
    errs = []
    for n in nlist:
        for wv in (0.3, 1.3, 2.5):
            gq = np.sum(Kt[n] * np.exp(1j * wv * tau) * wt)
            hq = 2 * np.sum(St[n] * np.cos(wv * tau) * wt)
            errs += [abs(gq - Ghat(wv, n, D)) / abs(Ghat(wv, n, D)), abs(hq - Hhat(wv, n, D)) / abs(Hhat(wv, n, D))]
    report("Ghat_n, Hhat_n = 2 coth Im Ghat vs quadrature, D=%.4f, n=%s" % (D, nlist), max(errs) < 1e-6, "max rel err %.1e" % max(errs))

# ---------------------------------------------------------------- 2. right KMS (Lemma 2), sign included, D = 1/2, n = 0
S0_spacelike = lambda a0: quad(lambda th: (np.cosh(th) - a0) ** -0.5, 0, np.inf)[0] / np.pi
xs2, ws2 = leggauss(4000); sg = 27.5 + 62.5 * xs2; ap = 1 + np.exp(sg); jac = 62.5 * ws2 * np.exp(sg)   # a' = 1 + e^s, s in [-35, 90]
K0p_grid = KS_prime(ap, 0.5, 0)[0][0]
for a0 in (0.2, 0.6, 0.9):
    lhs = a0 * (S0_spacelike(a0 * (1 + 1e-6)) - S0_spacelike(a0 * (1 - 1e-6))) / (2e-6 * a0)
    integ = np.sum((ap + a0) / (ap - a0) * K0p_grid * jac)
    rhs = ((1 + a0) / (1 - a0) / np.sqrt(2) + integ) / (2 * np.pi)
    report("right KMS  a0 S0'(a0) = (1/2pi)[delta + PV coth * K0'], a0=%.1f" % a0, abs(lhs - rhs) < 1e-6 * abs(lhs),
           "lhs %.10f rhs %.10f" % (lhs, rhs))

# ---------------------------------------------------------------- 3. D = 1/2: mode 0 and the full angular sum at U* = 11.616
Ustar = 11.616
m = e1_modes(Ustar, 0.5, 14)
e = m[:, 0] + m[:, 1]
full = e[0] + 2 * e[1:].sum()
report("D=1/2 mode 0 at U*=%.3f (source value +7.801e-5)" % Ustar, e[0] > 0 and abs(e[0] - 7.801e-5) < 1e-3 * 7.801e-5, "%.4e" % e[0])
print("    modes 1..7: " + " ".join("%.3e" % x for x in e[1:8]) + " ; |mode 14| = %.1e" % abs(e[14]))
report("D=1/2 full sum mode0 + 2 sum_{1..14} at U* (source -1.774e-4)", full < 0, "%.4e  (MEASURED, not a proof)" % full)
mlo = e1_modes(Ustar, 0.5, 0, Om=125.0, dw=0.08)
report("   Fourier-grid convergence of mode 0 (Om 125->250, dw .08->.04)", abs(mlo[0][:2].sum() - e[0]) < 1e-6 * e[0],
       "rel change %.1e" % (abs(mlo[0][:2].sum() - e[0]) / e[0]))
# sign theorem pieces at D = 1/2 on a U grid: noise >= 0, ret > 0 (single-sign switch)
ok = True
for U in (2.01, 3.0, 11.616, 50.0, 300.0):
    r = e1_modes(U, 0.5, 0)[0]
    ok &= (r[0] > 0) and (r[1] > 0)
report("D=1/2 mode 0: noise>0 and return>0 at U=2.01..300", ok, "")

# ---------------------------------------------------------------- 4. Delta edge, mode 0
for D in (0.55, 0.6, 2 / 3):
    worst = np.inf; okb = True
    for U in (2.05, 4.0, 20.0, 1e3, 1e5):
        for w in (0.3, 2 * np.log(2)):
            c = 0.0 if w > 1 else 0.5
            if U * np.exp(-(c + w / 2)) <= 1: continue
            noise, ret, brk = e1_modes(U, D, 0, w=w, c=c)[0]
            okb &= (noise + ret > brk) and (brk >= 0)
            worst = min(worst, (noise + ret) / brk)
    report("D=%.4f: e1 > bracket bound >= 0 (bumps, U=2..1e5)" % D, okb, "min e1/bound %.4f" % worst)
for D, U, w in ((0.4, 1.6, 0.9), (0.4, 2.5, 0.9), (0.9, 40.0, 2 * np.log(2))):
    noise, ret, _ = e1_modes(U, D, 0, w=w)[0]
    report("D=%.2f, w=%.3f, U=%.1f: e1 < 0 (MEASURED example)" % (D, w, U), noise + ret < 0,
           "noise %.3e return %.3e" % (noise, ret))

# late-time limit (proof of necessity): flat switch chi_W = e^{-D t} psi(t/W) at D = 0.7
D = 0.7; W = 40.0
psi = lambda x: bump(x, 2.0)
chiW = lambda t: np.exp(-D * t) * psi(t / W)
for lnU in (60.0, 120.0):
    U = np.exp(lnU)
    noise, ret, _ = e1_modes(U, D, 0, chi=chiW, t0=-W, t1=W, Nt=1500, Om=6.0, dw=0.002)[0]
    report("D=0.7 flat W=40, ln U=%.0f: e1 < 0 (late-time necessity)" % lnU, noise + ret < 0,
           "return/noise %.4f; flat-switch limit c/(1+c) = %.4f" % (ret / noise, np.cos(np.pi * D) / (1 + np.cos(np.pi * D))))

# ---------------------------------------------------------------- 5. large-a asymptotics used in the necessity proof
for D in (0.6, 0.7, 0.75):
    a = np.array([1e6, 1e9]); Kp, Sp = KS_prime(a, D, 0); s = np.sin(np.pi * D)
    Pp = Kp[0] * np.pi / s; Qp = (np.pi * Sp[0] - np.cos(np.pi * D) * Pp)
    rP = Pp / (-D * a ** (-D - 1) * np.log(a)); rQ = Qp / (-np.pi * D / s * a ** (-D - 1))
    print("    D=%.2f  P'(a)/(-D a^-(D+1) ln a) = %s   Q'(a)/(-(pi D/s) a^-(D+1)) = %s"
          % (D, np.array2string(rP, precision=4), np.array2string(rQ, precision=6)))

# ---------------------------------------------------------------- 6. Bessel footprint (D = 1/2)
Ag = np.linspace(1e-3, 2.5, 250)
w0 = Ag / (2 * np.sinh(Ag / 2)); wA = np.sqrt(Ag / np.sinh(Ag))
k = np.arange(2, 30)[:, None]
from math import factorial
fac = np.array([float(factorial(2 * kk)) for kk in range(2, 30)])[:, None]
Dfun = 2 * (k * (k - 1) * Ag[None, :] ** (2 * k - 3) / fac).sum(0)
worstV = worstD = 0.0
for n in (1, 2, 3, 5, 8, 13):
    K, _ = KS(np.cosh(Ag), 0.5, n); Kp, _ = KS_prime(np.cosh(Ag), 0.5, n)
    errV = np.abs(K[n] - w0 / np.sqrt(2) * j0(n * Ag)); bV = (w0 - wA) / np.sqrt(2)
    dKdA = Kp[n] * np.sinh(Ag)
    errD = np.abs(dKdA + n * w0 / np.sqrt(2) * j1(n * Ag)); bD = np.sqrt(2) / np.pi * n * (w0 - wA) + Dfun / np.sqrt(2)
    worstV = max(worstV, (errV / bV).max()); worstD = max(worstD, (errD / bD).max())
report("Bessel bounds V and D hold (n<=13, A<=2.5)", worstV <= 1 and worstD <= 1, "max err/bound V %.3f D %.3f" % (worstV, worstD))
Af = np.linspace(1e-4, 4.5, 200001)   # grid step 2.2e-5
w0f = Af / (2 * np.sinh(Af / 2)); wAf = np.sqrt(Af / np.sinh(Af))
Dff = 2 * sum(kk * (kk - 1) * Af ** (2 * kk - 3) / factorial(2 * kk) for kk in range(2, 40))
print("    n  cert x_J  cert x_G  meas x_J  meas x_S   (x = n A; cert = sign of the Theorem V/D bound on a 2e5-point grid)")
rows = {}
for n in range(1, 9):
    lj = n * w0f / np.sqrt(2) * j1(n * Af) - (np.sqrt(2) / np.pi * n * (w0f - wAf) + Dff / np.sqrt(2))
    lg = w0f * j0(n * Af) - (w0f - wAf)
    xJ = n * Af[np.argmax(lj <= 0)]; xG = n * Af[np.argmax(lg <= 0)]
    Am = np.linspace(0.005, 4.2 / n, 400)
    Kp, Sp = KS_prime(np.cosh(Am), 0.5, n)
    def first_change(idx, k):
        i = int(np.argmax((Kp if k == 0 else Sp)[n] >= 0)); lo, hi = Am[i - 1], Am[i]
        for _ in range(16):                                   # bisection on the exact kernel
            mid = (lo + hi) / 2; v = KS_prime(np.array([np.cosh(mid)]), 0.5, n)[k][n][0]
            lo, hi = (mid, hi) if v < 0 else (lo, mid)
        return n * (lo + hi) / 2
    mJ = first_change(None, 0); mS = first_change(None, 1)
    rows[n] = (xJ, xG, mJ, mS)
    print("    %d  %.4f    %.4f    %.4f    %.4f" % (n, xJ, xG, mJ, mS))
for N in (1, 2, 4, 8):
    AN = min(min(rows[n][0], rows[n][3]) / n for n in rows if n <= N)
    tauG = min(rows[n][1] / n for n in rows if n <= N)
    print("    N=%d  A_N=%.3f  tau_G=%.3f  widest switch w < %.3f" % (N, AN, tauG, min(tauG, np.log(np.cosh(AN)))))
print("time %.1f s" % (time.time() - T0))
