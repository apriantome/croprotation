# === Stage 18: Месячный отчёт ===
# Project: CropRotation
from collections import defaultdict
from datetime import datetime


MONTH_NAMES = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]


def build_month_report(plantings, season_start=None, season_end=None):
    """Summarize plantings for a given calendar month.

    Returns a dict with total plantings, per-crop counts, per-bed counts,
    the crop with the highest planting count, and a comparison with the
    previous month's report.
    """
    if not plantings:
        return empty_month_report()

    month_index = _month_index_for_plantings(plantings, season_start, season_end)

    crop_counts = defaultdict(int)
    bed_counts = defaultdict(int)
    for planting in plantings:
        crop_counts[planting.crop] += 1
        bed_counts[planting.bed] += 1

    total = len(plantings)
    busiest_crop, busiest_count = _most_common(crop_counts)

    previous_report = _fetch_previous_report(month_index, plantings)

    return {
        "month": MONTH_NAMES[month_index],
        "total_plantings": total,
        "crop_counts": dict(crop_counts),
        "bed_counts": dict(bed_counts),
        "busiest_crop": busiest_crop,
        "busiest_crop_count": busiest_count,
        "previous_month": MONTH_NAMES[previous_report["month_index"]],
        "previous_total": previous_report["total_plantings"],
        "delta": total - previous_report["total_plantings"],
        "trend": _describe_trend(delta),
    }


def _month_index_for_plantings(plantings, season_start, season_end):
    """Determine which month all plantings in the report share.

    Raises ValueError if the plantings span more than one calendar month.
    """
    first = min(plantings, key=_planting_month_index, season_start=season_start, season_end=season_end)
    last = max(plantings, key=_planting_month_index, season_start=season_start, season_end=season_end)
    if _planting_month_index(first, season_start, season_end) != _planting_month_index(last, season_start, season_end):
        raise ValueError("Plantings span more than one month; cannot build a single month report.")
    return _planting_month_index(first, season_start, season_end)


def _planting_month_index(planting, season_start, season_end):
    if season_start is not None and planting.season_start is not None:
        return (season_start.year, season_start.month)
    if season_end is not None and planting.season_end is not None:
        return (season_end.year, season_end.month)
    if planting.planted_on is not None:
        return (planting.planted_on.year, planting.planted_on.month)
    if planting.harvested_on is not None:
        return (planting.harvested_on.year, planting.planted_on.month)
    raise ValueError("Planting has no date to compute the month from.")


def _fetch_previous_report(month_index, plantings):
    """Build the report for the month immediately before the current one."""
    previous_index = (month_index - 1) % len(MONTH_NAMES)
    previous_month = MONTH_NAMES[previous_index]
    previous_plantings = [
        p for p in plantings
        if _planting_month_index(p, None, None) == previous_index
    ]
    if not previous_plantings:
        return {"month_index": previous_index, "total_plantings": 0}
    return build_month_report(previous_plantings)


def _most_common(counts):
    return max(counts.items(), key=lambda item: item[1])


def _describe_trend(delta):
    if delta > 0:
        return "up"
    if delta < 0:
        return "down"
    return "flat"
