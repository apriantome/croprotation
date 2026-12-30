# === Stage 65: Версия и список изменений ===
# Project: CropRotation
"""CropRotation project version and changelog module."""

VERSION = "1.0.0"

CHANGELOG = [
    {"version": "1.0.0", "date": "2024-01-15",
     "changes": ["Initial release of CropRotation.",
                 "Added plot, crop, and season entities.",
                 "Added planting record management."]},
    {"version": "1.0.1", "date": "2024-02-01",
     "changes": ["Fixed season validation for winter crops.",
                 "Improved harvest yield calculation."]},
]


def print_version():
    """Print the current project version."""
    print("CropRotation version:", VERSION)


def print_changelog():
    """Print the project changelog."""
    print("CropRotation changelog:")
    for entry in CHANGELOG:
        print("  v{} ({}):".format(entry["version"], entry["date"]))
        for change in entry["changes"]:
            print("    - {}".format(change))
