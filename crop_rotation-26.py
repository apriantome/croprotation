# === Stage 26: Активность по дням недели ===
# Project: CropRotation
import calendar
from collections import defaultdict


def build_day_activity_map(plantings):
    """Build a week-day activity map from a list of plantings.

    Each planting must expose a ``day_of_week`` attribute (an int from 0 to 6,
    where 0 is Monday) and a human readable ``name``. The returned dictionary
    maps each day-of-week int to a list of planting names active that day.

    Args:
        plantings (list): Iterable of planting objects.

    Returns:
        dict: Mapping of day-of-week (0-6) to a list of active planting names.
    """
    day_activity = defaultdict(list)
    for planting in plantings:
        day = planting.day_of_week
        if 0 <= day <= 6:
            day_activity[day].append(planting.name)
    return dict(day_activity)


def format_week_activity_map(day_activity):
    """Format a week-day activity map into a human readable text block.

    Args:
        day_activity (dict): Mapping of day-of-week (0-6) to planting names.

    Returns:
        str: Text representation of the activity map.
    """
    names = ["Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday"]
    lines = []
    for day, activities in day_activity.items():
        if activities:
            lines.append(f"{names[day]}: {', '.join(sorted(activities))}")
    if not lines:
        return "No planting activity scheduled."
    return "\n".join(lines)


def print_week_activity_map(day_activity):
    """Print a formatted week-day activity map to standard output.

    Args:
        day_activity (dict): Mapping of day-of-week (0-6) to planting names.
    """
    print(format_week_activity_map(day_activity))


def main():
    sample_plantings = [
        type("Planting", (), {"name": "Tomatoes", "day_of_week": 1})(),
        type("Planting", (), {"name": "Lettuce", "day_of_week": 1})(),
        type("Planting", (), {"name": "Peas", "day_of_week": 3})(),
        type("Planting", (), {"name": "Carrots", "day_of_week": 5})(),
    ]
    day_activity = build_day_activity_map(sample_plantings)
    print_week_activity_map(day_activity)


if __name__ == "__main__":
    main()
