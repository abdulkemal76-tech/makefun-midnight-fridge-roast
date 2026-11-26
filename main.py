#!/usr/bin/env python3
"""Midnight Fridge Roast.

Writes a single roast line (at most 200 characters) to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "At 2 AM my fridge won't open, "
    "as if the leftover fried chicken filed a restraining order against me."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> None:
    if not LINE or not LINE.strip():
        raise ValueError("roast line must not be empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(
            f"roast line is {len(LINE)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("roast line must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
