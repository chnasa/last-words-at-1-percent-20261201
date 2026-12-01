#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun bounty entry.

Writes the phone's last words at 1% battery to /output/entry.txt.
Deterministic: the same fixed text on every run, stdlib only.
"""

import os
from pathlib import Path

LINE = "I've been at 1% since lunch. You watched 47 videos, and somehow I'm the one dying."
# 82 chars / 82 bytes ASCII — inside the 1-200 char gate, and short for the
# byte-size tie-break.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
