# === Stage 29: Экспорт в JSON ===
# Project: CropRotation
import json


def to_json_record(fields):
    """Serialize a flat dict of fields into a JSON string.

    The output is pretty-printed with two-space indentation and the
    keys are sorted alphabetically so that the result is stable and
    human-readable. Non-string values are passed through as-is; the
    caller is responsible for converting them to JSON-friendly types.
    """
    return json.dumps(fields, indent=2, sort_keys=True, ensure_ascii=False)


def to_json_records(records):
    """Serialize a list of flat field dicts into a JSON array string.

    Each record is serialized with the same indentation and key
    sorting rules as :func:`to_json_record`, and the records are
    combined into a single JSON array. An empty list produces an
    empty array.
    """
    if not records:
        return json.dumps([], indent=2, sort_keys=True, ensure_ascii=False)
    return json.dumps(records, indent=2, sort_keys=True, ensure_ascii=False)


def export_plot(plot, records):
    """Export a plot together with its planting records to JSON.

    The plot is serialized as a single record using :func:`to_json_record`,
    and the planting records are serialized as an array using
    :func:`to_json_records`. The two are nested so that the plot object
    contains a ``plantings`` list of its associated planting records.
    """
    plot_record = to_json_record(plot)
    plantings_record = to_json_records(records)
    return json.dumps(
        {"plot": plot_record, "plantings": plantings_record},
        indent=2,
        sort_keys=True,
        ensure_ascii=False,
    )
