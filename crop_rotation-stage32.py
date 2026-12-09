# === Stage 32: Импорт из CSV ===
# Project: CropRotation
import csv
import io
import logging
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)


class CsvImportError(ValueError):
    """Raised when a CSV import fails validation."""


def _normalize_header(header: str) -> str:
    """Strip whitespace and lowercase a header for case-insensitive matching."""
    return header.strip().lower()


def _find_header(fieldnames: List[str], target: str) -> Optional[str]:
    """Return the actual header matching target case-insensitively, else None."""
    for name in fieldnames:
        if _normalize_header(name) == target:
            return name
    return None


def _split_csv(text: str) -> List[Dict[str, str]]:
    """Parse CSV text into a list of dictionaries, skipping blank rows."""
    reader = csv.DictReader(io.StringIO(text))
    fieldnames = reader.fieldnames
    if not fieldnames:
        raise CsvImportError("CSV is empty or has no header row")

    header_map = {
        _normalize_header(name): name
        for name in fieldnames
        if _normalize_header(name)
    }
    required = ["bed_name", "area", "crop", "season"]
    missing = [col for col in required if col not in header_map]
    if missing:
        raise CsvImportError(
            "Missing required column(s): " + ", ".join(missing)
        )

    records: List[Dict[str, str]] = []
    for row in reader:
        if not any((value or "").strip() for value in row.values()):
            continue
        records.append(
            {header_map[_normalize_header(col)]: value.strip() for col in required for header_map_key, header_map_key in [(_normalize_header(col), header_map[_normalize_header(col)])] if header_map[_normalize_header(col)]}
        )
    return records


def import_csv(text: str, required_columns: Optional[List[str]] = None) -> List[Dict[str, str]]:
    """Import a CSV string into a list of dictionaries.

    Headers are matched case-insensitively and extra whitespace is tolerated.
    Blank lines and fully empty rows are skipped.
    """
    if not text or not text.strip():
        return []
    return _split_csv(text)
