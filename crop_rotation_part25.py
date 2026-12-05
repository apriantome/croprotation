# === Stage 25: Ключевые метрики ===
# Project: CropRotation
from typing import List, Dict, Any


class ProjectMetrics:
    """Holds and computes the key project metrics from the garden data."""

    def __init__(self, beds: List[Dict[str, Any]]):
        self.beds = beds
        self.total_area = sum(bed["area"] for bed in beds)
        self.crop_count = len({bed["crop"] for bed in beds})
        self.season_count = len({bed["season"] for bed in beds})
        self.avg_area = self.total_area / len(beds) if beds else 0.0
        self.rotation_ratio = self._compute_rotation_ratio()

    def _compute_rotation_ratio(self) -> float:
        total_plantings = self.total_area
        unique_crops = max(self.crop_count, 1)
        return round(total_plantings / unique_crops, 2)

    def as_dict(self) -> Dict[str, Any]:
        return {
            "total_area": self.total_area,
            "crop_count": self.crop_count,
            "season_count": self.season_count,
            "avg_area": round(self.avg_area, 2),
            "rotation_ratio": self.rotation_ratio,
        }


def print_metrics(metrics: ProjectMetrics) -> None:
    """Prints the project metrics in a neat, aligned layout."""
    data = metrics.as_dict()
    width = 20

    header = f"{'METRIC':<16}{'VALUE':>14}"
    print(header)
    print("-" * len(header))

    print(f"{'Total area':<{width}}{data['total_area']:>14}")
    print(f"{'Crop count':<{width}}{data['crop_count']:>14}")
    print(f"{'Season count':<{width}}{data['season_count']:>14}")
    print(f"{'Avg area':<{width}}{data['avg_area']:>14}")
    print(f"{'Rotation ratio':<{width}}{data['rotation_ratio']:>14}")


if __name__ == "__main__":
    demo_beds = [
        {"name": "bed-1", "area": 10.0, "crop": "tomato", "season": "summer"},
        {"name": "bed-2", "area": 8.0, "crop": "pea", "season": "spring"},
        {"name": "bed-3", "area": 12.0, "crop": "tomato", "season": "summer"},
    ]
    print_metrics(ProjectMetrics(demo_beds))
