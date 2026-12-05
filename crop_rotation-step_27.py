# === Stage 27: Что требует внимания ===
# Project: CropRotation
from datetime import date


OVERDUE_DAYS = 30
STUCK_DAYS = 60


def _days_since(planting_date, today=None):
    today = today or date.today()
    return (today - planting_date).days


def find_overdue_plants(plants, today=None):
    overdue = []
    for plant in plants:
        if isinstance(plant, Planting) and _days_since(plant.planted_on, today) > OVERDUE_DAYS:
            overdue.append(plant)
    return overdue


def find_stuck_plants(plants, today=None):
    stuck = []
    for plant in plants:
        if isinstance(plant, Planting) and _days_since(plant.planted_on, today) > STUCK_DAYS:
            stuck.append(plant)
    return stuck


def find_incomplete_records(records):
    incomplete = []
    for record in records:
        missing = []
        if not record.name:
            missing.append("name")
        if not record.culture:
            missing.append("culture")
        if not record.season:
            missing.append("season")
        if missing:
            incomplete.append((record, missing))
    return incomplete


def summarize_attention(plants, records, today=None):
    overdue = find_overdue_plants(plants, today)
    stuck = find_stuck_plants(plants, today)
    incomplete = find_incomplete_records(records)

    report = {
        "overdue": overdue,
        "stuck": stuck,
        "incomplete": incomplete,
        "counts": {
            "overdue": len(overdue),
            "stuck": len(stuck),
            "incomplete": len(incomplete),
        },
    }
    return report


class Planting:
    def __init__(self, name, culture, season, planted_on, harvest_expected=None):
        self.name = name
        self.culture = culture
        self.season = season
        self.planted_on = planted_on
        self.harvest_expected = harvest_expected


def format_report(report):
    lines = []
    counts = report["counts"]
    lines.append("=== Что требует внимания ===")
    lines.append(f"Просроченные записи: {counts['overdue']}")
    lines.append(f"Застрявшие записи: {counts['stuck']}")
    lines.append(f"Неполные записи: {counts['incomplete']}")

    for plant in report["overdue"]:
        lines.append(f"  Просрочена: {plant.name} ({plant.culture}, {plant.season})")

    for plant in report["stuck"]:
        lines.append(f"  Застряла: {plant.name} ({plant.culture}, {plant.season})")

    for record, missing in report["incomplete"]:
        lines.append(f"  Неполная: {record.name}, не хватает: {', '.join(missing)}")

    return "\n".join(lines)
