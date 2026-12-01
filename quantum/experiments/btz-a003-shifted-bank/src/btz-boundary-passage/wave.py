"""Propagate an independent spectator scalar through the known crossing corridor."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

from run import OpticalMetric, light


MASS_SQ = -0.75
RAY_RANGE = (1.0e-4, 1.4e-4)
PULSE_RANGE = (1.05e-4, 1.35e-4)
FREQUENCIES = (95., 170.)
U_INITIAL = -2750.


def metric_panel(metric, time, z):
    phase = int(time > metric.times[0][-1])
    width, ext_f, ext_b, int_f, int_b = metric.phase[phase]
    outer = z <= 1
    if np.any(z <= 0):
        raise RuntimeError('The wave corridor touched the right boundary.')
    arrays = [np.empty_like(z) for _ in range(4)]
    for mask, f, beta, choice in ((outer, ext_f, ext_b, False), (~outer, int_f, int_b, True)):
        if not np.any(mask):
            continue
        scale = float(width(time)) if choice else 1.
        coord = (z[mask]-1)/scale if choice else z[mask]
        if np.any(coord > 1.001):
            raise RuntimeError('The wave corridor left the prepared domain.')
        for target, value in zip(arrays, (f.ev(time, coord), beta.ev(time, coord),
                                           f.ev(time, coord, dy=1)/scale, beta.ev(time, coord, dy=1)/scale)):
            target[mask] = value
    return arrays


def right_geometry(metric, labels, time):
    start, switch = metric.times[0][[0, -1]]
    u0 = np.exp(start)
    initial = np.stack(((1+u0*labels)/(1-u0*labels), np.log(2*u0/(1-u0*labels)**2)))

    def rhs(v, state):
        z, _ = state.reshape(2, -1)
        f, beta, f_z, beta_z = metric_panel(metric, v, z)
        speed = -np.exp(beta)/2
        return np.stack((speed*f, speed*(f_z+f*beta_z))).ravel()

    times = [time[time < switch], time[time >= switch]]
    phases = []
    for lo, hi, sample in ((start, switch, times[0]), (switch, time[-1], times[1])):
        solve = solve_ivp(rhs, (lo, hi), initial.ravel(), method='DOP853', rtol=2e-10, atol=2e-13,
                          max_step=0.06, dense_output=True)
        if not solve.success:
            raise RuntimeError(solve.message)
        phases.append(solve.sol(sample).T.reshape(len(sample), 2, len(labels)))
        initial = solve.y[:, -1].reshape(2, -1)
    z, jacobian = np.moveaxis(np.concatenate(phases), 1, 0)
    beta = np.array([metric_panel(metric, v, r)[1] for v, r in zip(time, z)])
    return 1/z, -np.exp(beta+jacobian)/z**2


def potential(time, labels, r, c):
    sw, se, nw, ne = r[:-1, :-1], r[:-1, 1:], r[1:, :-1], r[1:, 1:]
    radius = (sw+se+nw+ne)/4
    metric = (c[:-1, :-1]+c[:-1, 1:]+c[1:, :-1]+c[1:, 1:])/4
    ds, dt = np.diff(labels)[None, :], np.diff(time)[:, None]
    rd_s, rd_t = (se+ne-sw-nw)/2, (nw+ne-sw-se)/2
    integral = (ne-nw-se+sw)/(2*radius) - rd_s*rd_t/(4*radius**2) + ds*dt*metric*MASS_SQ/2
    return (1+integral/4)/(1-integral/4)


def evolve(time, labels, r, c, initial):
    ratio = potential(time, labels, r, c)
    state = np.zeros((len(time), len(labels), initial.shape[1]), dtype=complex)
    state[0] = initial
    for j in range(1, len(time)):
        for i in range(1, len(labels)):
            state[j, i] = ratio[j-1, i-1]*(state[j-1, i]+state[j, i-1])-state[j-1, i-1]
    return state


def test(metric, radial_nodes, time_nodes):
    labels = np.linspace(*RAY_RANGE, radial_nodes)
    phase = (np.log(labels)-np.log(PULSE_RANGE[0]))/np.log(PULSE_RANGE[1]/PULSE_RANGE[0])
    envelope = np.where((phase > 0) & (phase < 1), np.sin(np.pi*phase)**4, 0.)
    pulse = envelope[:, None]*np.exp(-1j*(np.log(labels[:, None]/np.sqrt(np.prod(PULSE_RANGE))))*FREQUENCIES)
    u0 = np.exp(metric.times[0][0])
    scale = np.sqrt(np.prod(RAY_RANGE))
    x = np.linspace(np.arcsinh(U_INITIAL*scale), np.arcsinh(u0*scale), time_nodes)
    u = np.sinh(x)/scale
    r_left = (1-u[:, None]*labels)/(1+u[:, None]*labels)
    c_left = -2*(np.cosh(x)/scale)[:, None]/(1+u[:, None]*labels)**2
    left = evolve(x, labels, r_left, c_left, pulse)

    boundary = light(metric, RAY_RANGE[1], metric.times[-1][-1], 0)
    end = boundary['right_r2_arrival_clock_label']+0.08
    times = np.linspace(metric.times[0][0], end, time_nodes)
    r_right, c_right = right_geometry(metric, labels, times)
    right = evolve(times, labels, r_right, c_right, left[-1])
    crossing_time, received = [], []
    for i in range(len(labels)):
        r = CubicSpline(times, r_right[:, i])
        time = brentq(lambda v: r(v)-2, end-1, end, xtol=2e-13)
        crossing_time.append(time)
        received.append(CubicSpline(times, right[:, i], axis=0)(time))
    received = np.array(received)
    pre = labels < PULSE_RANGE[0]
    metrics = []
    for i, frequency in enumerate(FREQUENCIES):
        peak = np.argmax(abs(received[:, i]))
        phase = np.unwrap(np.angle(received[:, i]))
        measured = -np.gradient(phase, crossing_time)[peak]
        tied = frequency*np.gradient(np.log(labels), crossing_time)[peak]
        metrics.append({'left_carrier': frequency,
                        'received_over_input_envelope_peak': float(np.max(abs(received[:, i]))/np.max(envelope)),
                        'relative_complex_error_vs_ray_transport': float(np.linalg.norm(received[:, i]-pulse[:, i])
                                                                        / np.linalg.norm(pulse[:, i])),
                        'measured_right_carrier_at_peak': float(measured),
                        'ray_predicted_right_carrier_at_peak': float(tied),
                        'maximum_pre_pulse_absolute_field': float(np.max(abs(received[pre, i])))})
    def complex_arrays(value):
        return {'real': value.real.tolist(), 'imaginary': value.imag.tolist()}
    output = {'scope': 'Independent test scalar. Characteristic launch in the finite left exterior, reception at right r=2.',
              'radial_and_time_nodes': [radial_nodes, time_nodes], 'initial_left_U': U_INITIAL,
              'initial_areal_radius_range': [float(min(r_left[0])), float(max(r_left[0]))],
              'packet_metrics': metrics, 'launch_ray_labels': labels.tolist(),
              'right_station_arrival_clock_labels': crossing_time,
              'input_sqrt_r_field': complex_arrays(pulse), 'received_sqrt_r_field': complex_arrays(received)}
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('metric', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--fine', action='store_true')
    args = parser.parse_args()
    resolution = (301, 721) if args.fine else (151, 361)
    result = test(OpticalMetric(args.metric), *resolution)
    with args.output.open('x') as dest:
        json.dump(result, dest, indent=2)
        dest.write('\n')


if __name__ == '__main__':
    main()
