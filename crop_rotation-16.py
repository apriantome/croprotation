# === Stage 16: Просмотр истории ===
# Project: CropRotation
from datetime import date


class BedHistory:
    """Compact history view for a single bed record."""

    def __init__(self, bed):
        self.bed = bed

    def render(self):
        lines = []
        lines.append(f"Bed: {self.bed.name}")
        lines.append(f"Area: {self.bed.area} m^2")
        lines.append(f"Season: {self.bed.season}")
        lines.append("History:")
        for planting in self.bed.plantings:
            lines.append(self._format_planting(planting))
        return "\n".join(lines)

    def _format_planting(self, planting):
        crop = planting.crop.name if planting.crop else "unknown"
        sown = planting.sown_on or "unknown"
        harvested = planting.harvested_on or "unknown"
        return f"  - {crop} (sown {sown}, harvested {harvested})"


def preview_bed_history(bed, max_plantings=5):
    """Return a compact history string, truncated to max_plantings entries."""
    if not bed.plantings:
        return f"Bed: {bed.name}\nNo plantings recorded yet."
    recent = bed.plantings[-max_plantings:]
    lines = [f"Bed: {bed.name}", f"Area: {bed.area} m^2", f"Season: {bed.season}"]
    lines.append("History:")
    for planting in recent:
        crop = planting.crop.name if planting.crop else "unknown"
        sown = planting.sown_on or "unknown"
        harvested = planting.harvested_on or "unknown"
        lines.append(f"  - {crop} (sown {sown}, harvested {harvested})")
    return "\n".join(lines)
