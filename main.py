#!/usr/bin/env python3
"""Write one line of advice for someone starting over to /output/entry.txt.

Deterministic: no network, no randomness, no input files. Every run writes
the exact same bytes.

The line is one sentence of advice for someone starting over, kept inside
the competition gate of 1 to 120 characters: it names a concrete, doable
first step instead of a slogan.
"""

from pathlib import Path

LINE = "Start over by shrinking the first step until you can take it today \u2014 one call, one page, one honest hour."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
