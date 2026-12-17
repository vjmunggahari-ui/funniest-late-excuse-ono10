#!/usr/bin/env python3
"""Write exactly one line: an excuse for being late to work."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 I waved back at a man who wasn't waving at me, "
    "panicked, and helped him carry his sofa up three flights to commit to the bit."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    output = LINE + "\n"
    assert output.count("\n") == 1
    assert 40 <= len(output) <= 160

    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    path = Path(output_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(output, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
