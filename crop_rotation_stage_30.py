# === Stage 30: Импорт из JSON ===
# Project: CropRotation
import json


class BadRecord(Exception):
    """Raised when an imported record fails validation."""

    def __init__(self, index, message):
        self.index = index
        self.message = message
        super().__init__(f"Record {index}: {message}")


def load_growbeds(json_str, expected_fields=("name", "area", "crop", "season")):
    """
    Parse a JSON string into a list of growbed records.

    Expected record shape:
        {
            "name": "string",
            "area": float,
            "crop": "string",
            "season": "string"
        }

    Invalid records are skipped. Each skipped record is recorded in the
    returned report instead of raising an exception, so the whole file can
    be loaded even if some rows are malformed.

    Returns a dict with keys:
        "records"  -> list of accepted growbed dicts
        "accepted" -> int count of accepted records
        "rejected" -> int count of rejected records
        "rejections"-> list of (index, reason) tuples
    """
    records = []
    rejections = []
    accepted = 0
    rejected = 0

    try:
        data = json.loads(json_str)
    except (json.JSONDecodeError, TypeError) as exc:
        return {
            "records": [],
            "accepted": 0,
            "rejected": 1,
            "rejections": [(0, f"invalid JSON: {exc}")],
        }

    if not isinstance(data, list):
        return {
            "records": [],
            "accepted": 0,
            "rejected": 1,
            "rejections": [(0, "top-level JSON is not a list")],
        }

    for index, raw in enumerate(data):
        if not isinstance(raw, dict):
            reason = "record is not an object"
            rejections.append((index, reason))
            rejected += 1
            continue

        missing = [f for f in expected_fields if f not in raw]
        if missing:
            reason = f"missing fields: {', '.join(missing)}"
            rejections.append((index, reason))
            rejected += 1
            continue

        name = raw.get("name")
        crop = raw.get("crop")
        season = raw.get("season")
        area = raw.get("area")

        if not isinstance(name, str) or not name.strip():
            reason = "name is not a non-empty string"
            rejections.append((index, reason))
            rejected += 1
            continue

        if not isinstance(crop, str) or not crop.strip():
            reason = "crop is not a non-empty string"
            rejections.append((index, reason))
            rejected += 1
            continue

        if not isinstance(season, str) or not season.strip():
            reason = "season is not a non-empty string"
            rejections.append((index, reason))
            rejected += 1
            continue

        if isinstance(area, bool) or not isinstance(area, (int, float)):
            reason = "area is not a number"
            rejections.append((index, reason))
            rejected += 1
            continue

        if area <= 0:
            reason = "area must be positive"
            rejections.append((index, reason))
            rejected += 1
            continue

        records.append({
            "name": name,
            "area": float(area),
            "crop": crop,
            "season": season,
        })
        accepted += 1

    return {
        "records": records,
        "accepted": accepted,
        "rejected": rejected,
        "rejections": rejections,
    }
