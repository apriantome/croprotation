# === Stage 46: Подсказки команд ===
# Project: CropRotation
import difflib


def suggest_command_typo(query, candidates, n=3):
    if query is None or query.strip() == "":
        return []
    query = query.strip()
    if query in candidates:
        return [query]
    suggestions = difflib.get_close_matches(query, candidates, n=n, cutoff=0.6)
    return suggestions


def suggest_crop_typo(query, crops, n=3):
    if query is None or query.strip() == "":
        return []
    query = query.strip()
    if query in crops:
        return [query]
    suggestions = difflib.get_close_matches(query, crops, n=n, cutoff=0.6)
    return suggestions


def suggest_season_typo(query, seasons, n=3):
    if query is None or query.strip() == "":
        return []
    query = query.strip()
    if query in seasons:
        return [query]
    suggestions = difflib.get_close_matches(query, seasons, n=n, cutoff=0.6)
    return suggestions
