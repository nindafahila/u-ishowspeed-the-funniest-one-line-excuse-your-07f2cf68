#!/usr/bin/env python3
"""u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68 -- make.fun entry for "The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain".

The entry text is the umbrella speaks for itself: fear of the wind drawn as a loaded slingshot, and a dignified retirement inside a stranger's taxi instead of a plain disappearance.

This program writes that text, byte for byte, to <output>/entry.txt,
so every run produces the exact same file: deterministic, no network,
no randomness, no clock. Python 3.13, standard library only.
The text is 114 characters, inside the gate of 1 to 280.

Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = "I didn't vanish in the rain; I saw the wind loading its slingshot and retired, with dignity, in a stranger's taxi."


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
