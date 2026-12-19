#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight: writes the pillow's 12 a.m. message.

The grader runs this from /bot on a read-only file system and reads the one
text it leaves in /output/entry.txt; MAKEFUN_OUTPUT_DIR points elsewhere in a
local run.
"""
import os
import sys

# One short funny line, the 12 a.m. text from the thing you sleep on.
PILLOW_LINE = (
    "You told the cat it's the only one who understands you. I'm literally under your head. But sure. The cat."
)

MAX_CHARS = 140


def build_line() -> str:
    line = " ".join(PILLOW_LINE.split())
    if not line.endswith("."):
        line += "."
    return line


def main() -> int:
    line = build_line()
    if not line or len(line) > MAX_CHARS:
        print(f"entry line is {len(line)} chars, outside the 1..{MAX_CHARS} gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
