#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes a single GPS one-liner to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). One line, no trailing newline,
well inside the 1-200 character gate.
"""

import os

MAX_CHARS = 200  # the gate in RULES.txt: entry.txt must be 1-200 characters

LINE = (
    "In 100 metres, turn left at the petrol station, "
    "then ask the man with the goats - he's more reliable than me right now."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert line and not line.isspace(), "entry must not be only whitespace"
    assert len(line) <= MAX_CHARS, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
