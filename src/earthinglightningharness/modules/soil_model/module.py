"""Plugin facade of the soil resistivity."""
from dataclasses import dataclass
from pathlib import Path

from earthinglightningharness.contracts.envelope import Output
from earthinglightningharness.core import language
from earthinglightningharness.core.formatting import compact
from earthinglightningharness.core.module import Module
from earthinglightningharness.core.storage import read_json
from earthinglightningharness.modules.soil_model import domain, parameters

HERE = Path(__file__).parent


def words():
    return read_json(HERE / f"words.{language.current()}.json")


@dataclass(frozen=True)
class Results:
    apparent: tuple
    design: float
    spread: float  # largest over smallest apparent resistivity


class SoilModelModule(Module):
    def parse(self, raw):
        return parameters.parse(raw)

    def compute(self, p, requirements):
        values, chosen = domain.design(p.readings, p.adoption, p.seasonal_factor)
        return Results(values, chosen, max(values) / min(values) if min(values) > 0 else float("inf"))

    def outputs(self, p, r):
        rows = [dict(spacing_m=x.spacing_m, resistance_ohm=x.resistance_ohm, resistivity_ohm_m=round(v, 1)) for x, v in zip(p.readings, r.apparent)]
        return [Output("soil.resistivity", round(r.design, 1), "ohm m"), Output("soil.measurements", rows, "-", "input")]

    def markers(self, p, r):
        w = words()
        rows = [f"| {w['spacing']} | {w['reading']} | {w['apparent']} |", "|---|---|---|"]
        rows += [f"| {compact(x.spacing_m)} | {compact(x.resistance_ohm)} | {compact(round(v, 1))} |" for x, v in zip(p.readings, r.apparent)]
        return {"TABLE_READINGS": "\n".join(rows), "ADOPTION": w["adoption"][p.adoption], "SEASONAL": compact(p.seasonal_factor),
                "DESIGN": compact(round(r.design, 1)), "READINGS": str(len(p.readings)),
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in self._matters(r, w)) or w["no_matters"]}

    @staticmethod
    def _matters(r, w):
        return [w["layered"].format(ratio=compact(round(r.spread, 1)))] if r.spread > 3 else []

    def serialize(self, p, r):
        return dict(apparent=[round(v, 2) for v in r.apparent], design_ohm_m=round(r.design, 2))
