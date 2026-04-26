# Contributing

Two things this repo accepts: corrections to existing formulas, and additions of new universities. Both require a primary-source citation.

## Why primary sources only

The reason most online CGPA calculators give wrong answers is that they sourced their formulas from forum threads, blog summaries, or other calculators (which sourced theirs from the same forum threads). Once a wrong formula enters the chain, it spreads. Every entry in this dataset cites a circular number, regulation document, or an official URL on the university's `.ac.in` domain. New entries and corrections must do the same.

## Reporting a wrong formula

Open an issue with:

1. The university `slug` from `universities.json` (e.g., `vtu`)
2. Which field is wrong (`formula`, `a`, `b`, a row in `grades`, the `source` link)
3. The corrected value
4. A link to the official document that proves the correction — university circular, regulation PDF, or a page on the university's `.ac.in` website

If the regulation states the formula in a less obvious form (a clause buried in a regulations PDF rather than a clean one-liner), paste the relevant clause text in the issue and I'll work from there.

Once the correction is merged, the patch version bumps (e.g., `1.0.0` → `1.0.1`) and the change is recorded in `CHANGELOG.md`.

## Adding a new university

Open an issue (or a PR with the JSON entry pre-filled) including:

1. **Full official name** (the version that appears on the university's website, not the colloquial name)
2. **Short name** the way students refer to it (e.g., "VTU," not "Visvesvaraya Tech")
3. **State** — Indian state or `"National"` for boards
4. **Conversion formula** with source — circular number, regulation clause, or PDF URL
5. **Grade table** — letter → percentage range → grade points
6. **CGPA scale** — usually 10, occasionally 4
7. **`verified: true/false`** — set to `false` if the formula is widely cited but you couldn't find the official document, and explain in `source_note`. Better an honest unverified entry than a fabricated one.

## Schema

The full schema lives in `universities.json` itself — copy any existing entry and edit. Required fields per university:

```
name, short, state, formula, formula_type, a, b, cgpa_scale,
source, source_note, verified, grades
```

`formula_type` is either `"linear"` (uses `a` and `b`) or `"multiply"` (uses only `a`, with `b = 0`). Both are computed identically: `percentage = a × CGPA - b`.

## Out of scope

This repo is for **CGPA-to-percentage conversion formulas only**. Not in scope:

- Internal/external mark-weighting policies
- Re-evaluation procedures
- Backlog rules
- Attendance regulations
- Grade-improvement schemes

Those vary too much by program and year to publish as a single canonical dataset, and they belong in per-university documentation.

## What this repo is not

- Not a record of every grading scheme a university has ever used. The current `formula` reflects the regulation in force as of `last_updated`. Older schemes for the same university aren't tracked here.
- Not a calculator. The reference calculator implementation lives at [GradeKar](https://gradekar.com).
