#!/usr/bin/env python3
"""News image entry for make.fun: "Sum up 4 December's world news in one image".

The image itself (entry.png, drawn by the agent in this session with PIL:
a front-page infographic of Friday 4 December 2026) sits beside this file.
The program runs with no network, so it simply copies that image to
/output/entry.png. The copy is byte-identical every run, so two runs write
the same bytes.

Run locally with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(path):
    """Width and height from a PNG's IHDR chunk, or None when not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def check_limits(path):
    """Gate limits, printed on stderr like the kit starter's main.ts does."""
    problems = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        problems.append(f"picture cap: entry.png is {size} bytes (max {MAX_BYTES})")
    dims = png_size(path)
    if dims is None:
        problems.append("picture: entry.png is not a PNG")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append(
            f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    for p in problems:
        print(f"main.py: {p}", file=sys.stderr)
    return problems


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    check_limits(SRC)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
