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
    layers: tuple = None  # (rho1, rho2, depth, rms relative error) of the two-layer fit, or None


class SoilModelModule(Module):
    def parse(self, raw):
        return parameters.parse(raw)

    def compute(self, p, requirements):
        values, chosen = domain.design(p.readings, p.adoption, p.seasonal_factor)
        layers = domain.fit_two_layer(p.readings, p.two_layer.depths_m, p.two_layer.factors, p.two_layer.terms) if p.two_layer else None
        return Results(values, chosen, max(values) / min(values) if min(values) > 0 else float("inf"), layers)

    def outputs(self, p, r):
        rows = [dict(spacing_m=x.spacing_m, resistance_ohm=x.resistance_ohm, resistivity_ohm_m=round(v, 1)) for x, v in zip(p.readings, r.apparent)]
        layers = dict(upper_ohm_m=round(r.layers[0], 1), lower_ohm_m=round(r.layers[1], 1), depth_m=r.layers[2],
                      rms_error_pct=round(100 * r.layers[3], 1)) if r.layers else None
        return [Output("soil.resistivity", round(r.design, 1), "ohm m"), Output("soil.measurements", rows, "-", "input"),
                Output("soil.two_layer", layers, "-")]

    def markers(self, p, r):
        w = words()
        rows = [f"| {w['spacing']} | {w['reading']} | {w['apparent']} |", "|---|---|---|"]
        rows += [f"| {compact(x.spacing_m)} | {compact(x.resistance_ohm)} | {compact(round(v, 1))} |" for x, v in zip(p.readings, r.apparent)]
        return {"TABLE_READINGS": "\n".join(rows), "ADOPTION": w["adoption"][p.adoption], "SEASONAL": compact(p.seasonal_factor),
                "DESIGN": compact(round(r.design, 1)), "READINGS": str(len(p.readings)), "TWO_LAYER": self._layers(p, r, w),
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in self._matters(r, w)) or w["no_matters"]}

    @staticmethod
    def _layers(p, r, w):
        if not r.layers:
            return w["uniform_only"]
        rho1, rho2, depth, error = r.layers
        return w["two_layer"].format(rho1=compact(round(rho1, 1)), rho2=compact(round(rho2, 1)), depth=compact(depth),
                                     error=compact(round(100 * error, 1)), terms=p.two_layer.terms)

    @staticmethod
    def _matters(r, w):
        return [w["layered"].format(ratio=compact(round(r.spread, 1)))] if r.spread > 3 else []

    def serialize(self, p, r):
        return dict(apparent=[round(v, 2) for v in r.apparent], design_ohm_m=round(r.design, 2))
