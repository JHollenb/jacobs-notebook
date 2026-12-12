#!/usr/bin/env python3
"""Certify the integer doubling example and the short Weil window with Arb."""

import json

from flint import acb, arb, ctx
from sympy import primerange


def check_integer_doubling():
    with ctx.workprec(256):
        n = 109
        limit = n**2
        mangoldt = {}
        for prime in primerange(2, limit + 1):
            log_prime = arb(prime).log()
            power = prime
            while power <= limit:
                mangoldt[power] = log_prime
                power *= prime

        euler = arb.const_euler()
        log_two_pi = (2 * arb.pi()).log()
        normalization = 2 + euler - (4 * arb.pi()).log()
        values = {}
        prime_sum = arb(0)
        difference = arb(0)
        for index in range(2, limit):
            if index in mangoldt:
                difference += mangoldt[index] / index
            prime_sum += difference
            if index + 1 in (n, limit):
                x = arb(index + 1)
                inverse = 1 / x
                correction = 1 - (1 - inverse**2).log() / 2 - x * inverse.atanh()
                centered = prime_sum - x * x.log() + (1 + euler) * x - log_two_pi + correction
                values[index + 1] = 2 * centered / (normalization * x.sqrt())

        margin = values[limit] + 2 - values[n]**2
        assert arb("1.5841953640930662") < margin < arb("1.5841953640930663")
        return {"n": n, "g_at_n": str(values[n]), "g_at_n_squared": str(values[limit]),
                "margin": str(margin)}


def check_first_prime_window():
    with ctx.workprec(160):
        width = arb(7) / 20
        half_width = width / 2
        sin_half = half_width.sinh()
        cos_half = half_width.cosh()
        cosh_norm_squared = width.sinh() + width
        sinh_norm_squared = width.sinh() - width
        log_pi = arb.pi().log()
        quarter = arb(1) / 4
        band = 40
        low_frequency_cutoff = 10

        def symbol(frequency):
            offset = acb(0, 1) * frequency / 2
            return ((quarter + offset).digamma() + (quarter - offset).digamma()) / 2 - log_pi

        cutoff_value = symbol(low_frequency_cutoff).real

        def archimedean_loss(frequency, _analytic):
            # Use the holomorphic continuation of the real symbol and projection residual.
            cos_term = (frequency * width).cos()
            sin_term = (frequency * width).sin()
            denominator = frequency**2 + quarter
            even = (sin_half * cos_term + 2 * frequency * cos_half * sin_term) / denominator
            odd = (cos_half * sin_term - 2 * frequency * sin_half * cos_term) / denominator
            residual = 2 * width - even**2 / cosh_norm_squared - odd**2 / sinh_norm_squared
            return (cutoff_value - symbol(frequency)) * residual

        integral = acb.integral(archimedean_loss, 0, low_frequency_cutoff).real
        c0 = cutoff_value - integral / arb.pi()
        b = symbol(band).real - cutoff_value
        shift = arb(2).log()
        assert shift < 2 * width < arb(3).log()
        endpoint_length = 2 * (2 * width - shift)
        d = shift / arb(2).sqrt()
        assert b > d
        prime_loss = d * b / (b - d) * endpoint_length * band / arb.pi()
        lower_bound = c0 - prime_loss
        assert arb("0.17795") < lower_bound < arb("0.17796")
        return {"half_width": "7/20", "c0": str(c0), "high_frequency_gain": str(b),
                "endpoint_loss": str(prime_loss), "lower_bound": str(lower_bound)}


if __name__ == "__main__":
    print(json.dumps({"integer_doubling": check_integer_doubling(),
                      "first_prime_weil_window": check_first_prime_window()}, indent=2))
