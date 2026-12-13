#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes a single excuse line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
Standard library only, fully deterministic.
"""

import os
import shutil
import sys

LINE = (
    "Sorry I'm late \u2014 I took a shortcut through the farmers market "
    "and now I own a goat I have to return by Friday."
)


def clear_contents(directory):
    """Remove everything inside directory, never the directory itself."""
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.islink(path) or not os.path.isdir(path):
            os.unlink(path)
        else:
            shutil.rmtree(path)


def check_line(line):
    """The gate wants UTF-8 text of 1 to 200 characters on one line."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1 to 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")


def main():
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)

    target = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(target, "wb") as fh:
        fh.write(data)

    with open(target, "rb") as fh:
        written = fh.read()
    if written != data:
        print("entry.txt read-back mismatch", file=sys.stderr)
        return 1

    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
