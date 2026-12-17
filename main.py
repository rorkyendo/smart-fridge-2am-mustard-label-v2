#!/usr/bin/env python3
"""Smart Fridge at 2 AM — one line for the family group chat.

Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
This line is 114 characters, clean and family-friendly.
"""

import os
import sys

LINE = (
    "2 AM, fourth opening, and he's reading the mustard label "
    "like a bedtime story, still waiting for the twist ending."
)


def output_path() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return "./entry.txt"


def main() -> None:
    assert len(LINE) == 114, len(LINE)
    assert 1 <= len(LINE) <= 180
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
