# === Stage 23: Текстовая гистограмма ===
# Project: CropRotation
from collections import Counter


def build_crop_histogram(garden_rows):
    """Return a text histogram of the 'culture' field across garden rows.

    Each distinct culture is rendered as a line: the culture name followed
    by a block of symbols, one block per occurrence.  The result is a
    plain string, ready to be printed to the console.
    """
    counts = Counter(row["culture"] for row in garden_rows)
    bars = ["="] * max(counts.values(), default=0)
    lines = []
    for culture, frequency in counts.most_common():
        lines.append(f"{culture:<15} {''.join(bars[:frequency])}")
    return "\n".join(lines)


def format_crop_distribution(garden_rows):
    """Return a formatted distribution report for the 'culture' field.

    The report prints the total number of planted rows, then a histogram
    of cultures ordered from the most to the least frequent.  The output
    is a single string with a trailing newline.
    """
    total = len(garden_rows)
    text = build_crop_histogram(garden_rows)
    header = f"Total planted rows: {total}\n"
    return header + text + "\n"


def render_crop_pie_legend(garden_rows):
    """Return a legend describing each culture and its share of the garden.

    For every culture the function computes the percentage of the total
    planted rows and returns a multi-line string that pairs the culture
    name with its share, ordered from the largest to the smallest portion.
    """
    total = len(garden_rows)
    if total == 0:
        return "No data to display.\n"
    counts = Counter(row["culture"] for row in garden_rows)
    lines = []
    for culture, frequency in counts.most_common():
        share = frequency / total * 100
        lines.append(f"{culture:<15} {share:5.1f}% ({frequency})")
    return "\n".join(lines) + "\n"


def summarize_crop_rotation(garden_rows):
    """Return a compact summary of the crop distribution for garden rows.

    Combines a frequency table with the dominant culture and its share.
    The function is safe to call on an empty garden, in which case it
    reports that no crops have been planted.
    """
    total = len(garden_rows)
    if total == 0:
        return "No crops planted.\n"
    counts = Counter(row["culture"] for row in garden_rows)
    dominant_culture, dominant_count = counts.most_common(1)[0]
    lines = [
        f"Crop distribution ({total} rows):",
    ]
    for culture, frequency in counts.most_common():
        lines.append(f"  {culture:<15} {frequency}")
    share = dominant_count / total * 100
    lines.append(f"Dominant crop: {dominant_culture} ({share:.1f}%)")
    return "\n".join(lines) + "\n"
