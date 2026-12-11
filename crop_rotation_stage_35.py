# === Stage 35: Отчёт в Markdown ===
# Project: CropRotation
import datetime


def render_rotation_report(gardens, harvests, as_of=None):
    if as_of is None:
        as_of = datetime.date.today()

    lines = []
    lines.append("# Garden Rotation Report")
    lines.append("")
    lines.append(f"_Generated on {as_of.isoformat()}_")
    lines.append("")
    lines.append("| Garden | Area (m^2) | Season | Crop |")
    lines.append("| --- | ---: | :--- | :--- |")
    for garden in gardens:
        area = f"{garden.area:.1f}"
        season = garden.season if garden.season else "N/A"
        crop = garden.crop if garden.crop else "N/A"
        lines.append(f"| {garden.name} | {area} | {season} | {crop} |")
    lines.append("")

    lines.append("## Harvest Log")
    lines.append("")
    lines.append("| Planting Date | Garden | Crop | Season |")
    lines.append("| --- | --- | :--- | :--- |")
    for harvest in harvests:
        date = harvest.planted.isoformat() if harvest.planted else "N/A"
        garden = harvest.garden if harvest.garden else "N/A"
        crop = harvest.crop if harvest.crop else "N/A"
        season = harvest.season if harvest.season else "N/A"
        lines.append(f"| {date} | {garden} | {crop} | {season} |")
    lines.append("")

    lines.append("## Succession Plan")
    lines.append("")
    lines.append("| Garden | Current Crop | Next Crop | Succession |")
    lines.append("| --- | :--- | :--- | :--- |")
    for garden in gardens:
        current = garden.crop if garden.crop else "N/A"
        next_crop = garden.next_crop if garden.next_crop else "N/A"
        successor = garden.successor if garden.successor else "N/A"
        lines.append(f"| {garden.name} | {current} | {next_crop} | {successor} |")
    lines.append("")

    return "\n".join(lines)


def export_report_to_markdown(gardens, harvests, path="rotation_report.md", as_of=None):
    report = render_rotation_report(gardens, harvests, as_of=as_of)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(report)
        handle.write("\n")
    return report
