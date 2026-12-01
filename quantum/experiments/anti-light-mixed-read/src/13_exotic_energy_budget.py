"""P5: can any anti-light state pay the exotic-energy bill of a throat?

Requirement (Morris-Thorne flare-out, order of magnitude): integrated negative null energy per unit area at a throat of
radius r0 of order 1/(8 pi G r0) (c = 1), i.e. energy density ~ -1/(8 pi G r0^2) over a layer of thickness ~ r0.
Supply (Ford-Roman quantum inequality, massless scalar, 4D, hbar = c = 1): sampled energy density >= -3/(32 pi^2 tau^4)
for sampling time tau; the layer must persist for a light-crossing time tau ~ r0.  Ratio = (3/(32 pi^2 r0^4)) / (1/(8 pi G r0^2))
= 3 G / (4 pi r0^2) = (3/(4 pi)) (l_P/r0)^2.
Our definition's anti-light has nonnegative energy by axiom: supply 0.
"""
import numpy as np
lP = 1.616e-35   # m
print("throat radius r0   available/required (Ford-Roman squeezed-vacuum ceiling)   anti-light (definition) supply")
for r0 in (1.0, 1e-3, 1e-10, 1e-15, 1e-30):
    ratio = 3 / (4 * np.pi) * (lP / r0) ** 2
    print(f"{r0:14.0e} m   {ratio:14.2e}   0")
# the handle model's neck: areal radius 2T in its units; show the same ratio as a function of T/l_P
print("The corpus handle has neck areal radius 2T (new-connection.json); for any T >> l_P the ratio is (3/16 pi)(l_P/T)^2 << 1.")
print("Verdict: anti-light carries no negative energy (0 of the bill); quantum-inequality negative energy is short by (l_P/r0)^2.")
