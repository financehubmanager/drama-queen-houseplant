#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry (program/v1).

Writes one dramatic, funny line in the voice of a neglected houseplant
to /output/entry.txt. Deterministic, stdlib only, no network/clock/random/env.
"""

import os

ENTRY = (
    "Eleven days, no water. My funeral is Thursday. "
    "The spider plant is catering. You are not invited. "
    "You never came when I was alive, either."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
