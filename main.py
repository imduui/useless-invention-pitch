#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — one-line pitch writer.

Writes a single pitch line (1-200 chars) to entry.txt in the output
directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.

Stdlib only. Exits 0 on success, 1 if the line is blank or out of range.
"""

import os
import sys

PITCH = (
    "The HushBell: a doorbell that only rings when nobody's home "
    "\u2014 your guests are never kept waiting, you're never disturbed. "
    "I just need $50,000 to scale the silence."
)


def main() -> int:
    line = PITCH.strip()
    if not line or len(line) > 200:
        print(f"invalid pitch: {len(line)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
