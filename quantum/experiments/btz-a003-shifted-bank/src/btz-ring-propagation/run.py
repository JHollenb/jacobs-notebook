"""Trace null clocks and finite scalar packets across a moving BTZ dust ring."""

import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.integrate import solve_ivp


ROOT = Path(__file__).resolve().parent.parent
RING_SOURCE = ROOT / 'btz-finite-flux-shell/run.py'
SOURCE_DATA = ROOT / 'btz-source-and-payload/results.json'
V_END = 1.10
RAY_RANGE = (0.88, 1.12)
ETA = 1.5
LOADS = (0.0, 0.06)
MASS_SQ = -0.75
PACKETS = ((-0.54, 0.19, 8), (-0.54, 0.19, 32), (0.22, 0.94, 8), (0.22, 0.94, 32))


def integrate(rhs, start, stop, state, event=None):
    solution = solve_ivp(rhs, (start, stop), state, events=event, dense_output=True,
                         method='DOP853', rtol=2e-12, atol=4e-14)
    if not solution.success:
        raise RuntimeError(solution.message)
    return solution


def shell_history(ring, launch, mu, profile):
    start = profile[0][0]
    radius, d, age, _ = ring['approach'](launch, ETA, mu, np.exp(start))
    state = (radius, d, age, 1.0, start)
    phases = []
    for low, high, incident in profile:
        high = min(high, V_END)

        def rhs(v, y):
            r, d, _, m, _ = y
            return (r*r-m-d*d)/2, r*d, d, float(incident(v)), d/(d+mu)

        result = integrate(rhs, low, high, state)
        state = result.y[:, -1]
        phases.append((high, result.sol))

    def shell(v):
        sol = phases[0][1] if v <= phases[0][0] else phases[1][1]
        r, d, tau, right, left_clock = sol(v)
        normal = (r*r-right+d*d)/(2*d)
        left = right-2*mu*normal-mu*mu
        return r, d, tau, right, left, left_clock

    return shell


def outgoing_grid(time, labels, shell, mu):
    """At a crossing, match the areal radius and the continuous double-null metric."""
    radii = np.empty((len(time), len(labels)))
    cross_metric = np.empty_like(radii)
    behind_mask = np.empty(radii.shape, dtype=bool)
    continuity_errors = []

    def rate(v, state, behind):
        r, jacobian = state
        _, d, _, mr, ml, _ = shell(v)
        a = d/(d+mu) if behind else 1
        return a*(r*r-(ml if behind else mr))/2, a*r*jacobian

    def crossing(v, state):
        return state[0]-shell(v)[0]

    crossing.terminal = True
    crossing.direction = 1
    for i, label in enumerate(labels):
        behind = label < shell(time[0])[0]
        initial = integrate(lambda v, y: rate(v, y, behind), time[0], time[-1],
                            (label, 1), crossing if behind else None)
        crosses = behind and initial.t_events[0].size > 0
        before = time < initial.t[-1] if crosses else np.ones(len(time), dtype=bool)
        first = initial.sol(time[before])
        scale = np.array([shell(v)[1]/(shell(v)[1]+mu) for v in time[before]]) if behind else 1
        radii[before, i], cross_metric[before, i] = first[0], scale*first[1]
        behind_mask[before, i] = behind
        if crosses:
            v = initial.t[-1]
            r, jacobian = initial.y[:, -1]
            rs, d, _, mr, ml, _ = shell(v)
            boost = d/(d+mu)
            next_jacobian = boost*jacobian
            final = integrate(lambda v, y: rate(v, y, False), v, time[-1], (r, next_jacobian))
            radii[~before, i], cross_metric[~before, i] = final.sol(time[~before])
            behind_mask[~before, i] = False
            p_times_d = (rs*rs-mr-d*d)/2
            relative_left = boost*(rs*rs-ml)/2-p_times_d
            relative_right = (rs*rs-mr)/2-p_times_d
            continuity_errors.append(abs(relative_right/relative_left-boost))
    if np.min(radii) <= 0 or np.any(np.diff(radii, axis=1) <= 0) or not np.isfinite(radii).all():
        raise RuntimeError('The characteristic diamond must stay regular and ordered.')
    return radii, cross_metric, behind_mask, continuity_errors


def boundary_drive(time):
    values = []
    for start, stop, frequency in PACKETS:
        phase = (time-start)/(stop-start)
        envelope = np.where((phase > 0) & (phase < 1), np.sin(np.pi*phase)**4, 0)
        values.append(envelope*np.exp(-1j*frequency*(time-(start+stop)/2)))
    return np.stack(values, axis=-1)


def field_evolution(time, labels, r, c, drive, method, *, mass_sq=MASS_SQ):
    """Advance the reduced Klein–Gordon equation on the characteristic diamond."""
    nv, nu = r.shape
    psi = np.zeros((nv, nu, drive.shape[1]), dtype=complex)
    psi[:, -1] = drive if method == 'flux' else drive*np.sqrt(r[:, -1, None])
    area = (time[1]-time[0])*(labels[1]-labels[0])
    sw, se, nw, ne = r[:-1, :-1], r[:-1, 1:], r[1:, :-1], r[1:, 1:]
    center = (sw+se+nw+ne)/4
    metric = (c[:-1, :-1]+c[:-1, 1:]+c[1:, :-1]+c[1:, 1:])/4
    if method == 'flux':
        west, east, south, north = (sw+nw)/2, (se+ne)/2, (sw+se)/2, (nw+ne)/2
        src = area*metric*center*mass_sq/4
        # Use east, south and southeast data to evolve inward in u at each v step.
        top_right = east+north-src
        bottom_right = -east-south-src
        bottom_left = west+south-src
        top_left = -west-north-src
        for j in range(1, nv):
            k = j-1
            for i in range(nu-2, -1, -1):
                psi[j, i] = -(top_right[k, i]*psi[j, i+1]+bottom_right[k, i]*psi[k, i+1]
                              +bottom_left[k, i]*psi[k, i])/top_left[k, i]
        return psi

    rdu = (se+ne-sw-nw)/2
    rdv = (nw+ne-sw-se)/2
    # The corner difference integrates r_uv, including the thin-shell contribution.
    potential = ((ne-nw-se+sw)/(2*center) - rdu*rdv/(4*center**2)
                 + area*metric*mass_sq/2)/4
    for j in range(1, nv):
        k = j-1
        for i in range(nu-2, -1, -1):
            q = potential[k, i]
            psi[j, i] = ((1-q)*(psi[j, i+1]+psi[k, i])-(1+q)*psi[k, i+1])/(1+q)
    return psi/np.sqrt(r[..., None])


def relative_error(left, right):
    return float(np.linalg.norm(left-right)/np.linalg.norm(left))


def packet_metrics(time, radii, behind, shell, mu, drive, field):
    output = []
    area_prediction = drive*np.sqrt(radii[:, -1, None]/radii[:, 0, None])
    clocks = np.array([shell(v)[-1] for v in time])
    for k, (start, stop, frequency) in enumerate(PACKETS):
        active = (time > start) & (time < stop)
        assert np.all(behind[active, 0]) and not np.any(behind[active, -1])
        left = field[:, 0, k]
        go = area_prediction[:, k]
        mask = (time >= start) & (time <= stop)
        peak = int(np.argmax(np.where(mask, np.abs(left), -np.inf)))
        instantaneous = -np.gradient(np.unwrap(np.angle(left)), clocks)[peak]
        d = shell(time[peak])[1]
        output.append({
            'injection_v': [start, stop], 'input_carrier': frequency,
            'peak_sample_v': float(time[peak]), 'receiver_clock_label_at_peak': float(clocks[peak]),
            'field_peak_over_area_prediction_peak': float(np.abs(left[peak])/max(np.abs(go))),
            'measured_frequency_in_behind_advanced_clock': float(instantaneous),
            'geometric_frequency_in_behind_advanced_clock': float(frequency*(1+mu/d)),
            'relative_complex_deviation_from_area_transport': relative_error(left[mask], go[mask]),
            'pre_pulse_max': float(max(np.abs(left[time < start]))),
        })
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    ring = runpy.run_path(str(RING_SOURCE))
    settings = json.loads(SOURCE_DATA.read_text())
    launch = settings['null_shell_payload']['positive_shell_launch_V']
    profile = ring['incoming_profile'](settings['finite_profile'], 640)
    time = np.linspace(profile[0][0], V_END, 321)
    labels = np.linspace(*RAY_RANGE, 321)
    data = {'advanced_time': time, 'initial_radius_labels': labels}
    reports = []
    for mu in LOADS:
        shell = shell_history(ring, launch, mu, profile)
        radii, metric, behind, errors = outgoing_grid(time, labels, shell, mu)
        drive = boundary_drive(time)
        flux = field_evolution(time, labels, radii, metric, drive, 'flux')
        transformed = field_evolution(time, labels, radii, metric, drive, 'transformed')
        coarse = field_evolution(time[::2], labels[::2], radii[::2, ::2], metric[::2, ::2],
                                 drive[::2], 'flux')
        states = np.array([shell(v) for v in time])
        report = {
            'rest_load_4Gm': mu, 'crossing_rays': len(errors),
            'max_crossing_jacobian_ratio_residual': float(max(errors, default=0)),
            'ingoing_clock_frequency_ratio_at_switch_on': float(1+mu/states[0, 1]),
            'ingoing_clock_frequency_ratio_at_switch_off': float(1+mu/shell(profile[0][1])[1]),
            'clock_ratio_min': float(min(1+mu/states[:, 1])),
            'clock_ratio_max': float(max(1+mu/states[:, 1])),
            'field_update_agreement': [relative_error(flux[:, 0, k],transformed[:,0,k])
                                       for k in range(len(PACKETS))],
            'coarse_to_fine_flux_difference': [relative_error(flux[::2,0,k],coarse[:,0,k])
                                               for k in range(len(PACKETS))],
            'packets': packet_metrics(time,radii,behind,shell,mu,drive,flux),
        }
        prefix = f'load_{mu:g}'
        data.update({f'{prefix}_shell': states, f'{prefix}_rays': radii,
                     f'{prefix}_wave_received': flux[:,0], f'{prefix}_independent_wave_received': transformed[:,0]})
        reports.append(report)
    output = {
        'scope': 'Characteristic data on a finite BTZ dust-ring diamond. Classical free scalar response.',
        'mechanics_status': 'see null junction and resolution comparisons',
        'instrument_status': 'ingoing clock map plus finite-radius characteristic scalar transport',
        'trend_status': 'see loaded and zero-load waveforms',
        'terminal_status': 'the global AdS boundary propagator and loaded Wightman state remain open',
        'initial_ray_radius_interval': list(RAY_RANGE), 'grid_size': [len(time),len(labels)], 'mass_squared': MASS_SQ,
        'reports': reports,
    }
    args.output.mkdir(parents=True, exist_ok=False)
    (args.output/'summary.json').write_text(json.dumps(output,indent=2)+'\n')
    np.savez_compressed(args.output/'waveforms.npz', drive=drive, **data)
    print(json.dumps(output,indent=2))


if __name__ == '__main__':
    main()
