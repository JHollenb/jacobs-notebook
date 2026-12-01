"""Infer the BTZ pulse stress, compare finite GJW stress, and load the thin-shell solution."""

import argparse
import json
from functools import lru_cache
from pathlib import Path

import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.optimize import brentq


PROBE = Path(__file__).resolve().parent.parent / 'btz-massive-probe/results.json'


def required_stress():
    """Compute 8 pi G T = Einstein(g) - g in unit-radius AdS3."""
    u, v, phi = sp.symbols('U V phi', real=True)
    coords = (u, v, phi)
    f = sp.Function('F')(u)
    q = 1 + u * v
    radius_squared = ((1 - u * v) / q)**2
    c = 4 / q**2
    metric = sp.Matrix([[c * f, -c / 2, 0], [-c / 2, 0, 0], [0, 0, radius_squared]])
    inverse = metric.inv().applyfunc(sp.factor)

    @lru_cache(None)
    def gamma(i, j, k):
        return sp.factor(sum(inverse[i, l] * (
            sp.diff(metric[l, k], coords[j]) + sp.diff(metric[l, j], coords[k])
            - sp.diff(metric[j, k], coords[l])) for l in range(3)) / 2)

    def ricci(i, j):
        return sp.factor(sum(
            sp.diff(gamma(k, i, j), coords[k]) - sp.diff(gamma(k, i, k), coords[j])
            + sum(gamma(k, k, l) * gamma(l, i, j) - gamma(k, j, l) * gamma(l, i, k)
                  for l in range(3)) for k in range(3)))

    curvature = sp.Matrix(3, 3, ricci)
    scalar = sp.factor(sp.trace(inverse * curvature))
    tensor = (curvature - (scalar / 2 + 1) * metric).applyfunc(sp.factor)
    source = u * f.diff(u) + 2 * f
    expected_tuv = 4 * u**2 * f / ((1 - u * v) * q**2)
    expected_tuu = 2 * (q * source - 4 * u**2 * f**2) / ((1 - u * v) * q**2)
    expected_tphi = -u**2 * f * radius_squared
    expected = sp.Matrix([[expected_tuu, expected_tuv, 0], [expected_tuv, 0, 0],
                          [0, 0, expected_tphi]])
    ray = sp.Matrix([1, f, 0])
    null_stress = 2 * source / (1 - (u * v)**2)
    assert (tensor - expected).applyfunc(sp.simplify).is_zero_matrix
    assert sp.simplify((ray.T * metric * ray)[0]) == 0
    assert sp.simplify((ray.T * tensor * ray)[0] - null_stress) == 0
    assert tensor.subs(f, 0).doit().is_zero_matrix
    return {
        'normalization': 'All tensor components below are 8*pi*G_3*T.',
        'T_UU': str(expected_tuu),
        'T_UV': str(expected_tuv),
        'T_VV': '0',
        'T_phi_phi': str(expected_tphi),
        'radial_null_contraction': str(null_stress),
    }


@lru_cache(None)
def quadrature_nodes(order):
    nodes, weights = leggauss(order)
    # x = (1+cos(theta))/2 cancels the endpoint weight 1/sqrt(x(1-x)).
    x = (1 + np.cos(np.pi * (np.arange(order) + 0.5) / order)) / 2
    return nodes, weights, x


def gjw_unit_stress(u, start, stop, order):
    """S/A on V=0 for Delta=1/2, with S=4*pi*G*T_UU and A=2*G*g/pi."""
    if u <= start:
        return 0.0
    nodes, weights, x = quadrature_nodes(order)
    upper = min(u, stop)
    t = (start + upper + (upper - start) * nodes) / 2
    t = t[:, None]
    dx = (u / t - 1) * x
    first = 2 + dx
    second = 1 + u * t + dx
    kernel = x * (1 / first + 3 / second) / (2 * t * np.sqrt(first) * second**1.5)
    positive = (upper - start) / 2 * (weights @ (np.pi * kernel.mean(axis=1)))
    boundary = np.pi / (np.sqrt(2) * (1 + u**2)**1.5) if u <= stop else 0
    return float(positive - boundary)


def finite_pulse(start, stop, amplitude):
    def envelope(u):
        return -amplitude * 2 * u / (1 + u**2)**2

    def expected_source(u):
        if start < u < stop:
            return -2 * amplitude * u * (3 - u**2) / (1 + u**2)**3
        return 0.0

    def integrals(order):
        def profile(u):
            return gjw_unit_stress(u, start, stop, order)

        during = quad(profile, start, stop, epsabs=5e-10)[0]
        tail = quad(lambda t: profile(1 / t) / t**2, 0, 1 / stop, epsabs=5e-10)[0]
        return amplitude * np.array((during, tail))

    during, tail = fine = integrals(96)
    coarse = integrals(48)
    exact_shift = -amplitude * (1 / (1 + start**2) - 1 / (1 + stop**2))

    def integral_until(u, first_moment=False):
        def integrand(t):
            return amplitude * gjw_unit_stress(t, start, stop, 96) * (t if first_moment else 1)

        points = [stop] if start < stop < u else None
        return quad(integrand, start, u, points=points, epsabs=2e-11)[0] if u > start else 0.0

    fit_at_stop = integral_until(stop, first_moment=True) / stop**2
    inward, outward = start * envelope(start), -stop * envelope(stop)
    interior = quad(expected_source, start, stop, epsabs=2e-12)[0]
    return {
        'stress_normalization': 'S = 4*pi*G_3*T_UU on the background horizon to first order.',
        'switch_on': start,
        'switch_off': stop,
        'amplitude': amplitude,
        'prescribed_source_impulse_on': inward,
        'prescribed_source_impulse_off': outward,
        'prescribed_source_interior_integral': interior,
        'prescribed_source_integral': inward + interior + outward,
        'same_target_shift_analytic': exact_shift,
        'gjw_source_integral_during': float(during),
        'gjw_source_integral_after': float(tail),
        'gjw_source_integral_total': float(during + tail),
        'gjw_tail_fraction_of_negative_during_magnitude': float(tail / abs(during)),
        'gjw_integral_error_vs_published_formula': float(during + tail - exact_shift),
        'doubling_quadrature_integral_max_difference': float(np.max(np.abs(fine - coarse))),
        'prescribed_radial_shift_at_switch_off': exact_shift,
        'horizon_matched_radial_shift_at_switch_off': integral_until(stop) - stop * fit_at_stop,
        'horizon_matched_metric_F_at_switch_off': fit_at_stop,
        'exact_prescribed_8piG_radial_null_stress_at_U1_V0': 2 * expected_source(1),
        'horizon_rows': [
            {'U': u, 'prescribed_continuous_S': expected_source(u),
             'gjw_S': amplitude * gjw_unit_stress(u, start, stop, 96)}
            for u in (0.51, 1, 1.8, 1.99999, 2.00001, 2.5, 5, 10, 100)
        ],
    }


def matched_shells(opening, launch_v, receiver_radius):
    """Hirano-Lei-van Leuven equations 3.20-3.22, normalized by initial R and M."""
    gap = opening - launch_v
    if launch_v <= 0 or gap <= 0:
        return {'inside_launch_window': False}

    def radii(beta):
        x = launch_v * beta
        r2 = (1 + x + np.sqrt((1 + x)**2 + 4 * x)) / 2
        mass3 = 1 - gap * beta * (r2 + 1)**2 / r2
        return r2, mass3

    r2_limit = np.sqrt(opening / gap)
    beta_limit = r2_limit * (r2_limit - 1) / (launch_v * (r2_limit + 1))
    root_check = brentq(lambda beta: radii(beta)[1], 0, 2 * beta_limit)
    # The outgoing shell has V_1 = -gap in the unchanged R_1 = 1 patch.
    u_at_receiver = (receiver_radius - 1) / ((receiver_radius + 1) * gap)
    c = -gap   # Choose the scale of V_3 so V_3(a+alpha) = V_1 on the shell.
    rows = []
    for fraction in (0, 0.25, 0.5, 0.9, 1, 1.1):
        beta = fraction * beta_limit
        r2, mass3 = radii(beta)
        row = {'fraction_of_limit': fraction, 'beta': float(beta),
               'M2_over_M0': float(r2**2), 'M3_over_M0': float(mass3)}
        if fraction < 1:
            r3 = np.sqrt(mass3)
            u = np.linspace(0, u_at_receiver, 101)
            u3 = (r3 - 1 + (r3 + 1) * c * u) / (c * (r3 + 1 + (r3 - 1) * c * u))
            radius_1 = (1 - u * c) / (1 + u * c)
            radius_3 = r3 * (1 - u3 * c) / (1 + u3 * c)
            row.update(status='outgoing_shell_reaches_station_on_BTz_branch',
                       shell_matching_max_radius_difference=float(max(abs(radius_1 - radius_3))),
                       receiver_radius_on_shell=float(radius_3[-1]))
        else:
            row['status'] = 'zero_R3_limit' if fraction == 1 else 'outside_positive_BTz_mass_branch'
        rows.append(row)
    return {
        'inside_launch_window': True,
        'negative_shell_alpha': -opening,
        'positive_shell_launch_V': launch_v,
        'outgoing_shell_V1': -gap,
        'station_arrival_U1': float(u_at_receiver),
        'beta_limit': float(beta_limit),
        'independent_root_difference': float(abs(root_check - beta_limit)),
        'beta_limit_times_remaining_coordinate_width': float(beta_limit * gap),
        'rows': rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    bench = json.loads(PROBE.read_text())
    pulse = bench['pulse']
    comparison = finite_pulse(pulse['u_start'], pulse['u_stop'], pulse['amplitude'])
    output = {
        'mechanics_status': 'exact tensor identity and independent quadrature and root checks',
        'instrument_status': 'finite comparison on background horizon at linear order',
        'trend_status': 'equal integrated shift with different profiles, classical null shell load sweep',
        'terminal_status': 'source realization for massive finite pulse remains open',
        'required_stress': required_stress(),
        'finite_profile': comparison,
        'null_shell_payload': matched_shells(-comparison['same_target_shift_analytic'],
                                             bench['launch']['v'], bench['receiver_radius']),
    }
    with args.output.open('x') as handle:
        json.dump(output, handle, indent=2)
        handle.write('\n')
    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
