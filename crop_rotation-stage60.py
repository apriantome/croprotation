# === Stage 60: Индексы по полям ===
# Project: CropRotation
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass
class BedIndex:
    """Secondary lookup structures built on top of a bed collection.

    Provides fast access to beds by name and by area without scanning the
    whole list every time a lookup is required.
    """

    beds_by_name: Dict[str, List["Bed"]] = field(default_factory=dict)
    beds_by_area: Dict[float, List["Bed"]] = field(default_factory=dict)

    def add(self, bed: "Bed") -> None:
        """Register a bed into both index maps."""
        self.beds_by_name.setdefault(bed.name, []).append(bed)
        self.beds_by_area.setdefault(bed.area, []).append(bed)

    def remove(self, bed: "Bed") -> None:
        """Drop a bed from both index maps, cleaning up empty buckets."""
        self.beds_by_name.get(bed.name, []).remove(bed)
        self.beds_by_area.get(bed.area, []).remove(bed)
        if not self.beds_by_name.get(bed.name):
            del self.beds_by_name[bed.name]
        if not self.beds_by_area.get(bed.area):
            del self.beds_by_area[bed.area]

    def find_by_name(self, name: str) -> List["Bed"]:
        """Return every bed whose name matches the given value."""
        return list(self.beds_by_name.get(name, []))

    def find_by_area(self, area: float) -> List["Bed"]:
        """Return every bed whose area matches the given value."""
        return list(self.beds_by_area.get(area, []))


@dataclass
class Bed:
    """A garden bed with an identifier, size, crop, and season."""

    name: str
    area: float
    crop: str
    season: str
    index: BedIndex = field(default_factory=BedIndex)


def build_index(beds: List[Bed]) -> BedIndex:
    """Create a fresh index for the supplied list of beds."""
    index = BedIndex()
    for bed in beds:
        index.add(bed)
    return index


def reindex(beds: List[Bed]) -> BedIndex:
    """Rebuild the index after beds were added or removed."""
    new_index = BedIndex()
    for bed in beds:
        new_index.add(bed)
    return new_index


def lookup_bed_by_name(index: BedIndex, name: str) -> Optional[Bed]:
    """Return the first bed with the given name, or None."""
    matches = index.find_by_name(name)
    return matches[0] if matches else None


def lookup_beds_by_area(index: BedIndex, area: float) -> List[Bed]:
    """Return all beds that share the given area."""
    return index.find_by_area(area)


def total_indexed_area(index: BedIndex) -> float:
    """Sum the areas of every bed currently represented in the index."""
    return sum(bed.area for beds in index.beds_by_area.values() for bed in beds)


if __name__ == "__main__":
    sample_beds = [
        Bed(name="north", area=2.5, crop="tomato", season="summer"),
        Bed(name="east", area=2.5, crop="pea", season="spring"),
        Bed(name="west", area=1.0, crop="carrot", season="spring"),
    ]

    built = build_index(sample_beds)
    print("beds named 'east':", built.find_by_name("east"))
    print("beds with area 2.5:", built.find_by_area(2.5))

    added = Bed(name="south", area=1.0, crop="onion", season="fall")
    built.add(added)
    print("beds with area 1.0:", built.find_by_area(1.0))

    removed = built.find_by_name("east")[0]
    built.remove(removed)
    print("beds named 'east' after removal:", built.find_by_name("east"))
    print("total indexed area:", total_indexed_area(built))
