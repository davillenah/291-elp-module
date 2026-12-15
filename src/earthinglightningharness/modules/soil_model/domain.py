"""Wenner method: the apparent resistivity of each reading is rho = 2 pi a R (a spacing, R reading). Pure.

Ported from EPC-291 (`calculation/grounding`, ADR 0006). The design value is the mean or the largest apparent
resistivity, multiplied by the seasonal factor the project declares.
"""
import math


def apparent(spacing_m, resistance_ohm):
    return 2 * math.pi * spacing_m * resistance_ohm


def design(readings, adoption, seasonal_factor):
    """(apparent resistivities, design resistivity) in ohm m."""
    values = tuple(apparent(r.spacing_m, r.resistance_ohm) for r in readings)
    chosen = max(values) if adoption == "max" else sum(values) / len(values)
    return values, chosen * seasonal_factor


def two_layer_apparent(rho1, k, depth_m, spacing_m, terms):
    """Wenner apparent resistivity over a two-layer earth (image series): upper layer ``rho1`` and ``depth_m`` deep,
    reflection factor ``k`` = (rho2 - rho1) / (rho2 + rho1)."""
    total = 0.0
    for n in range(1, terms + 1):
        r = 2 * n * depth_m / spacing_m
        total += k ** n * (1 / math.sqrt(1 + r * r) - 1 / math.sqrt(4 + r * r))
    return rho1 * (1 + 4 * total)


def fit_two_layer(readings, depths, factors, terms):
    """(rho1, rho2, depth, rms relative error) of the two-layer earth that best fits the readings: every depth and
    reflection factor of the grids is tried; for each, rho1 is the least squares value of the relative errors."""
    measured = [apparent(r.spacing_m, r.resistance_ohm) for r in readings]
    best = None
    for depth in depths:
        for k in factors:
            shape = [two_layer_apparent(1.0, k, depth, r.spacing_m, terms) / m for r, m in zip(readings, measured)]
            rho1 = sum(shape) / sum(x * x for x in shape)
            error = math.sqrt(sum((rho1 * x - 1) ** 2 for x in shape) / len(shape))
            if best is None or error < best[3]:
                best = (rho1, rho1 * (1 + k) / (1 - k), depth, error)
    return best
