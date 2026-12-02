# === Stage 21: Топ записей ===
# Project: CropRotation
"""
Top-N beds by a chosen metric.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Iterable, TypeVar

T = TypeVar("T")
K = TypeVar("K")


class Season(Enum):
    SPRING = "spring"
    SUMMER = "summer"
    AUTUMN = "autumn"
    WINTER = "winter"


@dataclass
class Bed:
    name: str
    area: float
    crop: str
    season: Season
    yield_: float = 0.0
    history: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)

    def record_prev(self, prev: str) -> None:
        if prev not in self.history:
            self.history.append(prev)

    def add_tag(self, tag: str) -> None:
        if tag not in self.tags:
            self.tags.append(tag)


def top_n(
    beds: Iterable[Bed],
    key: Callable[[Bed], T],
    n: int = 3,
    *,
    reverse: bool = False,
    tiebreak: Callable[[Bed], K] | None = None,
) -> list[Bed]:
    """Return the top ``n`` beds by ``key``.

    Ties are broken by ``tiebreak`` (None disables tie-breaking),
    then by bed name for a stable, deterministic order.
    """
    items = list(beds)
    if n <= 0:
        return []
    if not items:
        return []

    def sort_key(bed: Bed) -> tuple[T, K, str]:
        return (key(bed), tiebreak(bed) if tiebreak is not None else bed.name, bed.name)

    ordered = sorted(items, key=sort_key, reverse=reverse)
    return ordered[:n]


if __name__ == "__main__":
    sample = [
        Bed("north", area=1.5, crop="tomato", season=Season.SUMMER, yield_=8.2),
        Bed("east", area=1.0, crop="pea", season=Season.SPRING, yield_=5.1),
        Bed("west", area=2.0, crop="carrot", season=Season.AUTUMN, yield_=6.4),
        Bed("south", area=0.5, crop="lettuce", season=Season.SPRING, yield_=3.9),
    ]

    for metric in ("yield_", "area"):
        print(f"Top 2 by {metric}:")
        for b in top_n(sample, key=getattr, n=2, reverse=metric == "yield_"):
            print(f"  {b.name}: {metric}={getattr(b, metric)}")

    by_name = top_n(sample, key=lambda b: b.name, n=2)
    print("Top 2 by name:")
    for b in by_name:
        print(f"  {b.name}")
