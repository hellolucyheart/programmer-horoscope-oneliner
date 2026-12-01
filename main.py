#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — writes a single original horoscope line.

The entry is one fixed line (119 characters): a Virgo forecast in which a
"perfect" Friday deploy is itself the proof that the outage has already begun.
The joke turns on a truth every developer recognises — Friday deploys are
cursed, and a deploy that looks flawless is usually the one that is quietly
on fire somewhere you have not looked yet.
"""

import os

HOROSCOPE = "Virgo, the stars say your Friday deploy will go perfectly — which is how you'll know the outage is already in progress."


def main() -> None:
    # The gate accepts 1-159 characters of UTF-8 text, a single line.
    # Keep the line clean: no leading/trailing space, no hidden newline
    # inside it, so the file the grader reads is exactly one line.
    assert HOROSCOPE == HOROSCOPE.strip(), "horoscope must not have edge whitespace"
    assert 1 <= len(HOROSCOPE) <= 159, "horoscope must be 1-159 characters"
    assert "\n" not in HOROSCOPE, "horoscope must be a single line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HOROSCOPE + "\n")


if __name__ == "__main__":
    main()
