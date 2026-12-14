# === Stage 40: Настройки из окружения ===
# Project: CropRotation
import os
from typing import Any, Dict

PROJECT_PREFIX = "CROPROTATION"


def load_settings() -> Dict[str, Any]:
    """Load project settings from environment variables using the prefix.

    Reads variables named like ``CROPROTATION_<NAME>`` and converts each
    value to an appropriate Python type based on a small type map.
    """
    type_map = {
        "max_bed_count": int,
        "default_season": str,
        "enabled": bool,
    }
    settings: Dict[str, Any] = {}
    for key, value in os.environ.items():
        if not key.startswith(PROJECT_PREFIX + "_"):
            continue
        raw_name = key[len(PROJECT_PREFIX) + 1:]
        lower = raw_name.lower()
        if lower in type_map:
            settings[lower] = type_map[lower](value)
    return settings


def get_int(name: str, default: int) -> int:
    value = os.environ.get(f"{PROJECT_PREFIX}_{name}")
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        return default


def get_bool(name: str, default: bool) -> bool:
    value = os.environ.get(f"{PROJECT_PREFIX}_{name}")
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


if __name__ == "__main__":
    print(load_settings())
