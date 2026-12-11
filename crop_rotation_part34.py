# === Stage 34: Миграции схемы ===
# Project: CropRotation
from collections import defaultdict


SCHEMA_VERSIONS = {
    1: "beds_with_basic_fields",
    2: "beds_with_season",
    3: "beds_with_crops",
    4: "beds_with_plantings",
}


def _empty_schema(version):
    """Return an empty database snapshot for a given schema version."""
    data = {"schema_version": version, "beds": []}
    if version >= 2:
        data["seasons"] = []
    if version >= 3:
        data["crops"] = []
    if version >= 4:
        data["plantings"] = []
    return data


def migrate_1_to_2(beds):
    """Add a seasonal field to each bed record."""
    for bed in beds:
        bed.setdefault("season", "summer")
    return beds


def migrate_2_to_3(beds, seasons, crops):
    """Attach crop names to beds and seed the lookup tables."""
    crop_names = [c["name"] for c in crops]
    season_names = [s["name"] for s in seasons]
    for bed in beds:
        if not bed.get("crop"):
            bed["crop"] = crop_names[0] if crop_names else "onion"
        if not bed.get("season"):
            bed["season"] = season_names[0] if season_names else "summer"
    return beds, seasons, crops


def migrate_3_to_4(beds, crops, plantings):
    """Record planting events for each bed and crop."""
    for bed in beds:
        crop = bed.get("crop")
        crop_entry = next((c for c in crops if c["name"] == crop), None)
        if crop_entry and not any(
            p["bed_name"] == bed["name"] for p in plantings
        ):
            plantings.append(
                {
                    "bed_name": bed["name"],
                    "crop": crop,
                    "season": bed.get("season", "summer"),
                    "planted": "2024-06-01",
                }
            )
    return beds, crops, plantings


def migrate_between(from_version, to_version, schema):
    """Run the chain of migrations between two schema versions."""
    if from_version >= to_version:
        return schema

    ordered = sorted(SCHEMA_VERSIONS.items())
    steps = [
        (a, b)
        for i, a in enumerate(ordered)
        for b in ordered[i + 1 :]
        if (a[0] == from_version and b[0] == to_version)
        or (a[0] <= from_version and b[0] <= to_version)
    ]
    steps = sorted(steps, key=lambda pair: (pair[1][0], pair[0][0]))

    beds = schema.get("beds", [])
    seasons = schema.get("seasons", [])
    crops = schema.get("crops", [])
    plantings = schema.get("plantings", [])

    if from_version < 2:
        beds = migrate_1_to_2(beds)

    if from_version < 3:
        beds, seasons, crops = migrate_2_to_3(beds, seasons, crops)

    if from_version < 4:
        beds, crops, plantings = migrate_3_to_4(beds, crops, plantings)

    schema["schema_version"] = to_version
    schema["beds"] = beds
    schema["seasons"] = seasons
    schema["crops"] = crops
    schema["plantings"] = plantings
    return schema


def build_migration_chain():
    """Return the ordered list of schema migrations as functions."""
    return [
        migrate_1_to_2,
        migrate_2_to_3,
        migrate_3_to_4,
    ]


def upgrade_schema(schema):
    """Upgrade a schema to the latest available version in the chain."""
    chain = build_migration_chain()
    current = schema.get("schema_version", 1)
    for migration in chain:
        if current >= max(SCHEMA_VERSIONS):
            break
        current = migration(current)
    return schema
