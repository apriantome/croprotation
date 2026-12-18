# === Stage 47: Алиасы команд ===
# Project: CropRotation
ALIASES = {
    "bed": "plot",
    "pl": "plot",
    "crop": "culture",
    "cult": "culture",
    "sea": "season",
    "seas": "season",
    "area": "area",
    "name": "name",
    "prev": "predecessor",
    "pred": "predecessor",
    "harv": "harvest",
    "yield": "harvest",
}

SHORTHANDS = {
    "tom": "tomato",
    "tomato": "tomato",
    "pot": "potato",
    "potato": "potato",
    "car": "carrot",
    "carrot": "carrot",
    "on": "onion",
    "onion": "onion",
    "spr": "spring",
    "spring": "spring",
    "sum": "summer",
    "summer": "summer",
    "aut": "autumn",
    "autumn": "autumn",
    "win": "winter",
    "winter": "winter",
    "spring": "spring",
    "summer": "summer",
    "autumn": "autumn",
    "winter": "winter",
}

SEASON_NAMES = {"spring", "summer", "autumn", "winter"}
CULTURE_NAMES = {"tomato", "potato", "carrot", "onion", "lettuce", "pea", "bean"}


def expand_culture(value):
    if value in CULTURE_NAMES:
        return value
    if value in SHORTHANDS:
        return SHORTHANDS[value]
    if value.lower() in SHORTHANDS:
        return SHORTHANDS[value.lower()]
    return value


def expand_season(value):
    if value in SEASON_NAMES:
        return value
    if value.lower() in SEASON_NAMES:
        return value.lower()
    return value


def normalize_token(raw):
    token = raw.strip().lower()
    if token in ALIASES:
        return ALIASES[token]
    return token


def parse_plot_line(line):
    parts = line.split()
    if len(parts) < 3:
        return None
    name = normalize_token(parts[0])
    area_raw = parts[1]
    culture_raw = parts[2]
    season_raw = parts[3] if len(parts) > 3 else "spring"
    area = float(area_raw)
    culture = expand_culture(culture_raw)
    season = expand_season(season_raw)
    return {"name": name, "area": area, "culture": culture, "season": season}
