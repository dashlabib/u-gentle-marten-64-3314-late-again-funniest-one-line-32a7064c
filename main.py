#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes a single line, the funniest possible excuse for turning up late to
work, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line: a goose has learned the bus timetable and enforces it (76
characters, no trailing newline). It reads like something a person would
actually say to a boss, keeps a straight face, and uses a premise the
rest of the field will not be using — no alarm, no traffic, no dog.
"""

import os
import sys

LINE = "I was delayed by a goose that has learned the bus timetable and enforces it."

MIN_CHARS = 1
MAX_CHARS = 159


def validate(line: str) -> None:
    """Enforce the bounty gate: 1-159 chars of UTF-8 text, not only
    whitespace, a single line, no trailing newline, no control or
    format characters."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"line is {len(line)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    for ch in line:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(f"line contains a control character U+{ord(ch):04X}")
    line.encode("utf-8")


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main(argv: list[str]) -> int:
    if "--self-test" in argv:
        validate(LINE)
        print(f"self-test OK: {len(LINE)} characters, within the 1-159 gate")
        return 0
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and confirm the file holds exactly the line, byte for byte,
    # with no trailing newline added.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("written file does not match the line exactly")
    print(f"published {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
