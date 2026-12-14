#!/usr/bin/env python3
"""Write the competition artifact: one line, in the alarm clock's own voice.

Deterministic by construction: the line is a constant, so every run emits
identical bytes. Mirrors entry.txt, which holds the same text for humans.
"""

import os
import pathlib

# At most 200 characters, one line, English. Keep in sync with entry.txt.
LINE = (
    "I went off at 7 A.M. sharp, behind the dresser where you spiked me "
    "Sunday, to an audience of one dead moth — and even the moth sat up."
)


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
