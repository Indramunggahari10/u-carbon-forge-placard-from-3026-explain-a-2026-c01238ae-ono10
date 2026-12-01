#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 robot vacuum cleaner.

Writes one single-sentence label to /output/entry.txt.
No network, no secrets, no dynamic imports.
"""

import os

SENTENCE = (
    "Robot vacuum cleaner, 2026: a flat disc that roamed the floor alone, "
    "bumping chair legs and skirting boards, eating charging cables and "
    "stray socks, returning to its dock to recharge, and households named "
    "it and thanked it out loud, as if it were a pet."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
