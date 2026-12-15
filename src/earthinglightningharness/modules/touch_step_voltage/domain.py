"""Tolerable touch and step voltages and the screening of the rise of earth potential. Pure.

Ported from EPC-291 (`calculation/lightning/earthing_safety`, ADR 0006): I_B = k / sqrt(t);
E_touch = (R_B + f_t Cs rho_s) I_B; E_step = (R_B + f_s Cs rho_s) I_B; GPR = I R. A rise of potential under the
tolerable touch voltage needs no further study; above it the touch and step voltages of the real layout must be
calculated.
"""
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Result:
    body_current_a: float
    touch_v: float
    step_v: float
    gpr_v: float
    resistance_ohm: float


def check(p, resistance_ohm):
    body = p.body_coefficient / math.sqrt(p.clearing_time_s)
    surface = p.surface_factor * p.surface_resistivity_ohm_m
    return Result(body, (p.body_resistance_ohm + p.touch_factor * surface) * body, (p.body_resistance_ohm + p.step_factor * surface) * body,
                  p.fault_current_a * resistance_ohm, resistance_ohm)
