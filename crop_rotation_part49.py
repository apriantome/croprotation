# === Stage 49: Шаблоны записей ===
# Project: CropRotation
from abc import ABC, abstractmethod


class Bed(ABC):
    """Abstract base class for garden beds."""

    @abstractmethod
    def area(self) -> float:
        raise NotImplementedError

    @abstractmethod
    def season(self) -> str:
        raise NotImplementedError

    def name(self) -> str:
        return self.__class__.__name__


class SimpleBed(Bed):
    """A bed with fixed area and season."""

    def __init__(self, title: str, area: float, season: str, crop: str):
        self._title = title
        self._area = area
        self._season = season
        self._crop = crop

    def area(self) -> float:
        return self._area

    def season(self) -> str:
        return self._season


class SeasonalBed(SimpleBed):
    """A bed that overrides season behaviour."""

    def __init__(self, title: str, area: float, crop: str, season: str):
        super().__init__(title, area, season, crop)


if __name__ == "__main__":
    bed1 = SimpleBed("North", 4.0, "summer", "tomato")
    print(bed1.name(), bed1.area(), bed1.season(), bed1._crop)

    bed2 = SeasonalBed("South", 6.0, "corn", "autumn")
    print(bed2.name(), bed2.area(), bed2.season(), bed2._crop)
