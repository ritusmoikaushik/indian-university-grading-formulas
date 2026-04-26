# Indian University Grading Formulas

A machine-readable dataset of CGPA-to-percentage conversion formulas for 15 Indian universities, sourced from each university's official academic regulations.

Most CGPA calculators on the internet use a single formula (`CGPA × 9.5`, the CBSE one) and call it a day. That answer is wrong for almost every Indian university. This repo collects the actual formulas — VTU's `(CGPA - 0.75) × 10`, Mumbai's `(CGPA × 7.1) + 11`, Delhi's `CGPA × 9.5`, and so on — with a citation back to the source circular for each one.

Built and maintained alongside [GradeKar](https://gradekar.com), the reference implementation that uses this data for per-university calculator pages.

## What's in the dataset

15 verified universities. Each entry includes the conversion formula (as a readable string and as `a, b` linear coefficients), the grade-to-points table, the CGPA scale, and a link to the official source document.

| Slug | University | Short | State | Formula |
|---|---|---|---|---|
| `vtu` | Visvesvaraya Technological University | VTU | Karnataka | `(CGPA - 0.75) × 10` |
| `anna-university` | Anna University | Anna University | Tamil Nadu | `CGPA × 10` |
| `aktu` | Dr. A.P.J. Abdul Kalam Technical University | AKTU | Uttar Pradesh | `(CGPA - 0.75) × 10` |
| `mumbai-university` | University of Mumbai | Mumbai University | Maharashtra | `(CGPA × 7.1) + 11` |
| `sppu` | Savitribai Phule Pune University | SPPU | Maharashtra | `(CGPA - 0.75) × 10` |
| `jntuh` | Jawaharlal Nehru Technological University Hyderabad | JNTUH | Telangana | `(CGPA - 0.5) × 10` |
| `gtu` | Gujarat Technological University | GTU | Gujarat | `(CGPA - 0.5) × 10` |
| `rgpv` | Rajiv Gandhi Proudyogiki Vishwavidyalaya | RGPV | Madhya Pradesh | `CGPA × 10` |
| `du` | University of Delhi | Delhi University | Delhi | `CGPA × 9.5` |
| `calcutta-university` | University of Calcutta | Calcutta University | West Bengal | `CGPA × 10` |
| `amity-university` | Amity University | Amity | Uttar Pradesh | `CGPA × 10` |
| `srm-university` | SRM Institute of Science and Technology | SRM | Tamil Nadu | `CGPA × 10` |
| `vit` | Vellore Institute of Technology | VIT | Tamil Nadu | `CGPA × 10` |
| `cbse` | Central Board of Secondary Education | CBSE | National | `CGPA × 9.5` |
| `makaut` | Maulana Abul Kalam Azad University of Technology | MAKAUT | West Bengal | `(CGPA - 0.75) × 10` |

## Schema

`universities.json` is wrapped with metadata at the top level:

```json
{
  "name": "Indian University Grading Formulas",
  "version": "1.0.0",
  "last_updated": "2026-04-26",
  "license": "CC-BY-4.0",
  "attribution": { "required": true, "text": "...", "link": "https://gradekar.com" },
  "count": 15,
  "universities": {
    "vtu": { ... },
    "anna-university": { ... }
  }
}
```

Each university entry:

| Field | Type | Notes |
|---|---|---|
| `name` | string | Full official name |
| `short` | string | Common abbreviation used by students |
| `state` | string | Indian state, or `"National"` for boards |
| `formula` | string | Human-readable formula |
| `formula_type` | string | `"linear"` or `"multiply"` |
| `a` | number | Slope coefficient (`percentage = a × CGPA - b`) |
| `b` | number | Intercept (subtracted, so `b=7.5` means `−0.75 × 10`) |
| `cgpa_scale` | number | Usually 10 |
| `source` | string | Citation: circular number, regulation document, or official URL |
| `source_note` | string | Edge cases (which scheme/regulation it applies to, exceptions) |
| `verified` | boolean | Whether the formula was cross-checked against the official document |
| `grades` | array | Grade letter → percentage range → points |

## Usage

### Python

```python
import json

with open("universities.json", encoding="utf-8") as f:
    data = json.load(f)

vtu = data["universities"]["vtu"]
cgpa = 8.4

# Use the coefficients (works for every university)
percentage = vtu["a"] * cgpa - vtu["b"]
print(f"{cgpa} CGPA at {vtu['short']} = {percentage}%")
# 8.4 CGPA at VTU = 76.5%
```

### JavaScript

```js
const data = require("./universities.json");

const mumbai = data.universities["mumbai-university"];
const cgpa = 8.4;

const percentage = mumbai.a * cgpa - mumbai.b;
console.log(`${cgpa} CGPA at ${mumbai.short} = ${percentage}%`);
// 8.4 CGPA at Mumbai University = 70.64%
```

More worked examples in [`examples/`](./examples).

## Why the linear-coefficient form

Every formula in the dataset can be expressed as `percentage = a × CGPA - b`. Storing `a` and `b` lets you avoid string-parsing the human-readable `formula` field. The table:

- VTU / AKTU / SPPU / MAKAUT: `a=10, b=7.5` (the `−0.75` formulas)
- JNTUH / GTU: `a=10, b=5` (the `−0.5` formulas)
- Anna / RGPV / Calcutta / Amity / SRM / VIT: `a=10, b=0` (straight `× 10`)
- Delhi / CBSE: `a=9.5, b=0`
- Mumbai: `a=7.1, b=-11` (the `+11` becomes `b=-11` so the formula stays `a × CGPA - b`)

## Attribution

Use of this dataset requires attribution under [CC-BY-4.0](./LICENSE). Minimum form:

> Data from Indian University Grading Formulas, sourced via [GradeKar](https://gradekar.com).

In digital contexts, the link must be live and clickable.

## Contributing

Wrong formula? Missing university? See [CONTRIBUTING.md](./CONTRIBUTING.md). Primary-source citations required — forum threads and blog summaries don't count, since they're how the wrong formulas spread in the first place.

## License

[CC-BY-4.0](./LICENSE). Free to use commercially, with attribution.

## Maintainer

Ritusmoi Kaushik · [GradeKar](https://gradekar.com) · Issues and PRs welcome.
