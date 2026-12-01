"""Check the exact null-wave ambiguity and the crossed-wave readout."""

from itertools import combinations, product

from sympy import Function, Matrix, cos, diff, pi, simplify, sin, sqrt, symbols, zeros


def maxwell_stress(field, metric, inverse_metric):
    raised = inverse_metric * field * inverse_metric
    invariant = (field.T * raised).trace()
    stress = field * inverse_metric * field.T - metric * invariant / 4
    return stress.applyfunc(simplify)


def ricci_tensor(metric, coordinates):
    inverse = metric.inv()
    indices = range(len(coordinates))
    connection = {
        (a, b, c): simplify(
            sum(
                inverse[a, d]
                * (
                    diff(metric[d, b], coordinates[c])
                    + diff(metric[d, c], coordinates[b])
                    - diff(metric[b, c], coordinates[d])
                )
                for d in indices
            )
            / 2
        )
        for a, b, c in product(indices, repeat=3)
    }

    def contract(b, c):
        return simplify(
            sum(
                diff(connection[a, b, c], coordinates[a])
                - diff(connection[a, b, a], coordinates[c])
                + sum(
                    connection[a, a, d] * connection[d, b, c]
                    - connection[a, d, c] * connection[d, b, a]
                    for d in indices
                )
                for a in indices
            )
        )

    return Matrix(4, 4, contract)


def check_exact_wave():
    u, v, x, y, gravity = symbols("u v x y G", real=True)
    coordinates = (u, v, x, y)
    amplitude = Function("A", real=True)(u)
    angle = Function("theta", real=True)(u)
    profile = -4 * pi * gravity * amplitude**2 * (x**2 + y**2)
    metric = Matrix([[profile, -1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    inverse = metric.inv()
    assert metric.det() == -1

    field = zeros(4)
    field[0, 2] = amplitude * cos(angle)
    field[0, 3] = amplitude * sin(angle)
    field -= field.T
    for a, b, c in combinations(range(4), 3):
        assert diff(field[b, c], coordinates[a]) + diff(
            field[c, a], coordinates[b]
        ) + diff(field[a, b], coordinates[c]) == 0

    raised = inverse * field * inverse
    for b in range(4):
        assert sum(diff(raised[a, b], coordinates[a]) for a in range(4)) == 0

    stress = maxwell_stress(field, metric, inverse)
    expected = zeros(4)
    expected[0, 0] = amplitude**2
    assert stress == expected
    assert ricci_tensor(metric, coordinates) == 8 * pi * gravity * expected
    print("Exact Einstein–Maxwell wave checked for arbitrary A(u) and theta(u).")


def check_crossed_wave():
    px, py, qx, qy, beta = symbols("p_x p_y q_x q_y beta", real=True)
    metric = Matrix([[0, -1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    field = Matrix([[0, 0, px, py], [0, 0, qx, qy], [-px, -qx, 0, 0], [-py, -qy, 0, 0]])
    stress = maxwell_stress(field, metric, metric)
    time_axis = Matrix([1, 1, 0, 0]) / sqrt(2)
    assert (time_axis.T * stress * time_axis)[0].expand() == (px**2 + py**2 + qx**2 + qy**2) / 2

    positive = stress.subs({qx: beta, qy: 0})
    negative = stress.subs({qx: -beta, qy: 0})
    difference = positive - negative
    expected = zeros(4)
    expected[2:4, 2:4] = 2 * beta * Matrix([[-px, -py], [-py, px]])
    assert difference == expected
    response = Matrix([difference[2, 2], difference[2, 3]]).jacobian([px, py])
    assert response == -2 * beta * Matrix.eye(2)
    print("Reference sign reversal isolates two transverse stress components.")
    print("Their response recovers both incident polarizations for beta != 0.")


if __name__ == "__main__":
    check_exact_wave()
    check_crossed_wave()
