# ADR 0006: modules are ported from EPC-291 once, then evolve here
**Decision.** The engines and norm data of `EPC-291` for this discipline are the starting point of the modules. Each is
copied once, split into `domain`, `parameters`, `presenter` and `record`, fed by `knowledge/standards` instead of
embedded tables, and given a manifest, templates in both languages and an example.
**Why.** The methods exist and were tested there; the structure of this harness is different (plugins, contract,
i18n, simulations), so a straight copy would not fit.
**Consequence.** Every ported module records its origin below. Nothing imports from `EPC-291`. PDFs, golden files and
project data are never copied. Norm values keep the status `pending review` until a person approves them.

## Origins
| Module | Source in EPC-291 (`harness/src/engines/` unless stated) | Ported |
|---|---|---|
| earthing grid | calculation/grounding (`aea_earthing.py`: rod, horizontal conductor, grid by Sverak, TT limit, rods needed) and calculation/lightning (`earthing_safety.py`: touch and step voltages, rise of potential) | 2026-12-14, `soil-model`, `earthing-grid`, `touch-step-voltage`; the plate electrode, the PE and bonding sections and the fault loop stay out (EP-004) |
| lightning | calculation/lightning (`risk.py`) | 2026-12-14, `lightning-risk`; the reference table of the old engine was not copied: every constant (flash density coefficients, location factor, tolerable risk, sphere radius, probabilities and losses) is a project input `pending review`, because its own record said no primary standard was read |
