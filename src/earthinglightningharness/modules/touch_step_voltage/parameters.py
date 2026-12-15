"""The fault, the surface and the body model. Every value is declared by the project (pending review)."""
from dataclasses import dataclass

from earthinglightningharness.core.parameters import ParameterReader


@dataclass(frozen=True)
class Parameters:
    fault_current_a: float  # part of the earth fault current that flows through this earthing
    clearing_time_s: float
    surface_resistivity_ohm_m: float
    surface_factor: float  # derating of the surface layer, 1 without one
    body_coefficient: float  # k of I_B = k / sqrt(t)
    body_weight_kg: float
    body_resistance_ohm: float
    touch_factor: float
    step_factor: float


def parse(raw):
    r = ParameterReader(raw, "touch-step-voltage")
    return Parameters(r.number("fault_current_a", minimum=0.001), r.number("clearing_time_s", minimum=0.03, maximum=3),
                      r.number("surface_resistivity_ohm_m", minimum=1), r.number("surface_factor", minimum=0.1, maximum=1),
                      r.number("body_coefficient", minimum=0.01), r.number("body_weight_kg", minimum=20), r.number("body_resistance_ohm", minimum=100),
                      r.number("touch_factor", minimum=0), r.number("step_factor", minimum=0))
