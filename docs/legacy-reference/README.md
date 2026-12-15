# Legacy reference: EPC-291 earthing and lightning engines

Read-only copy of the former `EPC-291` engines `grounding` and `lightning` (repository `291-EPC`, branch `dev`,
commit `180c862`, 2026-12-13), kept so that later ports never depend on the old archive. It is reference only:
nothing in `src/` or `tests/` imports it and the test suite does not run it. The four modules of this harness were
ported from it (see the ADRs); its constants were written from memory, not from a standard, and stay pending review.

The old platform had **no two-layer soil model**: CHG-003 is new work, to be taken from the standards in `library/`.
