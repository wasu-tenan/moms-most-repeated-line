#!/usr/bin/env python3
"""Your Mom's Most Repeated Line.

Writes exactly one line to /output/entry.txt: the sentence my mom
has repeated ten thousand times at the dinner table, every single
night, while the sayur lodeh goes cold and Dad helps himself first.
"""

import argparse
import os
import sys

LINE = (
    "Eat your rice first, the sayur lodeh is going cold "
    "\u2014 your father took two drumsticks "
    "and left you the wing again."
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Write mom's most repeated line to entry.txt"
    )
    parser.add_argument(
        "--output",
        default=None,
        help="output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args()
    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
