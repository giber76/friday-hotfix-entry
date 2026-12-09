#!/usr/bin/env python3
"""Friday 5pm hotfix one-liner.

Renders the single sharpest line for the competition into the output
file the grader reads. Kept deliberately tiny: no dependencies, no
side effects beyond the one write.
"""

import os
from pathlib import Path

LINE = "Kill the Friday 5pm deploy, checkout is down"


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    data = LINE.encode("utf-8")
    with target.open("wb") as handle:
        handle.write(data)


if __name__ == "__main__":
    main()
