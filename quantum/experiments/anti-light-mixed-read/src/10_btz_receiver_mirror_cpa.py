"""P2: compact receiver as a thin absorber, with and without a reflecting collar (Salisbury-screen / critical coupling).

Thin resistive sheet with normalized admittance Y: amplitude r = -Y/(2+Y), t = 2/(2+Y) (so single-pass absorption
A = 1 - |r|^2 - |t|^2 = 4Y/(2+Y)^2).  Perfect mirror (reflection -1) at distance L behind the sheet.
Total reflection by the Fabry-Perot sum; absorbed = 1 - |R_tot|^2.  Scan kL.  Capacity 2p-1 for the flagged erasure channel.
"""
import numpy as np
from scipy.optimize import brentq

def sheet(Y):
    return -Y / (2 + Y), 2 / (2 + Y)

def absorbed_with_mirror(Y, kL):
    r, t = sheet(Y)
    rm = -1.0
    ph = np.exp(2j * kL)
    R_tot = r + t * t * rm * ph / (1 - r * rm * ph)      # sheet is symmetric: back-side reflection = r
    return 1 - abs(R_tot) ** 2

A_target = 0.010183
Y = brentq(lambda y: 4 * y / (2 + y) ** 2 - A_target, 1e-6, 1.0)
r, t = sheet(Y)
A_single = 1 - abs(r) ** 2 - abs(t) ** 2
print(f"sheet admittance Y = {Y:.6f}: single-pass absorption A = {A_single:.6f} (target {A_target})")
kL = np.linspace(0, 2 * np.pi, 2001)
ab = absorbed_with_mirror(Y, kL)
print(f"P2a: without mirror, absorbed = A = {A_single:.6f} for all L")
print(f"P2b: with mirror, absorbed in [{ab.min():.6f}, {ab.max():.6f}], max at kL = {kL[ab.argmax()]:.4f} rad; period pi: {abs(ab[0]-ab[1000]):.1e}")
print(f"     predicted 4A/(1+A)^2 = {4*A_single/(1+A_single)**2:.6f}; exact antinode formula 4Y/(1+Y)^2 = {4*Y/(1+Y)**2:.6f}; ratio max/A = {ab.max()/A_single:.3f}")
print("P2c: critical coupling scan")
for A1 in (0.1, 0.3, 4/9, 0.5):
    Yc = brentq(lambda y: 4 * y / (2 + y) ** 2 - A1, 1e-6, 2.0)
    mx = absorbed_with_mirror(Yc, kL).max()
    print(f"  single-pass A = {A1:.4f} (Y = {Yc:.4f}) -> max absorbed with mirror = {mx:.6f}")
print("  Perfect absorption needs Y = 1, i.e. single-pass A = 4/9 = 0.4444, not 0.5; a thin sheet cannot exceed A = 0.5 (Y = 2) single pass.")
print("P2d: flagged erasure capacity Q = max(0, 2p - 1)")
for p in (0.010183, ab.max(), 0.3994, 0.5599, 0.6087):
    print(f"  receipt p = {p:.4f}: Q = {max(0.0, 2*p-1):.4f} qubits per use")
print("The mirror raises receipt by about 4x in the thin-absorber limit; capacity stays zero below 50% receipt.")
print("Dictionary: CPA condition = incoming field in the time-reverse of the detector's emission mode = the corpus's mode-matched read.")
