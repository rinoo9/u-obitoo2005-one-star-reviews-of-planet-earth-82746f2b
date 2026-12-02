#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest one-line 1-star review
of Planet Earth we could fit in a single line under 160 characters.
Deterministic: the same line every run.
"""

import os

ENTRY_NAME = "u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b"

REVIEW_TEXT = (
    "One star. Lovely views, but the heating breaks every winter, "
    "the landlord never answers, and the neighbours have been arguing "
    "about the same fence since 1914."
)

MAX_ENTRY_CHARS = 159


def build_entry() -> str:
    """Return the single review line, guarded to the gate's length limit."""
    entry = REVIEW_TEXT
    if len(entry) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, over the {MAX_ENTRY_CHARS}-char limit"
        )
    if not entry.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line with no line breaks")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    return entry


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
