# EP-002 Soil and earthing grid
Harness: `291-elp-module` · Priority: 1 · Status: open

## Goal
Design an earthing system that is safe under the worst fault.

## Scope
- Soil resistivity model.
- Grid and electrode resistance.
- Touch and step voltage limits.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] `soil-model` module.
- [ ] `earthing-grid` module.
- [ ] `touch-step-voltage` module.

## Source in EPC-291
calculation/grounding. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
