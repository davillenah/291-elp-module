"""Plugin facade of the section of the protective conductors."""
from dataclasses import dataclass
from pathlib import Path

from earthinglightningharness.contracts.envelope import Output
from earthinglightningharness.core import language
from earthinglightningharness.core.formatting import compact
from earthinglightningharness.core.module import Module
from earthinglightningharness.core.storage import read_json
from earthinglightningharness.knowledge.standards import Standards
from earthinglightningharness.modules.protective_conductor import domain, parameters

HERE = Path(__file__).parent


def words():
    return read_json(HERE / f"words.{language.current()}.json")


@dataclass(frozen=True)
class Check:
    circuit: object
    k_line: float
    k_pe: float
    by_line: float
    adiabatic: float
    required: float  # standard size, or None when the list of sizes stops short
    time_out_of_range: bool


def _r(value):
    return compact(round(value, 2))


class ProtectiveConductorModule(Module):
    def parse(self, raw):
        return parameters.parse(raw, Standards())

    def compute(self, p, requirements):
        return tuple(self._check(p, c) for c in p.circuits)

    @staticmethod
    def _check(p, c):
        k_line, k_pe = p.k_line[(c.line_insulation, c.line_material)], p.k_pe[(c.arrangement, c.pe_insulation, c.pe_material)]
        ratio = 1.0 if c.pe_material == c.line_material else k_line / k_pe
        by_line, heat = domain.by_line(c.line_mm2, p.steps, ratio), domain.adiabatic(c.fault_a, c.time_s, k_pe)
        lo, hi = p.time_range
        return Check(c, k_line, k_pe, by_line, heat, domain.next_size(max(by_line, heat), p.sizes), not lo <= c.time_s <= hi)

    def outputs(self, p, r):
        rows = [dict(circuit=x.circuit.id, required_mm2=x.required, declared_mm2=x.circuit.declared_mm2 or None) for x in r]
        return [Output("protection.pe_sections", rows, "mm2")]

    def markers(self, p, r):
        w = words()
        head = [f"| {w['circuit']} | {w['line']} | {w['pe_kind']} | k₁ / k₂ | {w['by_line']} | {w['fault']} | {w['adiabatic']} | {w['required']} | {w['declared']} |",
                "|---|---|---|---|---|---|---|---|---|"]
        rows = [f"| {x.circuit.id} | {compact(x.circuit.line_mm2)} {w['materials'][x.circuit.line_material]} | "
                f"{w['materials'][x.circuit.pe_material]}, {w['arrangements'][x.circuit.arrangement]} | {compact(x.k_line)} / {compact(x.k_pe)} | "
                f"{_r(x.by_line)} | {compact(round(x.circuit.fault_a))} A, {compact(x.circuit.time_s)} s | {_r(x.adiabatic)} | "
                f"{compact(x.required) if x.required else w['none']} | {self._declared(x, w)} |" for x in r]
        return {"STANDARD": w["standards"][p.standard], "SIZES": ", ".join(compact(s) for s in p.sizes),
                "T_MIN": compact(p.time_range[0]), "T_MAX": compact(p.time_range[1]), "TABLE": "\n".join(head + rows),
                "COUNT": str(len(r)), "SHORT": str(sum(1 for x in r if self._short(x))),
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in self._matters(r, w)) or w["no_matters"]}

    @staticmethod
    def _short(x):
        return x.required is None or (x.circuit.declared_mm2 and x.circuit.declared_mm2 < x.required)

    @staticmethod
    def _declared(x, w):
        if not x.circuit.declared_mm2:
            return w["not_declared"]
        return f"{compact(x.circuit.declared_mm2)} ({w['complies'] if x.required and x.circuit.declared_mm2 >= x.required else w['fails']})"

    def _matters(self, r, w):
        found = []
        for x in r:
            if x.required is None:
                found.append(w["matters"]["no_size"].format(circuit=x.circuit.id, value=_r(max(x.by_line, x.adiabatic))))
            elif x.circuit.declared_mm2 and x.circuit.declared_mm2 < x.required:
                found.append(w["matters"]["short"].format(circuit=x.circuit.id, declared=compact(x.circuit.declared_mm2), required=compact(x.required)))
            if x.time_out_of_range:
                found.append(w["matters"]["time"].format(circuit=x.circuit.id, time=compact(x.circuit.time_s)))
        return found + [w["matters"]["review"]]

    def serialize(self, p, r):
        return dict(checks=[dict(circuit=x.circuit.id, by_line=x.by_line, adiabatic=x.adiabatic, required=x.required) for x in r])

    def blockers(self, p, r):
        w = words()
        return [self._matters((x,), w)[0] for x in r if self._short(x)]
