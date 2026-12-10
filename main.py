#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line, the note a neglected houseplant leaves for the
person who forgot to water it, to /output/entry.txt.

The line stays polite on the surface and cutting underneath, uses
one concrete detail of plant life (drooping leaves), and never
explains itself. Deterministic: the same bytes on every run.
"""

import os

LINE = "It's fine \u2014 my leaves only droop like this when they're thinking of you."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def verify_written():
    """Post-write check: the file holds exactly the line, one line,
    1-200 characters, not only whitespace — the same gate the
    sealed scorer applies."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == LINE + "\n", "entry.txt is not byte-identical to the line"
    body = text.strip()
    assert 1 <= len(body) <= 200, "entry must be 1-200 characters"
    assert body and not body.isspace(), "entry must not be only whitespace"
    assert "\n" not in body, "entry must stay a single line"
    print("verified: %d characters, 1 line" % len(body))


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)
    verify_written()


if __name__ == "__main__":
    main()
