#!/usr/bin/env python3
"""Print one funny note for a bathroom mirror."""

import os
from pathlib import Path

NOTE = (
    "Good morning: the toothpaste on your chin is not a look, the meeting "
    "is in twenty minutes, and yes, you still have to floss."
)
OUTPUT_NAME = "entry.txt"


def validate_note(text):
    if not text.strip():
        raise ValueError("the note cannot be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the note must be a single line")
    if "  " in text:
        raise ValueError("the note must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("the note must end with a full stop")
    return text


def write_note(text, folder):
    target = Path(folder) / OUTPUT_NAME
    target.write_text(text + "\n", encoding="utf-8")
    return target


def run():
    line = validate_note(NOTE)
    write_note(line, Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")))
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
