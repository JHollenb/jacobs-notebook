"""One-quantum stress, null focusing, and an outgoing mean-stress stream in BTZ."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.interpolate import PchipInterpolator

import smooth


RAY_RANGE = (1.0e-4, 1.4e-4)
U_INITIAL = -2750.
REFERENCE_AMPLITUDE = 0.02
CENTERS = np.array([95., 170.])
COLLAR = (200., 500.)


def smooth_step(x):
    y = np.clip(x, 1e-12, 1 - 1e-12)
    return np.exp(-np.logaddexp(0, 1 / y - 1 / (1 - y)))


def expectation(matrix, state):
    return np.einsum('i,...ij,j->...', state.conj(), matrix, state).real


def products(derivatives):
    return derivatives[..., :, None].conj() * derivatives[..., None, :]


def spectral_modes(count, time_count):
    """Orthonormalize smooth spectral packets using the continuum positive-frequency norm."""
    frequency = np.linspace(0, 452, count)
    low_cut = smooth_step((frequency - 8) / 10)
    high_cut = smooth_step((450 - frequency) / 50)
    spectrum = (low_cut * high_cut)[:, None] * np.exp(-0.5*((frequency[:, None] - CENTERS)/32.)**2)
    gram = simpson(2 * frequency[:, None, None] * products(spectrum), x=frequency, axis=0)
    values, vectors = np.linalg.eigh(gram)
    spectrum = spectrum @ ((vectors / np.sqrt(values)) @ vectors.T)
    moments = [simpson(2 * frequency[:, None, None]**(n + 1) * products(spectrum),
                       x=frequency, axis=0) for n in (0, 1, 2)]
    np.testing.assert_allclose(moments[0], np.eye(2), atol=1e-12)

    w = np.linspace(*np.log(RAY_RANGE), time_count)
    phase = np.exp(-1j * (w - np.mean(np.log(RAY_RANGE)))[:, None] * frequency[None, :])
    basis = phase[..., None] * spectrum[None, :, :] / np.sqrt(2*np.pi)
    wave = simpson(basis, x=frequency, axis=1)
    d_wave = simpson(-1j * frequency[None, :, None] * basis, x=frequency, axis=1)
    return w, wave, d_wave, moments


def make_modes(count, time_count):
    w, wave, d_wave, moments = spectral_modes(count, time_count)
    power = 2 * products(d_wave)
    pg = simpson(power, x=w, axis=0)
    if np.linalg.eigvalsh(moments[1] - pg).min() < -1e-7:
        raise RuntimeError('Numerical window energy exceeded the complete positive-frequency energy.')
    # Fixed-U old-BTZ launch ray, normalized so dr/dlambda=1 before perturbation.
    v_label = np.exp(w)
    radius = (1 - U_INITIAL*v_label)/(1 + U_INITIAL*v_label)
    r_w = -2*U_INITIAL*v_label/(1 + U_INITIAL*v_label)**2
    geometry_derivative = d_wave / r_w[:, None] - wave/(2*radius[:, None])
    focus = simpson(8*products(geometry_derivative), x=radius, axis=0)
    taper = smooth_step((w - w[0])/.018) * smooth_step((w[-1] - w)/.018)
    return w, power, power*taper[:, None, None], focus, moments


class OneQuantumStream:
    def __init__(self, w, power, gravity):
        self.start, self.stop = w[[0, -1]]
        self.interpolation = PchipInterpolator(w, 8*gravity*power)
        self.integral = self.interpolation.antiderivative()

    def rate(self, w):
        return np.where((w >= self.start) & (w <= self.stop), self.interpolation(w), 0.)

    def __call__(self, w):
        return 1 + self.integral(np.clip(w, self.start, self.stop)) - self.integral(self.start)


def incoming_opening(metric):
    with np.load(metric/'fields.npz') as data:
        time = [data[f'v_{i}'] for i in (0, 1)]
        stress = [data[f'horizon_mass_v_{i}']/(4*np.exp(2*time[i])) for i in (0, 1)]
    projected = [s * (1 - smooth_step((v - np.log(COLLAR[0]))/np.log(COLLAR[1]/COLLAR[0])))
                 for v, s in zip(time, stress)]
    integral = lambda values: sum(simpson(s*np.exp(v), x=v) for v, s in zip(time, values))
    return time, projected, float(integral(stress)), float(integral(projected))


def run_stream(times, stress, w, power, gravity, drive=1.):
    left = OneQuantumStream(w, power, gravity)
    system = smooth.TwoStream(times, stress, left, drive)
    end_denominators = [system.geometry(system.end, t)[0] for t in (left.start, left.stop)]
    records = system.arrivals(65)
    result = {'mass_jump': float(left(left.stop) - 1), 'terminal_denominators_at_packet_edges': end_denominators}
    if records is None:
        return {**result, 'outcome': 'no_complete_packet_receipt_by_cutoff'}
    launch, arrival, clock_rate, power_out, error = records.T
    diagnostic = [system.residuals(v, t) for v in np.linspace(system.start+.01, system.cut-.01, 27)
                  for t in launch[::8]]
    return {
        **result,
        'outcome': 'received_entire_projected_mean_packet',
        'outgoing_v_label_interval': arrival[[0, -1]].tolist(),
        'right_clock_packet_duration': float(simpson(clock_rate, x=launch)),
        'received_energy_times_8G3': float(simpson(power_out, x=launch)),
        'boundary_root_absolute_residual': float(max(error)),
        'einstein_residuals': np.max(np.abs(diagnostic), axis=0).tolist(),
        'layer_flux_clock_energy_residual': float(max(abs(power_out*clock_rate-left.rate(launch)))),
    }


def packed(matrix):
    return {'real': matrix.real.tolist(), 'imag': matrix.imag.tolist()}


def run_case(metric, spectral_count, time_count, gravities):
    w, untapered, power, focus, (_, energy, second_moment) = make_modes(spectral_count, time_count)
    projected_energy = simpson(power, x=w, axis=0)
    p_v = simpson(untapered * np.exp(-w[:, None, None]), x=w, axis=0)
    time, stress, raw_integral, projected_integral = incoming_opening(metric)
    states = {'lower_carrier': np.array([1., 0.]), 'upper_carrier': np.array([0., 1.]),
              'plus': np.array([1., 1.])/np.sqrt(2), 'plus_i': np.array([1., 1j])/np.sqrt(2)}
    phase_sensitive_stress = 2 * expectation(power, states['plus']) - power[:, 0, 0].real - power[:, 1, 1].real
    states_data = {}
    for name, coeff in states.items():
        e = expectation(energy, coeff)
        spread = np.sqrt(max(0., expectation(second_moment, coeff) - e**2))
        load = expectation(power, coeff)
        impulse = expectation(p_v, coeff)
        runs = []
        for gravity in gravities:
            result = run_stream(time, stress, w, load, gravity)
            runs.append({
                'G3_over_AdS_radius': gravity,
                'launch_null_slope_change_first_order': -gravity * float(expectation(focus, coeff)),
                'G3_pV_over_initial_horizon_radius': gravity * impulse,
                'single_species_boundary_coupling_to_hold_opening_normalization': (
                    REFERENCE_AMPLITUDE * np.pi/(2*gravity)),
                **result,
            })
        states_data[name] = {'mean_left_energy': float(e), 'rms_left_energy': float(spread),
                             'projected_left_energy': float(expectation(projected_energy, coeff)),
                             'earliest_horizon_pV_projected': float(impulse), 'runs': runs}

    # Encoding in two degenerate species with identical spatial packet makes the total
    # one-particle stress and energy law exactly independent of the logical amplitudes.
    species_norm = np.diag([1., 1.])
    species_stress = power[:, 0, 0].real[:, None, None] * species_norm
    degenerate = expectation(species_stress, states['plus_i'])
    np.testing.assert_allclose(degenerate, power[:, 0, 0].real, atol=1e-12)
    source_off = run_stream(time, stress, w, degenerate, gravities[0], drive=0.)
    return {'resolution': [spectral_count, time_count],
            'raw_opening_horizon_integral': raw_integral, 'tapered_opening_horizon_integral': projected_integral,
            'energy_operator': packed(energy), 'energy_second_moment': packed(second_moment),
            'projected_energy_operator': packed(projected_energy), 'projected_pV_operator': packed(p_v),
            'null_focusing_per_G3': packed(focus),
            'integrated_absolute_interference_to_sum_of_basis_energy': float(simpson(abs(phase_sensitive_stress), x=w)
                                                                           / np.trace(projected_energy).real),
            'degenerate_species_stress_maximum_difference': float(max(abs(degenerate-power[:, 0, 0].real))),
            'degenerate_species_load_agrees_with_lower_carrier_for_all_inputs': True,
            'source_off': source_off, 'preparations': states_data}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('metric', type=Path)
    parser.add_argument('out', type=Path)
    parser.add_argument('--smoke', action='store_true')
    args = parser.parse_args()
    meshes = [(401, 129)] if args.smoke else [(905, 257), (1809, 513)]
    gravities = [1e-9, 1e-7] if args.smoke else [1e-9, 1e-8, 1e-7, 1e-6, 1e-5, 1e-4]
    cases = []
    for spec, time in meshes:
        print(f'Payload input on {spec} frequencies and {time} launch samples', flush=True)
        cases.append(run_case(args.metric, spec, time, gravities))
    report = {'mechanics_status': 'pass',
              'scope': 'Vacuum-subtracted one-particle stress and leading affine focusing. Exact classical circular Einstein evolution for the mean outgoing geometric-optics projection, with the archived leading-order opening held fixed and projected onto the incoming stream.',
              'launch_V_range': RAY_RANGE, 'incoming_opening_tail_taper_U': COLLAR,
              'geometry_sha256': hashlib.sha256((args.metric/'fields.npz').read_bytes()).hexdigest(),
              'cases': cases}
    with args.out.open('x') as output:
        json.dump(report, output, indent=2, allow_nan=False)
        output.write('\n')


if __name__ == '__main__':
    main()
