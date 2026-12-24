# === Stage 55: Тесты основных операций ===
# Project: CropRotation
import unittest


class TestBed(unittest.TestCase):
    def test_create_bed(self):
        bed = create_bed("bed_1", 10.0, "tomato", "summer")
        self.assertEqual(bed.name, "bed_1")
        self.assertEqual(bed.area, 10.0)
        self.assertEqual(bed.crop, "tomato")
        self.assertEqual(bed.season, "summer")

    def test_create_bed_defaults(self):
        bed = create_bed("bed_2")
        self.assertEqual(bed.area, 0.0)
        self.assertEqual(bed.crop, None)
        self.assertEqual(bed.season, None)

    def test_update_crop(self):
        bed = create_bed("bed_3", 5.0, "carrot", "spring")
        bed.update_crop("pea")
        self.assertEqual(bed.crop, "pea")
        self.assertEqual(bed.area, 5.0)
        self.assertEqual(bed.season, "spring")

    def test_update_area(self):
        bed = create_bed("bed_4", 2.0, "cucumber", "summer")
        bed.update_area(4.0)
        self.assertEqual(bed.area, 4.0)
        self.assertEqual(bed.crop, "cucumber")


class Bed:
    def __init__(self, name, area=0.0, crop=None, season=None):
        self.name = name
        self.area = area
        self.crop = crop
        self.season = season

    def update_crop(self, crop):
        self.crop = crop

    def update_area(self, area):
        self.area = area


def create_bed(name, area=0.0, crop=None, season=None):
    return Bed(name, area, crop, season)


if __name__ == "__main__":
    unittest.main()
