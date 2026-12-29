# === Stage 64: Самопроверка ===
# Project: CropRotation
from collections import defaultdict


def classify_rotation_quality(plots):
    """Return a short report describing how well the beds follow rotation rules."""
    by_crop_prev = defaultdict(list)
    for plot in plots:
        by_crop_prev[plot.crop].append(plot.predecessor)

    warnings = []
    for crop, predecessors in by_crop_prev.items():
        unique = set(predecessors)
        if "tomato" in unique and "potato" in unique:
            warnings.append("nightshades and solanaceae should not follow each other")
        if "cabbage" in unique and "carrot" in unique:
            warnings.append("crucifers and umbellifers should not follow each other")

    if warnings:
        return f"rotation needs attention: {len(warnings)} rule(s) violated", warnings
    return "rotation looks healthy", []


def summarize_garden(plots):
    """Build a compact overview of the whole garden from the list of plots."""
    area_by_season = defaultdict(float)
    crop_counts = defaultdict(int)
    for plot in plots:
        area_by_season[plot.season] += plot.area
        crop_counts[plot.crop] += 1

    lines = [f"garden summary: {len(plots)} bed(s)", ""]
    lines.append("seasons:")
    for season, area in sorted(area_by_season.items()):
        lines.append(f"  - {season}: {area:.2f} m^2")
    lines.append("crops:")
    for crop, count in sorted(crop_counts.items()):
        lines.append(f"  - {crop}: {count} bed(s)")
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        Plot(name="bed-1", area=4.0, crop="tomato", season="summer", predecessor="cucumber"),
        Plot(name="bed-2", area=2.5, crop="cabbage", season="spring", predecessor="carrot"),
    ]
    print(classify_rotation_quality(sample))
    print(summarize_garden(sample))
