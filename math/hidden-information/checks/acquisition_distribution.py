#!/usr/bin/env python3
"""Exact signature-collision distributions for stage-one factor portfolios."""

from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import Counter
from pathlib import Path

from sympy import primerange

IDENTITY = (1, 0, 0, 1)


def mat_mul(
    a: tuple[int, int, int, int], b: tuple[int, int, int, int], modulus: int
) -> tuple[int, int, int, int]:
    return (
        (a[0] * b[0] + a[1] * b[2]) % modulus,
        (a[0] * b[1] + a[1] * b[3]) % modulus,
        (a[2] * b[0] + a[3] * b[2]) % modulus,
        (a[2] * b[1] + a[3] * b[3]) % modulus,
    )


def mat_pow(
    matrix: tuple[int, int, int, int], exponent: int, modulus: int
) -> tuple[int, int, int, int]:
    result = IDENTITY
    while exponent:
        if exponent & 1:
            result = mat_mul(result, matrix, modulus)
        matrix = mat_mul(matrix, matrix, modulus)
        exponent >>= 1
    return result


def stage_one_exponent(bound: int) -> int:
    exponent = 1
    for prime in primerange(2, bound + 1):
        power = prime
        while power * prime <= bound:
            power *= prime
        exponent *= power
    return exponent


def lucas_matrix(parameter: int) -> tuple[int, int, int, int]:
    """Trace P, determinant one; P=3 is the paper's golden matrix."""
    return (1, 1, parameter - 2, parameter - 1)


def success_count(signatures: list[tuple[bool, ...]]) -> int:
    cells = Counter(signatures)
    total = math.comb(len(signatures), 2)
    return total - sum(math.comb(size, 2) for size in cells.values())


def projected_signatures(
    full: list[tuple[bool, ...]], indices: tuple[int, ...]
) -> list[tuple[bool, ...]]:
    return [tuple(signature[index] for index in indices) for signature in full]


def factor_from_method(
    n: int, exponent: int, method: tuple[str, int]
) -> int | None:
    kind, parameter = method
    if kind == "pminus1":
        divisor = math.gcd(pow(parameter, exponent, n) - 1, n)
    else:
        matrix = mat_pow(lucas_matrix(parameter), exponent, n)
        divisor = n
        for entry in (matrix[0] - 1, matrix[1], matrix[2], matrix[3] - 1):
            divisor = math.gcd(divisor, entry)
    return divisor if 1 < divisor < n else None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime-bound", type=int, default=5000)
    parser.add_argument("--bound", type=int, default=71)
    parser.add_argument("--validation-bound", type=int, default=150)
    parser.add_argument("--lucas-parameters", default="3,4,5,6,7")
    parser.add_argument("--out", type=Path, default=Path("acquisition-distribution.json"))
    args = parser.parse_args()

    exponent = stage_one_exponent(args.bound)
    primes = list(primerange(7, args.prime_bound))
    validation_primes = [p for p in primes if p < args.validation_bound]
    lucas_parameters = [int(value) for value in args.lucas_parameters.split(",")]
    methods = [("pminus1", 2), *(('lucas', value) for value in lucas_parameters)]
    method_names = [
        f"pollard_p_minus_1_base_{value}" if kind == "pminus1" else f"lucas_P_{value}"
        for kind, value in methods
    ]

    signatures = []
    for prime in primes:
        bits = []
        for kind, parameter in methods:
            if kind == "pminus1":
                bits.append(pow(parameter, exponent, prime) == 1)
            else:
                bits.append(mat_pow(lucas_matrix(parameter), exponent, prime) == IDENTITY)
        signatures.append(tuple(bits))

    total_pairs = math.comb(len(primes), 2)
    subset_rows = []
    for size in range(1, len(methods) + 1):
        for indices in itertools.combinations(range(len(methods)), size):
            projected = projected_signatures(signatures, indices)
            count = success_count(projected)
            subset_rows.append(
                {
                    "indices": indices,
                    "methods": [method_names[index] for index in indices],
                    "method_count": size,
                    "success_count": count,
                    "success_rate": count / total_pairs,
                    "signature_cell_count": len(set(projected)),
                }
            )

    best_by_size = []
    for size in range(1, len(methods) + 1):
        candidates = [row for row in subset_rows if row["method_count"] == size]
        best_by_size.append(max(candidates, key=lambda row: row["success_count"]))

    named = {tuple(row["methods"]): row for row in subset_rows}
    golden_pollard = named[(method_names[0], method_names[1])]

    validation_failures = []
    validation_cases = 0
    local_by_prime = dict(zip(primes, signatures))
    for p, q in itertools.combinations(validation_primes, 2):
        n = p * q
        for index, method in enumerate(methods):
            expected = local_by_prime[p][index] != local_by_prime[q][index]
            observed = factor_from_method(n, exponent, method) is not None
            validation_cases += 1
            if expected != observed:
                validation_failures.append(
                    {
                        "p": p,
                        "q": q,
                        "method": method_names[index],
                        "expected": expected,
                        "observed": observed,
                    }
                )

    cell_counts = Counter(signatures)
    collision_probability_with_replacement = sum(
        (size / len(primes)) ** 2 for size in cell_counts.values()
    )
    checks = {
        "nonempty_prime_pool": len(primes) > 1,
        "single_golden_matches_prior_census": args.prime_bound != 5000
        or named[("lucas_P_3",)]["success_count"] == 110_313,
        "single_pollard_matches_prior_census": args.prime_bound != 5000
        or named[("pollard_p_minus_1_base_2",)]["success_count"] == 110_693,
        "golden_pollard_union_matches_prior_census": args.prime_bound != 5000
        or golden_pollard["success_count"] == 153_935,
        "coverage_is_monotone_under_best_budget": all(
            left["success_count"] <= right["success_count"]
            for left, right in itertools.pairwise(best_by_size)
        ),
        "n_only_validation_has_no_failures": not validation_failures,
    }

    result = {
        "schema": "acquisition-signature-distribution-v1",
        "theorem": {
            "finite_pool": (
                "For signature-cell sizes n_s in a prime pool of size m, "
                "portfolio successes are C(m,2)-sum_s C(n_s,2)."
            ),
            "iid": (
                "For independent local signatures with masses mu_s, success "
                "probability is 1-sum_s mu_s^2."
            ),
        },
        "prime_bound": args.prime_bound,
        "prime_count": len(primes),
        "pair_count": total_pairs,
        "stage_one_bound": args.bound,
        "stage_one_exponent_bits": exponent.bit_length(),
        "methods": method_names,
        "full_signature_cell_counts": {
            "".join("1" if bit else "0" for bit in signature): size
            for signature, size in sorted(cell_counts.items())
        },
        "iid_success_probability": 1 - collision_probability_with_replacement,
        "golden_pollard": golden_pollard,
        "best_by_method_count": best_by_size,
        "validation_cases": validation_cases,
        "validation_failures": validation_failures[:20],
        "checks": checks,
    }
    result["mechanics_status"] = "pass" if all(checks.values()) else "fail"
    args.out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
