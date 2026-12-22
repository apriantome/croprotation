# === Stage 50: Пошаговый ввод ===
# Project: CropRotation
from datetime import datetime


class PlotDataError(ValueError):
    """Raised when entered plot data is invalid."""


def prompt_plot_name():
    while True:
        name = input("Enter plot name: ").strip()
        if name:
            return name
        print("Plot name must not be empty. Please try again.")


def prompt_area():
    while True:
        raw = input("Enter plot area in square meters: ").strip()
        try:
            area = float(raw)
        except ValueError:
            print("Area must be a number. Please try again.")
            continue
        if area <= 0:
            print("Area must be positive. Please try again.")
            continue
        return area


def prompt_crop():
    while True:
        crop = input("Enter crop name: ").strip()
        if crop:
            return crop
        print("Crop name must not be empty. Please try again.")


def prompt_season():
    while True:
        raw = input("Enter season (spring/summer/autumn/winter): ").strip().lower()
        if raw in {"spring", "summer", "autumn", "winter"}:
            return raw
        print("Invalid season. Choose spring, summer, autumn, or winter.")


def create_plot_interactive():
    """Collect plot data from the user with re-prompting on errors and return a Plot instance."""
    from plot import Plot

    name = prompt_plot_name()
    area = prompt_area()
    crop = prompt_crop()
    season = prompt_season()

    try:
        plot = Plot(name=name, area=area, crop=crop, season=season)
    except (TypeError, ValueError) as err:
        print(f"Failed to create plot: {err}")
        return None

    print(f"Plot '{name}' created successfully: {plot}")
    return plot


if __name__ == "__main__":
    new_plot = create_plot_interactive()
    if new_plot:
        print("Recording saved.")
    else:
        print("No plot was saved. Operation cancelled.")
    print("Done.")
