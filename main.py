#!/usr/bin/env python3
"""news-image-20261203 entry (Python 3.13, standard library only).

The entry is the entry.png beside this file: a newspaper front page
("THE WORLD TODAY — THURSDAY 3 DECEMBER 2026") drawn from scratch with
shapes and text, summing up 3 December 2026 world news. This program
copies it to the output directory ($MAKEFUN_OUTPUT_DIR, else /output),
then self-checks the gate limits (PNG, at most 1 MiB, at most 1024x1024,
all chunk CRCs valid) and exits 1 if the picture would be refused.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys
import zlib

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_refusals(path):
    """Gate limits the picture at `path` is past, one line each, else []."""
    with open(path, "rb") as f:
        data = f.read()
    name = os.path.basename(path)
    found = []
    if len(data) > MAX_BYTES:
        found.append(
            f"picture cap: {name} is {len(data):,} bytes (max {MAX_BYTES:,})"
        )
    size = png_size(data)
    if size is None:
        found.append(
            f"picture: {name} is neither a PNG nor a JPEG whose size can be read"
        )
    else:
        w, h = size
        if w > MAX_WIDTH or h > MAX_HEIGHT:
            found.append(
                f"picture cap: {name} is {w}x{h} pixels "
                f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
            )
        elif w < 1 or h < 1:
            found.append(f"picture cap: {name} is {w}x{h} pixels (min 1x1)")
        else:
            bad_crc = png_bad_crc(data)
            if bad_crc:
                found.append(f"picture: {name} has a bad CRC in chunk {bad_crc}")
    if not found:
        return []
    facts = (
        f"{len(data):,} bytes"
        if size is None
        else f"{len(data):,} bytes, {size[0]}x{size[1]} pixels"
    )
    return [
        f"main.py: copied {name} ({facts}), but the gate refuses it "
        f"({len(found)} reason{'s' if len(found) != 1 else ''}):",
        *[f"  {line}" for line in found],
    ]


def png_size(data):
    """(width, height) from a PNG IHDR, else None."""
    if len(data) < 24:
        return None
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if data[12:16] != b"IHDR":
        return None
    w, h = struct.unpack(">II", data[16:24])
    return w, h


def png_bad_crc(data):
    """Name of the first PNG chunk with a bad CRC, else None."""
    pos = 8
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            return ctype.decode("latin-1")
        stored = struct.unpack(">I", data[pos + 8 + length:end])[0]
        actual = zlib.crc32(data[pos + 4:pos + 8 + length]) & 0xFFFFFFFF
        if stored != actual:
            return ctype.decode("latin-1")
        pos = end
        if ctype == b"IEND":
            break
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print(f"main.py: no entry.png beside this file ({src})", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    refusals = picture_refusals(src)
    for line in refusals:
        print(line, file=sys.stderr)
    return 1 if refusals else 0


if __name__ == "__main__":
    sys.exit(main())
