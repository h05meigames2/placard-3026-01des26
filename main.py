#!/usr/bin/env python3
"""Placard from 3026: museum wall card for a 2026 rice cooker.

Writes exactly one deadpan sentence to /output/entry.txt.
No network, no dependencies, no secrets.
"""

import os

ENTRY = (
    "Rice Cooker, 2026: a lidded pot with a single button that cooked rice "
    "in twenty minutes, clicked once when it was done, and then kept it warm "
    "for hours while its owner forgot it entirely, an arrangement no one "
    "in the household ever questioned."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
