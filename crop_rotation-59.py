# === Stage 59: Замеры производительности ===
# Project: CropRotation
import time

import numpy as np


def build_demo_records(n=1000):
    """Create n demonstration planting records for benchmarking."""
    beds = ["bed_north", "bed_south", "bed_east", "bed_west"]
    crops = ["tomato", "cucumber", "pea", "carrot", "onion"]
    seasons = ["spring", "summer", "autumn"]
    records = []
    rng = np.random.default_rng(42)
    for i in range(n):
        records.append(
            {
                "bed_id": beds[rng.integers(len(beds))],
                "area": float(rng.uniform(1.0, 12.0)),
                "crop": crops[rng.integers(len(crops))],
                "season": seasons[rng.integers(len(seasons))],
                "prev_crop": crops[rng.integers(len(crops))],
                "yield_kg": float(rng.uniform(0.5, 20.0)),
            }
        )
    return records


def time_function(func, records, repeats=3):
    """Return the best (minimum) wall-clock time over several runs."""
    best = float("inf")
    for _ in range(repeats):
        start = time.perf_counter()
        func(records)
        elapsed = time.perf_counter() - start
        if elapsed < best:
            best = elapsed
    return best


def benchmark_group_by_crop(records):
    """Time grouping records by crop field."""
    time_function(lambda r: list(dict.fromkeys(r["crop"] for r in r)), records)


def benchmark_group_by_bed(records):
    """Time grouping records by bed field."""
    time_function(lambda r: list(dict.fromkeys(r["bed_id"] for r in r)), records)


def benchmark_group_by_season(records):
    """Time grouping records by season field."""
    time_function(lambda r: list(dict.fromkeys(r["season"] for r in r)), records)


def benchmark_search_by_prev_crop(records):
    """Time linear search for records with a given predecessor crop."""
    time_function(lambda r: [rec for rec in r if rec["prev_crop"] == "tomato"], records)


def benchmark_search_by_yield(records):
    """Time linear search for records with a yield above a threshold."""
    time_function(lambda r: [rec for rec in r if rec["yield_kg"] > 10.0], records)


def benchmark_filter_by_area(records):
    """Time filtering records by area threshold."""
    time_function(lambda r: [rec for rec in r if rec["area"] > 5.0], records)


def benchmark_aggregate_yield(records):
    """Time aggregation of total and average yield."""
    time_function(
        lambda r: (sum(rec["yield_kg"] for rec in r), sum(rec["yield_kg"] for rec in r) / len(r)),
        records,
    )


def benchmark_sort_by_yield(records):
    """Time sorting records by yield."""
    time_function(lambda r: sorted(r, key=lambda rec: rec["yield_kg"]), records)


def benchmark_sort_by_area(records):
    """Time sorting records by area."""
    time_function(lambda r: sorted(r, key=lambda rec: rec["area"]), records)


def main():
    records = build_demo_records(1000)
    print("Benchmark on", len(records), "records:\n")
    print("Group by crop:      {:.6f} s".format(benchmark_group_by_crop(records)))
    print("Group by bed:       {:.6f} s".format(benchmark_group_by_bed(records)))
    print("Group by season:    {:.6f} s".format(benchmark_group_by_season(records)))
    print("Search prev crop:   {:.6f} s".format(benchmark_search_by_prev_crop(records)))
    print("Search by yield:    {:.6f} s".format(benchmark_search_by_yield(records)))
    print("Filter by area:     {:.6f} s".format(benchmark_filter_by_area(records)))
    print("Aggregate yield:    {:.6f} s".format(benchmark_aggregate_yield(records)))
    print("Sort by yield:      {:.6f} s".format(benchmark_sort_by_yield(records)))
    print("Sort by area:       {:.6f} s".format(benchmark_sort_by_area(records)))


if __name__ == "__main__":
    main()
