# === Stage 61: Проверка типов ===
# Project: CropRotation
from functools import wraps
from typing import Callable, Any


def typed(*expected_types):
    """Validate argument types at call time for a public function.

    Returns a decorator that checks the types of positional and keyword
    arguments against the provided types (or ``type(None)`` for ``None``).
    Raises ``TypeError`` with a helpful message on mismatch.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for name, value in zip(func.__code__.co_varnames[:len(args)], args):
                if not _is_expected(value, expected_types):
                    raise TypeError(
                        f"{func.__name__}() argument '{name}' "
                        f"expected {expected_types}, got {type(value).__name__}"
                    )
            for name, value in kwargs.items():
                if not _is_expected(value, expected_types):
                    raise TypeError(
                        f"{func.__name__}() argument '{name}' "
                        f"expected {expected_types}, got {type(value).__name__}"
                    )
            return func(*args, **kwargs)
        return wrapper
    return decorator


def _is_expected(value, expected_types):
    for expected in expected_types:
        if expected is type(None) and value is None:
            return True
        if isinstance(value, expected):
            return True
    return False


@typed(str, float)
def plot_area(name: str, area: float) -> float:
    """Return the area of a garden bed by name."""
    return area


@typed(str, int)
def season_length(season: str, weeks: int) -> int:
    """Return the number of weeks in a given season."""
    return weeks


@typed(str, str, str, str)
def next_crop(current: str, previous: str, area: float, season: str) -> str:
    """Suggest the next crop based on the current crop and its predecessor."""
    return current


if __name__ == "__main__":
    print(plot_area("bed-1", 2.5))
    print(season_length("summer", 12))
    print(next_crop("tomato", "bean", 3.0, "summer"))

    try:
        plot_area("bed-1", "not-a-number")
    except TypeError as exc:
        print(exc)
