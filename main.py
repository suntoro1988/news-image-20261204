#!/usr/bin/env python3
# Entry for make.fun "Sum up 4 December's world news in one image".
# The finished front page lives next to this file as entry.png; grading only
# needs those bytes placed at /output/entry.png, with no network and no extra
# packages, so a byte-for-byte copy is the whole job and two runs always match.
import os
import sys

PICTURE = os.path.join(os.path.dirname(os.path.realpath(__file__)), "entry.png")
TARGET_DIR = sys.argv[1] if len(sys.argv) > 1 else "/output"


def run() -> int:
    try:
        with open(PICTURE, "rb") as src:
            data = src.read()
    except OSError as err:
        sys.stderr.write("cannot read the front page: %s\n" % err)
        return 1
    if data[:8] != b"\x89PNG\r\n\x1a\n" or len(data) > 1024 * 1024:
        sys.stderr.write("the front page is not a PNG under 1 MiB\n")
        return 1
    # make the folder only if missing; the grader's /output is never removed
    os.makedirs(TARGET_DIR, exist_ok=True)
    with open(os.path.join(TARGET_DIR, "entry.png"), "wb") as out:
        out.write(data)
    sys.stdout.write("front page copied, %d bytes\n" % len(data))
    return 0


if __name__ == "__main__":
    sys.exit(run())
