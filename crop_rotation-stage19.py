# === Stage 19: Скользящее среднее ===
# Project: CropRotation
from collections import deque


def simple_moving_average(values, window):
    """Return a list of simple moving averages over numeric values.

    A trailing window of ``window`` consecutive values is averaged at each
    position. Values that do not yet have ``window`` predecessors are ignored.
    """
    if window <= 0:
        raise ValueError("window must be a positive integer")

    averages = []
    window = deque(maxlen=window)
    for value in values:
        window.append(value)
        if len(window) == window.maxlen:
            averages.append(sum(window) / window.maxlen)
    return averages


def cumulative_moving_average(values, window):
    """Return a simple moving average centered on each value.

    The average is taken over the ``window`` values that include the current
    element and the same number of elements on each side. Elements without a
    full window on both sides are excluded from the result.
    """
    if window <= 0:
        raise ValueError("window must be a positive integer")

    averages = []
    for index in range(len(values)):
        start = index - window
        end = index + window + 1
        if start < 0 or end > len(values):
            continue
        slice_values = values[start:end]
        averages.append(sum(slice_values) / len(slice_values))
    return averages


def weighted_moving_average(values, weights, window):
    """Return a weighted moving average over numeric values.

    ``weights`` must have the same length as ``values``. At each position the
    trailing ``window`` values are combined using the corresponding weights,
    normalized so that the weights always sum to one. Positions without a full
    window are skipped.
    """
    if window <= 0:
        raise ValueError("window must be a positive integer")
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")

    averages = []
    window = deque(maxlen=window)
    weight_window = deque(maxlen=window)
    for value, weight in zip(values, weights):
        window.append(value)
        weight_window.append(weight)
        if len(window) == window.maxlen:
            total_weight = sum(weight_window)
            if total_weight == 0:
                continue
            weighted_sum = sum(pair[0] * pair[1] for pair in zip(window, weight_window))
            averages.append(weighted_sum / total_weight)
    return averages


def moving_average_by_garden(garden_values, window):
    """Compute a simple moving average per garden bed.

    ``garden_values`` is an iterable of ``(garden_name, value)`` pairs, e.g.
    yields a numeric indicator such as average yield per bed. The result maps
    each garden name to its list of moving averages in the order the values
    were provided.
    """
    grouped = {}
    order = []
    for garden_name, value in garden_values:
        if garden_name not in grouped:
            grouped[garden_name] = []
            order.append(garden_name)
        grouped[garden_name].append(value)

    result = {}
    for name in order:
        result[name] = simple_moving_average(grouped[name], window)
    return result


def rolling_percentile(values, window, percentile):
    """Return the given percentile of a trailing moving window.

    ``percentile`` is a number between 0 and 100. The result contains one value
    per position once a full window is available; earlier positions are skipped.
    """
    if not 0 <= percentile <= 100:
        raise ValueError("percentile must be between 0 and 100")

    ordered = sorted(values)
    indices = []
    for index in range(len(values)):
        start = index - window
        end = index + window + 1
        if start < 0 or end > len(values):
            continue
        slice_values = sorted(values[start:end])
        rank = (len(slice_values) - 1) * (percentile / 100.0)
        lower = int(rank)
        upper = min(lower + 1, len(slice_values) - 1)
        if lower == upper:
            indices.append(slice_values[lower])
        else:
            fraction = rank - lower
            indices.append(slice_values[lower] * (1 - fraction) + slice_values[upper] * fraction)
    return indices
