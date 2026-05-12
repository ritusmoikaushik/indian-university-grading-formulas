# Changelog

All notable changes to this dataset are recorded here. Versions follow [Semantic Versioning](https://semver.org/) where:

- **Major** — breaking schema change (renaming or removing a field)
- **Minor** — adding a university, adding an optional field
- **Patch** — formula correction, source link update, grade-table fix

## [1.1.0] — 2026-05-12

Formula correction for VTU, repeal flag for Mumbai University, and degree-classification data added for twelve universities.

### Corrected

- **VTU formula changed from `(CGPA − 0.75) × 10` to `CGPA × 10`.** VTU's own page at `vtu.ac.in/en/cgpa-standard-formula/` scopes the subtraction formula to the 2015 / 2017 / 2018 schemes only. The 2021 / 2022 schemes (under which all current B.E./B.Tech students graduate) use a straight `CGPA × 10`. The 1.0.0 entry was wrong for the majority of current VTU users. `a` updated 10 → 10, `b` updated 7.5 → 0, `formula_type` updated `linear` → `multiply`. The older-scheme formula and its 7.75 / 6.75 / 5.75 / 4.75 classification anchors are now documented in `source_note` and `distinction_rule`. Consumers calculating percentages for VTU 2018-scheme alumni should subtract 0.75 from the CGPA before multiplying by 10.

### Added (optional fields, all backward-compatible)

- **`verified_date`** (per university, ISO 8601 date) — when each entry was last re-checked against its source document. Replaces the implicit promise of top-level `last_updated`. All 15 universities now carry a `verified_date`.
- **`classifications`** (per university, array) — degree-class thresholds. Each element has `name`, `min_cgpa` (lower bound, inclusive), `cls` (CSS class hint: `distinction` | `first-class` | `second-class` | `pass`), and an optional `caveat` string for backlog / first-appearance rules. Twelve universities now have this: Anna, AKTU, VTU, MAKAUT, JNTUH, GTU, SPPU, RGPV, Delhi University, SRM, Calcutta University, Amity. Empty for VIT (no source) and CBSE (school board, no degree classifications). Mumbai stays empty per the repeal (see below).
- **`distinction_rule`** (per university, long string) — prose explanation of the gating conditions for the highest classification. Different universities have meaningfully different rules — first-attempt only, no-backlog-ever, CGPA-floor-every-semester, or no condition — and the rule is the only place a student can read it without trawling the ordinance. Twelve universities now have this; same coverage as `classifications`.

### Mumbai University — formula repealed

Mumbai University's Board of Examination and Evaluation issued Circular `Exam/Result/803 of 2026` on 1 January 2026, repealing the `(CGPA × 7.1) + 11` general-faculty formula and the `(CGPA × 7.4) + 12` engineering formula. Mumbai no longer applies a CGPA-to-percentage formula; instead the affiliated college now computes percentage from actual semester marks (total marks obtained ÷ total maximum marks × 100), and the University issues a conversion certificate on request only. The Mumbai entry in this dataset now carries:

- `repealed: true`
- `repealed_date: "2026-01-01"`
- `repealed_by_circular: "Exam/Result/803 of 2026"`
- `repealed_by_circular_url` (link to the circular)
- `new_method` (prose describing the actual-marks conversion)

The pre-2026 `(CGPA × 7.1) + 11` formula and `a` / `b` coefficients are retained for back-calculating implied CGPAs on older transcripts.

### Source quality notes

Most Indian university regulations are published as image-scanned (CCITT-fax or JPEG-in-PDF) documents that aren't OCR-readable. The cutoffs in this release were cross-checked between the official PDF (where text-extractable) and third-party transcriptions; the `source` string on each university entry names the cross-check path so consumers can audit it. Where multiple third-party transcriptions disagreed, the dataset adopted the figures that algebraically aligned with each university's own published conversion formula (conventional 75 / 60 / 50 / 40 percentage bands).

### Coverage gaps

- **VIT** has no `classifications` block. The VIT Vellore / Chennai / Bhopal regulations PDFs were all either image-scanned or returned SSL handshake errors when fetched; no third-party transcription found that lists VIT's classification cutoffs explicitly. Will be added in a future release when a text-readable source is available.

## [1.0.0] — 2026-04-26

Initial public release.

- 15 verified universities: VTU, Anna University, AKTU, Mumbai University, SPPU, JNTUH, GTU, RGPV, Delhi University, Calcutta University, Amity University, SRM, VIT, CBSE, MAKAUT
- Top-level metadata wrapper: `version`, `last_updated`, `license`, `attribution`, `count`
- Each university entry has the human-readable `formula`, the linear coefficients (`a`, `b`), the grade-to-points table, and a citation to the source circular or regulation
