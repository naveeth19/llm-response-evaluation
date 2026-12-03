"""Validate human ratings and aggregate them with a configurable rubric.

Nothing here judges text. A person supplies every score; the code checks and
combines them.
"""

import json
from pathlib import Path


def load_rubric(path: Path) -> dict:
    rubric = json.loads(Path(path).read_text())
    total = sum(d["weight"] for d in rubric["dimensions"].values())
    if abs(total - 1.0) > 1e-9:
        raise ValueError(f"dimension weights must sum to 1, got {total}")
    unknown = set(rubric["caps"]) - set(rubric["dimensions"])
    if unknown:
        raise ValueError(f"caps refer to unknown dimensions: {sorted(unknown)}")
    return rubric


def validate_scores(scores: dict, rubric: dict) -> None:
    low, high = rubric["scale"]
    expected = set(rubric["dimensions"])
    if set(scores) != expected:
        raise ValueError(f"missing {sorted(expected - set(scores))}, unexpected {sorted(set(scores) - expected)}")
    for name, value in scores.items():
        if type(value) is not int or not low <= value <= high:
            raise ValueError(f"{name}: score must be an integer from {low} to {high}, got {value!r}")


def overall(scores: dict, rubric: dict) -> float:
    """Weighted mean, capped when a critical dimension scores 2 or lower."""
    validate_scores(scores, rubric)
    value = sum(scores[n] * d["weight"] for n, d in rubric["dimensions"].items())
    for name, cap in rubric["caps"].items():
        if scores[name] <= 2:
            value = min(value, cap)
    return round(value, 2)


def preference(a: float, b: float, rubric: dict) -> str:
    if abs(a - b) <= rubric["tie_margin"]:
        return "tie"
    return "A" if a > b else "B"
