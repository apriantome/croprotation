# === Stage 56: Тесты запросов ===
# Project: CropRotation
from typing import List, Callable, TypeVar

T = TypeVar("T")


def filter_by_season(beds: List[dict], season: str) -> List[dict]:
    return [bed for bed in beds if bed["season"] == season]


def filter_by_area(beds: List[dict], min_area: float, max_area: float = None) -> List[dict]:
    result = [bed for bed in beds if bed["area"] >= min_area]
    if max_area is not None:
        result = [bed for bed in result if bed["area"] <= max_area]
    return result


def filter_by_crop(beds: List[dict], crop: str) -> List[dict]:
    return [bed for bed in beds if bed["crop"] == crop]


def sort_by_area(beds: List[dict], descending: bool = True) -> List[dict]:
    return sorted(beds, key=lambda bed: bed["area"], reverse=descending)


def sort_by_name(beds: List[dict], case_insensitive: bool = True) -> List[dict]:
    key = lambda bed: bed["name"].lower() if case_insensitive else bed["name"]
    return sorted(beds, key=key)


def search_by_name(beds: List[dict], query: str, case_insensitive: bool = True) -> List[dict]:
    pattern = query.lower() if case_insensitive else query
    return [bed for bed in beds if pattern in bed["name"]]


def search_by_crop(beds: List[dict], crop: str) -> List[dict]:
    return [bed for bed in beds if crop.lower() in bed["crop"].lower()]


def search_by_area_range(beds: List[dict], min_area: float, max_area: float = None) -> List[dict]:
    result = [bed for bed in beds if bed["area"] >= min_area]
    if max_area is not None:
        result = [bed for bed in result if bed["area"] <= max_area]
    return result


def combine_filters(beds: List[dict], filters: List[Callable[[dict], bool]]) -> List[dict]:
    result = beds
    for predicate in filters:
        result = [bed for bed in result if predicate(bed)]
    return result


def sort_with_key(beds: List[dict], key: Callable[[dict], T], reverse: bool = False) -> List[dict]:
    return sorted(beds, key=key, reverse=reverse)


def filter_with_predicate(beds: List[dict], predicate: Callable[[dict], bool]) -> List[dict]:
    return [bed for bed in beds if predicate(bed)]


def search_with_predicate(beds: List[dict], predicate: Callable[[dict], bool]) -> List[dict]:
    return [bed for bed in beds if predicate(bed)]


def apply_operations(beds: List[dict], operations: List[Callable[[List[dict]], List[dict]]]) -> List[dict]:
    result = beds
    for operation in operations:
        result = operation(result)
    return result


if __name__ == "__main__":
    sample_beds = [
        {"name": "Bed A", "area": 10.5, "crop": "Tomato", "season": "summer"},
        {"name": "Bed B", "area": 8.0, "crop": "Carrot", "season": "fall"},
        {"name": "Bed C", "area": 15.0, "crop": "Tomato", "season": "summer"},
        {"name": "Bed D", "area": 5.0, "crop": "Lettuce", "season": "spring"},
    ]

    filtered = filter_by_season(sample_beds, "summer")
    print("Summer beds:", filtered)

    sorted_beds = sort_by_area(sample_beds)
    print("Sorted by area:", sorted_beds)

    searched = search_by_name(sample_beds, "bed c")
    print("Search 'bed c':", searched)
