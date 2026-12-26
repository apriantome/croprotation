# === Stage 58: Проверки на случайных данных ===
# Project: CropRotation
import random

SEED = 12345


def _generate_random_bed_data() -> dict:
    """Return a dict with randomly generated bed properties."""
    names = [
        "North", "South", "East", "West", "Center",
        "Front", "Back", "Left", "Right", "Middle",
    ]
    crops = [
        "tomato", "cucumber", "pepper", "cabbage", "carrot",
        "potato", "onion", "bean", "lettuce", "corn",
    ]
    seasons = ["spring", "summer", "autumn", "winter"]
    areas = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 10.0, 12.0, 15.0, 20.0]

    return {
        "name": random.choice(names),
        "area": random.choice(areas),
        "crop": random.choice(crops),
        "season": random.choice(seasons),
    }


def check_bed_properties(data: dict) -> bool:
    """Validate that a bed record has correct and valid properties.

    Returns True if all fields are present, of the correct type, and
    the values fall within acceptable ranges. Returns False otherwise.
    """
    required_fields = ["name", "area", "crop", "season"]

    if not isinstance(data, dict):
        return False

    for field in required_fields:
        if field not in data:
            return False

    name = data["name"]
    area = data["area"]
    crop = data["crop"]
    season = data["season"]

    if not isinstance(name, str) or len(name) == 0:
        return False

    if not isinstance(area, (int, float)) or isinstance(area, bool):
        return False
    if area <= 0:
        return False

    if not isinstance(crop, str) or len(crop) == 0:
        return False

    if not isinstance(season, str) or len(season) == 0:
        return False

    return True


def run_property_checks() -> None:
    """Generate random bed data and verify property checks pass."""
    random.seed(SEED)

    valid_count = 0
    total_count = 0

    for _ in range(100):
        data = _generate_random_bed_data()
        total_count += 1
        if check_bed_properties(data):
            valid_count += 1

    print(f"Checked {total_count} random beds.")
    print(f"Valid records: {valid_count}")
    print(f"Validity rate: {valid_count / total_count:.2%}")


if __name__ == "__main__":
    run_property_checks()
