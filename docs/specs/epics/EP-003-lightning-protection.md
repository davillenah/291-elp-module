# EP-003 Lightning protection
Harness: `291-elp-module` · Priority: 2 · Status: open

## Goal
Decide whether a structure needs protection and design it.

## Scope
- Risk assessment.
- Protection level, rolling sphere and air termination.
- Down conductors and separation distance.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] `lightning-risk` module.
- [ ] `lps-design` module.

## Source in EPC-291
calculation/lightning. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
