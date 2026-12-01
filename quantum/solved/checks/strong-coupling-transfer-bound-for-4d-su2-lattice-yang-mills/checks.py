"""Float and mpmath checks for the strong-coupling SU(2) note (runs in well under a minute).

1. Closed forms of Theorems A and A'' against a direct root of the time-weighted row sum.
2. The identity T1 = 2(Vperp - Vpar)/(kappa A) = (2/kappa)(I2/I1 - I3/I2) = S2/S1 - S3/S2.
3. The series Phi of Lemma 6 solves Lap Phi = -e^{kappa x1} in the ball with the Neumann datum.
4. The flow identity E_B<grad g, Y> = E_B g - E_S g for g = x1 and g = x1^2, the value of
   E_B Y_1, and q(kappa) = T1 - E_B|Y|^2 at kappa = 0.3, 4/3, 2, together with float samples of
   sup|Y|^2 (evidence only; the proof uses the Arb certificate in arb_certificate_summary.json).
None of these float checks is used as a proof step.
"""
import math

from scipy import optimize, special

# ---------- 1. closed forms
def lam_closed(beta, c_over_beta):
    w = math.sqrt(1 / (c_over_beta * beta) - 9) - 1
    return ((w + math.sqrt(w * w - 4)) / 2) ** 2

def lam_root(beta, c_over_beta):
    c = c_over_beta * beta
    f = lambda l: max(c * (12 + l + 1 / l + 2 * l ** .5 + 2 * l ** -.5), c * (6 + 6 * l ** .5 + 6 * l ** -.5)) - 1
    return optimize.brentq(f, 1 + 1e-12, 1e9)

for name, cb in (("A (c=beta/2)", 0.5), ("A'' (c=beta/4)", 0.25)):
    l1, l2 = lam_closed(1 / 109, cb), lam_root(1 / 109, cb)
    print(f"{name}: lambda(1/109) closed {l1:.6f} root {l2:.6f} gap {math.log(l1):.6f}")
print("lambda''(b) = lambda_A(b/2) at b=0.1:", lam_closed(0.1, 0.25), lam_closed(0.05, 0.5))
phi = (1 + 5 ** .5) / 2
print("golden coupling for A'':", 4 / (15 + 2 * 5 ** .5), "lambda'' there:", lam_closed(4 / (15 + 2 * 5 ** .5), 0.25), phi ** 2)

# ---------- Lemma 2: L < A < kappa/4
ks = [10 ** (e / 50) for e in range(-150, 131)]
Aks = [special.ive(2, k) / special.ive(1, k) for k in ks]
Lks = [(math.sqrt(k * k + 4) - 2) / k for k in ks]
print("Lemma 2 on [1e-3, 400]: min(A-L) > 0:", all(a > l for a, l in zip(Aks, Lks)), " A < kappa/4:", all(a < k / 4 for a, k in zip(Aks, ks)))

# ---------- series objects
def S(m, y, J=40):
    return sum(y ** j / (math.factorial(j) * math.factorial(j + m)) for j in range(J))

def T(n, z, J=40):
    return sum(z ** i / (math.factorial(i + 1) * math.factorial(i + n + 2)) for i in range(J))

def Tt(n, z, J=40):
    return sum((n + 2 + 2 * i) * z ** i / (math.factorial(i + 1) * math.factorial(i + n + 2)) for i in range(J))

def U(n, t):
    return special.eval_chebyu(n, t)

def dU(n, t):
    # derivative of U_n: ((n+1) T_{n+1} - t U_n) / (t^2 - 1), use recurrence instead for stability
    u = [1.0, 2 * t]; d = [0.0, 2.0]
    for k in range(1, n):
        u.append(2 * t * u[k] - u[k - 1]); d.append(2 * u[k] + 2 * t * d[k] - d[k - 1])
    return d[n]

NMAX = 24

def flow(kap):
    y = kap * kap / 4
    a = S(2, y) / (2 * S(1, y))
    D = {n: Tt(n, y) / 4 - a * S(n + 1, y) for n in range(1, NMAX + 1)}
    def drPhi(r, t):
        z = y * r * r
        s = -r * Tt(0, z) / 4
        for n in range(1, NMAX + 1):
            s += (n + 1) * (kap / 2) ** n * U(n, t) * (D[n] * r ** (n - 1) - r ** (n + 1) * Tt(n, z) / 4)
        return s
    def dtPhi_over_r(r, t):
        z = y * r * r
        s = 0.0
        for n in range(1, NMAX + 1):
            s += (n + 1) * (kap / 2) ** n * dU(n, t) * (D[n] * r ** (n - 1) / n - r ** (n + 1) * T(n, z) / 4)
        return s
    def Phi(r, t):
        z = y * r * r
        s = -r * r * T(0, z) / 4
        for n in range(1, NMAX + 1):
            s += (n + 1) * (kap / 2) ** n * U(n, t) * (D[n] * r ** n / n - r ** (n + 2) * T(n, z) / 4)
        return s
    return a, drPhi, dtPhi_over_r, Phi

# ---------- 2. T1 identity
for kap in (0.3, 4 / 3, 2.0):
    A = special.iv(2, kap) / special.iv(1, kap)
    Vperp = A / kap; Vpar = 1 - A * A - 3 * A / kap
    y = kap * kap / 4
    print(f"kappa={kap:.4f}: T1 three ways {2*(Vperp-Vpar)/(kap*A):.12f} "
          f"{2/kap*(A - special.iv(3,kap)/special.iv(2,kap)):.12f} {S(2,y)/S(1,y)-S(3,y)/S(2,y):.12f}; A/kappa={Vperp:.12f} S2/(2S1)={S(2,y)/(2*S(1,y)):.12f}")

# ---------- 3. boundary and PDE residuals
for kap in (4 / 3, 2.0):
    a, drPhi, dtPhi_over_r, Phi = flow(kap)
    bres = max(abs(drPhi(1.0, t) + a * math.exp(kap * t)) for t in (-0.9, -0.3, 0.0, 0.5, 0.99))
    print(f"kappa={kap:.4f}: max |d_r Phi + (A/kappa) e^(kappa t)| on r=1: {bres:.2e}")

def lap_residual(kap, pts, h=1e-3):
    a, drPhi, dtPhi_over_r, Phi = flow(kap)
    def f(x):
        r = math.sqrt(sum(v * v for v in x)); return Phi(r, x[0] / r)
    out = 0.0
    for x in pts:
        lap = 0.0
        for i in range(4):
            xp = list(x); xm = list(x); xp[i] += h; xm[i] -= h
            lap += (f(xp) - 2 * f(x) + f(xm)) / h ** 2
        out = max(out, abs(lap + math.exp(kap * x[0])))
    return out
for kap in (4 / 3, 2.0):
    print(f"kappa={kap:.4f}: max |Lap Phi + e^(kappa x1)| at 3 interior points (FD h=1e-3): "
          f"{lap_residual(kap, [(0.3,0.2,-0.1,0.4),(-0.5,0.1,0.3,-0.2),(0.6,-0.3,0.2,0.1)]):.1e}")

# ---------- 4. flow identity and q
import numpy as np
RG, RW = np.polynomial.legendre.leggauss(40); RG = (RG + 1) / 2; RW = RW / 2          # r in (0,1)
M = 60; TG = np.cos(np.arange(1, M + 1) * np.pi / (M + 1))                         # Gauss-Chebyshev 2nd kind
TW = np.pi / (M + 1) * np.sin(np.arange(1, M + 1) * np.pi / (M + 1)) ** 2  # includes the weight sqrt(1-t^2)

def ball_avg(fun, kap):
    # E_B over the unit ball of R^4 with weight e^{kappa x1}; zonal integrand fun(r, t); dx ~ r^3 sqrt(1-t^2) dr dt
    num = den = 0.0
    for r, wr in zip(RG, RW):
        for t, wt in zip(TG, TW):
            w = wr * wt * r ** 3 * math.exp(kap * r * t)
            num += fun(r, t) * w; den += w
    return num / den

def sphere_avg(fun, kap):
    w = [wt * math.exp(kap * t) for t, wt in zip(TG, TW)]
    return sum(fun(t) * wi for t, wi in zip(TG, w)) / sum(w)

for kap in (0.3, 4 / 3, 2.0):
    a, drPhi, dtPhi_over_r, Phi = flow(kap)
    A = special.iv(2, kap) / special.iv(1, kap)
    Vperp = A / kap; Vpar = 1 - A * A - 3 * A / kap
    T1 = 2 * (Vperp - Vpar) / (kap * A)
    # Y = e^{-kappa x1} grad Phi; components along e1 and the radial/angular frame
    Y1 = lambda r, t: math.exp(-kap * r * t) * (t * drPhi(r, t) + (1 - t * t) * dtPhi_over_r(r, t))
    Y2 = lambda r, t: math.exp(-2 * kap * r * t) * (drPhi(r, t) ** 2 + (1 - t * t) * dtPhi_over_r(r, t) ** 2)
    lhs1 = ball_avg(Y1, kap); rhs1 = ball_avg(lambda r, t: r * t, kap) - A
    lhs2 = ball_avg(lambda r, t: 2 * r * t * Y1(r, t), kap)
    rhs2 = ball_avg(lambda r, t: (r * t) ** 2, kap) - sphere_avg(lambda t: t * t, kap)
    EY2 = ball_avg(Y2, kap)
    supY2 = max(Y2(r, t) for r in [i / 40 for i in range(41)] for t in [-1 + j / 40 for j in range(81)])
    print(f"kappa={kap:.4f}: E_B Y1 {lhs1:.10f} vs E_B x1 - A {rhs1:.10f} vs -(Vperp-Vpar)/A {-(Vperp-Vpar)/A:.10f}")
    print(f"   g=x1^2: E_B<grad g,Y> {lhs2:.10f} vs E_B g - E_S g {rhs2:.10f}")
    print(f"   T1 {T1:.6f}  E_B|Y|^2 {EY2:.6f}  q {T1-EY2:.6f}  float grid sup|Y|^2 {supY2:.6f}")
