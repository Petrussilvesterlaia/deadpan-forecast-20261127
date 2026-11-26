#!/usr/bin/env python3
"""Deadpan forecast for Bramblewick, a city that does not exist.

Writes a single-line weather forecast (at most 160 characters) to
/output/entry.txt, validates it, then reads it back and prints it
with its character count.
"""

import os
import sys

FORECAST = (
    "Tonight in Bramblewick, a low of 4 degrees, drizzle that tastes "
    "faintly of pennies, and fog so thick the 7:15 bus has filed a "
    "missing-person report."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text):
    """A valid entry: one line, 1-160 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("forecast must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("forecast must be a single line")
    if not text.strip():
        raise ValueError("forecast must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"forecast is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    # No control characters: the gate reads the file as plain UTF-8 text.
    bad = [c for c in text if ord(c) < 0x20 or ord(c) == 0x7F]
    if bad:
        raise ValueError(f"forecast holds control characters: {bad!r}")
    # Must survive a UTF-8 round trip, byte for byte.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("forecast is not clean UTF-8 text")
    return text


def main():
    line = validate(FORECAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read-back verification: the file must hold exactly what we wrote.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        back = f.read()
    assert back == line, "read-back mismatch"
    assert "\n" not in back, "entry.txt must be a single line"
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw == line.encode("utf-8"), "entry.txt bytes differ from forecast"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"
    print(f"entry ({len(back)} chars): {back}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
