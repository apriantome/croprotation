# === Stage 28: Рекомендации ===
# Project: CropRotation
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Plot:
    name: str
    area: float
    crop: str
    season: str
    previous_crop: Optional[str] = None


@dataclass
class Sowing:
    plot_name: str
    crop: str
    season: str
    area: float


class RecommendationEngine:
    """Provides next-action recommendations based on current garden state."""

    _GOOD_PREDECESSORS: Dict[str, List[str]] = {
        "tomato": ["beans", "peas", "lettuce", "carrot"],
        "pepper": ["beans", "onion", "carrot"],
        "cucumber": ["lettuce", "onion", "potato"],
        "potato": ["beans", "peas", "onion"],
        "carrot": ["lettuce", "peas", "beans"],
        "lettuce": ["tomato", "carrot"],
        "onion": ["cucumber", "potato"],
        "beans": ["carrot", "lettuce"],
        "peas": ["carrot", "lettuce"],
        "corn": ["beans", "peas"],
    }

    _HEAVY_FEEDERS: set = {"tomato", "pepper", "cucumber"}
    _LIGHT_FEEDERS: set = {"lettuce", "carrot", "onion", "beans", "peas"}

    def __init__(self, plots: List[Plot]):
        self.plots = plots
        self._by_name = {p.name: p for p in plots}

    def next_crop_for_plot(self, plot_name: str) -> Optional[str]:
        plot = self._by_name.get(plot_name)
        if plot is None:
            return None
        last = plot.previous_crop
        suggestions = self._GOOD_PREDECESSORS.get(last, [])
        return suggestions[0] if suggestions else None

    def best_plot_for_crop(self, crop: str) -> Optional[str]:
        compatible = [
            p.name
            for p in self.plots
            if self._compatible_with(p.previous_crop, crop)
        ]
        return compatible[0] if compatible else None

    def _compatible_with(self, previous: Optional[str], crop: str) -> bool:
        if previous is None:
            return True
        return crop in self._GOOD_PREDECESSORS.get(previous, [])

    def recommend_sequence(self) -> List[str]:
        actions = []
        for plot in self.plots:
            next_crop = self.next_crop_for_plot(plot.name)
            if next_crop:
                actions.append(f"Plant {next_crop} in {plot.name}")
        return actions

    def report(self) -> str:
        lines = []
        for plot in self.plots:
            nxt = self.next_crop_for_plot(plot.name)
            nxt_str = nxt if nxt else "unspecified"
            lines.append(
                f"{plot.name}: last={plot.previous_crop or 'none'} -> next={nxt_str}"
            )
        return "\n".join(lines)


if __name__ == "__main__":
    garden = [
        Plot("bed1", 4.0, "tomato", "summer", previous_crop="beans"),
        Plot("bed2", 3.5, "lettuce", "spring", previous_crop="corn"),
        Plot("bed3", 5.0, "cucumber", "summer", previous_crop="onion"),
        Plot("bed4", 2.5, "carrot", "spring", previous_crop=None),
    ]
    engine = RecommendationEngine(garden)
    print(engine.report())
    print(engine.recommend_sequence())
    print(engine.best_plot_for_crop("tomato"))
