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
