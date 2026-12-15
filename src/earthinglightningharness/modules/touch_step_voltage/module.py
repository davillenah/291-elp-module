"""Plugin facade of the touch and step voltages."""
from pathlib import Path

from earthinglightningharness.contracts.envelope import Output
from earthinglightningharness.core import language
from earthinglightningharness.core.formatting import compact
from earthinglightningharness.core.module import Module
from earthinglightningharness.core.storage import read_json
from earthinglightningharness.modules.touch_step_voltage import domain, parameters

HERE = Path(__file__).parent


def words():
    return read_json(HERE / f"words.{language.current()}.json")


def _r(value, digits=1):
    return compact(round(value, digits))


class TouchStepVoltageModule(Module):
    def parse(self, raw):
        return parameters.parse(raw)

    def compute(self, p, requirements):
        return domain.check(p, float(requirements["earthing.resistance"]))

    def outputs(self, p, r):
        return [Output("safety.touch_step", dict(touch_v=round(r.touch_v, 1), step_v=round(r.step_v, 1), gpr_v=round(r.gpr_v, 1),
                                                 screening_ok=r.gpr_v <= r.touch_v), "V")]

    def markers(self, p, r):
        w = words()
        return {"FAULT": _r(p.fault_current_a), "TIME": compact(p.clearing_time_s), "RHO_S": compact(p.surface_resistivity_ohm_m),
                "CS": compact(p.surface_factor), "K": compact(p.body_coefficient), "WEIGHT": compact(p.body_weight_kg),
                "RB": compact(p.body_resistance_ohm), "FT": compact(p.touch_factor), "FS": compact(p.step_factor),
                "R": compact(round(r.resistance_ohm, 2)), "IB": compact(round(r.body_current_a, 4)), "TOUCH": _r(r.touch_v),
                "STEP": _r(r.step_v), "GPR": _r(r.gpr_v), "VERDICT": w["safe"] if r.gpr_v <= r.touch_v else w["over"],
                "OPEN_MATTERS": f"- {w['study']}" if r.gpr_v > r.touch_v else w["no_matters"]}

    def serialize(self, p, r):
        return r.__dict__

    def blockers(self, p, r):
        return [words()["study"]] if r.gpr_v > r.touch_v else []
