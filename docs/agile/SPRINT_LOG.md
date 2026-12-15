# Sprint log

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
