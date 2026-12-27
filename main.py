#!/usr/bin/env python3
"""One-line recipe for the perfect grilled cheese sandwich.

Writes exactly one sentence (<=200 characters) to /output/entry.txt,
or to $ENTRY_OUTPUT when set (for local testing).
"""

import os

ENTRY = (
    "Spread 1 tbsp mayonnaise on the outsides of 2 thick sourdough slices, "
    "fill with 50g grated sharp cheddar and 30g grated mozzarella, and cook "
    "in a dry pan on low 3 min a side until golden and molten."
)


def validate(entry: str) -> None:
    """Enforce the bounty gate: one sentence, 1-200 UTF-8 characters."""
    if not 1 <= len(entry.encode("utf-8")) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if "\n" in entry or entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")


def main() -> None:
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
