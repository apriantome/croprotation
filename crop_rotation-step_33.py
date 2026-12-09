# === Stage 33: Загрузка из файла ===
# Project: CropRotation
import json
import logging
from pathlib import Path


def load_garden_state(path):
    logger = logging.getLogger(__name__)
    path = Path(path)

    if not path.exists():
        logger.info("State file %s not found; starting with an empty garden.", path)
        return {"beds": []}

    if path.is_dir():
        logger.warning("Expected file %s is actually a directory; starting empty.", path)
        return {"beds": []}

    try:
        content = path.read_text(encoding="utf-8")
    except OSError as err:
        logger.error("Could not read state file %s: %s", path, err)
        return {"beds": []}

    try:
        data = json.loads(content)
    except json.JSONDecodeError as err:
        logger.error("State file %s is corrupted (JSON error): %s", path, err)
        return {"beds": []}

    if not isinstance(data, dict):
        logger.error("State file %s has an unexpected structure; starting empty.", path)
        return {"beds": []}

    beds = data.get("beds", [])
    if not isinstance(beds, list):
        logger.error("Field 'beds' in %s is not a list; starting empty.", path)
        return {"beds": []}

    cleaned = []
    for entry in beds:
        if not isinstance(entry, dict):
            logger.warning("Skipping malformed bed entry: %r", entry)
            continue

        name = entry.get("name")
        if not isinstance(name, str) or not name.strip():
            logger.warning("Skipping bed entry without a valid name: %r", entry)
            continue

        cleaned.append(
            {
                "name": name,
                "area": entry.get("area", 0),
                "crop": entry.get("crop"),
                "season": entry.get("season"),
            }
        )

    logger.info("Loaded %d bed(s) from %s.", len(cleaned), path)
    return {"beds": cleaned}
