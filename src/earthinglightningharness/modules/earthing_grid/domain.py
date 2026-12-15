"""Resistance of earth electrodes in uniform soil and the limit of a TT earthing. Pure; ohm, metres, ohm metres.

Ported from EPC-291 (`calculation/grounding/aea_earthing`, ADR 0006):
- vertical rod: R = rho / (2 pi L) (ln(8 L / d) - 1);
- horizontal conductor: R = rho / (2 pi L) (ln(4 L / d) + ln(L / h) - 2 + 2 h / L - (h / L)^2 + h^4 / (2 L^4));
- grid (Sverak): R = rho (1 / L + 1 / sqrt(20 A) (1 + 1 / (1 + h sqrt(20 / A))));
- n rods in parallel with the utilisation factor eta: R = R1 / (n eta); different electrodes far enough apart in parallel;
- limit of a TT earthing: Ra <= min(k UL / I_dn, Ra largest).
"""
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Part:
    kind: str  # rods, conductor, grid
    resistance_ohm: float
    single_ohm: float  # one rod, or the part itself


def rod(rho, length, diameter):
    return rho / (2 * math.pi * length) * (math.log(8 * length / diameter) - 1)


def conductor(rho, length, diameter, depth):
    L, h = length, depth
    return rho / (2 * math.pi * L) * (math.log(4 * L / diameter) + math.log(L / h) - 2 + 2 * h / L - (h / L) ** 2 + h ** 4 / (2 * L ** 4))


def grid(rho, area, length, depth):
    return rho * (1 / length + 1 / math.sqrt(20 * area) * (1 + 1 / (1 + depth * math.sqrt(20 / area))))


def parallel(values):
    return 1 / sum(1 / v for v in values)


def limit(rcd_a, touch_v, factor, largest):
    return min(factor * touch_v / rcd_a, largest)


def rods_needed(single, target, utilisation):
    """The fewest identical rods in parallel that reach the target."""
    return max(1, math.ceil(single / (utilisation * target)))


def parts(rho, p):
    found = []
    if p.rods:
        one = rod(rho, p.rods.length_m, p.rods.diameter_m)
        found.append(Part("rods", one / (p.rods.count * p.rods.utilisation), one))
    if p.conductor:
        value = conductor(rho, p.conductor.length_m, p.conductor.diameter_m, p.conductor.depth_m)
        found.append(Part("conductor", value, value))
    if p.grid:
        value = grid(rho, p.grid.area_m2, p.grid.conductor_m, p.grid.depth_m)
        found.append(Part("grid", value, value))
    return tuple(found)
