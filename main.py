#!/usr/bin/env python3
"""One Instant Noodle Pack Upgrade entry writer.

Writes the single-sentence entry text to /output/entry.txt.
Deterministic: the exact same bytes are written on every run.
"""

import os

ENTRY_TEXT = "Crack a jammy soft-boiled egg over the steaming noodles so its golden yolk melts into the broth, turning the salty soup silk-rich and restaurant-worthy."

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Guard: entry must be 1-180 chars and exactly one sentence."""
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must not contain line breaks")


def main():
    validate_entry(ENTRY_TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
