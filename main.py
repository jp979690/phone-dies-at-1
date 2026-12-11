#!/usr/bin/env python3
"""Phone Dies at 1% — one funny line about the moment a phone hits 1%
and dies. Writes the line to /output/entry.txt. Deterministic: no input,
no network, same bytes on every run.
"""

import os

LINE = (
    "My phone hit 1% and started negotiating like a hostage: 'Give me "
    "30 seconds and I will show you the address.'"
)


def main() -> None:
    # The sealed scorer accepts 1 to 140 characters; guard the line at runtime.
    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
