"""Check exact local solves and singular sampling gaps for a golden-ratio kernel."""

import json
from cmath import exp
from dataclasses import dataclass
from itertools import accumulate, product
from math import gcd, prod, sin, tau
from operator import index
from random import Random

ZERO = (0, 0)
ONE = (1, 0)
RHO = (-1, 1)  # phi**-1 = phi - 1


@dataclass(frozen=True)
class SinePhaseRepair:
    harmonic: int
    tick: int
    phase_count: int

    def recover(self, real_coefficient, residual_power):
        """Recover c when the residual power is -2 Im(c) sin(harmonic * phase)."""
        angle = tau * (self.harmonic * self.tick % self.phase_count) / self.phase_count
        return complex(real_coefficient, -residual_power / (2 * sin(angle)))


@dataclass(frozen=True)
class PhaseReadAudit:
    phase_count: int
    labels: tuple[int, ...]
    buckets: tuple[tuple[int, ...], ...]

    @property
    def rank(self):
        return len(self.buckets)

    @property
    def intrinsic_nullity(self):
        return len(self.labels) - len(set(self.labels))

    @property
    def sampling_nullity(self):
        return len(set(self.labels)) - self.rank

    @property
    def aliased_labels(self):
        return tuple(tuple(self.labels[i] for i in bucket)
                     for bucket in self.buckets if len(bucket) > 1)

    def resolve_bins(self, bins):
        """Read individual coefficients from normalized Fourier bins if identifiable."""
        if len(bins) != self.phase_count:
            raise ValueError("The Fourier record length does not match the phase clock.")
        if self.rank != len(self.labels):
            raise ValueError(f"The phase clock returns sums for aliased labels {self.aliased_labels}.")
        return [bins[label % self.phase_count] for label in self.labels]

    def single_sine_repair(self, companion_count=109):
        """Find the strongest companion tick for a lone Hermitian Nyquist alias."""
        companion_count = index(companion_count)
        if companion_count < 1:
            raise ValueError("The companion phase clock must have a positive length.")
        labels = set(self.labels)
        if 0 not in labels or labels != {-label for label in labels} or self.intrinsic_nullity:
            return None
        collisions = self.aliased_labels
        if len(collisions) != 1 or len(collisions[0]) != 2:
            return None
        a, b = collisions[0]
        if a != -b:
            return None
        harmonic = abs(a)
        divisor = gcd(harmonic, companion_count)
        order = companion_count // divisor
        if order <= 2:
            return None
        quarter = (order + 2) // 4
        tick = quarter * pow(harmonic // divisor, -1, order) % order
        return SinePhaseRepair(harmonic, tick, companion_count)

    def resolve_power_with_sine_sample(self, bins, power, companion_count=109):
        """Read Hermitian power coefficients using one additional real power sample."""
        if len(bins) != self.phase_count:
            raise ValueError("The Fourier record length does not match the phase clock.")
        repair = self.single_sine_repair(companion_count)
        if repair is None:
            raise ValueError("The phase record has no single-sine repair on this companion clock.")
        harmonic, tick, count = repair.harmonic, repair.tick, repair.phase_count
        known = {label: bins[label % self.phase_count] for label in self.labels
                 if abs(label) != harmonic}
        phase = tau * tick / count
        real_coefficient = bins[harmonic % self.phase_count].real / 2
        known_power = sum(value * exp(1j * label * phase)
                          for label, value in known.items()).real
        known_power += 2 * real_coefficient * exp(1j * harmonic * phase).real
        coefficient = repair.recover(real_coefficient, power - known_power)
        known[harmonic] = coefficient
        known[-harmonic] = coefficient.conjugate()
        return [known[label] for label in self.labels]


def audit_phase_read(labels, phase_count):
    """Find the exact column groups for uniform complex Fourier observations."""
    phase_count = index(phase_count)
    if phase_count < 1:
        raise ValueError("The phase clock must have a positive length.")
    labels = tuple(map(index, labels))
    residues = {}
    for column, label in enumerate(labels):
        residues.setdefault(label % phase_count, []).append(column)
    buckets = tuple(tuple(residues[residue]) for residue in sorted(residues))
    return PhaseReadAudit(phase_count, labels, buckets)


def covariance_phase_labels(tags):
    """Label an aggregate diagonal and each oriented off-diagonal covariance."""
    tags = tuple(map(index, tags))
    return (0, *(right - left for i, left in enumerate(tags)
                 for j, right in enumerate(tags) if i != j))


@dataclass(frozen=True)
class GoldenRing:
    modulus: int

    def add(self, x, y):
        return (x[0] + y[0]) % self.modulus, (x[1] + y[1]) % self.modulus

    def subtract(self, x, y):
        return (x[0] - y[0]) % self.modulus, (x[1] - y[1]) % self.modulus

    def multiply(self, x, y):
        a, b = x
        c, d = y
        return (a * c + b * d) % self.modulus, (a * d + b * c + b * d) % self.modulus

    def power(self, x, exponent):
        result = ONE
        while exponent:
            if exponent & 1:
                result = self.multiply(result, x)
            exponent >>= 1
            x = self.multiply(x, x)
        return result


def ratios(ring, gaps):
    return [ring.power(RHO, gap) for gap in gaps]


def pivots(ring, weights):
    return [ONE] + [ring.subtract(ONE, ring.multiply(r, r)) for r in weights]


def dense_kernel(ring, gaps):
    positions = [0, *accumulate(gaps)]
    return [[ring.power(RHO, abs(x - y)) for y in positions] for x in positions]


def dense_apply(ring, matrix, inputs):
    output = []
    for row in matrix:
        value = ZERO
        for weight, item in zip(row, inputs, strict=True):
            value = ring.add(value, ring.multiply(weight, item))
        output.append(value)
    return output


def apply_kernel(ring, weights, inputs):
    """Multiply the dense kernel by a vector in two linear sweeps."""
    left = [inputs[0]]
    for weight, value in zip(weights, inputs[1:], strict=True):
        left.append(ring.add(value, ring.multiply(weight, left[-1])))
    right = inputs[-1]
    for i in range(len(weights) - 1, -1, -1):
        right = ring.add(inputs[i], ring.multiply(weights[i], right))
        left[i] = ring.subtract(ring.add(left[i], right), inputs[i])
    return left


def difference(ring, weights, values):
    return [values[0]] + [
        ring.subtract(current, ring.multiply(weight, previous))
        for weight, previous, current in zip(
            weights, values[:-1], values[1:], strict=True
        )
    ]


def transpose_difference(ring, weights, values):
    return [
        ring.subtract(current, ring.multiply(weight, following))
        for weight, current, following in zip(
            weights, values[:-1], values[1:], strict=True
        )
    ] + [values[-1]]


def regular_solve(ring, values):
    """Three-sample inverse stencil for K[i,j] = (phi-1)**abs(i-j)."""
    if len(values) == 1:
        return list(values)
    center = [
        ring.subtract(ring.subtract(((b << 1) - a, (a << 1) + b), left), right)
        for left, (a, b), right in zip(
            values[:-2], values[1:-1], values[2:], strict=True
        )
    ]
    a, b = values[0]
    first = ring.subtract((b, a + b), values[1])
    a, b = values[-1]
    last = ring.subtract((b, a + b), values[-2])
    return [first, *center, last]


def check_diagonal(ring, matrix, weights):
    columns = [difference(ring, weights, col) for col in zip(*matrix, strict=True)]
    actual = [difference(ring, weights, row) for row in zip(*columns, strict=True)]
    diagonal = pivots(ring, weights)
    assert actual == [
        [v if i == j else ZERO for j in range(len(diagonal))]
        for i, v in enumerate(diagonal)
    ]


def scalar_solve(a, b, modulus):
    divisor = gcd(a, modulus)
    if b % divisor:
        return None
    quotient = modulus // divisor
    value = (
        (b // divisor) * pow(a // divisor, -1, quotient) % quotient
        if quotient > 1
        else 0
    )
    return value, divisor


def roots_109(exponent):
    root = 11
    modulus = 109
    for _ in range(1, exponent):
        adjustment = -(root * root - root - 1) // modulus
        root += modulus * (adjustment * pow(2 * root - 1, -1, 109) % 109)
        modulus *= 109
    other = (1 - root) % modulus
    assert all((r * r - r - 1) % modulus == 0 for r in (root, other))
    return root, other


def evaluate(element, root, modulus):
    return (element[0] + element[1] * root) % modulus


def split_solve(ring, weights, values, roots):
    """One solution and the exact number of solutions, including singular systems."""
    modulus = ring.modulus
    inverse_difference = pow(roots[0] - roots[1], -1, modulus)
    coordinates = []
    count = 1
    for pivot, value in zip(
        pivots(ring, weights), difference(ring, weights, values), strict=True
    ):
        solved = [
            scalar_solve(
                evaluate(pivot, r, modulus), evaluate(value, r, modulus), modulus
            )
            for r in roots
        ]
        if None in solved:
            return None, 0
        (left, n_left), (right, n_right) = solved
        b = (left - right) * inverse_difference % modulus
        coordinates.append(((left - roots[0] * b) % modulus, b))
        count *= n_left * n_right
    return transpose_difference(ring, weights, coordinates), count


def scalar_ring_kernel(element, modulus):
    """Kernel size of multiplication by a+b*phi, via a 2x2 integer Smith form."""
    a, b = element
    factor = gcd(a, b)
    if factor == 0:
        return modulus**2
    norm = a * a + a * b - b * b
    return gcd(factor, modulus) * gcd(norm // factor, modulus)


def v_p(n, p):
    valuation = 0
    while n % p == 0:
        n //= p
        valuation += 1
    return valuation


def check_phase_reads():
    tags = (0, 1, 7)
    labels = covariance_phase_labels(tags)
    ranks = {count: (audit_phase_read(tags, count).rank, audit_phase_read(labels, count).rank)
             for count in (5, 6, 9, 12, 24, 36, 109)}
    assert tuple(ranks.values()) == ((3, 5), (2, 3), (3, 7), (3, 6), (3, 7), (3, 7), (3, 7))
    repeated = audit_phase_read(covariance_phase_labels((0, 1, 2)), 109)
    assert (repeated.intrinsic_nullity, repeated.sampling_nullity) == (2, 0)
    assert repeated.single_sine_repair() is None

    aliased = audit_phase_read(labels, 12)
    assert (aliased.intrinsic_nullity, aliased.sampling_nullity) == (0, 1)
    assert aliased.single_sine_repair() == SinePhaseRepair(6, 59, 109)
    expected = {0: 3, 1: .1-.2j, 6: .2+.3j, 7: .1j}
    expected.update({-label: value.conjugate() for label, value in tuple(expected.items()) if label})

    def power(tick, count):
        return sum(value * exp(1j * tau * label * tick / count)
                   for label, value in expected.items()).real

    samples = [power(tick, 12) for tick in range(12)]
    bins = [sum(value * exp(-1j * tau * harmonic * tick / 12)
                for tick, value in enumerate(samples)) / 12 for harmonic in range(12)]
    try:
        aliased.resolve_bins(bins)
    except ValueError:
        pass
    else:
        raise AssertionError("An aliased Fourier sum was returned as an individual coefficient.")
    recovered = aliased.resolve_power_with_sine_sample(bins, power(59, 109))
    assert max(abs(value - expected[label])
               for label, value in zip(labels, recovered, strict=True)) < 1e-12
    return {"ranks": ranks, "twelve_phase_companion_tick": 59,
            "equally_spaced_paths_intrinsic_nullity": repeated.intrinsic_nullity}


def check_regular(rng):
    cases = 0
    for modulus, size in product((2, 5, 25, 109, 109**2, 1729), (1, 2, 5, 12)):
        ring = GoldenRing(modulus)
        inputs = [tuple(rng.randrange(modulus) for _ in range(2)) for _ in range(size)]
        matrix = dense_kernel(ring, [1] * (size - 1))
        output = dense_apply(ring, matrix, inputs)
        assert output == apply_kernel(ring, ratios(ring, [1] * (size - 1)), inputs)
        assert regular_solve(ring, output) == inputs
        cases += 1
    return cases


def check_separable_grids(rng):
    """Check the tensor-product inverse without ever using a dense 2D solve."""
    cases = []
    for modulus, (height, width) in product((5, 109, 1729), ((3, 4), (5, 6))):
        ring = GoldenRing(modulus)
        points = list(product(range(height), range(width)))
        inputs = [tuple(rng.randrange(modulus) for _ in range(2)) for _ in points]
        dense = [
            [ring.power(RHO, abs(i - u) + abs(j - v)) for u, v in points]
            for i, j in points
        ]
        output = dense_apply(ring, dense, inputs)
        rows = [
            regular_solve(ring, output[start : start + width])
            for start in range(0, len(output), width)
        ]
        restored_columns = [regular_solve(ring, col) for col in zip(*rows, strict=True)]
        restored = [item for row in zip(*restored_columns, strict=True) for item in row]
        assert restored == inputs
        cases.append({"modulus": modulus, "height": height, "width": width})
    return cases


def check_split(rng):
    exponent = 6
    ring = GoldenRing(109**exponent)
    roots = roots_109(exponent)
    gaps = [1, 54, 108, 54 * 109, 54 * 109**6, 27, 55]
    weights = ratios(ring, gaps)
    matrix = dense_kernel(ring, gaps)
    check_diagonal(ring, matrix, weights)
    valuations = [
        min(exponent, 1 + v_p(gap // 54, 109)) if gap % 54 == 0 else 0 for gap in gaps
    ]
    diagonal = pivots(ring, weights)
    for pivot, v in zip(diagonal, [0, *valuations], strict=True):
        assert [gcd(evaluate(pivot, r, ring.modulus), ring.modulus) for r in roots] == [
            109**v
        ] * 2
        assert scalar_ring_kernel(pivot, ring.modulus) == 109 ** (2 * v)
    unique = 0
    for _ in range(12):
        inputs = [tuple(rng.randrange(ring.modulus) for _ in range(2)) for _ in matrix]
        output = dense_apply(ring, matrix, inputs)
        assert apply_kernel(ring, weights, inputs) == output
        solution, count = split_solve(ring, weights, output, roots)
        assert dense_apply(ring, matrix, solution) == output
        assert count == 109 ** (2 * sum(valuations))
        regular_output = apply_kernel(ring, [RHO] * len(gaps), inputs)
        assert split_solve(ring, [RHO] * len(gaps), regular_output, roots) == (
            inputs,
            1,
        )
        unique += 1
    bad_rhs = [ZERO] * len(matrix)
    bad_rhs[2] = ONE
    assert split_solve(ring, weights, bad_rhs, roots) == (None, 0)
    return {
        "modulus": ring.modulus,
        "roots": roots,
        "gaps": gaps,
        "clipped_pivot_valuations_in_each_lane": valuations,
        "solutions_for_each_compatible_rhs": count,
        "solution_count_as_power_of_109": 2 * sum(valuations),
        "compatible_rhs_checked": unique,
        "incompatible_rhs_rejected": 1,
    }


def check_ramified():
    e = 5
    ring = GoldenRing(5**e)
    gaps = [1, 2, 10, 50, 2 * 5**5, 3]
    weights = ratios(ring, gaps)
    matrix = dense_kernel(ring, gaps)
    check_diagonal(ring, matrix, weights)
    depths = [min(2 * e, 1 + 2 * v_p(g, 5)) if g % 2 == 0 else 0 for g in gaps]
    diagonal = pivots(ring, weights)
    assert [scalar_ring_kernel(d, ring.modulus) for d in diagonal] == [1] + [
        5**d for d in depths
    ]

    small = GoldenRing(5)
    points = list(product(range(5), repeat=2))
    exhaustive = {}
    for g in (1, 2, 10):
        mat = dense_kernel(small, [g])
        exhaustive[g] = sum(
            dense_apply(small, mat, x) == [ZERO, ZERO]
            for x in product(points, repeat=2)
        )
        assert exhaustive[g] == prod(
            scalar_ring_kernel(d, 5) for d in pivots(small, ratios(small, [g]))
        )
    return {
        "modulus": ring.modulus,
        "gaps": gaps,
        "clipped_pivot_depths_at_sqrt_5": depths,
        "kernel_size_as_power_of_5": sum(depths),
        "exhaustive_two_sample_kernel_sizes_mod_five": exhaustive,
    }


def huge_schedule():
    ring = GoldenRing(109**30)
    count = 10**40
    gap = 54 * 109**18
    pivot = pivots(ring, ratios(ring, [gap]))[1]
    assert scalar_ring_kernel(pivot, ring.modulus) == 109**38
    return {
        "samples": count,
        "modulus": "109**30",
        "constant_gap": gap,
        "kernel_size_exponent_base_109": 38 * (count - 1),
    }


if __name__ == "__main__":
    rng = Random(261122)
    print(
        json.dumps(
            {
                "phase_reads": check_phase_reads(),
                "regular_dense_round_trips": check_regular(rng),
                "separable_two_dimensional_round_trips": check_separable_grids(rng),
                "split_irregular": check_split(rng),
                "ramified_irregular": check_ramified(),
                "huge_periodic_schedule": huge_schedule(),
            },
            indent=2,
        )
    )
