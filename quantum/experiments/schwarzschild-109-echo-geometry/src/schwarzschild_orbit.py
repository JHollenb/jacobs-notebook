"""Circular-orbit model used by the Schwarzschild replay."""

from dataclasses import dataclass
from fractions import Fraction
from math import sqrt

import numpy as np
from scipy.integrate import solve_ivp


@dataclass(frozen=True)
class CircularOrbit:
    radius: int
    timelike: bool = True

    @property
    def angular_momentum_squared(self):
        # For the photon orbit fix the affine scale by E=1. All units use M=1.
        return Fraction(self.radius**2, self.radius - 3) if self.timelike else Fraction(27)

    @property
    def acceleration_slope(self):
        return (self.angular_momentum_squared - 2 * self.timelike * self.radius) / self.radius**4

    def potential(self, radius):
        return (1 - 2 / radius) * (self.timelike + float(self.angular_momentum_squared) / radius**2)

    def clock_scale(self, clock, radius, energy):
        """Rate of proper or affine parameter per unit of the selected clock."""
        if clock == "proper_or_affine":
            return 1.0
        if clock == "killing":
            return (1 - 2 / radius) / energy
        if clock == "azimuth":
            return radius**2 / sqrt(self.angular_momentum_squared)
        raise ValueError(f"Unknown clock {clock!r}")

    def native_radius(self, clock, gap, offset):
        radius, velocity = self.radius + offset[0], offset[1]
        energy_sq = velocity**2 + self.potential(radius)
        energy = sqrt(energy_sq)
        angular_sq = float(self.angular_momentum_squared)

        def rhs(_, state):
            r, u = state
            # Factored radial force gives exactly zero at the declared circular state.
            force = (r - self.radius) * (angular_sq - self.timelike * (r + self.radius)) / r**4
            return self.clock_scale(clock, r, energy) * np.array([u, force])

        trajectory = solve_ivp(rhs, (0, gap), (radius, velocity), method="DOP853", rtol=2e-13, atol=2e-14)
        if not trajectory.success or trajectory.y[0].min() <= 2:
            raise RuntimeError("Native replay left its Schwarzschild exterior integration domain.")
        radii, velocities = trajectory.y
        residual = max(abs(velocities**2 + self.potential(radii) - energy_sq))
        return float(radii[-1]), float(residual)
