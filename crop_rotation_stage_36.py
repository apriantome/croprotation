# === Stage 36: HTML-отчёт ===
# Project: CropRotation
def escape_text(value):
    if value is None:
        return ""
    text = str(value)
    replacements = {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#x27;",
    }
    for char, replacement in replacements.items():
        text = text.replace(char, replacement)
    return text


def escape_number(value):
    if value is None:
        return "0"
    try:
        return str(value)
    except Exception:
        return "&mdash;"


def build_row(fields):
    cells = []
    for field in fields:
        if isinstance(field, tuple):
            label, content = field
            cells.append("<th scope=\"row\">" + escape_text(label) + "</th>")
            cells.append("<td>" + escape_text(content) + "</td>")
        else:
            cells.append("<td>" + escape_text(field) + "</td>")
    return "<tr>" + "".join(cells) + "</tr>"


def build_table(header, rows):
    header_cells = "".join("<th>" + escape_text(cell) + "</th>" for cell in header)
    body = "".join(build_row(row) for row in rows)
    table = "<table border=\"1\" cellpadding=\"4\" cellspacing=\"0\">"
    table += "<thead><tr>" + header_cells + "</tr></thead>"
    table += "<tbody>" + body + "</tbody>"
    table += "</table>"
    return table


def generate_html_report(title, header, rows):
    document = "<!DOCTYPE html>"
    document += "<html lang=\"en\">"
    document += "<head><meta charset=\"utf-8\">"
    document += "<title>" + escape_text(title) + "</title>"
    document += "</head>"
    document += "<body>"
    document += "<h1>" + escape_text(title) + "</h1>"
    document += build_table(header, rows)
    document += "</body>"
    document += "</html>"
    return document


def render_garden_report(gardens):
    header = [
        ("Bed", "name"),
        ("Area", "area"),
        ("Crop", "crop"),
        ("Season", "season"),
    ]
    rows = []
    for garden in gardens:
        rows.append([
            (garden["name"], garden["name"]),
            (garden["area"], escape_number(garden["area"])),
            (garden["crop"], garden["crop"]),
            (garden["season"], garden["season"]),
        ])
    title = "CropRotation Garden Report"
    return generate_html_report(title, header, rows)


if __name__ == "__main__":
    sample = [
        {
            "name": "Bed A",
            "area": 2.5,
            "crop": "Tomato",
            "season": "Summer",
        },
        {
            "name": "Bed B",
            "area": 1.0,
            "crop": "Lettuce",
            "season": "Spring",
        },
    ]
    report = render_garden_report(sample)
    with open("garden_report.html", "w", encoding="utf-8") as handle:
        handle.write(report)
    print(report)
