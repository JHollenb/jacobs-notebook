#!/usr/bin/env python3
"""Exact checks for the signal-processing companion, using only the standard library."""

from collections import Counter
from fractions import Fraction
from math import gcd


ONE = (1, 0)


def multiply(left, right, prime):
    a, b = left
    c, d = right
    return ((a * c - b * d) % prime, (a * d + b * c) % prime)


def power(value, exponent, prime):
    result = ONE
    while exponent:
        if exponent & 1:
            result = multiply(result, value, prime)
        value = multiply(value, value, prime)
        exponent >>= 1
    return result


def ntt(values, root, prime):
    if len(values) == 1:
        return list(values)
    squared = multiply(root, root, prime)
    even = ntt(values[::2], squared, prime)
    odd = ntt(values[1::2], squared, prime)
    first, second = [], []
    phase = ONE
    for (a, b), other in zip(even, odd):
        c, d = multiply(phase, other, prime)
        first.append(((a + c) % prime, (b + d) % prime))
        second.append(((a - c) % prime, (b - d) % prime))
        phase = multiply(phase, root, prime)
    return first + second


def direct_bin(values, root, prime):
    a = b = 0
    phase = ONE
    for value in values:
        a += value * phase[0]
        b += value * phase[1]
        phase = multiply(phase, root, prime)
    return a % prime, b % prime


def cosine_bin(values, trace, frequency, prime):
    half = len(values) // 2
    result = values[0] + (-1)**frequency * values[half]
    previous, current = 2, trace
    for value in values[1:half]:
        result += value * current
        previous, current = current, (trace * current - previous) % prime
    return result % prime


def check_transform():
    for prime in (3, 7, 31, 127):
        length = prime + 1
        for a in range(prime):
            # (a+i)/(a-i) has norm one. Here p = 3 mod 4, so i^2 = -1.
            scale = pow(a*a + 1, -1, prime)
            root = ((a*a - 1) * scale % prime, 2*a * scale % prime)
            if power(root, length // 2, prime) != ONE:
                break
        else:
            raise AssertionError(f'No primitive norm-one root at {prime}')
        assert power(root, length, prime) == ONE

        signal = [(j*j + 2*j + 3) % prime for j in range(length // 2 + 1)]
        signal += signal[-2:0:-1]
        spectrum = ntt([(value, 0) for value in signal], root, prime)
        for k, (real, imaginary) in enumerate(spectrum):
            phase = power(root, k, prime)
            reflected = power(root, (-k) % length, prime)
            assert reflected == (phase[0], -phase[1] % prime)
            assert spectrum[k] == spectrum[-k % length] == direct_bin(signal, phase, prime)
            assert imaginary == 0 and real == cosine_bin(signal, 2 * phase[0], k, prime)

        inverse = ntt(spectrum, (root[0], -root[1] % prime), prime)
        scale = pow(length, -1, prime)
        assert [(a * scale % prime, b * scale % prime) for a, b in inverse] == [(value, 0) for value in signal]


def check_time_varying_and_period_reads():
    previous, current = 0, 1
    following = 3 * current - previous
    initial_cassini = current**2 - previous * following
    next_value = 4 * following - current
    assert initial_cassini == 1 and following**2 - current * next_value == -2
    # The trace of the product of the two companion matrices is ab - 2.
    coefficients = (1, -1)
    first, second = [((a, -1), (1, 0)) for a in coefficients]
    assert sum(second[i][j] * first[j][i] for i in range(2) for j in range(2)) == -3
    assert [(f % 5, f % 7) for f in (2, 23)] == [(2, 2), (3, 2)]
    assert [f for f in range(35) if (f % 5, f % 7) == (3, 2)] == [23]

    units = [pow(2, tick, 35) for tick in range(12)]
    trace = [(unit + pow(unit, -1, 35)) % 35 for unit in units]
    assert pow(2, 12, 35) == 1
    assert all(any(trace[tick] != trace[(tick + shift) % 12] for tick in range(12))
               for shift in range(1, 12))
    mean = Fraction(sum(trace), 12)
    covariance = sum((value - mean) * (trace[(tick + 1) % 12] - mean)
                     for tick, value in enumerate(trace)) / 12
    assert covariance == Fraction(-25, 144)
    assert Fraction(sum((-1)**tick * value for tick, value in enumerate(trace)), 12) == Fraction(-35, 12)


def check_precision_and_reversibility():
    def quadratic(x):
        return x*x - 2

    def mixed(x, reference):
        return quadratic(x + reference) - quadratic(x) - quadratic(reference) + quadratic(0)

    for prime in (3, 109):
        for digits in (1, 2, 3):
            for reference_digits in (0, 1, 2):
                scale = prime**reference_digits
                reference = 2 * scale
                output_modulus = prime**digits * scale
                for input_value in (-7, 0, 1, 13, prime**digits - 1):
                    output = mixed(input_value, reference)
                    assert output == 2 * input_value * reference
                    assert quadratic(input_value + reference) - quadratic(input_value - reference) == 2 * output
                    recovered = (output % output_modulus) // scale * pow(4, -1, prime**digits)
                    assert recovered % prime**digits == input_value % prime**digits
                    neighbor = input_value + prime**(digits - 1)
                    assert (mixed(neighbor, reference) - output) % (output_modulus // prime) == 0

    for modulus, witness, fiber_size in ((7, 2, 2), (35, 2, 4), (385, 2, 8)):
        units = [x for x in range(modulus) if gcd(x, modulus) == 1]
        traces = {x: (x + pow(x, -1, modulus)) % modulus for x in units}
        assert Counter(traces.values())[traces[witness]] == fiber_size
        encoded = range(1 << modulus.bit_length())
        permutation = {(x, output ^ traces[x]) for x in units for output in encoded}
        assert len(permutation) == len(units) * len(encoded)

    for modulus in (358, 109, 109**2):
        previous, current = 0, 1
        for _ in range(100):
            following = (109 * current - previous) % modulus
            assert (109 * current - following) % modulus == previous
            assert (current**2 - previous * following) % modulus == 1
            previous, current = current, following


if __name__ == '__main__':
    check_transform()
    check_time_varying_and_period_reads()
    check_precision_and_reversibility()
    print('Norm-one cosine NTT, folding, time-varying recurrence, spectral examples, and reversible trace boundaries verified.')
