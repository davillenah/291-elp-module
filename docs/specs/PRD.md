# Product requirements

## Purpose
Earthing and lightning protection engineering harness: produce earthing-lightning engineering calculation reports and data from validated project inputs, with traceable results.

## Users
A designer who owns the project data, and the licensed professional who reviews and signs.

## In scope
- Soil resistivity interpretation and earthing grid design.
- Touch and step voltages.
- Lightning risk assessment and lightning protection systems.
- Equipotential bonding and surge protection.
- Reports in Spanish or English, rebuilt from templates on every run, and numbered simulations with fictitious data.

## Out of scope
- Earthing arrangement checks of an installation (`291-lv-module`).
- Civil works (`291-csa-module`).
- Approval of engineering.

## Requirements
1. A change in an earlier module propagates through the whole pipeline.
2. Templates hold no project data and are never written by code.
3. Offline runs are reproducible.
4. Nothing private is published to the repository.
5. No norm value is hard-coded: it is read from `knowledge/standards` and stays `pending review` until a person approves it.

## Epics
| ID | Epic | PRD |
|---|---|---|
| EP-001 | Foundation | `docs/specs/epics/EP-001-foundation.md` |
| EP-002 | Soil and earthing grid | `docs/specs/epics/EP-002-soil-and-earthing-grid.md` |
| EP-003 | Lightning protection | `docs/specs/epics/EP-003-lightning-protection.md` |
| EP-004 | Bonding and surge protection | `docs/specs/epics/EP-004-bonding-and-surge-protection.md` |
| EP-005 | Deliverables | `docs/specs/epics/EP-005-deliverables.md` |
| EP-006 | Contracts and integration | `docs/specs/epics/EP-006-contracts-and-integration.md` |
