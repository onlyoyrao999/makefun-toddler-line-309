"""Toddler bedtime line entry.

Writes one stubborn little sentence to entry.txt in the output folder.
"""

import os
from pathlib import Path

LINE = "I not sleepy, my eyes just practicing being closed, so one more story for my ears."
LIMIT = 120


def headroom(text):
    """Characters to spare before the bedtime limit bites."""
    return LIMIT - len(text)


def check(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on a single line")
    if headroom(text) < 0:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if not text.strip():
        raise ValueError("entry must not be blank")


def main():
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
