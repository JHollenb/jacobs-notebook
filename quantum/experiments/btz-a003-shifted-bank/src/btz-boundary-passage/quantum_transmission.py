"""Quantize the finite BTZ characteristic corridor and read a dual-rail qubit."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal

from run import OpticalMetric, light
from wave import FREQUENCIES, PULSE_RANGE, RAY_RANGE, U_INITIAL, potential, right_geometry


def adjoint_evolve(ratio, top):
    """Evolve detector solutions backward with zero data on the last-label edge."""
    rows, cols = ratio.shape
    state = np.zeros((rows + 1, cols + 1, top.shape[1]), dtype=complex)
    state[-1] = top
    for j in range(rows - 1, -1, -1):
        for i in range(cols - 1, -1, -1):
            state[j, i] = ratio[j, i] * (state[j + 1, i] + state[j, i + 1]) - state[j + 1, i + 1]
    return state[0], state[:, 0]


def forward_edges(ratio, bottom, west):
    rows, cols = ratio.shape
    state = np.zeros((rows + 1, cols + 1, bottom.shape[1]), dtype=complex)
    state[0], state[:, 0] = bottom, west
    for j in range(rows):
        for i in range(cols):
            state[j + 1, i + 1] = ratio[j, i] * (state[j + 1, i] + state[j, i + 1]) - state[j, i]
    return state[-1], state[:, -1]


def kg(first, second):
    """Discrete Klein-Gordon flux on an increasing null edge, with common angular factor removed."""
    return 1j * (first[:-1].conj().T @ second[1:] - first[1:].conj().T @ second[:-1])


def positive_modes(count):
    """Positive spectrum of i times the open-chain null form, with the shared corner fixed."""
    if count % 2:
        raise ValueError('Each edge needs an even number of live coordinates.')
    values, vectors = eigh_tridiagonal(np.zeros(count), np.ones(count - 1),
                                       select='i', select_range=(count // 2, count - 1))
    modes = (-1j) ** (np.arange(count) % 4)[:, None] * vectors / np.sqrt(values)
    return np.vstack((np.zeros((1, count // 2)), modes))


def normalize_gram(gram):
    weights, axes = np.linalg.eigh(gram)
    if np.min(weights) <= 0:
        raise ValueError('The two packet modes do not have a positive Gram matrix.')
    return (axes / np.sqrt(weights)) @ axes.conj().T


def canonicalize(rows):
    """Calibrate the selected real quadratures to two exact canonical pairs."""
    def bracket(a, b):
        return a[::2] @ b[1::2] - a[1::2] @ b[::2]

    pairs = []
    for q, p in rows.reshape(-1, 2, rows.shape[1]):
        q, p = q.copy(), p.copy()
        for previous_q, previous_p in pairs:
            q -= bracket(q, previous_p) * previous_q - bracket(q, previous_q) * previous_p
            p -= bracket(p, previous_p) * previous_q - bracket(p, previous_q) * previous_p
        p /= bracket(q, p)
        pairs.append((q, p))
    return np.array(pairs).reshape(rows.shape)


def quadratures(alpha, beta):
    out = np.empty((2 * alpha.shape[0], 2 * alpha.shape[1]))
    out[::2, ::2] = (alpha + beta).real
    out[::2, 1::2] = -(alpha - beta).imag
    out[1::2, ::2] = (alpha + beta).imag
    out[1::2, 1::2] = (alpha - beta).real
    return out


def complex_channel(rows):
    u = rows[::2, ::2] + 1j * rows[1::2, ::2]
    v = rows[::2, 1::2] + 1j * rows[1::2, 1::2]
    return (u - 1j * v) / 2, (u + 1j * v) / 2


def single_particle_outputs(x, vacuum_covariance):
    """Compute every single-particle output entry by Wick integration of Weyl characteristic functions."""
    identity = np.eye(2)
    eta = (1j * np.eye(4)[::2] - np.eye(4)[1::2]) / np.sqrt(2)
    xi = eta @ x.T
    total = vacuum_covariance + np.eye(4) / 2
    covariance = np.linalg.inv(total)
    normalization = 1 / np.sqrt(np.linalg.det(total))

    def expect(left, right):
        return left @ covariance @ right

    output = np.zeros((2, 2, 2, 2), dtype=complex)
    vacuum = np.zeros((2, 2), dtype=complex)
    for a, b in np.ndindex(2, 2):
        c, d = eta[a], eta[b].conj()
        cd = expect(c, d)
        vacuum[a, b] = normalization * (identity[a, b] - cd)
        for i, j in np.ndindex(2, 2):
            e, f = xi[j], xi[i].conj()
            ef = expect(e, f)
            output[i, j, a, b] = normalization * (
                (identity[i, j] - ef) * (identity[a, b] - cd)
                + expect(c, e) * expect(d, f) + expect(c, f) * expect(d, e)
            )
    return output, vacuum


def recovery(blocks, vacuum):
    choi = blocks.transpose(0, 2, 1, 3).reshape(4, 4) / 2
    bell = np.eye(2).ravel() / np.sqrt(2)
    receipt = choi.trace().real
    joint = (bell @ choi @ bell).real
    success_effect = np.trace(blocks, axis1=2, axis2=3).T
    dephased = blocks.copy()
    dephased[0, 1] = dephased[1, 0] = 0
    incoherent_choi = dephased.transpose(0, 2, 1, 3).reshape(4, 4) / 2
    conditional = choi / receipt
    partial_transpose = conditional.reshape(2, 2, 2, 2).transpose(2, 1, 0, 3).reshape(4, 4)
    return {
        'receipt_maximally_mixed': float(receipt),
        'receipt_eigenvalue_range': np.linalg.eigvalsh(success_effect).tolist(),
        'vacuum_false_receipt': float(vacuum.trace().real),
        'bell_fidelity_with_erasure_orthogonal_to_code': float(joint),
        'bell_fidelity_conditioned_on_one_particle': float(joint / receipt),
        'dephasing_control_conditioned_bell_fidelity': float((bell @ incoherent_choi @ bell).real / receipt),
        'conditional_reference_negativity': float(np.maximum(0, -np.linalg.eigvalsh(partial_transpose)).sum()),
        'minimum_choi_eigenvalue': float(np.linalg.eigvalsh(choi)[0]),
        'choi_one_particle': packed(choi),
    }


def packed(array):
    return {'real': array.real.tolist(), 'imag': array.imag.tolist()}


def run_case(metric, radial_nodes, time_nodes):
    labels = np.geomspace(*RAY_RANGE, radial_nodes)
    log_labels = np.log(labels)
    lo, hi = np.log(PULSE_RANGE)
    phase = (log_labels - lo) / (hi - lo)
    envelope = np.where((phase > 0) & (phase < 1), np.sin(np.pi * phase) ** 4, 0.)
    raw = envelope[:, None] * np.exp(-1j * (log_labels[:, None] - (lo + hi) / 2) * FREQUENCIES)

    u0 = np.exp(metric.times[0][0])
    scale = np.sqrt(np.prod(RAY_RANGE))
    left_time = np.linspace(np.arcsinh(U_INITIAL * scale), np.arcsinh(u0 * scale), time_nodes)
    u = np.sinh(left_time) / scale
    r_left = (1 - u[:, None] * labels) / (1 + u[:, None] * labels)
    c_left = -2 * (np.cosh(left_time) / scale)[:, None] / (1 + u[:, None] * labels) ** 2
    left_ratio = potential(left_time, labels, r_left, c_left)

    ray = light(metric, RAY_RANGE[1], metric.times[-1][-1], 0)
    end = ray['right_r2_arrival_clock_label'] + 0.08
    time = np.linspace(metric.times[0][0], end, time_nodes)
    r_right, c_right = right_geometry(metric, labels, time)
    right_ratio = potential(time, labels, r_right, c_right)
    if min(r_right[-1]) <= 2 or max(r_right[0]) >= 2:
        raise RuntimeError('The fixed receiver cut does not cover the full packet corridor beyond r=2.')

    source_modes = positive_modes(radial_nodes - 1)
    side_modes = positive_modes(2 * (time_nodes - 1))
    logical = kg(source_modes, raw)
    logical = logical @ normalize_gram(logical.conj().T @ logical)
    logical_preparation = source_modes @ logical
    zero_side = np.zeros((time_nodes, 2), dtype=complex)
    middle, left_discard = forward_edges(left_ratio, logical_preparation, zero_side)
    final, right_discard = forward_edges(right_ratio, middle, zero_side)
    flux_error = kg(final, final) + kg(left_discard, left_discard) + kg(right_discard, right_discard) - np.eye(2)
    if np.max(abs(flux_error)) > 1e-9:
        raise RuntimeError('Discrete null flux failed to close on the complete outgoing edges.')

    observations = {}
    for name, weight in {
        'full': np.ones(radial_nodes),
        'middle_half': np.where(abs(phase - 0.5) < 0.25, np.cos(2 * np.pi * (phase - 0.5)) ** 2, 0.),
    }.items():
        templates = raw * weight[:, None]
        templates = templates @ normalize_gram(kg(templates, templates))
        bridge, right_side = adjoint_evolve(right_ratio, templates)
        source, left_side = adjoint_evolve(left_ratio, bridge)
        side = np.vstack((left_side, right_side[1:]))
        forward_transfer = kg(templates, final)
        alpha = np.column_stack((kg(source, source_modes), kg(side, side_modes)))
        beta = np.column_stack((kg(source, source_modes.conj()), kg(side, side_modes.conj())))
        alpha_consistency = np.linalg.norm(alpha[:, :logical.shape[0]] @ logical - forward_transfer)
        if alpha_consistency > 1e-9:
            raise RuntimeError('Forward and backward receiver transfer disagree.')
        commutator = alpha @ alpha.conj().T - beta @ beta.conj().T
        anomalous_commutator = alpha @ beta.T - beta @ alpha.T
        raw_rows = quadratures(alpha, beta)
        canonical_rows = canonicalize(raw_rows)
        alpha, beta = complex_channel(canonical_rows)
        alice = logical.shape[0]
        transfer = alpha[:, :alice] @ logical
        creation = beta[:, :alice] @ logical.conj()
        left, singular, right = np.linalg.svd(transfer)
        decoder = (left @ right).conj().T
        x = quadratures(decoder @ transfer, decoder @ creation)
        full_map = quadratures(decoder @ alpha, decoder @ beta)
        covariance = full_map @ full_map.T / 2
        blocks, vacuum = single_particle_outputs(x, covariance)
        observations[name] = {
            'transfer': packed(transfer),
            'logical_creation': packed(creation),
            'transfer_singular_values': singular.tolist(),
            'incident_vacuum_mean_detector_particles': float(np.linalg.norm(beta) ** 2),
            'raw_detector_commutator_residual': float(np.max(abs(commutator - np.eye(2)))),
            'raw_detector_anomalous_commutator': float(np.max(abs(anomalous_commutator))),
            'relative_quadrature_calibration': float(np.linalg.norm(raw_rows-canonical_rows) / np.linalg.norm(raw_rows)),
            'forward_backward_transfer_residual': float(alpha_consistency),
            'output_vacuum_covariance_after_decoder': covariance.tolist(),
            **recovery(blocks, vacuum),
        }
    return {
        'nodes': [radial_nodes, time_nodes],
        'receiver_last_null_cut_right_clock': float(end),
        'receiver_last_null_cut_radius_range': [float(min(r_right[-1])), float(max(r_right[-1]))],
        'input_packet_change_under_vacuum_projection_relative_l2': float(np.linalg.norm(
            raw - source_modes @ kg(source_modes, raw)) / np.linalg.norm(raw)),
        'full_discrete_null_flux_residual': float(np.max(abs(flux_error))),
        'observations': observations,
    }


def verify_fock_integral():
    vacc = np.eye(4) / 2
    for p in (0.18, 0.57, 1.):
        blocks, vacuum = single_particle_outputs(np.eye(4) * np.sqrt(p), vacc)
        result = recovery(blocks, vacuum)
        np.testing.assert_allclose(result['receipt_maximally_mixed'], p, atol=1e-14)
        np.testing.assert_allclose(result['bell_fidelity_conditioned_on_one_particle'], 1, atol=1e-14)
        np.testing.assert_allclose(result['dephasing_control_conditioned_bell_fidelity'], 0.5, atol=1e-14)
        np.testing.assert_allclose(result['conditional_reference_negativity'], 0.5, atol=1e-14)

    unitary = np.array([[1, 1j], [1j, 1]]) / np.sqrt(2)
    blocks, _ = single_particle_outputs(quadratures(unitary, np.zeros((2, 2))), vacc)
    np.testing.assert_allclose(blocks, np.einsum('ai,bj->ijab', unitary, unitary.conj()), atol=1e-14)
    n = 0.2
    _, clicks = single_particle_outputs(np.zeros((4, 4)), np.diag([n + 0.5, n + 0.5, 0.5, 0.5]))
    np.testing.assert_allclose(clicks, np.diag([n / (1 + n)**2, 0]), atol=1e-14)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('metric', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--smoke', action='store_true')
    args = parser.parse_args()
    verify_fock_integral()
    metric = OpticalMetric(args.metric)
    rows = []
    geometry = ((51, 121),) if args.smoke else ((151, 361), (301, 721), (451, 1081))
    for radial, time in geometry:
        print(f'Computing receiver for {radial} by {time} nodes', flush=True)
        rows.append(run_case(metric, radial, time))
    report = {
        'schema': 'btz-finite-null-quantum-channel-v1',
        'mechanics_status': 'pass',
        'scope': 'Free circular spectator on the saved leading-order metric. Finite-grid positive-spectrum vacuum on both incoming characteristic edges, with fixed left corner. Detector is two complex modes on a late right null cut past r=2.',
        'geometry_input_sha256': {
            name: hashlib.sha256((args.metric / name).read_bytes()).hexdigest()
            for name in ('fields.npz', 'summary.json')
        },
        'cases': rows,
    }
    with args.output.open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
        stream.write('\n')
    print(f'Report written to {args.output}', flush=True)


if __name__ == '__main__':
    main()
