# === Stage 51: Постраничная навигация ===
# Project: CropRotation
"""
pagination.py

Page-wise "next/previous" navigation for the CropRotation console app.

The navigation logic is fully decoupled from any real terminal, so it can be
unit-tested and reused from tests, CI, or non-interactive runners.
"""

from __future__ import annotations

from typing import List, Sequence, Tuple

__all__ = ["PageNavigator", "PageState", "out_of_bounds"]


class PageState:
    """Immutably describes where the user currently is on the page stack."""

    __slots__ = ("current", "total", "has_next", "has_prev")

    def __init__(self, current: int, total: int) -> None:
        self.current = max(0, min(current, total - 1)) if total else 0
        self.total = max(1, total)
        self.has_next = self.current < self.total - 1
        self.has_prev = self.current > 0

    def __eq__(self, other: object) -> bool:
        return isinstance(other, PageState) and (self.current, self.total) == (
            other.current,
            other.total,
        )

    def __repr__(self) -> str:
        return f"PageState(current={self.current}, total={self.total})"


def clamp_page(index: int, total: int) -> int:
    """Return the index constrained to the valid range [0, total - 1]."""
    if total <= 0:
        return 0
    return max(0, min(index, total - 1))


class PageNavigator:
    """Drives forward/backward movement across a fixed number of pages.

    The class is stateless regarding the underlying data; it only tracks the
    current page number, which keeps it trivial to test in isolation.
    """

    def __init__(self, total_pages: int = 1) -> None:
        self.total_pages = max(1, total_pages)
        self.current_page = 0

    @property
    def state(self) -> PageState:
        return PageState(self.current_page, self.total_pages)

    def has_next(self) -> bool:
        return self.current_page < self.total_pages - 1

    def has_prev(self) -> bool:
        return self.current_page > 0

    def go_next(self) -> PageState:
        if self.has_next():
            self.current_page += 1
        return self.state

    def go_prev(self) -> PageState:
        if self.has_prev():
            self.current_page -= 1
        return self.state

    def go_to(self, target_page: int) -> PageState:
        self.current_page = clamp_page(target_page, self.total_pages)
        return self.state

    def reset(self) -> PageState:
        self.current_page = 0
        return self.state


def out_of_bounds(index: int, total_pages: int) -> bool:
    """Return True when *index* cannot address a real page."""
    return index < 0 or index > total_pages - 1


def page_range(total_pages: int) -> Sequence[int]:
    """Yield the full list of valid page indices for *total_pages*."""
    return list(range(total_pages))


if __name__ == "__main__":
    demo_pages = 5
    nav = PageNavigator(demo_pages)

    print("Total pages:", nav.total_pages)
    while True:
        state = nav.state
        if state.has_next():
            print(f"Page {state.current + 1}/{state.total} -> next")
            nav.go_next()
        elif state.has_prev():
            print(f"Page {state.current + 1}/{state.total} -> prev")
            nav.go_prev()
        else:
            print(f"Reached page {state.current + 1}/{state.total}")
            break

    print("Jump to page 3:", nav.state)
    print("Current index:", nav.current_page)
    print("out_of_bounds(0, 5):", out_of_bounds(0, 5))
    print("page_range(5):", page_range(5))
