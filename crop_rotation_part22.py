# === Stage 22: Предшественники ===
# Project: CropRotation
"""CropRotation: Check whether a crop is compatible to follow a given predecessor.

This module is a self-contained step in the CropRotation project. It provides
a compatibility table and helper functions to decide whether a crop may be
planted after a specific predecessor on a bed.
"""

# Canonical identifiers for crops and predecessors used in the compatibility
# rules. Keeping them in a single table makes the rules easy to read and edit.
CROPS = {
    "tomato",
    "potato",
    "cabbage",
    "carrot",
    "onion",
    "pea",
    "bean",
    "cucumber",
    "corn",
    "lettuce",
    "strawberry",
}

# Each entry maps a crop to the set of predecessors it is compatible with.
# A predecessor may be the crop itself (self-compatibility) or a different
# crop that improves soil and controls pests.
COMPATIBILITY = {
    "tomato": {"potato", "cabbage", "carrot", "onion", "pea"},
    "potato": {"tomato", "cabbage", "carrot", "bean", "cucumber"},
    "cabbage": {"potato", "carrot", "onion", "pea", "tomato"},
    "carrot": {"potato", "cabbage", "onion", "cucumber", "tomato"},
    "onion": {"potato", "cabbage", "carrot", "pea", "cucumber"},
    "pea": {"tomato", "potato", "cabbage", "carrot", "corn", "bean"},
    "bean": {"potato", "cabbage", "carrot", "onion", "pea"},
    "cucumber": {"potato", "carrot", "onion", "pea", "bean"},
    "corn": {"pea", "bean", "lettuce", "strawberry"},
    "lettuce": {"tomato", "potato", "corn", "strawberry", "cucumber"},
    "strawberry": {"lettuce", "corn", "carrot"},
}


def is_known(identifier):
    """Return True if identifier is a recognised crop or predecessor."""
    return identifier in CROPS


def is_compatible(crop, predecessor):
    """Return True if crop may follow predecessor.

    Both crop and predecessor must be known identifiers. A crop is compatible
    with a predecessor when the predecessor appears in the crop's compatibility
    set.
    """
    if not is_known(crop) or not is_known(predecessor):
        return False
    return predecessor in COMPATIBILITY.get(crop, set())


def suggest_predecessors(crop):
    """Return a sorted list of predecessors compatible with the given crop."""
    return sorted(COMPATIBILITY.get(crop, set()))
