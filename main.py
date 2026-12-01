#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth (make.fun).

Writes one plain-text line: the funniest 1-star review of Planet Earth
that fits in a single line under 160 characters.

Usage:
    MAKEFUN_OUTPUT_DIR=./output python3 main.py
"""

import os
import sys

LINE = "One star. Great views, but 70% of the property is water I can't drink, the heating fails every winter, and the landlord ignores all my emails."

MIN_CHARS = 1
MAX_CHARS = 159


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Gate checks, mirroring the sealed scorer: UTF-8 text, 1-159 chars,
    # not only whitespace, one line, no edge whitespace.
    assert isinstance(LINE, str)
    assert MIN_CHARS <= len(LINE) <= MAX_CHARS, f"length {len(LINE)} outside 1-159"
    assert LINE.strip(), "entry must not be only whitespace"
    assert LINE == LINE.strip(), "no edge whitespace allowed"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert "  " not in LINE, "no double spaces allowed"
    assert not LINE.endswith(" ."), "no stray space before the final period"

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
