"""The circuits whose protective conductor is checked. Every value is declared by the project; the rules and the k values
come from the standard the project names."""
from dataclasses import dataclass

from earthinglightningharness.core.errors import ParameterError
from earthinglightningharness.core.parameters import ParameterReader

TABLE = "protective-conductor-section"
STANDARDS = ("aea-90364-7-771",)  # standards whose protective conductor rules are extracted and worded in the report
MATERIALS = ("copper", "aluminium", "steel")
ARRANGEMENTS = {"separate": 0, "in_cable": 1}  # grid of the k values of each arrangement in the extracted table
LINE_GRID = 2


@dataclass(frozen=True)
class Circuit:
    id: str
    line_mm2: float
    line_material: str
    line_insulation: str
    pe_material: str
    pe_insulation: str
    arrangement: str
    fault_a: float
    time_s: float
    declared_mm2: float  # 0: not declared


@dataclass(frozen=True)
class Parameters:
    standard: str
    sizes: tuple
    steps: tuple  # (largest line section or None, rule)
    k_line: dict  # (insulation, material) -> k of the line conductor
    k_pe: dict  # (arrangement, insulation, material) -> k of the protective conductor
    time_range: tuple
    circuits: tuple


def _grids(table):
    grids = table["grids"]
    k_pe = {}
    for arrangement, index in ARRANGEMENTS.items():
        columns = grids[index]["columns"]
        for row in grids[index]["rows"]:
            k_pe.update({(arrangement, row[0], m): row[columns.index(m)] for m in MATERIALS})
    columns = grids[LINE_GRID]["columns"]
    k_line = {(row[0], m): row[columns.index(m)] for row in grids[LINE_GRID]["rows"] for m in ("copper", "aluminium")}
    return k_line, k_pe


def _choice(reader, key, allowed):
    value = reader.text(key)
    if value not in allowed:
        raise ParameterError(f"{reader._where(key)}: expected one of {sorted(allowed)}, got {value!r}")
    return value


def _circuit(reader, k_line, k_pe):
    arrangement = _choice(reader, "pe_arrangement", ARRANGEMENTS)
    line = (_choice(reader, "line_insulation", {i for i, _ in k_line}), _choice(reader, "line_material", {m for _, m in k_line}))
    pe = (_choice(reader, "pe_insulation", {i for a, i, _ in k_pe if a == arrangement}), _choice(reader, "pe_material", MATERIALS))
    return Circuit(reader.text("id"), reader.number("line_mm2", minimum=0.5), line[1], line[0], pe[1], pe[0], arrangement,
                   reader.number("fault_current_a", minimum=0), reader.number("clearing_time_s", minimum=0),
                   reader.number("pe_mm2", minimum=0, default=0))


def parse(raw, standards):
    reader = ParameterReader(raw, "protective-conductor")
    standard = reader.text("standard")
    if standard not in STANDARDS:
        raise ParameterError(f"protective-conductor.standard: expected one of {list(STANDARDS)}, got {standard!r}")
    table = standards.table(standard, TABLE)
    k_line, k_pe = _grids(table)
    sizes = tuple(float(v) for v in reader.series("standard_sizes_mm2"))
    items = reader.raw("circuits")
    if not isinstance(items, list) or not items:
        raise ParameterError("protective-conductor.circuits: expected a non-empty list")
    circuits = tuple(_circuit(ParameterReader(item, f"protective-conductor.circuits[{i}]"), k_line, k_pe) for i, item in enumerate(items))
    steps = tuple((s["line_up_to_mm2"], s["pe"]) for s in table["rules"]["by_line_section"])
    return Parameters(standard, sizes, steps, k_line, k_pe, tuple(table["rules"]["adiabatic_time_s"]), circuits)
