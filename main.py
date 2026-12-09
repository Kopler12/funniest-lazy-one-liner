#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes a single original one-liner about being lazy to /output/entry.txt.
Standard library only, no external dependencies.
"""

# A lazy joke should land like a pillow: soft, sudden, and very hard to get up from.

import os

JOKE = (
    "I tried leaving my bed this morning, but it whispered 'stay' "
    "\u2014 and honestly, it's the most committed relationship I've ever had."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
