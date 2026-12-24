# === Stage 54: Ближайшая неделя ===
# Project: CropRotation
from collections import defaultdict


def build_weekly_schedule(plantings):
    """Group plantings by day and return a 7-day schedule.

    Accepts an iterable of planting dicts that contain a 'day' key
    (an int from 0 to 6) and any number of other planting fields.
    Returns a list of 7 days; each day entry is a dict with a
    'day' key and a 'plantings' list of the plantings for that day.
    """
    grouped = defaultdict(list)
    for planting in plantings:
        day = planting.get('day')
        if day is None:
            continue
        grouped[day].append(planting)

    schedule = []
    for index in range(7):
        schedule.append({
            'day': index,
            'plantings': sorted(
                grouped.get(index, []),
                key=lambda item: item.get('planting_id', ''),
            ),
        })
    return schedule


def format_weekly_schedule(schedule):
    """Render the weekly schedule as a compact multi-line string."""
    lines = []
    for entry in schedule:
        day_label = 'Mon' if entry['day'] == 0 else '...'
        if entry['plantings']:
            names = ', '.join(
                item.get('crop', item.get('name', '?'))
                for item in entry['plantings']
            )
            lines.append(f"{day_label}: {names}")
        else:
            lines.append(day_label)
    return '\n'.join(lines)
