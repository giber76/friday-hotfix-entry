#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
the commit subject for a Friday 5 PM production hotfix. It names what
broke (the deploy took checkout down) and that it is fixed (revert),
in as few hard words as possible; the only colour is the hour itself.
"""
import os
import sys

ENTRY = "Revert Friday 5pm deploy that killed checkout"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
