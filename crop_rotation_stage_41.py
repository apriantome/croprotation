# === Stage 41: Урожайность ===
# Project: CropRotation
"""Stage 41: yield per square meter for CropRotation."""

from typing import Dict, Tuple

YIELD_PER_SQ_M: Dict[str, float] = {
    "tomato": 12.0,
    "cucumber": 15.0,
    "pepper": 8.0,
    "carrot": 4.5,
    "lettuce": 3.0,
}

UNIT = "kg"


def yield_per_sq_m(crop: str, area: float) -> float:
    """Return the harvest weight for a given crop and bed area."""
    if area < 0:
        raise ValueError("area must be non-negative")
    return YIELD_PER_SQ_M[crop] * area


def harvest_report(bed_name: str, crop: str, area: float) -> Tuple[float, float]:
    """Return a (per_sq_m, total) report for a bed."""
    per_sq_m = YIELD_PER_SQ_M[crop]
    total = yield_per_sq_m(crop, area)
    return per_sq_m, total


if __name__ == "__main__":
    print(harvest_report("bed-1", "tomato", 4.0))
