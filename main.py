"""Cutest Kitten Picture Showdown - entry program.

Copies the AI-generated kitten picture (kitten.png) to /output/entry.png.
"""

import os
import shutil
import struct

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kitten.png")
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def check_png(path):
    # Gate: a whole PNG, at most 1 MiB and at most 1024 by 1024 pixels.
    size = os.path.getsize(path)
    assert size <= MAX_BYTES, f"image is {size} bytes, must be at most {MAX_BYTES}"
    with open(path, "rb") as f:
        header = f.read(33)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG file"
    assert header[12:16] == b"IHDR", "missing PNG IHDR chunk"
    width, height = struct.unpack(">II", header[16:24])
    assert width <= MAX_DIM and height <= MAX_DIM, f"image is {width}x{height}, must be at most {MAX_DIM}x{MAX_DIM}"
    return size, width, height


def main():
    size, width, height = check_png(SRC)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, "/output/entry.png")
    print(f"wrote {width}x{height}, {size} bytes to /output/entry.png")


if __name__ == "__main__":
    main()
