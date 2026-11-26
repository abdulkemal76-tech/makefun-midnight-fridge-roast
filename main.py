#!/usr/bin/env python3
"""Midnight Fridge Roast — a smart fridge with a curfew.

The fridge locks at midnight and the leftover fried chicken is the hostage.
This program writes the one-line roast to /output/entry.txt for the judge,
keeping it a single line inside the competition's 200-character gate.

Standard library only; no third-party imports.
"""

from pathlib import Path

ROAST = (
    "At 2 AM my fridge won't open, "
    "as if the leftover fried chicken filed a restraining order against me."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def check_line(line: str) -> None:
    """Reject anything that is not a single roast line inside the limit."""
    if not line.strip():
        raise ValueError("roast line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"roast line is {len(line)} chars, over {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be a single line")


def main() -> None:
    check_line(ROAST)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
