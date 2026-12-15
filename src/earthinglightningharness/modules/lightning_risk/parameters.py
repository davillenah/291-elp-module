"""The structure, the lightning of the site, the risk components and the air terminals. Every value is declared by the
project: the probabilities, losses, location factor, tolerable risk and sphere radius stay `pending review`."""
from dataclasses import dataclass

from earthinglightningharness.core.errors import ParameterError
from earthinglightningharness.core.parameters import ParameterReader


@dataclass(frozen=True)
class Component:
    name: str
    probability: float
    loss: float


@dataclass(frozen=True)
class Terminal:
    id: str
    height_m: float
    points_m: tuple  # heights of the parts that must be protected around it


@dataclass(frozen=True)
class Parameters:
    length_m: float
    width_m: float
    height_m: float
    flash_density: float  # flashes per km2 per year, declared, or 0 to derive it from the thunderstorm days
    thunderstorm_days: float
    density_coefficient: float
    density_exponent: float
    location_factor: float
    components: tuple
    tolerable_risk: float
    level: str
    sphere_radius_m: float
    terminals: tuple


def parse(raw):
    r = ParameterReader(raw, "lightning-risk")
    s = ParameterReader(r.raw("structure"), "lightning-risk.structure")
    f = ParameterReader(r.raw("flashes"), "lightning-risk.flashes")
    density = f.number("density_per_km2_year", minimum=0, default=0.0)
    days = f.number("thunderstorm_days", minimum=0, default=0.0)
    if not density and not days:
        raise ParameterError("lightning-risk.flashes: give the flash density or the thunderstorm days")
    components = tuple(Component(c.text("name"), c.number("probability", minimum=0, maximum=1), c.number("loss", minimum=0, maximum=1))
                       for c in r.items("components"))
    level = ParameterReader(r.raw("protection"), "lightning-risk.protection")
    terminals = tuple(Terminal(t.text("id"), t.number("height_m", minimum=0.1), t.series("protect_heights_m")) for t in level.items("terminals"))
    return Parameters(s.number("length_m", minimum=0.1), s.number("width_m", minimum=0.1), s.number("height_m", minimum=0.1), density, days,
                      f.number("coefficient", minimum=0) if days and not density else 0.0, f.number("exponent", minimum=0) if days and not density else 0.0,
                      r.number("location_factor", minimum=0.01), components, r.number("tolerable_risk", minimum=1e-9, maximum=1),
                      level.text("level"), level.number("sphere_radius_m", minimum=1), terminals)
