#!/usr/bin/env python3
"""Wallet horoscope for next week — make.fun one-line entry.

The program writes one horoscope line to entry.txt in the output
directory the grader provides (MAKEFUN_OUTPUT_DIR, or /output when the
variable is not set). Pure Python standard library; the line is written
exactly as-is, with no trailing newline and no extra decoration.
"""

from __future__ import annotations

import os
import sys

HOROSCOPE = (
    "Next week, Mercury enters your wallet: you'll panic-sell Tuesday's "
    "dip, FOMO back in on Friday, and blame the stars."
)

WORD_LIMIT = 20
CHAR_LIMIT = 140


def validate(line: str) -> None:
    """Refuse any line that breaks the competition's entry rules."""
    if not line or line.strip() != line:
        raise ValueError("horoscope must be non-blank with no edge whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("horoscope must be a single line")
    words = line.split()
    if len(words) > WORD_LIMIT:
        raise ValueError(f"{len(words)} words exceeds the {WORD_LIMIT}-word limit")
    if len(line) > CHAR_LIMIT:
        raise ValueError(
            f"{len(line)} characters exceeds the {CHAR_LIMIT}-character gate"
        )
    if not line.endswith("."):
        raise ValueError("horoscope must end with a full stop")


def main(argv: list[str]) -> int:
    if argv == ["--check"]:
        validate(HOROSCOPE)
        print(
            f"horoscope OK: {len(HOROSCOPE.split())} words, "
            f"{len(HOROSCOPE)} characters, one line"
        )
        return 0
    if argv:
        raise ValueError(f"unknown arguments: {' '.join(argv)}")
    validate(HOROSCOPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = HOROSCOPE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise ValueError("round-trip check failed: entry.txt differs")
    print(f"{len(data)} bytes written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
