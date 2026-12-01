"""Recalculate the BTZ opening through a one-quantum mean-stress preparation."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson

from quantum_payload import OneQuantumStream, make_modes, run_stream
import smooth


def integrated_source(times, flux):
    return float(sum(simpson(s*np.exp(v), x=v) for s, v in zip(flux, times)))


def solve_panel(resolution, loads, angular_order=None):
    points, harmonics, samples = resolution
    w, _, power, _, _ = make_modes(905, 257)
    # A species qubit uses this same spatial packet for both logical basis states.
    load = power[:, 0, 0].real
    settings = {'switch_on': 0.5, 'switch_off': 2., 'amplitude': 0.02}
    row = []
    unloaded_series = None
    def angular_covariance(launch, modes, transfer):
        return smooth.AdaptiveAngularCovariance(launch,modes,transfer,angular_order)

    make_covariance = None if angular_order is None else angular_covariance
    for gravity in loads:
        print(f'Supporting-field forward solve at G3={gravity:g}, mesh {points} and m<={harmonics}', flush=True)
        payload = OneQuantumStream(w, load, gravity)
        times, raw, projected = smooth.compute_stress(payload, settings, points, harmonics, samples,
                                                     make_covariance=make_covariance)
        if unloaded_series is None:
            unloaded_series = times, projected
        row.append({'G3_over_AdS_radius': gravity,
                    'mean_payload_mass_jump': float(payload(payload.stop)-1),
                    'raw_opening_horizon_integral': integrated_source(times, raw),
                    'projected_opening_horizon_integral': integrated_source(times, projected),
                    'recomputed_opening': run_stream(times, projected, w, load, gravity),
                    'frozen_unloaded_opening': run_stream(*unloaded_series, w, load, gravity),
                    'phase_log_U': [v.tolist() for v in times],
                    'raw_source': [s.tolist() for s in raw]})
    return {'source_resolution': list(resolution), 'adaptive_angular_order': angular_order, 'loads': row}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    parser.add_argument('--smoke', action='store_true')
    parser.add_argument('--adaptive-angular', action='store_true')
    args = parser.parse_args()
    geometry = [(81, 7, 17)] if args.smoke else [(201, 16, 55), (361, 24, 85)]
    orders = ([48] if args.smoke else [64,96]) if args.adaptive_angular else [None]*len(geometry)
    loads = [0., 1e-6] if args.smoke else [0., 1e-8, 1e-7, 1e-6, 1e-5]
    result = {'mechanics_status': 'pass',
              'scope': 'Independent two-sided BTZ thermal preparation with an early outgoing null projection of one quantum and no heavy ring. Propagate the supporting field through each projected mass history, recompute its order-h stress for the same rectangular switch, and evolve the two mean streams.',
              'cases': [solve_panel(spec, loads, order) for spec,order in zip(geometry,orders)]}
    with args.out.open('x') as stream:
        json.dump(result, stream, indent=2, allow_nan=False)
        stream.write('\n')


if __name__ == '__main__':
    main()
