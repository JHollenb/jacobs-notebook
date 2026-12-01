"""Couple a timelike dust ring to a finite, horizon-calibrated BTZ Vaidya flux."""

import argparse
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline


ROOT = Path(__file__).resolve().parent.parent
RADIUS = 2.0
SOURCE = ROOT / 'btz-source-and-payload'
RAPIDITIES = (1.25, 1.5, 2.0, 3.0)
REST_LOADS = (0.0, 0.002, 0.01, 0.03, 0.06, 0.12, 0.25)
V_LIMIT = np.log(100_000.0)


def solve(rhs, start, stop, state, events=(), rtol=3e-10, atol=3e-12):
    result = solve_ivp(rhs, (start, stop), state, events=events, rtol=rtol, atol=atol,
                       method='DOP853', dense_output=True)
    if not result.success:
        raise RuntimeError(result.message)
    return result


def incoming_profile(settings, points):
    """Calibrate dM_R/dv to 4 U**2 S(U) evaluated on the original BTZ horizon."""
    source = runpy.run_path(str(SOURCE / 'run.py'))['gjw_unit_stress']
    u_on, u_off, amplitude = (settings[k] for k in ('switch_on', 'switch_off', 'amplitude'))
    v_on, v_off = np.log([u_on, u_off])

    def make_spline(low, high, at_edge):
        times = np.linspace(low, high, points)
        u = at_edge(np.exp(times))
        samples = [4 * t**2 * amplitude * source(t, u_on, u_off, 96) for t in u]
        return CubicSpline(times, samples)

    def closed_interval(u):
        return np.clip(u, np.nextafter(u_on, np.inf), u_off)

    def right_limit(u):
        return np.maximum(u, np.nextafter(u_off, np.inf))

    return ((v_on, v_off, make_spline(v_on, v_off, closed_interval)),
            (v_off, V_LIMIT, make_spline(v_off, V_LIMIT, right_limit)))


def receiver(v, state):
    return state[0] - RADIUS


def singularity(v, state):
    return state[0]


receiver.terminal = True
receiver.direction = 1
singularity.terminal = True
singularity.direction = -1


def approach(launch_v, eta, mu, u_on):
    """Fix launch radius, ahead-side Kruskal label, and behind-side local rapidity."""
    chi = (RADIUS - 1) / (RADIUS + 1)
    u0 = -chi / launch_v
    base = RADIUS**2 - 1
    behind_lapse = np.sqrt(base + mu**2 * np.sinh(eta)**2) - mu * np.cosh(eta)
    if behind_lapse <= 0:
        raise ValueError('The fixed-radius launcher must be in the behind-side exterior.')
    p0 = -behind_lapse * np.sinh(eta)
    eta_ahead = np.arcsinh(-p0 / np.sqrt(base))
    w0 = np.sqrt(base) / (-u0 * np.exp(eta_ahead))
    mass_behind = RADIUS**2 - behind_lapse**2

    def geometry(u, state):
        v, w, _ = state
        return ((1 + u * v)**2 * w**2 / 4, -2 * v * w / (1 + u * v), w)

    v, w, tau = solve(geometry, u0, u_on, (launch_v, w0, 0)).y[:, -1]
    return (1 - u_on * v) / (1 + u_on * v), u_on * w, tau, mass_behind


def trace(launch_v, eta, mu, profile, scale=1.0, independent=False, tight=False):
    """Evolve the dust ring, incident mass function, and transmitted mass function."""
    r, d, tau, behind_mass = approach(launch_v, eta, mu, np.exp(profile[0][0]))
    initial_behind_mass = behind_mass
    # The independent formulation carries radial velocity and the signed
    # ahead-side normal separately through the incident and transmitted flux.
    f = r**2 - 1
    p = (f - d**2) / (2 * d)
    b = p + d
    state = (r, p, b, tau, 1.0, behind_mass) if independent else (r, d, tau, 1.0, behind_mass)
    constraint_error = 0.0
    exterior_reached = False
    for lower, upper, flux in profile:
        def rhs(v, state):
            mdot = scale * float(flux(v))
            if independent:
                r, p, b, _, mass, _ = state
                d = b - p
                return p*d, -r*d - mdot/(2*d), -mdot/(2*d), d, mdot, mdot*(1 + mu/d)
            r, d, _, mass, _ = state
            return (r*r - mass - d*d)/2, r*d, d, mdot, mdot*(1 + mu/d)

        result = solve(rhs, lower, upper, state, (receiver, singularity),
                       rtol=2e-12 if tight else 3e-10, atol=3e-14 if tight else 3e-12)
        state = result.y[:, -1]
        if independent:
            radii, velocities, normals, clocks, ahead_masses, behind_masses = result.y
            constraint_error = max(constraint_error, float(np.max(np.abs(
                normals**2 - velocities**2 - radii**2 + ahead_masses))))
        else:
            radii, gaps, clocks, ahead_masses, behind_masses = result.y
            normals = (radii**2 - ahead_masses + gaps**2) / (2 * gaps)
        constraint_error = max(constraint_error, float(np.max(np.abs(
            behind_masses - (ahead_masses - 2 * mu * normals - mu**2)))))
        exterior_reached |= bool(np.any(radii**2 > ahead_masses))
        if any(events.size for events in result.t_events):
            break
    outcome = ('received' if result.t_events[0].size else
               'hit_r_zero' if result.t_events[1].size else 'right_censored')
    return {
        'launch_rapidity': eta, 'rest_load_4Gm': mu, 'outcome': outcome,
        'last_advanced_time': float(result.t[-1]), 'last_radius': float(radii[-1]),
        'proper_time': float(clocks[-1]), 'initial_behind_mass': float(initial_behind_mass),
        'final_behind_mass': float(behind_masses[-1]), 'final_ahead_mass': float(ahead_masses[-1]),
        'ever_outside_ahead_apparent_horizon_after_turn_on': exterior_reached,
        'max_junction_residual': constraint_error,
    }


def null_bridge(settings):
    """Check the massive/finite-radius junction against the two-null-shell limit."""
    shock = settings['null_shell_payload']
    a, alpha = shock['positive_shell_launch_V'], shock['negative_shell_alpha']
    reference = shock['rows'][2]
    jump = reference['M2_over_M0'] - 1
    checks = []
    for u in (0.04, 0.01, 0.0025, 0.000625):
        for mu in (0.03, 0.01, 0.003, 0.001):
            radius = (1 - u*a)/(1 + u*a)
            f_before = radius**2 - 1
            b = -(jump + mu**2)/(2*mu)
            p = -np.sqrt(b**2 - f_before)
            d = f_before/(b+p)
            increment = 4*u*alpha
            transmitted = increment*(1 + mu/d)
            after = 1 + jump + transmitted
            dtr_mass = 1 + jump + increment*(f_before-jump)/f_before
            checks.append({'shock_U': u, 'rest_load_4Gm': mu, 'behind_mass_after': float(after),
                           'difference_from_finite_radius_DTR': float(after-dtr_mass),
                           'difference_from_published_horizon_limit': float(after-reference['M3_over_M0'])})
    return {'comparison_mass': reference['M3_over_M0'], 'fixed_incoming_behind_mass_jump': jump,
            'rows': checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    settings = json.loads((SOURCE / 'results.json').read_text())
    launch_v = settings['null_shell_payload']['positive_shell_launch_V']
    core = settings['finite_profile']
    profile = incoming_profile(core, 320)
    refined_profile = incoming_profile(core, 640)
    pilot = {(eta, mu): trace(launch_v, eta, mu, profile) for eta in RAPIDITIES for mu in REST_LOADS}
    refined = {(eta, mu): trace(launch_v, eta, mu, refined_profile, tight=True) for eta, mu in pilot}
    central = [(1.5, 0.0), (1.5, 0.03), (2.0, 0.0), (2.0, 0.06), (3.0, 0.12)]
    independent = {key: trace(launch_v, *key, refined_profile, independent=True, tight=True)
                   for key in central}
    comparison = {
        'outcome_changes_under_refinement': [list(k) for k in pilot if pilot[k]['outcome'] != refined[k]['outcome']],
        'independent_pairs': [{'reference': refined[key], 'alternate': row}
                              for key, row in independent.items()],
        'max_junction_residual': max(row['max_junction_residual'] for row in (*refined.values(), *independent.values())),
    }
    output = {
        'mechanics_status': 'see junction residual, refinement, zero-mass and null-shell comparisons',
        'instrument_status': 'finite Vaidya source calibrated to the unloaded GJW horizon',
        'trend_status': 'see fixed-launch payload sweep',
        'terminal_status': 'coupled classical closure. Loaded quantum stress remains uncomputed.',
        'incident_horizon_calibration': {'launch_v': launch_v, 'source_amplitude': core['amplitude']},
        'rows': list(refined.values()),
        'controls': [trace(launch_v, eta, 0.03, refined_profile, scale=scale, tight=True)
                     | {'source_sign': scale} for eta in (1.5, 2, 3) for scale in (0, -1)],
        'checks': comparison,
        'null_bridge': null_bridge(settings),
    }
    with args.output.open('x') as handle:
        json.dump(output, handle, indent=2)
        handle.write('\n')
    for row in output['rows']:
        print(row['launch_rapidity'], row['rest_load_4Gm'], row['outcome'],
              f"tau={row['proper_time']:.6g}", f"r={row['last_radius']:.6g}")
    print('max junction residual', comparison['max_junction_residual'])


if __name__ == '__main__':
    main()
