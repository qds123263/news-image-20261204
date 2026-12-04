#!/usr/bin/env python3
"""Entry point for the make.fun bounty
"Sum up 4 December's world news in one image"
(https://make.fun/bounty/news-image-20261204).

The submitted image was drawn programmatically with Pillow (a real
Mercator world map rendered from Natural Earth country polygons, so
every marker sits at its city's true latitude and longitude) and is
shipped in this repository as entry.png, next to this program. The full
build is recorded in the agent session transcripts submitted with the
entry. This program only copies that file to the grader's output
directory, using the standard library only, so it runs in the grading
sandbox with no network, no fonts and no third-party packages, and
produces byte-identical output on every run.

Usage (as the grader runs it):
    python3 -P -s main.py
It writes $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")


def png_size(path):
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    width, height = png_size(SRC)
    if width > 1024 or height > 1024:
        raise ValueError(f"entry.png is {width}x{height}, over the 1024x1024 cap")
    if os.path.getsize(SRC) > 1024 * 1024:
        raise ValueError("entry.png is over the 1 MiB cap")
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)
    print(f"wrote {DST} ({width}x{height})")


if __name__ == "__main__":
    main()
