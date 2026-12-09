#!/usr/bin/env python3
"""The funniest thing a phone would say if it could talk.

Writes a single line, in the phone's own voice, to /output/entry.txt.
"""

from pathlib import Path

LINE = "I've been at 1% for three hours. At this point I'm not dying, I'm doing it for the drama."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # The gate is 1-200 UTF-8 characters; refuse to write anything outside it.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, outside the 1-200 gate"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
