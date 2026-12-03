#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single funny line - a cat's honest review of its human - to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Gate: exactly one line, 1-120 UTF-8 characters, non-blank, no trailing
newline. Python 3.13, stdlib only, no network.
"""

import os
import sys

LINE = "★★★★☆ — The warm laptop bed is five stars, minus one because my human keeps moving it to 'work' mid-nap."


def main() -> int:
    line = LINE

    # Validation: single line, 1-120 chars, non-blank.
    if not line.strip():
        print("error: entry line is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 120:
        print(f"error: entry line is {len(line)} chars, must be 1-120", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: exactly one line.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    print(f"wrote {out_path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
