# === Stage 31: Экспорт в CSV ===
# Project: CropRotation
import csv
from io import StringIO


def to_csv_rows(gardens):
    headers = ["name", "area", "crop", "season"]
    rows = [headers]
    for garden in gardens:
        rows.append([garden["name"], garden["area"], garden["crop"], garden["season"]])
    return rows


def export_gardens_to_csv(gardens):
    rows = to_csv_rows(gardens)
    output = StringIO()
    writer = csv.writer(output, quoting=csv.QUOTE_MINIMAL, escapechar="\\")
    writer.writerows(rows)
    return output.getvalue()


def export_planting_to_csv(planting):
    headers = ["bed_name", "crop", "season", "planted_on", "expected_harvest"]
    rows = [headers]
    rows.append([
        planting["bed_name"],
        planting["crop"],
        planting["season"],
        planting["planted_on"],
        planting["expected_harvest"],
    ])
    output = StringIO()
    writer = csv.writer(output, quoting=csv.QUOTE_MINIMAL, escapechar="\\")
    writer.writerows(rows)
    return output.getvalue()


def escape_field(value):
    if value is None:
        return ""
    return str(value)


def build_csv_string(records, headers):
    output = StringIO()
    writer = csv.writer(output, quoting=csv.QUOTE_MINIMAL, escapechar="\\")
    writer.writerow(headers)
    for record in records:
        writer.writerow([escape_field(record.get(header)) for header in headers])
    return output.getvalue()
