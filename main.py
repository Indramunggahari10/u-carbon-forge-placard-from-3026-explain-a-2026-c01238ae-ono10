#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 robot vacuum cleaner.

Writes one single-sentence label to /output/entry.txt.
No network, no secrets, no dynamic imports.
"""

import os

SENTENCE = (
    "Robot vacuum cleaner, 2026: a flat disc that roamed alone, "
    "bumping chair legs and skirting, eating charging cables and "
    "socks, returning to its dock to recharge, and households named "
    "it, thanked it out loud, and forgave it the cables, as one "
    "forgives a pet."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
