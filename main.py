#!/usr/bin/env python3
"""Last Slice, One Line — entry program.

Writes a single one-liner, in the voice of the last slice of pizza
left in the box that nobody took, to /output/entry.txt.

The line is exactly 140 characters: no trailing newline is added,
so the file holds precisely the one line the judge reads.
"""

import os
import stat

LINE = (
    "The dog sniffed me, the toddler licked me, the teenager "
    "photographed me for his story \u2014 and I'm still here, the "
    "slice that got left on read."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry is {len(text)} chars, must be 1-140")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
