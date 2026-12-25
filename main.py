#!/usr/bin/env python3
"""A dying phone's farewell messages at one percent.

The list escalates from love (the charger) to confession (Maps)
and saves the blame for last: the flashlight app knows what it did.

The grader runs this program and reads /output/entry.txt. For local
testing, set MAKEFUN_OUTPUT_DIR to a writable directory instead.
"""

import os
from pathlib import Path

LINE = "Tell my charger I loved her, tell Maps I lied about the ETA, and tell that flashlight app it knows what it did."


def main() -> None:
    # One percent of battery, one line of last words.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
