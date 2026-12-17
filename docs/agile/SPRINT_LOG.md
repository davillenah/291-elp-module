# Sprint log

Entries up to 2026-12-17. Every later entry is its own file in `sprint-log/`; `python tools/sprint_log.py` prints the whole log.

## 2026-12-07
- Harness created from the skeleton of `291-lv-module` (EP-001).
- Epics and their PRDs written from the structure of EPC-291.

## 2026-12-14: first modules (CHG-001)
Soil resistivity, earth electrodes, touch and step voltages and lightning risk, ported from EPC-291, with the invented example `industrial-site` running in both languages. Open: CHG-002 (verify the constants against the standards), CHG-003 (the rest of the discipline).

## 2026-12-14: protective conductor section (CHG-003)
`protective-conductor` (ELP-MC-05): Table 771.18.III, the k1/k2 scaling of 771-C.II and the adiabatic check of
771-C.3.1.1, with the k values of Tables 771-C.III, 771-C.V and 771.19.II read from AEA 90364-7-771 into
`knowledge/standards` (PDF pp. 138, 147, 202, 203), pending review. Tests: 112 OK.

## 2026-12-15
- Owner decision: IEC 62305 (IRAM 2184) and IEEE 80 are the base standards of CHG-002; waiting for the documents in the library.

## 2026-12-15: legacy reference of EPC-291
The old grounding and lightning engines are kept in `docs/legacy-reference/`, reference only. The old platform had no
two-layer soil model, so CHG-003 starts from the standards.

## 2026-12-08: ownership, steps 1 and 2
Three commands let whoever coordinates avoid touching this harness's files: `import` (lists an envelope under this project's
own imports), `questionnaire apply --answers` (saves the given answers as this project's own, then applies them) and `show`
(project, questions, answers, requests, read-only JSON). Existing commands and outputs are unchanged.

## 2026-12-08: H-04, one place for the project paths
`Project` now builds every path used to read `project.json`, the inputs, their translations and the provenance and assets of a
project: new `document_file`, `read_document`, `inputs_file`, `translation_files` and `copy_inputs`. The sites that built those
paths by themselves now call them. Nothing else changed: same layout, same files, same output. `tests/unit/test_project_facade.py`
lists every line outside `core/project.py` that still builds such a path, with the reason it is not a read of project data.

## 2026-12-08: the data of a project is written only through Project
The design loop, the questionnaire and scaffold no longer write project data themselves: `Project` has `write_document`, `write_inputs`, `write_translation`, `write_pending`, `record_decision`, `write_questionnaire` and `write_questionnaire_text`. The layout stays the one of this harness (project file and inputs in view); `Project` also answers `translation_file`, `pending_file` and `questionnaire_directory`. Same layout, files and output. `tests/unit/test_project_writes_audit.py` lists every file that still writes, with the matrix row it belongs to; `test_project_writers.py` fixes the writers.

## 2026-12-08: permanent tests for the writes and the simulation snapshot
Two test files: `test_data_flows.py` runs the design loop (`pending`, `apply`, the history of decisions) and the creation of a project (`create`, `from_project`) on real projects, and `test_simulation_snapshot.py` runs a whole `simulate` on a project with no modules and checks the copy of the inputs and of the project file. Before them, line coverage showed that no executed test reached those lines in most harnesses. Tests only; no source changed.
