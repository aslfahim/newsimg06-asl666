#!/usr/bin/env python3
"""Entry point: copy the pre-rendered comic front page to the output dir.

Standard library only. Verifies the image is a whole PNG of at most
1024x1024 pixels and at most 1 MiB before copying it, so both grader runs
write the same bytes.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    """Return (width, height) from a PNG's IHDR chunk, or None."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def png_is_whole(path):
    """A whole PNG ends with its IEND chunk (12 trailing bytes)."""
    with open(path, "rb") as fh:
        fh.seek(-12, os.SEEK_END)
        tail = fh.read(12)
    return len(tail) == 12 and tail[4:8] == b"IEND" and tail[8:12] == b"\xaeB`\x82"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        sys.stderr.write("MAKEFUN_OUTPUT_DIR is not set\n")
        return 1
    if not os.path.isfile(src):
        sys.stderr.write("entry.png missing from repository\n")
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        sys.stderr.write("entry.png is %d bytes, over the 1 MiB limit\n" % size)
        return 1
    dims = read_png_size(src)
    if dims is None:
        sys.stderr.write("entry.png is not a valid PNG\n")
        return 1
    if not png_is_whole(src):
        sys.stderr.write("entry.png is truncated: missing IEND chunk\n")
        return 1
    width, height = dims
    if width > MAX_DIM or height > MAX_DIM:
        sys.stderr.write("entry.png is %dx%d, over 1024x1024\n" % (width, height))
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("copied entry.png (%dx%d, %d bytes) to %s" % (width, height, size, dst))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
