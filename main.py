#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty entry.

Writes one original line (<= 280 characters) promoting Indonesia to the
world, to /output/entry.txt. Python 3.13, standard library only, no network.
Deterministic: the same line is written on every run.

Gate self-check (mirrors the bounty gate in competition.yaml): the written
text must be UTF-8, 1 to 280 characters, a single line, and not only
white space. The program refuses to write a line that fails it.
"""

import os
import sys

LINE = (
    "Wake up above a sea of mist on Mount Bromo, eat rendang still warm "
    "from the fire, then watch the sun sink into the Indian Ocean off "
    "Bali \u2014 one day in Indonesia and you'll already be planning "
    "your way back."
)


def check_gate(line: str) -> None:
    """Fail loudly if the line would fail the bounty gate."""
    if not line or line != line.strip():
        sys.exit("gate check failed: line is empty or has stray whitespace")
    if "\n" in line or "\r" in line:
        sys.exit("gate check failed: line is not a single line")
    if len(line) > 280:
        sys.exit(f"gate check failed: line is {len(line)} characters, over 280")


def main() -> None:
    check_gate(LINE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write exactly the line, no trailing newline, so the file content
    # is the entry itself and nothing else.
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
