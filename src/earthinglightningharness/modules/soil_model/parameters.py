"""Wenner readings and how the design value is adopted from them."""
from dataclasses import dataclass

from earthinglightningharness.core.errors import ParameterError
from earthinglightningharness.core.parameters import ParameterReader

ADOPTIONS = ("mean", "max")


@dataclass(frozen=True)
class Reading:
    spacing_m: float
    resistance_ohm: float


@dataclass(frozen=True)
class Parameters:
    readings: tuple
    adoption: str  # mean or max of the apparent resistivities
    seasonal_factor: float  # the measurement is multiplied by it to cover the dry season


def parse(raw):
    reader = ParameterReader(raw, "soil-model")
    readings = tuple(Reading(r.number("spacing_m", minimum=0.1), r.number("resistance_ohm", minimum=0)) for r in reader.items("readings"))
    adoption = reader.text("adoption")
    if adoption not in ADOPTIONS:
        raise ParameterError(f"soil-model.adoption: use one of {', '.join(ADOPTIONS)}")
    return Parameters(readings, adoption, reader.number("seasonal_factor", minimum=1))
