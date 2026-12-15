"""Plugin facade of the earthing electrodes and grid."""
from dataclasses import dataclass
from pathlib import Path

from earthinglightningharness.contracts.envelope import Output
from earthinglightningharness.core import language
from earthinglightningharness.core.errors import ParameterError
from earthinglightningharness.core.formatting import compact
from earthinglightningharness.core.module import Module
from earthinglightningharness.core.storage import read_json
from earthinglightningharness.knowledge.standards import Standards
from earthinglightningharness.modules.earthing_grid import domain, parameters

HERE = Path(__file__).parent


def words():
    return read_json(HERE / f"words.{language.current()}.json")


@dataclass(frozen=True)
class Results:
    rho: float
    parts: tuple
    total: float
    limit: float
    rods_needed: int  # rods that alone would reach the limit, 0 when no rods are designed


def _round(value):
    return compact(round(value, 2))


class EarthingGridModule(Module):
    def parse(self, raw):
        p = parameters.parse(raw, Standards())
        if not (p.rods or p.conductor or p.grid):
            raise ParameterError("earthing-grid: design at least one electrode (rods, conductor or grid)")
        return p

    def compute(self, p, requirements):
        rho = float(requirements["soil.resistivity"])
        found = domain.parts(rho, p)
        target = domain.limit(p.limit.rcd_a, p.limit.touch_v, p.limit.adoption_factor, p.limit.largest_ohm)
        needed = domain.rods_needed(found[0].single_ohm, target, p.rods.utilisation) if p.rods else 0
        return Results(rho, found, domain.parallel([x.resistance_ohm for x in found]), target, needed)

    def outputs(self, p, r):
        parts = [dict(kind=x.kind, resistance_ohm=round(x.resistance_ohm, 3)) for x in r.parts]
        return [Output("earthing.resistance", round(r.total, 3), "ohm"), Output("earthing.limit", round(r.limit, 3), "ohm"),
                Output("earthing.electrodes", parts, "-")]

    def markers(self, p, r):
        w = words()
        rows = [f"| {w['part']} | {w['description']} | {w['resistance']} |", "|---|---|---|"]
        for x in r.parts:
            rows.append(f"| {w['kinds'][x.kind]} | {self._describe(p, x.kind, w)} | {_round(x.resistance_ohm)} |")
        complies = r.total <= r.limit
        return {"RHO": compact(round(r.rho, 1)), "TABLE_PARTS": "\n".join(rows), "TOTAL": _round(r.total), "LIMIT": _round(r.limit),
                "RCD_MA": compact(round(p.limit.rcd_a * 1000)), "UL": compact(p.limit.touch_v), "FACTOR": compact(p.limit.adoption_factor),
                "LARGEST": compact(p.limit.largest_ohm),
                "LIMIT_ORIGIN": w["from_standard"][p.limit.standard] if p.limit.standard else w["declared"], "VERDICT": w["complies"] if complies else w["fails"],
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in self._matters(p, r, w)) or w["no_matters"]}

    @staticmethod
    def _describe(p, kind, w):
        if kind == "rods":
            return w["rods"].format(count=p.rods.count, length=compact(p.rods.length_m), diameter=compact(round(p.rods.diameter_m * 1000, 1)),
                                    eta=compact(p.rods.utilisation))
        if kind == "conductor":
            return w["conductor"].format(length=compact(p.conductor.length_m), depth=compact(p.conductor.depth_m))
        return w["grid"].format(area=compact(p.grid.area_m2), length=compact(p.grid.conductor_m), depth=compact(p.grid.depth_m))

    @staticmethod
    def _matters(p, r, w):
        found = []
        if r.total > r.limit:
            found.append(w["over"].format(total=_round(r.total), limit=_round(r.limit)) + (w["more_rods"].format(count=r.rods_needed) if p.rods else ""))
        if len(r.parts) > 1:
            found.append(w["apart"])
        return found

    def serialize(self, p, r):
        return dict(rho=r.rho, parts=[x.__dict__ for x in r.parts], total=r.total, limit=r.limit, rods_needed=r.rods_needed)

    def blockers(self, p, r):
        return [self._matters(p, r, words())[0]] if r.total > r.limit else []
