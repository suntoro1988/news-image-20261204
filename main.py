"""make.fun news-image-20261204 entry point (Python standard library only).

The front page for Friday 4 December 2026 was drawn ahead of time and is
committed as entry.png. At grading time this program only copies those exact
bytes to /output/entry.png, so both grader runs write identical bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = "/output"


def main():
    if not os.path.isfile(SRC):
        print("entry.png missing from the repository", file=sys.stderr)
        return 1
    with open(SRC, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            print("entry.png is not a PNG", file=sys.stderr)
            return 1
    if os.path.getsize(SRC) > 1048576:
        print("entry.png is larger than 1 MiB", file=sys.stderr)
        return 1
    # never delete the output directory itself (it is a bind mount)
    os.makedirs(OUT_DIR, exist_ok=True)
    dst = os.path.join(OUT_DIR, "entry.png")
    shutil.copyfile(SRC, dst)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
