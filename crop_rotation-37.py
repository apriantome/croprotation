# === Stage 37: Карточка записи ===
# Project: CropRotation
from datetime import date


class Bed:
    def __init__(self, name, area, crop, season, plantings=None):
        self.name = name
        self.area = area
        self.crop = crop
        self.season = season
        self.plantings = plantings or []

    def add_planting(self, planting):
        self.plantings.append(planting)

    def total_plantings(self):
        return len(self.plantings)

    def format_card(self):
        lines = [
            f"Bed: {self.name}",
            f"Area: {self.area}",
            f"Crop: {self.crop}",
            f"Season: {self.season}",
            f"Plantings: {self.total_plantings()}",
        ]
        for p in self.plantings:
            lines.append(f"  - {p}")
        return "\n".join(lines)

    def __str__(self):
        return self.format_card()
