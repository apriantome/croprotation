# === Stage 17: Общая сводка ===
# Project: CropRotation
from statistics import mean


def summarize_beds(beds):
    """Return an overview of all beds: count, area distribution, and
    the most recent records (those with the latest season)."""
    if not beds:
        return {
            "total_beds": 0,
            "total_area": 0.0,
            "average_area": 0.0,
            "area_by_season": {},
            "latest_records": [],
        }

    total_area = sum(bed["area"] for bed in beds)
    area_by_season = {}
    for bed in beds:
        area_by_season.setdefault(bed["season"], 0.0)
        area_by_season[bed["season"]] += bed["area"]

    latest = sorted(beds, key=lambda b: b["season"])[-1]["season"]
    latest_records = [bed for bed in beds if bed["season"] == latest]
    latest_records.sort(key=lambda b: b["name"], reverse=True)

    return {
        "total_beds": len(beds),
        "total_area": total_area,
        "average_area": mean(bed["area"] for bed in beds),
        "area_by_season": area_by_season,
        "latest_records": latest_records,
    }


def format_bed_summary(summary):
    """Render a human-readable report from a summarize_beds result."""
    lines = []
    lines.append("Crop Rotation — Bed Summary")
    lines.append("===========================")
    lines.append(f"Total beds:        {summary['total_beds']}")
    lines.append(f"Total area:        {summary['total_area']:.2f} m2")
    lines.append(f"Average area:      {summary['average_area']:.2f} m2")
    lines.append("")
    lines.append("Area distribution by season:")
    for season, area in sorted(
        summary["area_by_season"].items(),
        key=lambda kv: kv[1],
        reverse=True,
    ):
        lines.append(f"  {season:<8} {area:.2f} m2")
    lines.append("")
    lines.append(f"Most recent season: {summary['latest_records'][0]['season'] if summary['latest_records'] else 'n/a'}")
    lines.append("Latest records:")
    for bed in summary["latest_records"]:
        lines.append(
            f"  - {bed['name']} ({bed['crop']}), "
            f"{bed['area']:.2f} m2"
        )
    return "\n".join(lines)
