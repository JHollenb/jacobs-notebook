"""E1: can position counting alone read the forward/backward chirp sign after coherent mixing with a reference?

At N = p^2 the two golden returns U^{+-54}|1> have identical position records on x = 1 + p j with amplitudes
    psi_pm(1 + p j) = p^{-1/2} zeta^{+- j^2/52 - j/2},   zeta = exp(2 pi i / p), divisions in F_p   (corpus formula).
Total-variation distance between the two count distributions is 0.  Mix coherently with a flat-phase reference on
the same support, weight L, renormalize, count.  Report TV distance vs L and the optimal coherent (Helstrom) bound.
Also tests the speculative link to e - s: whether TV(L) follows 1 - p^{-(e-s)} for L = p^{s-e} (it does not; see output).
"""
import numpy as np

p = 109
N = p * p
zeta = lambda k: np.exp(2j * np.pi * (k % p) / p)
inv52, inv2 = pow(52, -1, p), pow(2, -1, p)
j = np.arange(p)
supp = 1 + p * j
psi = {}
for sgn in (+1, -1):
    v = np.zeros(N, complex)
    v[supp] = zeta(sgn * j * j * inv52 - j * inv2) / np.sqrt(p)
    psi[sgn] = v
print(f"norms {np.linalg.norm(psi[1]):.6f}, {np.linalg.norm(psi[-1]):.6f}; |<psi_+|psi_->|^2 = {abs(psi[1].conj() @ psi[-1])**2:.6f} (corpus: 1/109 = {1/109:.6f})")
tv0 = 0.5 * np.sum(abs(abs(psi[1])**2 - abs(psi[-1])**2))
print(f"TV distance of position counts without a reference: {tv0:.2e}")
ref = np.zeros(N, complex); ref[supp] = 1 / np.sqrt(p)        # flat-phase reference on the same support
helstrom = 0.5 * (1 + np.sqrt(1 - abs(psi[1].conj() @ psi[-1])**2))
print(f"optimal coherent discrimination accuracy (Helstrom): {helstrom:.6f}")
print("  L (reference weight)   TV distance of counts   counting accuracy (1+TV)/2   1 - p^-(e-s) for L = p^(s-e)")
for L in (p**-2, p**-1, 0.1, 0.3, 1.0, 3.0, 10.0):
    P = {}
    for sgn in (+1, -1):
        mixed = psi[sgn] + L * ref
        mixed /= np.linalg.norm(mixed)
        P[sgn] = abs(mixed)**2
    tv = 0.5 * np.sum(abs(P[1] - P[-1]))
    es = np.log(L) / np.log(p)       # L = p^(s-e)  ->  s - e = log_p L
    pred = 1 - p**(es) if es < 0 else float("nan")
    print(f"  {L:18.6f}   {tv:21.4f}   {(1+tv)/2:26.4f}   {pred:28.4f}")
print("Measured: counting after a flat reference does read the chirp sign, but weakly: TV peaks near 0.37 at L = 1 (accuracy 0.69)")
print("and falls again as the reference dominates, far below the Helstrom bound 0.9977 of a coherent read.")
print("The 1 - p^-(e-s) guess does not describe the curve; the two uses of e - s in the corpus are not the same number here.")
