#!/usr/bin/env python3
"""Write the competition artifact: one changelog line, at most 160 characters.

The line lives in entry.txt beside this file; its exact bytes are copied to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), with no trailing
newline, so every run produces byte-identical output.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
MAX_CHARS = 160


def main():
    with open(SOURCE, "r", encoding="utf-8") as handle:
        text = handle.read().strip("\r\n")

    # Guard the gate: 1 to 160 UTF-8 characters, not only white space.
    if not text.strip():
        sys.exit("entry text is empty")
    if len(text) > MAX_CHARS:
        sys.exit("entry text is %d characters, limit is %d" % (len(text), MAX_CHARS))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "wb") as handle:
        handle.write(text.encode("utf-8"))

    print("wrote %s (%d characters)" % (out_path, len(text)))


if __name__ == "__main__":
    main()
