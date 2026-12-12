"""Numerical checks of Theorem 6.2 (phase-aligned continuum limit of the golden map).

For odd N, U_N = F_N^dag L_N^{-1} F_N L_N is the finite Weil operator of C = [[2,1],[1,1]] and
U~_N = A_N U_N A_N with A_N = diag((-1)^j). On the centered grid q_j = Delta_N (j - N/2),
Delta_N = sqrt(2 pi hbar / N), the script checks:

1. the exact identity U~_N = F_c^dag M(-1) F_c M(1) used in the proof;
2. Weyl covariance U_N D(v) U_N^dag = D(Cv) (up to phase) in the convention of Section 3;
3. the sampled evolution of the minimum-uncertainty Gaussian against the Fresnel kernel of Section 6.2,
   which converges inside the Ehrenfest window t < t_*(N) = ln N / (2 ln phi^2) and fails beyond it;
4. the interpolation W_N(s) = U~_N^k V_N(r) at fractional times against U(s) on the same Gaussian.

5. no-alignment control: without the carrier A_N (or on the uncentered grid q_j = Delta_N j) the one-step
   finite state does not approach the Fresnel kernel (error near sqrt(2));
6. alternate-grid control: the in-window convergence holds on the odd N = 101, 107, 109, 113 alike (grid-generic);
7. exponential revival: U_109^54 returns the Gaussian exactly (phase-free), while the continuum overlap at the
   same time is sech(54 ln phi^2) ~ 5e-23: fixed-time convergence coexists with finite revival.

No phase is fitted: the finite state is compared with the continuum kernel directly.
"""

import math
import sys

import numpy as np

HBAR = 1.0
PHI = (1 + 5**0.5) / 2
S0 = 2 * math.log(PHI)


def centered_ops(N):
    j = np.arange(N)
    D = math.sqrt(2 * np.pi * HBAR / N)
    q = D * (j - N / 2)
    Fc = np.exp(-1j * np.outer(q, q) / HBAR) / np.sqrt(N)
    M = lambda u: np.exp(1j * u * q * q / (2 * HBAR))
    return q, D, Fc, M


def weil_ops(N):
    j = np.arange(N)
    F = np.exp(-2j * np.pi * np.outer(j, j) / N) / np.sqrt(N)
    Ld = np.exp(2j * np.pi * (((N + 1) // 2 * j * j) % N) / N)
    U = F.conj().T @ np.diag(1 / Ld) @ F @ np.diag(Ld)
    A = (-1.0) ** j
    return U, (A[:, None] * U) * A[None, :]


def weyl(N, qq, mm):
    z = np.arange(N)
    w = np.exp(2j * np.pi / N)
    D = np.zeros((N, N), complex)
    D[(z + qq) % N, z] = w ** ((mm * ((z + qq * ((N + 1) // 2)) % N)) % N)
    return D


def C_t(t):
    c, s = math.cosh(S0 * t), math.sinh(S0 * t) / 5**0.5
    return c + s, 2 * s, c - s  # a_t, b_t, d_t


def U_gauss(t, x):
    """Fresnel kernel of Section 6.2 applied to (pi hbar)^(-1/4) exp(-y^2/(2 hbar)), in closed form."""
    a, b, d = C_t(t)
    pref = np.exp(-1j * np.pi * np.sign(b) / 4) / np.sqrt(2 * np.pi * HBAR * abs(b))
    al = 1 / (2 * HBAR) - 1j * a / (2 * HBAR * b)
    be = -1j * x / (HBAR * b)
    return (pref * (np.pi * HBAR) ** -0.25 * np.sqrt(np.pi / al)
            * np.exp(be**2 / (4 * al)) * np.exp(1j * d * x * x / (2 * HBAR * b)))


def V(r, Fc, M):
    a, b, d = C_t(r)
    th = 5**0.5 * math.tanh(S0 * r / 2)
    x, z = (th - 1) / 2, (th + 1) / 2
    return np.diag(M(x)) @ Fc.conj().T @ np.diag(M(-b)) @ Fc @ np.diag(M(z))


def main():
    checks = []

    def check(name, ok):
        checks.append(bool(ok))
        print(("PASS " if ok else "FAIL ") + name)

    Ns = [51, 101, 201, 401, 801, 1601]
    err = {}
    for N in Ns:
        q, D, Fc, M = centered_ops(N)
        U, Ut = weil_ops(N)
        ident = np.abs(Ut - Fc.conj().T @ np.diag(M(-1)) @ Fc @ np.diag(M(1))).max()
        check(f"N={N}: U~_N = F_c^dag M(-1) F_c M(1) exactly (max diff {ident:.1e})", ident < 1e-11)
        if N <= 201:
            Cm = np.array([[2, 1], [1, 1]])
            cov = 0.0
            for v in [(1, 0), (0, 1)]:
                Cv = Cm @ np.array(v)
                L, R = U @ weyl(N, *v) @ U.conj().T, weyl(N, int(Cv[0]) % N, int(Cv[1]) % N)
                k = np.argmax(abs(R))
                cov = max(cov, np.abs(L - L.flat[k] / R.flat[k] * R).max())
            check(f"N={N}: Weyl covariance of U_N (max diff {cov:.1e})", cov < 1e-10)
        f = np.sqrt(D) * (np.pi * HBAR) ** -0.25 * np.exp(-q * q / (2 * HBAR))
        v = f.copy()
        for t in range(1, 6):
            v = Ut @ v
            err[N, t] = np.linalg.norm(v - np.sqrt(D) * U_gauss(t, q))
        for s in (0.5, 1.5, 2.25):
            k, r = int(math.floor(s)), s - math.floor(s)
            w = V(r, Fc, M) @ f
            for _ in range(k):
                w = Ut @ w
            err[N, s] = np.linalg.norm(w - np.sqrt(D) * U_gauss(s, q))
        tstar = math.log(N) / (2 * math.log(PHI**2))
        print(f"  N={N:5d} t*={tstar:.2f}  sampled Gaussian error: "
              + " ".join(f"t={t}:{err[N, t]:.1e}" for t in [0.5, 1, 1.5, 2, 2.25, 3, 4, 5]))

    q, D, Fc, M = centered_ops(101)
    _, Ut = weil_ops(101)
    check("V_N(0) = I and V_N(1) = U~_N", np.abs(V(0, Fc, M) - np.eye(101)).max() < 1e-11
          and np.abs(V(1, Fc, M) - Ut).max() < 1e-11)
    check("t=1: error below 1e-12 for N >= 201", all(err[N, 1] < 1e-12 for N in Ns if N >= 201))
    check("t=2: error decreasing in N and below 1e-11 at N=1601",
          all(err[a, 2] > err[b, 2] for a, b in zip(Ns, Ns[1:])) and err[1601, 2] < 1e-11)
    check("t=3: error decreasing in N", all(err[a, 3] > err[b, 3] for a, b in zip(Ns, Ns[1:])))
    check("fractional times 0.5, 1.5, 2.25: interpolation error decreasing in N and below 1e-9 at N=1601",
          all(err[a, s] > err[b, s] or err[b, s] < 1e-12 for s in (0.5, 1.5, 2.25) for a, b in zip(Ns, Ns[1:]))
          and all(err[1601, s] < 1e-9 for s in (0.5, 1.5, 2.25)))
    check("beyond the window (t=5 > t* for every N tested) the error stays above 0.5",
          all(err[N, 5] > 0.5 for N in Ns))

    # 5. no-alignment control
    q, D, Fc, M = centered_ops(109)
    U, Ut = weil_ops(109)
    g = lambda x: np.sqrt(D) * (np.pi * HBAR) ** -0.25 * np.exp(-x * x / (2 * HBAR))
    e_noc = np.linalg.norm(U @ g(q) - np.sqrt(D) * U_gauss(1, q))
    qu = D * np.arange(109)
    e_unc = np.linalg.norm(Ut @ g(qu) - np.sqrt(D) * U_gauss(1, qu))
    print(f"  N=109 t=1 error without carrier {e_noc:.3f}, uncentered grid {e_unc:.3f}")
    check("no carrier / uncentered grid: one-step error stays above 1 (aligned error is ~1e-8)",
          e_noc > 1 and e_unc > 1)

    # 6. alternate odd grids
    e1 = {}
    for N in (101, 107, 109, 113):
        q, D, Fc, M = centered_ops(N)
        _, Ut = weil_ops(N)
        v = np.sqrt(D) * (np.pi * HBAR) ** -0.25 * np.exp(-q * q / (2 * HBAR))
        e1[N, 1] = np.linalg.norm(Ut @ v - np.sqrt(D) * U_gauss(1, q))
        e1[N, 2] = np.linalg.norm(Ut @ (Ut @ v) - np.sqrt(D) * U_gauss(2, q))
    print("  in-window errors: " + " ".join(f"N={N}:t=1 {e1[N, 1]:.2e}, t=2 {e1[N, 2]:.2e};" for N in (101, 107, 109, 113)))
    check("N = 101, 107, 109, 113: t=1 error below 1e-7 and decreasing in N, t=2 error below 0.1 and decreasing in N",
          all(e1[N, 1] < 1e-7 for N in (101, 107, 109, 113))
          and all(e1[a, 1] > e1[b, 1] for a, b in zip((101, 107, 109), (107, 109, 113)))
          and all(e1[N, 2] < 0.1 for N in (101, 107, 109, 113))
          and all(e1[a, 2] > e1[b, 2] for a, b in zip((101, 107, 109), (107, 109, 113))))

    # 7. exponential revival at N = 109
    q, D, Fc, M = centered_ops(109)
    _, Ut = weil_ops(109)
    f = np.sqrt(D) * (np.pi * HBAR) ** -0.25 * np.exp(-q * q / (2 * HBAR))
    v = f.copy()
    for _ in range(54):
        v = Ut @ v
    ov = np.vdot(f, v)
    ret = np.linalg.norm(v - ov / abs(ov) * f)
    sech = 1 / math.cosh(54 * S0)
    print(f"  N=109 54-step return (phase-free) {ret:.2e}, |<f|U^54 f>| = {abs(ov):.15f}; continuum sech overlap {sech:.2e}")
    check("N=109: 54 steps return the state to 1e-12 (phase-free) while the continuum overlap is below 1e-20",
          ret < 1e-12 and sech < 1e-20)
    print(f"{sum(checks)}/{len(checks)} checks passed")
    sys.exit(0 if all(checks) else 1)


if __name__ == "__main__":
    main()
