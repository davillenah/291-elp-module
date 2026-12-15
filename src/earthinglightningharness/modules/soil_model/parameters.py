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
class TwoLayer:
    """The search of a two-layer earth: the depths of the upper layer tried, the reflection factors tried, the terms of the series."""
    depths_m: tuple
    factors: tuple
    terms: int


@dataclass(frozen=True)
class Parameters:
    readings: tuple
    adoption: str  # mean or max of the apparent resistivities
    seasonal_factor: float  # the measurement is multiplied by it to cover the dry season
    two_layer: object = None  # TwoLayer, or None: the soil is taken as uniform only


def parse(raw):
    reader = ParameterReader(raw, "soil-model")
    readings = tuple(Reading(r.number("spacing_m", minimum=0.1), r.number("resistance_ohm", minimum=0)) for r in reader.items("readings"))
    adoption = reader.text("adoption")
    if adoption not in ADOPTIONS:
        raise ParameterError(f"soil-model.adoption: use one of {', '.join(ADOPTIONS)}")
    return Parameters(readings, adoption, reader.number("seasonal_factor", minimum=1), _two_layer(reader, readings))


def _range(reader, key, low, high):
    first, last, step = reader.series(key, length=3)
    if not low < first <= last < high or step <= 0:
        raise ParameterError(f"{reader._where(key)}: expected [first, last, step] with {low} < first <= last < {high} and step > 0")
    count = int(round((last - first) / step)) + 1
    return tuple(round(first + i * step, 6) for i in range(count))


def _two_layer(reader, readings):
    if reader.raw("two_layer", None) is None:
        return None
    if len(readings) < 3:
        raise ParameterError("soil-model.two_layer: a two-layer earth needs at least three readings")
    r = ParameterReader(reader.raw("two_layer"), "soil-model.two_layer")
    return TwoLayer(_range(r, "depth_m", 0, float("inf")), _range(r, "reflection_factor", -1, 1), r.integer("series_terms", minimum=1))
