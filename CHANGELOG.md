# Changelog

All notable changes to this dataset are recorded here. Versions follow [Semantic Versioning](https://semver.org/) where:

- **Major** — breaking schema change (renaming or removing a field)
- **Minor** — adding a university, adding an optional field
- **Patch** — formula correction, source link update, grade-table fix

## [1.0.0] — 2026-04-26

Initial public release.

- 15 verified universities: VTU, Anna University, AKTU, Mumbai University, SPPU, JNTUH, GTU, RGPV, Delhi University, Calcutta University, Amity University, SRM, VIT, CBSE, MAKAUT
- Top-level metadata wrapper: `version`, `last_updated`, `license`, `attribution`, `count`
- Each university entry has the human-readable `formula`, the linear coefficients (`a`, `b`), the grade-to-points table, and a citation to the source circular or regulation
