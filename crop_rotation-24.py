# === Stage 24: Прогноз сроков ===
# Project: CropRotation
from __future__ import annotations
from dataclasses import dataclass
from datetime import date, timedelta
from statistics import mean, stdev
from typing import List, Optional


@dataclass
class RotationInterval:
    """A single measured interval between two consecutive plantings."""

    crop: str
    start: date
    end: date

    @property
    def length_days(self) -> int:
        return (self.end - self.start).days


@dataclass
class BedForecast:
    """Forecast for a bed's next planting window based on history."""

    bed_name: str
    area: float
    previous_crops: List[str]
    next_crop: str
    next_season: str
    recommended_start: date
    recommended_end: date
    expected_yield: float


def estimate_interval_mean(intervals: List[RotationInterval]) -> float:
    """Return the average length in days of the provided intervals."""
    if not intervals:
        raise ValueError("No intervals provided")
    return mean(i.length_days for i in intervals)


def estimate_interval_confidence(intervals: List[RotationInterval]) -> float:
    """Return the spread of interval lengths as a coefficient of variation."""
    if len(intervals) < 2:
        return 0.0
    m = estimate_interval_mean(intervals)
    if m <= 0:
        return 0.0
    return stdev(i.length_days for i in intervals) / m


def project_next_window(
    bed_name: str,
    area: float,
    previous_crops: List[str],
    next_crop: str,
    next_season: str,
    last_planting: date,
    intervals: List[RotationInterval],
    current_year: int,
) -> BedForecast:
    """Build a forecast for the next planting window of a bed."""
    avg = estimate_interval_mean(intervals)
    variation = estimate_interval_confidence(intervals)
    safety_margin = int(avg * variation) if variation > 0 else int(avg * 0.1)

    recommended_start = last_planting + timedelta(days=safety_margin)
    recommended_end = recommended_start + timedelta(days=int(avg * 0.6))

    seasonal_offset = {"spring": 0, "summer": 0, "autumn": 0, "winter": 0}.get(
        next_season, 0
    )
    recommended_start += timedelta(days=seasonal_offset)

    area_yield_factor = 0.8 if area < 1 else (1.0 if area < 5 else 1.1)
    expected_yield = round(avg * area_yield_factor, 1)

    return BedForecast(
        bed_name=bed_name,
        area=area,
        previous_crops=previous_crops,
        next_crop=next_crop,
        next_season=next_season,
        recommended_start=recommended_start,
        recommended_end=recommended_end,
        expected_yield=expected_yield,
    )


def classify_season(day_of_year: int) -> str:
    """Map a day-of-year index to a coarse growing-season label."""
    if 1 <= day_of_year <= 80:
        return "spring"
    if 81 <= day_of_year <= 179:
        return "summer"
    if 180 <= day_of_year <= 303:
        return "autumn"
    return "winter"


def suggest_crop(previous: List[str], candidates: List[str]) -> str:
    """Pick a crop that avoids immediate repetition of the last one."""
    if not candidates:
        return previous[-1] if previous else ""
    last = previous[-1] if previous else ""
    for crop in candidates:
        if crop != last:
            return crop
    return candidates[0]


if __name__ == "__main__":
    history = [
        RotationInterval("tomato", date(2023, 4, 10), date(2023, 9, 5)),
        RotationInterval("tomato", date(2022, 4, 8), date(2022, 9, 3)),
    ]
    forecast = project_next_window(
        bed_name="bed-01",
        area=2.5,
        previous_crops=["tomato", "pea"],
        next_crop="pea",
        next_season="spring",
        last_planting=date(2023, 9, 5),
        intervals=history,
        current_year=2024,
    )
    print(f"Bed {forecast.bed_name}: plant {forecast.next_crop} between "
          f"{forecast.recommended_start} and {forecast.recommended_end}, "
          f"expected yield {forecast.expected_yield}")
