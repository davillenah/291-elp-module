"""Plugin facade of the lightning risk and rolling sphere."""
from dataclasses import dataclass
from pathlib import Path

from earthinglightningharness.contracts.envelope import Output
from earthinglightningharness.core import language
from earthinglightningharness.core.formatting import compact
from earthinglightningharness.core.module import Module
from earthinglightningharness.core.storage import read_json
from earthinglightningharness.modules.lightning_risk import domain, parameters

HERE = Path(__file__).parent


def words():
    return read_json(HERE / f"words.{language.current()}.json")


@dataclass(frozen=True)
class Results:
    exposure: object
    needed: bool
    radii: tuple  # (terminal, point height, radius or None)


SUPERSCRIPT = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def _sci(value):
    """A small number as mantissa × 10 to a power, with the decimal mark of the language."""
    if value == 0:
        return "0"
    mantissa, exponent = f"{value:.2e}".split("e")
    return f"{compact(float(mantissa))} × 10{str(int(exponent)).translate(SUPERSCRIPT)}"


class LightningRiskModule(Module):
    def parse(self, raw):
        return parameters.parse(raw)

    def compute(self, p, requirements):
        found = domain.exposure(p)
        radii = tuple((t.id, h, domain.protected_radius(t.height_m, h, p.sphere_radius_m)) for t in p.terminals for h in t.points_m)
        return Results(found, found.total > p.tolerable_risk, radii)

    def outputs(self, p, r):
        e = r.exposure
        return [Output("lightning.risk", dict(density_per_km2_year=round(e.density, 3), collection_area_m2=round(e.area_m2, 1),
                                              events_per_year=e.events, total_risk=e.total, tolerable_risk=p.tolerable_risk,
                                              protection_needed=r.needed), "-"),
                Output("lightning.protection", dict(level=p.level, sphere_radius_m=p.sphere_radius_m,
                                                    radii=[dict(terminal=t, height_m=h, radius_m=None if x is None else round(x, 2)) for t, h, x in r.radii]), "m")]

    def markers(self, p, r):
        w, e = words(), r.exposure
        risks = [f"| {w['component']} | P | L | R |", "|---|---|---|---|"]
        risks += [f"| {c.name} | {compact(c.probability)} | {compact(c.loss)} | {_sci(x)} |" for c, (_, x) in zip(p.components, e.risks)]
        radii = [f"| {w['terminal']} | {w['terminal_height']} | {w['point']} | {w['radius']} |", "|---|---|---|---|"]
        heights = {t.id: t.height_m for t in p.terminals}
        radii += [f"| {t} | {compact(heights[t])} | {compact(h)} | {w['taller'] if x is None else compact(round(x, 2))} |" for t, h, x in r.radii]
        source = w["declared"] if p.flash_density else w["derived"].format(days=compact(p.thunderstorm_days), c=compact(p.density_coefficient),
                                                                            e=compact(p.density_exponent))
        return {"L": compact(p.length_m), "W": compact(p.width_m), "H": compact(p.height_m), "NG": compact(round(e.density, 3)), "NG_SOURCE": source,
                "AD": compact(round(e.area_m2, 1)), "CD": compact(p.location_factor), "ND": _sci(e.events), "TABLE_RISK": "\n".join(risks),
                "TOTAL": _sci(e.total), "RT": _sci(p.tolerable_risk), "VERDICT": w["needed"] if r.needed else w["not_needed"],
                "LEVEL": p.level, "SPHERE": compact(p.sphere_radius_m), "TABLE_RADII": "\n".join(radii),
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in self._matters(r, w)) or w["no_matters"]}

    @staticmethod
    def _matters(r, w):
        found = [w["needs_design"]] if r.needed else []
        found += [w["taller_matter"].format(terminal=t) for t, _, x in r.radii if x is None]
        found += [w["unprotected"].format(terminal=t, height=compact(h)) for t, h, x in r.radii if x == 0.0]
        return list(dict.fromkeys(found))

    def serialize(self, p, r):
        return dict(total=r.exposure.total, needed=r.needed, radii=[list(x) for x in r.radii])

    def blockers(self, p, r):
        return [w for w in self._matters(r, words()) if w != words()["needs_design"]]
