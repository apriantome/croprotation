# === Stage 38: Цветной вывод ===
# Project: CropRotation
import os

ANSI_RESET = "\033[0m"
ANSI_BOLD = "\033[1m"
ANSI_COLORS = {
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "red": "\033[31m",
}


def colors_enabled():
    return os.environ.get("NO_COLOR") is None


def colorize(text, color):
    if not colors_enabled():
        return text
    return f"{ANSI_COLORS.get(color, '')}{text}{ANSI_RESET}"


def print_header(title):
    print()
    print(colorize(title, "cyan"))
    print(colorize("─" * len(title), "cyan"))


def print_bed(bed):
    print(f"{colorize(bed['season'], 'green')} {bed['name']}  "
          f"{bed['crop']}  {bed['area']} m²")


def print_planting(planting):
    print(f"{colorize(planting['crop'], 'yellow')}  "
          f"on {colorize(planting['bed'], 'magenta')}  "
          f"yield: {planting['yield']}")


def print_success(message):
    print(colorize(message, "green"))


def print_warning(message):
    print(colorize(message, "yellow"))
