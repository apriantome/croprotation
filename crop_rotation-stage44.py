# === Stage 44: Разбор чисел и дат ===
# Project: CropRotation
def parse_int(text, *, fallback=None, base=10):
    try:
        return int(text, base)
    except (TypeError, ValueError):
        if fallback is None:
            raise ValueError(f"not an integer: {text!r}") from None
        return fallback


def parse_float(text, *, fallback=None):
    try:
        return float(text)
    except (TypeError, ValueError):
        if fallback is None:
            raise ValueError(f"not a number: {text!r}") from None
        return fallback


def parse_date(text, *, fallback=None, formats=None):
    if formats is None:
        formats = ("%Y-%m-%d", "%Y/%m/%d", "%d.%m.%Y", "%m/%d/%Y")
    value = text.strip()
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    if fallback is None:
        raise ValueError(f"not a valid date: {text!r}") from None
    return fallback
