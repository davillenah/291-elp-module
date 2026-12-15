"""The electrodes the project designs and the limit of its earthing system. Every value is declared by the project."""
from dataclasses import dataclass

from earthinglightningharness.core.parameters import ParameterReader


@dataclass(frozen=True)
class Rods:
    count: int
    length_m: float
    diameter_m: float
    utilisation: float  # share of the parallel resistance the rods really give (mutual influence)


@dataclass(frozen=True)
class Conductor:
    length_m: float
    diameter_m: float
    depth_m: float


@dataclass(frozen=True)
class Grid:
    area_m2: float
    conductor_m: float
    depth_m: float


@dataclass(frozen=True)
class Limit:
    rcd_a: float  # rated residual current of the protection
    touch_v: float  # conventional touch voltage limit
    adoption_factor: float  # share of UL / I_dn adopted
    largest_ohm: float  # permanent largest resistance


@dataclass(frozen=True)
class Parameters:
    rods: object
    conductor: object
    grid: object
    limit: Limit


def _optional(reader, key, build):
    return build(ParameterReader(reader.raw(key), f"earthing-grid.{key}")) if reader.raw(key, None) else None


def parse(raw):
    reader = ParameterReader(raw, "earthing-grid")
    rods = _optional(reader, "rods", lambda r: Rods(r.integer("count", minimum=1), r.number("length_m", minimum=0.3), r.number("diameter_m", minimum=0.005),
                                                   r.number("utilisation", minimum=0.1, maximum=1)))
    conductor = _optional(reader, "conductor", lambda r: Conductor(r.number("length_m", minimum=0.5), r.number("diameter_m", minimum=0.002),
                                                                   r.number("depth_m", minimum=0.1)))
    grid = _optional(reader, "grid", lambda r: Grid(r.number("area_m2", minimum=1), r.number("conductor_m", minimum=1), r.number("depth_m", minimum=0.1)))
    limit = ParameterReader(reader.raw("limit"), "earthing-grid.limit")
    return Parameters(rods, conductor, grid, Limit(limit.number("rcd_a", minimum=0.001), limit.number("touch_v", minimum=1),
                                                   limit.number("adoption_factor", minimum=0.1, maximum=1), limit.number("largest_ohm", minimum=0.1)))
