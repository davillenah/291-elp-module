"""Lightning exposure, risk and rolling sphere. Pure; metres, flashes per year.

Ported from EPC-291 (`calculation/lightning/risk`, ADR 0006):
- flash density from the thunderstorm days N_g = c Td^e, unless the project declares N_g;
- collection area of an isolated structure A_d = L W + 2 (3 H)(L + W) + pi (3 H)^2;
- dangerous events N_D = N_g A_d C_d 1e-6;
- risk R = sum of N_D P L over the components, against the tolerable risk;
- radius protected by a vertical terminal of height H at the height h, sphere of radius R_s:
  r = sqrt(H (2 R_s - H)) - sqrt(h (2 R_s - h)), zero above the terminal.
"""
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Exposure:
    density: float
    area_m2: float
    events: float
    risks: tuple  # (name, risk)
    total: float


def density(p):
    return p.flash_density or p.density_coefficient * p.thunderstorm_days ** p.density_exponent


def collection_area(length, width, height):
    return length * width + 2 * (3 * height) * (length + width) + math.pi * (3 * height) ** 2


def exposure(p):
    ng = density(p)
    area = collection_area(p.length_m, p.width_m, p.height_m)
    events = ng * area * p.location_factor * 1e-6
    risks = tuple((c.name, events * c.probability * c.loss) for c in p.components)
    return Exposure(ng, area, events, risks, sum(r for _, r in risks))


def protected_radius(terminal_m, point_m, sphere_m):
    """None when the terminal is taller than the sphere radius (the method does not apply)."""
    if terminal_m > sphere_m:
        return None
    if point_m >= terminal_m:
        return 0.0
    return max(math.sqrt(terminal_m * (2 * sphere_m - terminal_m)) - math.sqrt(point_m * (2 * sphere_m - point_m)), 0.0)
