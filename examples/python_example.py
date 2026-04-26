"""
Convert a CGPA to a percentage using the Indian University Grading Formulas dataset.

Run from the repo root:
    python examples/python_example.py
"""

import json
from pathlib import Path

DATASET = Path(__file__).resolve().parent.parent / "universities.json"


def load_dataset():
    with open(DATASET, encoding="utf-8") as f:
        return json.load(f)


def cgpa_to_percentage(university: dict, cgpa: float) -> float:
    """Apply the linear formula: percentage = a * cgpa - b."""
    return university["a"] * cgpa - university["b"]


def main():
    data = load_dataset()
    print(f"Dataset version {data['version']}, last updated {data['last_updated']}")
    print(f"{data['count']} universities loaded.\n")

    cgpa = 8.4
    for slug in ("vtu", "mumbai-university", "anna-university", "du"):
        uni = data["universities"][slug]
        pct = cgpa_to_percentage(uni, cgpa)
        print(f"{cgpa} CGPA at {uni['short']:20s} = {pct:6.2f}%   ({uni['formula']})")


if __name__ == "__main__":
    main()
