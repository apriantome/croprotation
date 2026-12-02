# === Stage 20: Аномальные значения ===
# Project: CropRotation
from statistics import mean, stdev, median


def detect_anomalies(garden_rows, field_name, k=2.0):
    """
    Identify anomalous values in a numeric garden field using a simple
    statistical method (modified Z-score with robust median/MAD centering).

    garden_rows: iterable of dicts, each representing a bed and containing
                 the numeric values of the given field_name.
    field_name:  name of the numeric field to inspect.
    k:           threshold multiplier; values with |z| > k are anomalies.

    Returns a list of dicts describing the detected anomalies.
    """
    values = [row[field_name] for row in garden_rows if field_name in row]

    if len(values) < 3:
        return []

    center = median(values)
    mad = median([abs(v - center) for v in values])
    scale = 1.4826 * mad if mad > 0 else stdev(values)

    if scale <= 0:
        return []

    anomalies = []
    for row in garden_rows:
        if field_name not in row:
            continue
        z = (row[field_name] - center) / scale
        if abs(z) > k:
            anomalies.append({
                "field": field_name,
                "value": row[field_name],
                "z_score": round(z, 2),
            })

    return anomalies


def find_bed_anomalies(beds, field_name, k=2.0):
    """Convenience wrapper that reports anomalous beds by their name."""
    return [
        {"bed": bed["name"], **anomaly}
        for anomaly in detect_anomalies(beds, field_name, k)
    ]


if __name__ == "__main__":
    beds = [
        {"name": "bed-1", "area_sqm": 4.0, "crop_count": 3},
        {"name": "bed-2", "area_sqm": 5.5, "crop_count": 4},
        {"name": "bed-3", "area_sqm": 5.0, "crop_count": 5},
        {"name": "bed-4", "area_sqm": 6.0, "crop_count": 6},
        {"name": "bed-5", "area_sqm": 5.2, "crop_count": 4},
        {"name": "bed-6", "area_sqm": 6.1, "crop_count": 7},
        {"name": "bed-7", "area_sqm": 120.0, "crop_count": 2},
    ]

    print("Anomalous beds (area_sqm):")
    for hit in find_bed_anomalies(beds, "area_sqm"):
        print(f"  {hit['bed']}: value={hit['value']} z={hit['z_score']}")

    print("\nAnomalous beds (crop_count):")
    for hit in find_bed_anomalies(beds, "crop_count"):
        print(f"  {hit['bed']}: value={hit['value']} z={hit['z_score']}")
