"""Check logarithmic spacing in rays, tree Green functions, and the 109-adic boost."""

import json
from fractions import Fraction
from math import factorial, log, sqrt
from pathlib import Path

from scipy.integrate import quad
from scipy.optimize import brentq
from sympy import Matrix, Rational

from golden_bridge_solver import roots_109


P = 109
RECEIPTS = Path(__file__).with_name("receipts")


def photon_sphere(charge):
    q2 = charge**2
    radius = (3+sqrt(9-8*q2))/2
    uc = 1/radius
    fc = 1-2*uc+q2*uc*uc
    critical_impact = radius/sqrt(fc)
    angular_rate = 1/critical_impact
    angular_instability = sqrt(1-2*q2*uc*uc)
    return uc, angular_rate, angular_instability


def ray_round_trip(offset, charge, observation_radius):
    """Total azimuth and Killing time between the two crossings of r=R."""
    uc, omega, gamma = photon_sphere(charge)
    q2 = charge**2
    cubic = -2+4*q2*uc
    deficit = omega**2*offset*(2+offset)/(1+offset)**2
    w = brentq(lambda x: x*x*(gamma*gamma+cubic*x-q2*x*x)-deficit, 0, uc, xtol=1e-16)
    u0 = uc-w
    upper = sqrt(1-1/(observation_radius*u0))
    impact = (1+offset)/omega

    def angle_density(t):
        d = u0*t*t
        # Factor the radial polynomial by the distance from the turning point.
        derivative = 2*u0*w*(3-4*q2*uc+2*q2*w)
        remaining = derivative+d*(-1+6*u0-6*q2*u0*u0)+d*d*(-2+4*q2*u0)-q2*d**3
        return 4*sqrt(u0)/sqrt(remaining)

    def time_density(t):
        u = u0*(1-t*t)
        return angle_density(t)/(impact*u*u*(1-2*u+q2*u*u))

    angle, angle_error = quad(angle_density, 0, upper, epsabs=1e-11, epsrel=1e-11)
    elapsed, time_error = quad(time_density, 0, upper, epsabs=1e-10, epsrel=1e-11)
    return {"total_azimuth_radians": angle, "killing_time_over_M": elapsed,
            "angle_quadrature_error": angle_error, "time_quadrature_error": time_error}


def round_trip_tower(radix, charge, observation_radius, depth):
    uc, omega, gamma = photon_sphere(charge)
    lyapunov = omega*gamma
    rows = []
    for e in range(1, depth+1):
        values = ray_round_trip(1/radix**e, charge, observation_radius)
        row = {"depth": e, **values}
        if rows:
            prior = rows[-1]
            dphi = row["total_azimuth_radians"]-prior["total_azimuth_radians"]
            dt = row["killing_time_over_M"]-prior["killing_time_over_M"]
            row["increment"] = {"angle": dphi, "time_over_M": dt, "angle_times_gamma": gamma*dphi,
                                "time_times_lyapunov": lyapunov*dt, "time_over_angle": dt/dphi}
        rows.append(row)
    return {"radix": radix, "charge_over_M": charge, "matching_radius_over_M": observation_radius,
            "photon_sphere_over_M": 1/uc, "omega_times_M": omega, "lyapunov_times_M": lyapunov,
            "predicted_angle_increment": log(radix)/gamma,
            "predicted_time_increment_over_M": log(radix)/lyapunov, "rows": rows}


def tree_quotient(p, loop, delta):
    a = Rational(1,p**delta)
    # The off-axis branches have already been eliminated via their exact
    # decaying solution. The remaining operator is a periodic tridiagonal one.
    operator = Matrix.eye(loop)*(a+1/a)
    for vertex in range(loop):
        operator[vertex,(vertex+1) % loop] -= 1
        operator[vertex,(vertex-1) % loop] -= 1
    source = Matrix([1]+[0]*(loop-1))
    solved = operator.inv()*source
    prefactor = 1/(1/a-a)
    exact = [prefactor*(a**distance+a**(loop-distance))/(1-a**loop) for distance in range(loop)]
    assert list(solved) == exact
    return {"edges": loop, "scaling_dimension": delta, "green_at_source_exact": str(solved[0]),
            "one_winding_weight_exact": str(a**loop), "minus_log_winding_weight": delta*loop*log(p)}


def residue(rational, modulus):
    return rational.numerator*pow(rational.denominator,-1,modulus) % modulus


def principal_log(unit, depth):
    modulus = P**depth
    u = (unit-1) % modulus
    assert u % P == 0
    return sum((-1)**(k+1)*pow(u,k,modulus)*pow(k,-1,modulus)
               for k in range(1,depth)) % modulus


def oriented_boost_logs():
    inputs=json.loads((RECEIPTS/"schwarzschild.json").read_text())["holonomy"][str(P)]
    previous=json.loads((RECEIPTS/"negative-geometry.json").read_text())["curvature_reversal"]
    result = {}
    for source in inputs:
        if source["digits"] != 1:
            continue
        eta = Fraction(source["rapidity"])
        rows = []
        for e in range(2,9):
            modulus = P**e
            principal = pow(roots_109(e)[0],108,modulus)
            generator_log = principal_log(principal,e)
            assert generator_log//P % P == 55
            gain = residue(sum(eta**k/factorial(k) for k in range(e)), modulus)
            boost_log = principal_log(gain,e)
            assert boost_log == residue(eta,modulus)
            backwards = pow(gain,-1,modulus)
            assert principal_log(backwards,e) == -boost_log % modulus
            k = (boost_log//P)*pow(generator_log//P,-1,modulus//P) % (modulus//P)
            assert pow(principal,k,modulus)==gain
            if e <= 6:
                assert k == previous[source["width"]][e-2]["golden_return_count"]
            rows.append({"precision": e, "log_golden_return_divided_by_p": generator_log//P,
                         "log_boost_divided_by_p": boost_log//P, "golden_return_count": k,
                         "reverse_count": -k % (modulus//P)})
        result[source["width"]] = rows
    return result


def quantum_logs():
    archive = json.loads((RECEIPTS/"negative-geometry.json").read_text())["depth_predictions"]
    rows=[]
    for value in archive:
        spread=value["position_support"]
        measured=value["fidelity_measured"]
        entropy=log(spread)
        assert abs(-log(measured)-entropy)<1e-12
        rows.append({"digits":value["digits"], "preserved_digits":value["preserved_digits"],
                     "position_entropy_nats":entropy, "minus_log_measured_fidelity":-log(measured)})
    return rows


def main():
    rays = {str(b):round_trip_tower(b,0,30,6) for b in (10,107,P,113)}
    squared = round_trip_tower(P*P,0,30,3)
    for even, coarse in zip(rays[str(P)]["rows"][1::2],squared["rows"],strict=True):
        assert even["killing_time_over_M"] == coarse["killing_time_over_M"]
        assert even["total_azimuth_radians"] == coarse["total_azimuth_radians"]
    radii_control = round_trip_tower(P,0,10,6)
    charged_control = round_trip_tower(P,0.9,30,6)
    for result in (*rays.values(),squared,radii_control,charged_control):
        final=result["rows"][-1]["increment"]
        target=log(result["radix"])
        assert abs(final["time_times_lyapunov"]-target)<5e-3
        assert abs(final["angle_times_gamma"]-target)<5e-3
    print(json.dumps({"schema":"109-logarithmic-geometry-v1", "regular_log_109":log(P),
        "golden_intervals_per_log_scale":log(P)/(2*log((1+sqrt(5))/2)),
        "schwarzschild_rays":rays, "radix_109_squared":squared,
        "endpoint_control":radii_control, "charged_control":charged_control,
        "tree_quotient": {p:[tree_quotient(p,e,delta) for delta in (1,2) for e in range(1,7)]
                          for p in (7,107,P,113)},
        "oriented_boost_logs":oriented_boost_logs(), "quantum_logs":quantum_logs()}, indent=2,allow_nan=False))


if __name__ == "__main__":
    main()
