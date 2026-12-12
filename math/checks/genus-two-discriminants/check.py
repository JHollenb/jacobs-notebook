#!/usr/bin/env python3
"""Exact checks for the genus-two specialization of the arithmetic star."""

import json
from fractions import Fraction

from sympy import Matrix, Poly, ZZ, discriminant, expand, prod, sqrt, symbols
from sympy.matrices.normalforms import smith_normal_form
from sympy.ntheory.modular import crt


def check_curve_polynomials():
    x, a, z = symbols("x a z")
    roots = (1, 2, 3, 6)
    curve = (x**2 - a) * prod(x - root for root in roots)
    expected = 57600 * a * prod((a - root**2)**2 for root in roots)
    assert expand(discriminant(curve, x) - expected) == 0
    root_two = sqrt(2)
    numerator, denominator = z - 2 * root_two, z - root_two
    transformed = Poly((numerator**2 - a * denominator**2)
                       * prod(numerator - root * denominator for root in roots) / 4, z)
    assert transformed.nth(2) == 21 * a - 68
    assert expand(transformed.nth(3) - root_two * (48 - 20 * a)) == 0
    assert transformed.nth(4) == (33 * a - 53) / 2
    assert (4 - 5 + Fraction(5, 2) + Fraction(1, 2) + Fraction(1, 2)) / 6 == Fraction(5, 12)

    for a_value in (-1, 44099, 88199):
        assert (21 * a_value - 68) % 2 == ((33 * a_value - 53) // 2) % 2 == 1
        assert (12 - 5 * a_value) % 2 == 1
        assert a_value % 9 == 8 and a_value % 25 == 24 and a_value % 7 == 6
        assert (a_value - 4) % 25 == 20 and (a_value - 9) % 25 == 15


def check_depths_and_lifts():
    prime = 109
    exceptional_modulus = 44100

    def golden(n):
        return n*n + n - 1

    def cyclotomic(n):
        return n**36 - n**18 + 1

    def parameter(n):
        return golden(n) * cyclotomic(n) * ((n - 10)**2 - prime)

    first_inputs = {3: 10}
    marked_sections = [(3, 10)]
    marked_roots = []
    for polynomial, second_digit in ((golden, 83), (cyclotomic, 78)):
        root = 10 + second_digit * prime
        for precision in range(2, 8):
            step = prime**precision
            assert polynomial(root) % step == 0
            lift = next(root + digit * step for digit in range(prime)
                        if polynomial(root + digit * step) % (prime * step) == 0)
            input_value = root + ((lift - root) // step + 1) % prime * step
            depth = precision + 2
            assert parameter(input_value) % prime**depth == 0
            assert parameter(input_value) % prime**(depth + 1) != 0
            first_inputs[depth] = input_value
            marked_sections.append((depth, input_value))
            root = lift
        marked_roots.append(root)

    alpha, tau = marked_roots
    assert pow(1 + alpha, 108, prime**2) == 1 + 55 * prime
    check_marked_depths(prime, alpha, tau, marked_sections)

    for depth, input_value in first_inputs.items():
        modulus_at_prime = prime**(depth + 1)
        old_parameter = parameter(input_value)
        remainder, modulus = map(int, crt(
            (exceptional_modulus, modulus_at_prime), (-1, old_parameter)
        ))
        lower = 400 * modulus**2
        first_lift = lower + remainder
        assert first_lift % modulus_at_prime == old_parameter % modulus_at_prime
        assert first_lift % exceptional_modulus == exceptional_modulus - 1
        assert first_lift % prime**depth == 0 and first_lift % modulus_at_prime != 0
        assert lower > prime**(2 * depth - 2) * 5**4
    return sorted(first_inputs)


def check_marked_depths(prime, alpha, tau, sections):
    for depth, n in sections:
        center = n - 10
        multiplication = Matrix([
            [n - tau, 0, 0, 0],
            [(tau - alpha) // prime, n - alpha, 0, 0],
            [(tau - 10) // prime, 0, center, -1],
            [-1, 0, -prime, center],
        ])
        smith = smith_normal_form(multiplication, domain=ZZ)
        for value, exponent in zip(smith.diagonal(), (0, 0, 1, depth - 1)):
            assert value % prime**exponent == 0 and value % prime**(exponent + 1) != 0


if __name__ == "__main__":
    check_curve_polynomials()
    depths = check_depths_and_lifts()
    print(json.dumps({
        "mechanics_status": "pass",
        "checked_depths": depths,
        "marked_smith_depths": [[depth - 1, 1] for depth in depths],
        "dyadic_thickness": "5/12",
    }, indent=2))
