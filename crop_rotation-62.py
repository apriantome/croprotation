# === Stage 62: Вспомогательные функции ===
# Project: CropRotation
"""
crop_rotation.py

CropRotation — севооборот огорода: грядки, культуры, предшественники и урожай.

Small independent modules built on the standard library only.
Identifiers, comments and docstrings are in English.

Entities:
  - Bed:    a garden bed (name, area, crop, season).
  - Planting: a single planting record on a bed (crop, season, area).

This module provides small helpers that operate on Bed and Planting so the
rest of the program does not repeat the same logic.
"""

from __future__ import annotations

from typing import List, Optional, Sequence, Tuple, Union


# --- Domain identifiers ---------------------------------------------------

SEASONS = ("spring", "summer", "autumn", "winter")
CROP_TYPES = ("vegetable", "fruit", "herb", "flower", "cover")


# --- Small helpers for Bed ------------------------------------------------

def format_bed_summary(bed: "Bed") -> str:
    """Return a one-line human-readable summary of a bed."""
    return (
        f"{bed.name}: {bed.area:g} m^2, "
        f"crop={bed.crop}, season={bed.season}"
    )


def bed_total_area(beds: Sequence["Bed"]) -> float:
    """Sum the area of all beds in the given sequence."""
    return sum(bed.area for bed in beds)


def bed_by_season(beds: Sequence["Bed"], season: str) -> List["Bed"]:
    """Return the beds whose season matches *season*."""
    return [bed for bed in beds if bed.season == season]


def crop_in_beds(crops: Sequence[str], beds: Sequence["Bed"]) -> List["Bed"]:
    """Return the beds that grow any of the given crops."""
    wanted = set(crops)
    return [bed for bed in beds if bed.crop in wanted]


def beds_by_area(beds: Sequence["Bed"], descending: bool = True) -> List["Bed"]:
    """Return beds sorted by area, optionally largest first."""
    return sorted(beds, key=lambda bed: bed.area, reverse=descending)


# --- Small helpers for Planting -------------------------------------------

def planting_label(planting: "Planting") -> str:
    """Return a readable label for a planting record."""
    return f"{planting.crop} ({planting.season}) on {planting.bed_name}"


def planting_for_crop(
    plantings: Sequence["Planting"], crop: str
) -> List["Planting"]:
    """Return the plantings whose crop equals *crop*."""
    return [p for p in plantings if p.crop == crop]


def planting_for_season(
    plantings: Sequence["Planting"], season: str
) -> List["Planting"]:
    """Return the plantings whose season equals *season*."""
    return [p for p in plantings if p.season == season]


def planting_total_area(plantings: Sequence["Planting"]) -> float:
    """Sum the area claimed by all plantings."""
    return sum(p.area for p in plantings)


def unique_crops(plantings: Sequence["Planting"]) -> List[str]:
    """Return the crops grown, in order of first appearance, de-duplicated."""
    seen: dict[str, None] = {}
    for p in plantings:
        seen.setdefault(p.crop, None)
    return list(seen)


def crop_pair_count(pairs: Sequence[Tuple[str, str]]) -> dict[str, int]:
    """Count how often each unordered crop pair appears in *pairs*."""
    counts: dict[Tuple[str, str], int] = {}
    for a, b in pairs:
        key = tuple(sorted((a, b)))
        counts[key] = counts.get(key, 0) + 1
    return counts


# --- Small helpers accepting both types -----------------------------------

def sort_by_name(items: Sequence[Union["Bed", "Planting"]]) -> List[Union["Bed", "Planting"]]:
    """Sort a mixed sequence of beds and plantings by their name."""
    return sorted(items, key=lambda item: item.name)


def filter_by_season(
    items: Sequence[Union["Bed", "Planting"]], season: str
) -> List[Union["Bed", "Planting"]]:
    """Keep items whose *season* attribute matches *season*."""
    return [item for item in items if getattr(item, "season", None) == season]


def find_by_name(items: Sequence[Union["Bed", "Planting"]], name: str) -> Optional[Union["Bed", "Planting"]]:
    """Return the first item with a matching *name*, or None."""
    for item in items:
        if item.name == name:
            return item
    return None


def group_by_season(items: Sequence[Union["Bed", "Planting"]]) -> dict[str, List[Union["Bed", "Planting"]]]:
    """Group items by their *season* attribute, preserving insertion order."""
    buckets: dict[str, List[Union["Bed", "Planting"]]] = {}
    for item in items:
        buckets.setdefault(item.season, []).append(item)
    return buckets


def describe_yields(plantings: Sequence["Planting"]) -> str:
    """Build a short report describing the plantings by crop."""
    lines: List[str] = []
    for crop in unique_crops(plantings):
        crop_plantings = planting_for_crop(plantings, crop)
        total = planting_total_area(crop_plantings)
        lines.append(f"{crop}: {len(crop_plantings)} planting(s), {total:g} m^2")
    return "\n".join(lines)


# --- Data container (kept local so the module stays self-contained) -------

class Bed:
    """A garden bed: name, area, crop and season."""

    def __init__(
        self,
        name: str,
        area: float,
        crop: str,
        season: str,
    ) -> None:
        self.name = name
        self.area = float(area)
        self.crop = crop
        self.season = season

    def __repr__(self) -> str:
        return f"Bed(name={self.name!r}, area={self.area}, crop={self.crop!r}, season={self.season!r})"


class Planting:
    """A single planting record on a bed."""

    def __init__(
        self,
        crop: str,
        season: str,
        area: float,
        bed_name: str,
    ) -> None:
        self.crop = crop
        self.season = season
        self.area = float(area)
        self.bed_name = bed_name

    def __repr__(self) -> str:
        return f"Planting(crop={self.crop!r}, season={self.season!r}, area={self.area}, bed_name={self.bed_name!r})"
