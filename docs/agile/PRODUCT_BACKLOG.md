# Product backlog

Macro backlog: one line per epic. Each epic has its PRD with the stories; the stories enter the sprint backlog only when
the epic is started. `CHG` is a change left open by an earlier modification. Priority: 1 highest. Status: open,
in progress, blocked, done. No project data here.

Scope: earthing and lightning protection engineering harness. One discipline is finished before the next starts.

## Epics
| ID | Epic | Goal | PRD | Priority | Status |
|---|---|---|---|---|---|
| EP-001 | Foundation | Engine ready and the shared facts of every earthing-lightning study in one design basis, fed by standards data. | `docs/specs/epics/EP-001-foundation.md` | 1 | in progress |
| EP-002 | Soil and earthing grid | Design an earthing system that is safe under the worst fault. | `docs/specs/epics/EP-002-soil-and-earthing-grid.md` | 1 | done 2026-12-14 |
| EP-003 | Lightning protection | Decide whether a structure needs protection and design it. | `docs/specs/epics/EP-003-lightning-protection.md` | 2 | in progress |
| EP-004 | Bonding and surge protection | Equalise potentials and coordinate surge protective devices. | `docs/specs/epics/EP-004-bonding-and-surge-protection.md` | 2 | open |
| EP-005 | Deliverables | Issue the documents of the discipline in Spanish and English, rebuilt from templates on every run. | `docs/specs/epics/EP-005-deliverables.md` | 3 | open |
| EP-006 | Contracts and integration | Exchange data with the other harnesses only through the versioned communication contract. | `docs/specs/epics/EP-006-contracts-and-integration.md` | 2 | open |

## Changes
| ID | Change | Impact | Affected paths | Priority | Status |
|---|---|---|---|---|---|
| CHG-001 | First modules, ported from EPC-291: `soil-model` (Wenner), `earthing-grid` (rods, conductor, grid, TT limit), `touch-step-voltage` (IEEE 80 forms, rise of potential) and `lightning-risk` (exposure, risk, rolling sphere), with the invented example `industrial-site` in both languages. Every constant is a project input `pending review` | first deliverables of the discipline | `modules/`, `examples/industrial-site` | 1 | done 2026-12-14 |
| CHG-002 | The constants of the earthing and lightning methods (IEEE 80 body coefficients, flash density, location factor, tolerable risk, sphere radii, probabilities and losses of IEC 62305-2, utilisation factor of rods) come from the author's memory in EPC-291: read them in the standards of `library/` and record them in `knowledge/standards`. 2026-12-14: verified against AEA 90364-7-771 (2006) and recorded: the TT limit (UL 24 V, column 3 = half of column 2, 40 ohm permanent; Table 771.3.I, PDF p. 20) and the rod and horizontal conductor formulas (771-C.10, PDF pp. 209-210), which match `earthing-grid`. Still unverified because the library holds neither IEEE 80 nor IEC 62305: the body coefficients and factors of `touch-step-voltage`, the grid formula (Sverak), the flash density, location factor, tolerable risk, sphere radii, probabilities and losses of `lightning-risk` | values not verified | `knowledge/standards`, example inputs | 1 | in progress |
| CHG-003 | Still to port or build: two-layer soil model, `lps-design` (air terminals, down conductors, earth termination of the protection), the touch and step voltages of the real grid layout, the plate electrode and the PE and bonding sections (EP-004), and the handoff to the drawing harness | discipline partial | new modules | 2 | in progress 2026-12-14: the PE section is done as `protective-conductor` (ELP-MC-05): Table 771.18.III by the line section, times k1/k2 for another material (771-C.II), and the adiabatic check of 771-C.3.1.1 with k of Tables 771-C.III, 771-C.V and 771.19.II, all read from the standard (PDF pp. 138, 147, 202, 203) into `knowledge/standards`. 2026-12-15: the two-layer earth is fitted to the Wenner readings by the image series, over the depths and reflection factors the project declares, published as `soil.two_layer` for information (the design resistivity is unchanged). Still open: `lps-design`, touch and step of the real grid layout, plate electrode, bonding sections, handoff to drawing |
| CHG-004 | The modules take the norm values as project inputs; EP-002 asks that they be read from `knowledge/standards`. `earthing-grid` should take the TT limit from `aea-90364-7-771/tt-protective-earth-resistance` by the rated residual current, and say so in its report | values typed per project | `modules/earthing_grid`, `knowledge/standards` | 2 | done 2026-12-14: `limit` may name `standard: aea-90364-7-771` with `rcd_a`; UL, the adoption factor and the permanent largest come from the table, the report says so, and a test checks that the stored rule gives every row of Table 771.3.I. Declared values remain for other jurisdictions |
