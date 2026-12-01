"""M1: anti-screening (asymptotic freedom) against the proved strong-coupling gap bound for SU(2) Wilson.

Three curves in lattice units vs beta = 4/g^2:
 (a) Theorem A' bound (PROVED in the corpus, SHARPENED-STRONG-COUPLING.md section 6): m_A'(beta) = ln lambda'(beta),
     lambda' = ((w + sqrt(w^2-4))/2)^2, w = sqrt(1/(beta L*) - 9) - 1, L* = 0.354988, for beta < beta1 = 0.1565.
 (b) leading strong-coupling glueball estimate a m_0++ ~ -4 ln(beta/4) (nonrigorous, one-plaquette excitation).
 (c) two-loop asymptotic-freedom scaling a sqrt(sigma) = (sqrt(sigma)/Lambda_L) f(g^2), f = (b0 g^2)^(-b1/(2 b0^2)) exp(-1/(2 b0 g^2)),
     calibrated at beta = 2.4 to a sqrt(sigma) = 0.266 (Teper), with a m_2++ = 5.5 a sqrt(sigma).
"""
import numpy as np

Lstar, beta1 = 0.354988, 0.1565
N = 2
b0 = 11 * N / (48 * np.pi**2)          # 22/(48 pi^2) for SU(2)
b1 = 34 * N**2 / (3 * (16 * np.pi**2)**2)   # standard two-loop: b1 = 34 N^2/3 /(16 pi^2)^2

def m_Aprime(beta):
    w = np.sqrt(1 / (beta * Lstar) - 9) - 1
    if w <= 2: return 0.0
    lam = ((w + np.sqrt(w * w - 4)) / 2) ** 2
    return np.log(lam)

def f_af(beta):
    g2 = 4 / beta
    return (b0 * g2) ** (-b1 / (2 * b0**2)) * np.exp(-1 / (2 * b0 * g2))

cal = 0.266 / f_af(2.4)     # sqrt(sigma)/Lambda_L in this normalization
print(f"b0 = {b0:.5f}, b1 = {b1:.6f}, sqrt(sigma)/Lambda_L calibrated at beta=2.4: {cal:.2f}")
print("== M1a/M1b: lattice-unit gap curves ==")
print("  beta    | proved m_A'(beta) | strong-coupling -4 ln(beta/4) | AF-extrapolated a sqrt(sigma) | AF a m_2++")
for beta in (1/109, 0.02, 0.05, 0.10, 0.13, 0.15, 0.156, 0.1565):
    ma = m_Aprime(beta) if beta < beta1 else 0.0
    sc = -4 * np.log(beta / 4)
    asig = cal * f_af(beta)
    print(f"  {beta:7.4f} | {ma:17.4f} | {sc:29.3f} | {asig:29.1f} | {5.5*asig:10.1f}")
print(f"M1a: m_A'(1/109) = {m_Aprime(1/109):.4f} (note: 5.5703); m_A'(0.10) = {m_Aprime(0.10):.4f}; m_A' -> 0 at beta1: {m_Aprime(0.15649):.2e}")
print("M1b: the proved bound vanishes at the wall while the strong-coupling estimate there is ~13; the AF curve is > 50 in a sqrt(sigma).")
# intersection check: proved curve vs AF a m_2 curve in (0, beta1)
betas = np.linspace(0.002, 0.1564, 2000)
diff = np.array([m_Aprime(b) - 5.5 * cal * f_af(b) for b in betas])
print(f"     sign changes of (proved - AF a m_2) in (0, beta1): {np.sum(np.diff(np.sign(diff)) != 0)}  (0 = no intersection)")
print()
print("== M1c: where the AF curve crosses the one-tick golden threshold a m_2 = 2 ln phi ==")
thr = 2 * np.log((1 + np.sqrt(5)) / 2)
bs = np.linspace(2.0, 3.0, 20001)
vals = 5.5 * cal * f_af(bs)
bc = bs[np.argmin(abs(vals - thr))]
print(f"  a m_2++ = 5.5 a sqrt(sigma) equals {thr:.4f} at beta = {bc:.3f} (corpus Monte Carlo crossover: between 2.5 and 2.6; LTW puts it at 2.51)")
for b in (2.3, 2.4, 2.5, 2.6):
    print(f"  beta {b}: AF a sqrt(sigma) = {cal*f_af(b):.3f} (Teper: 0.369, 0.266, 0.187, 0.133), a m_2 = {5.5*cal*f_af(b):.3f}")
print()
print("== M1d: the sign of b0 ==")
print("  anti-screening (b0 > 0): a -> 0 needs beta -> infinity, the far end from the proved region beta < 0.1565.")
print("  screening (b0 < 0, e.g. SU(3) with N_f > 16.5): the coupling grows in the UV; a continuum would sit at beta -> 0, inside the proved region, but no such 4D theory is asymptotically safe at weak coupling.")
print("  The stuck margin is the sign of b0: the rigorous tools are strong-coupling tools and the continuum is at weak coupling.")
