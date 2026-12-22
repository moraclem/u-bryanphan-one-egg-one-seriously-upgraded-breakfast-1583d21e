#!/usr/bin/env python3
"""Write the one-line breakfast upgrade to /output/entry.txt."""

import os

ENTRY = (
    "Crush a handful of salt-and-vinegar chips into one beaten egg; "
    "fry 90 seconds a side for a fluffy Spanish tortilla, crisp and "
    "tangy, no potato peeling."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
