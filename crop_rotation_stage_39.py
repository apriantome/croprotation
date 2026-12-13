# === Stage 39: Настройки приложения ===
# Project: CropRotation
"""CropRotation application settings with validation and default values."""

DEFAULTS = {
    "app_name": "CropRotation",
    "app_version": "1.0.0",
    "max_bed_area": 500.0,
    "min_bed_area": 1.0,
    "max_bed_name_length": 50,
    "valid_seasons": ("spring", "summer", "autumn", "winter"),
    "valid_crops": (
        "tomato", "cucumber", "pepper", "cabbage", "carrot",
        "potato", "onion", "bean", "lettuce", "beet",
    ),
    "default_crop": "tomato",
    "default_season": "summer",
    "allowed_units": ("m2", "sqm", "square_meters"),
    "default_unit": "m2",
    "rotation_steps": 3,
}

UNIT_ALIASES = {
    "sqm": "m2",
    "square_meters": "m2",
    "sq m": "m2",
    "a": "m2",
}

SEASON_ALIASES = {
    "sp": "spring",
    "su": "summer",
    "au": "autumn",
    "wi": "winter",
}


def _validate_string(value, default, allowed=None):
    if value is None:
        return default
    if value in (allowed or ()):
        return value
    if value.lower() in (allowed or ()):
        return value.lower()
    return default


def _validate_number(value, default, minimum=None, maximum=None):
    if value is None:
        return default
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    if minimum is not None and number < minimum:
        return default
    if maximum is not None and number > maximum:
        return default
    return number


def _validate_unit(value, default, aliases=None):
    if value is None:
        return default
    if value in (aliases or ()):
        return value
    if value.lower() in UNIT_ALIASES:
        return UNIT_ALIASES[value.lower()]
    return default


def _validate_bool(value, default):
    if value is None:
        return default
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        if value.strip().lower() in ("true", "1", "yes", "y"):
            return True
        if value.strip().lower() in ("false", "0", "no", "n"):
            return False
    return default


def get_settings(config=None):
    settings = dict(DEFAULTS)
    config = config or {}
    settings["app_name"] = _validate_string(
        config.get("app_name"), settings["app_name"]
    )
    settings["app_version"] = _validate_string(
        config.get("app_version"), settings["app_version"]
    )
    settings["max_bed_area"] = _validate_number(
        config.get("max_bed_area"),
        settings["max_bed_area"],
        minimum=settings["min_bed_area"],
        maximum=settings["max_bed_area"],
    )
    settings["min_bed_area"] = _validate_number(
        config.get("min_bed_area"),
        settings["min_bed_area"],
        minimum=settings["min_bed_area"],
        maximum=settings["max_bed_area"],
    )
    settings["max_bed_name_length"] = _validate_number(
        config.get("max_bed_name_length"),
        settings["max_bed_name_length"],
        minimum=1,
    )
    settings["valid_seasons"] = tuple(
        _validate_string(s, s, allowed=settings["valid_seasons"])
        for s in config.get("valid_seasons", settings["valid_seasons"])
    )
    settings["valid_crops"] = tuple(
        _validate_string(c, c, allowed=settings["valid_crops"])
        for c in config.get("valid_crops", settings["valid_crops"])
    )
    settings["default_crop"] = _validate_string(
        config.get("default_crop"), settings["default_crop"],
        allowed=settings["valid_crops"],
    )
    settings["default_season"] = _validate_string(
        config.get("default_season"), settings["default_season"],
        allowed=settings["valid_seasons"],
    )
    settings["allowed_units"] = tuple(
        _validate_unit(u, u, aliases=UNIT_ALIASES)
        for u in config.get("allowed_units", settings["allowed_units"])
    )
    settings["default_unit"] = _validate_unit(
        config.get("default_unit"), settings["default_unit"],
        aliases=UNIT_ALIASES,
    )
    settings["rotation_steps"] = _validate_number(
        config.get("rotation_steps"), settings["rotation_steps"],
        minimum=1,
    )
    settings["strict_validation"] = _validate_bool(
        config.get("strict_validation"), False
    )
    return settings
