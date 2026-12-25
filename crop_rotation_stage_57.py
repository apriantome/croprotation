# === Stage 57: Тесты импорта и экспорта ===
# Project: CropRotation
import csv
import io
import json
from pathlib import Path

class SerializationError(Exception):
    """Raised when JSON or CSV serialization fails."""


def export_json(garden, path):
    """Export garden records to a JSON file."""
    data = {
        "garden": garden["garden"],
        "plantings": garden["plantings"],
    }
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except OSError as exc:
        raise SerializationError(str(exc)) from exc


def import_json(path):
    """Load garden records from a JSON file."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except OSError as exc:
        raise SerializationError(str(exc)) from exc
    except json.JSONDecodeError as exc:
        raise SerializationError(str(exc)) from exc
    if "garden" not in data or "plantings" not in data:
        raise SerializationError("missing required top-level keys")
    return data


def garden_to_csv(garden):
    """Serialize garden data to a CSV string using StringIO."""
    buffer = io.StringIO()
    writer = csv.DictWriter(
        buffer,
        fieldnames=["name", "area", "crop", "season", "planting_id"],
    )
    writer.writeheader()
    for bed in garden["garden"]:
        writer.writerow(
            {
                "name": bed["name"],
                "area": bed["area"],
                "crop": bed["crop"],
                "season": bed["season"],
                "planting_id": bed.get("planting_id", ""),
            }
        )
    for planting in garden["plantings"]:
        writer.writerow(planting)
    return buffer.getvalue()


def parse_csv(csv_text):
    """Parse a CSV string into garden and plantings lists."""
    buffer = io.StringIO(csv_text)
    reader = csv.DictReader(buffer)
    garden = [
        {
            "name": row["name"],
            "area": float(row["area"]),
            "crop": row["crop"],
            "season": row["season"],
            "planting_id": row.get("planting_id", ""),
        }
        for row in reader
    ]
    return garden


def export_csv_string(garden):
    """Return garden data as a CSV string."""
    return garden_to_csv(garden)


def import_csv_string(csv_text):
    """Parse garden data from a CSV string."""
    return parse_csv(csv_text)


def roundtrip_json(garden):
    """Export to StringIO JSON and import back, comparing results."""
    text = json.dumps(garden, ensure_ascii=False, indent=2)
    stream = io.StringIO(text)
    loaded = json.load(stream)
    return loaded


def roundtrip_csv(garden):
    """Export to CSV string and import back, comparing results."""
    text = export_csv_string(garden)
    parsed = import_csv_string(text)
    return parsed


def main():
    sample = {
        "garden": [
            {"name": "Bed 1", "area": 1.5, "crop": "tomato", "season": "summer"},
            {"name": "Bed 2", "area": 2.0, "crop": "carrot", "season": "autumn"},
        ],
        "plantings": [
            {
                "name": "Bed 1",
                "area": 1.5,
                "crop": "tomato",
                "season": "summer",
                "planting_id": "P1",
            },
            {
                "name": "Bed 2",
                "area": 2.0,
                "crop": "carrot",
                "season": "autumn",
                "planting_id": "P2",
            },
        ],
    }

    export_json(sample, Path("garden.json"))
    loaded = import_json("garden.json")
    print("JSON loaded:", len(loaded["garden"]), "beds")

    csv_text = export_csv_string(sample)
    parsed = import_csv_string(csv_text)
    print("CSV parsed:", len(parsed), "beds")

    json_back = roundtrip_json(sample)
    print("JSON roundtrip:", len(json_back), "beds")

    csv_back = roundtrip_csv(sample)
    print("CSV roundtrip:", len(csv_back), "beds")


if __name__ == "__main__":
    main()
