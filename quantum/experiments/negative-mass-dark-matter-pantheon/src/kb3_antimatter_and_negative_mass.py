"""Anti-matter and anti-mass follow-ups.

 1. Mixed read and CP: M(x, h) = |x+h|^2 - |x|^2 - |h|^2 + |0|^2 = 2 Re(x conj h). For A = A1 + A2 with weak phases phi_i and
    strong phases delta_i (CP flips phi only): |A|^2 - |Abar|^2 = M(A1, A2) - M(Abar1, Abar2) = -4 a1 a2 sin(phi1-phi2) sin(d1-d2).
 2. Standard Model CP at the electroweak scale: J * prod(mass^2 differences) / T^12 (Shaposhnikov-type estimate), against
    eta = 6.12e-10 (PDG 2024 BBN review, CMB value). J = 3.12e-5 (PDG 2024 CKM review). Quark masses: PDG central values (ASSERTED).
 3. Negative-mass FRW against Pantheon+ (diagonal errors only, z > 0.01, calibrators removed, absolute magnitude
    marginalised analytically). Models: flat LCDM; positive + negative dust with free curvature (net Omega_d may be < 0);
    flat dust + constant negative density (w = -1 forced by conservation); Dirac-Milne coasting. Also the bounce redshift
    where H^2 = 0 for net-negative dust (with radiation Omega_r = 9e-5), against the CMB at z = 1090.
 4. Negative-mass dark matter: Gauss law bound v^2 <= G M_baryon / r for a spherical average.
Usage: python3 -B kb3_antimatter_and_negative_mass.py <path to Pantheon+SH0ES.dat>. Single process, a few seconds.
Writes results/kb3_antimatter_and_negative_mass.json.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import minimize_scalar

OUT = Path(__file__).resolve().parents[1] / "results" / "kb3_antimatter_and_negative_mass.json"
res = {}
rng = np.random.default_rng(109)

# 1. mixed read and CP
M = lambda x, h: abs(x + h) ** 2 - abs(x) ** 2 - abs(h) ** 2
errs = []
for _ in range(1000):
    a1, a2 = rng.uniform(0.1, 2, 2)
    p1, p2, d1, d2 = rng.uniform(-np.pi, np.pi, 4)
    A1, A2 = a1 * np.exp(1j * (p1 + d1)), a2 * np.exp(1j * (p2 + d2))
    B1, B2 = a1 * np.exp(1j * (-p1 + d1)), a2 * np.exp(1j * (-p2 + d2))
    lhs = abs(A1 + A2) ** 2 - abs(B1 + B2) ** 2
    errs.append(max(abs(lhs - (M(A1, A2) - M(B1, B2))), abs(lhs + 4 * a1 * a2 * np.sin(p1 - p2) * np.sin(d1 - d2))))
res["cp_mixed_read"] = {"max_identity_error_1000_draws": float(max(errs)),
                        "single_amplitude_asymmetry": float(abs(a1 * np.exp(1j * (p1 + d1))) ** 2 - abs(a1 * np.exp(1j * (-p1 + d1))) ** 2)}

# 2. SM CP estimate
J = 3.12e-5
mt, mc, mu, mb, ms, md = 172.6, 1.27, 0.00216, 4.18, 0.0935, 0.00470
T = 100.0
num = (mt**2 - mc**2) * (mt**2 - mu**2) * (mc**2 - mu**2) * (mb**2 - ms**2) * (mb**2 - md**2) * (ms**2 - md**2)
dcp = J * num / T ** 12
res["sm_cp_estimate"] = {"J": J, "T_GeV": T, "delta_CP": dcp, "eta_obs": 6.12e-10, "shortfall_orders": float(np.log10(6.12e-10 / dcp))}

# 3. Pantheon+
d = np.genfromtxt(sys.argv[1], names=True, dtype=None, encoding=None)
sel = (d["zHD"] > 0.01) & (d["IS_CALIBRATOR"] == 0)
z, mu_obs, sig = d["zHD"][sel], d["MU_SH0ES"][sel], d["MU_SH0ES_ERR_DIAG"][sel]
o = np.argsort(z); z, mu_obs, sig = z[o], mu_obs[o], sig[o]
w = 1 / sig ** 2
zg = np.concatenate([[0.0], z])


def mu_model(E2):
    """distance modulus up to an additive constant, for E^2(z) = H^2/H0^2 on zg; Omega_k from E2 curvature term."""
    E = np.sqrt(E2)
    chi = cumulative_trapezoid(1 / E, zg, initial=0)[1:]
    return chi


def chi2(E2fun, Ok):
    E2 = E2fun(zg)
    if np.any(E2 <= 0):
        return np.inf
    chi = mu_model(E2)
    if Ok > 1e-12:
        S = np.sinh(np.sqrt(Ok) * chi) / np.sqrt(Ok)
    elif Ok < -1e-12:
        S = np.sin(np.sqrt(-Ok) * chi) / np.sqrt(-Ok)
    else:
        S = chi
    m = 5 * np.log10((1 + z) * S)
    off = np.sum(w * (mu_obs - m)) / np.sum(w)                        # analytic marginalisation of the offset
    return float(np.sum(w * (mu_obs - m - off) ** 2))


fits = {}
r = minimize_scalar(lambda Om: chi2(lambda x: Om * (1 + x) ** 3 + 1 - Om, 0.0), bounds=(0.0, 1.0), method="bounded")
fits["flat_LCDM"] = {"Omega_m": r.x, "chi2": r.fun, "q0": r.x / 2 - (1 - r.x)}
r2 = minimize_scalar(lambda Od: chi2(lambda x: Od * (1 + x) ** 3 + (1 - Od) * (1 + x) ** 2, 1 - Od),
                     bounds=(-3.0, 1.0), method="bounded")
fits["pos_plus_neg_dust_free_curvature"] = {"Omega_d_net": r2.x, "Omega_k": 1 - r2.x, "chi2": r2.fun, "q0": r2.x / 2}
r3 = minimize_scalar(lambda Oc: chi2(lambda x: (1 - Oc) * (1 + x) ** 3 + Oc, 0.0), bounds=(-3.0, 0.0), method="bounded")
fits["flat_dust_plus_constant_negative_density"] = {"Omega_c": r3.x, "Omega_m": 1 - r3.x, "chi2": r3.fun, "q0": (1 - r3.x) / 2 - r3.x}
fits["Dirac_Milne_coasting"] = {"chi2": chi2(lambda x: (1 + x) ** 2, 1.0), "q0": 0.0}
fits["EdS_reference"] = {"chi2": chi2(lambda x: (1 + x) ** 3, 0.0), "q0": 0.5}
for k in fits:
    fits[k]["delta_chi2_vs_LCDM"] = fits[k]["chi2"] - fits["flat_LCDM"]["chi2"]
res["pantheon_plus"] = {"N": int(z.size), "z_max": float(z.max()), "fits": fits,
                        "note": "diagonal errors only (no covariance); offset marginalised; values are for model ranking"}
# bounce redshift for the best net-negative dust fit, with radiation
Od, Or = r2.x, 9.0e-5
if Od < 0:
    zz = np.logspace(-3, 4, 200001)
    E2 = Or * (1 + zz) ** 4 + Od * (1 + zz) ** 3 + (1 - Od - Or) * (1 + zz) ** 2
    zb = zz[np.argmax(E2 <= 0)] if np.any(E2 <= 0) else None
    res["pantheon_plus"]["bounce_redshift_best_net_negative_dust"] = float(zb) if zb is not None else None
# Planck curvature: Omega_k = 0.001 +- 0.002 (Planck 2018, CITED from memory) vs fitted Omega_k
res["pantheon_plus"]["fitted_Omega_k_sigma_from_Planck"] = float((1 - r2.x - 0.001) / 0.002)

# 4. negative-mass dark matter
Gk = 4.30091e-6                       # kpc (km/s)^2 / Msun
Mb = 6e10
res["negative_mass_dm"] = {f"v_max_kms_at_{rk}kpc": float(np.sqrt(Gk * Mb / rk)) for rk in [10, 20, 30]}
res["negative_mass_dm"]["M_enc_needed_for_200kms_at_30kpc_Msun"] = 200 ** 2 * 30 / Gk
json.dump(res, open(OUT, "w"), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
