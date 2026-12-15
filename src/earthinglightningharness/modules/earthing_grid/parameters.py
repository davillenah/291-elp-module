"""The electrodes the project designs and the limit of its earthing system. Every value is declared by the project."""
from dataclasses import dataclass

from earthinglightningharness.core.errors import ParameterError
from earthinglightningharness.core.parameters import ParameterReader

TT_TABLE = "tt-protective-earth-resistance"
STANDARDS = ("aea-90364-7-771",)  # standards whose TT table is extracted and worded in the report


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
    standard: str = ""  # the standard the values come from; empty: declared by the project


@dataclass(frozen=True)
class Parameters:
    rods: object
    conductor: object
    grid: object
    limit: Limit


def _optional(reader, key, build):
    return build(ParameterReader(reader.raw(key), f"earthing-grid.{key}")) if reader.raw(key, None) else None


def parse(raw, standards):
    reader = ParameterReader(raw, "earthing-grid")
    rods = _optional(reader, "rods", lambda r: Rods(r.integer("count", minimum=1), r.number("length_m", minimum=0.3), r.number("diameter_m", minimum=0.005),
                                                   r.number("utilisation", minimum=0.1, maximum=1)))
    conductor = _optional(reader, "conductor", lambda r: Conductor(r.number("length_m", minimum=0.5), r.number("diameter_m", minimum=0.002),
                                                                   r.number("depth_m", minimum=0.1)))
    grid = _optional(reader, "grid", lambda r: Grid(r.number("area_m2", minimum=1), r.number("conductor_m", minimum=1), r.number("depth_m", minimum=0.1)))
    return Parameters(rods, conductor, grid, _limit(ParameterReader(reader.raw("limit"), "earthing-grid.limit"), standards))


def _limit(reader, standards):
    """The values of the limit, declared by the project or read from the table of the standard it names."""
    rcd = reader.number("rcd_a", minimum=0.001)
    name = reader.raw("standard", None)
    if name is None:
        return Limit(rcd, reader.number("touch_v", minimum=1), reader.number("adoption_factor", minimum=0.1, maximum=1),
                     reader.number("largest_ohm", minimum=0.1))
    if name not in STANDARDS:
        raise ParameterError(f"earthing-grid.limit.standard: use one of {', '.join(STANDARDS)}, or declare the values")
    for key in ("touch_v", "adoption_factor", "largest_ohm"):
        if reader.raw(key, None) is not None:
            raise ParameterError(f"earthing-grid.limit: {key} comes from {name}; do not declare it too")
    rules = standards.table(name, TT_TABLE)["rules"]
    return Limit(rcd, rules["touch_voltage_limit_v"], rules["adoption_factor"], rules["largest_permanent_ohm"], name)
