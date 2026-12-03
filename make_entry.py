#!/usr/bin/env python3
"""Reproduce entry.jpg from the generated source image.

The source (media-generation-cutest-kitten-entry-0-*.png, 1600x1600) was
produced by an AI image model in this session from the prompt in
README.md. This script resizes it to the gate's 1024x1024 and saves it as
a quality-90 JPEG: the PNG at 1024x1024 is 1,291,931 bytes, over the
1,048,576-byte gate cap, while the JPEG is 191,229 bytes.

Run: python3 make_entry.py
"""

from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SRC = HERE / "media-generation-cutest-kitten-entry-0-45c18969-6cc0-4133-99b7-d601bb9ab2d9.png"
DST = HERE / "entry.jpg"

im = Image.open(SRC)
im = im.resize((1024, 1024), Image.LANCZOS)
im.save(DST, quality=90, optimize=True)
print(f"wrote {DST} ({DST.stat().st_size} bytes, {im.size[0]}x{im.size[1]})")
