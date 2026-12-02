#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza - make.fun entry.

Writes the one-line pizza pitch to /output/entry.txt (UTF-8).

The entry: One kilo of pizza, 80 grams of protein: the only gym meal
that arrives hot, counts as a cheat day, and still hits your macros.
"""

import sys
from pathlib import Path

ENTRY = "One kilo of pizza, 80 grams of protein: the only gym meal that arrives hot, counts as a cheat day, and still hits your macros."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 600


def validate_entry(text):
    """Competition gate: the entry must be 1-600 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-600 chars, got %d" % len(text))
    # No leading/trailing whitespace: a stray space would silently change the entry.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # A pitch is one complete sentence with a promise in it.
    if not text.endswith("."):
        raise ValueError("pitch must end with a full stop")
    if len(text.split()) < 5:
        raise ValueError("pitch must be at least 5 words")
    # The pitch only works if it names the selling point.
    if "protein" not in text:
        raise ValueError("pitch must mention protein")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    path = write_entry(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
