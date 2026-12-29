# === Stage 63: Демонстрационный сценарий ===
# Project: CropRotation
"""Demo module for the CropRotation project.

Shows the main scenario of working with plots and plantings.
This module is self-contained and only uses the standard library.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


CULTIVAR = "zucchini"
SEASON = "summer"
PLOT_NAME = "bed-1"
AREA_SQM = 4.0


@dataclass
class Plot:
    name: str
    area_sqm: float
    cultivar: str
    season: str


@dataclass
class Planting:
    plot: Plot
    cultivar: str
    area_sqm: float
    planted_on: date
    expected_harvest: date


def demo() -> None:
    plot = Plot(
        name=PLOT_NAME,
        area_sqm=AREA_SQM,
        cultivar=CULTIVAR,
        season=SEASON,
    )

    planting = Planting(
        plot=plot,
        cultivar=CULTIVAR,
        area_sqm=AREA_SQM,
        planted_on=date(2025, 4, 10),
        expected_harvest=date(2025, 7, 20),
    )

    print("Plot:", planting.plot.name)
    print("Area (sqm):", planting.plot.area_sqm)
    print("Cultivar:", planting.plot.cultivar)
    print("Season:", planting.plot.season)
    print("Planted on:", planting.planted_on.isoformat())
    print("Expected harvest:", planting.expected_harvest.isoformat())
    print("Yield (kg):", planting.area_sqm * 3.5)


if __name__ == "__main__":
    demo()
