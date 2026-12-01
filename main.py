#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single vivid horoscope line (under 160 characters) to
/output/entry.txt. Deterministic, Python standard library only, no
network access, no input files.

The line reads like a real star-sign forecast until the last few words,
then lands on a specific, concrete piece of programmer life: a pull
request, a reviewer who vanished for nine days, an approval that takes
four seconds. No Mercury retrograde, no stock bug joke.
"""

import os

LINE = (
    "Leo: Jupiter enters your pull request today, and the reviewer who "
    "ghosted you for nine days will approve it in four seconds without "
    "reading a line."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 159:
        raise ValueError("horoscope line must be 1-159 characters, got %d" % len(LINE))
    if LINE != LINE.strip():
        raise ValueError("horoscope line must not start or end with whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("horoscope line must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
