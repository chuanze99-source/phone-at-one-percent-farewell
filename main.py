#!/usr/bin/env python3
"""One-line excuse from a phone at 1% battery.

The joke: the phone burned its own battery doomscrolling all night
and is now faking its death to dodge the explanation.
"""

import os
from pathlib import Path

# The entry line: the phone fakes its 1% death scene.
LINE = "My phone's at 1% because it spent the night doomscrolling without me and now it's pretending to die to avoid explaining itself."
MAX_CHARS = 140


def main() -> None:
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit is {MAX_CHARS}"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{LINE} ({len(LINE)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
