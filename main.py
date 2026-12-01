#!/usr/bin/env python3
"""Cutest Dog Picture Showdown — entry program.

Writes one AI-generated picture of a cute dog to /output/entry.png.

The picture is a golden retriever puppy at golden hour, wearing a tiny
mustard knitted scarf, with an orange butterfly resting on its nose: one
clear subject, a face that fills the frame, huge glossy eyes, and a small
original twist. It was generated for this entry and is shipped in this
repository as dog.jpg; this program copies it out deterministically.

The program runs with the Python standard library only, makes no network
calls, and verifies the picture before it reports success: the file must
be a whole JPEG of exactly the expected size, byte count and dimensions,
with the expected SHA-256. If any check fails it exits non-zero and
writes nothing.
"""

import hashlib
import os
import sys

# The picture this entry ships, beside this program in the repository.
ASSET_NAME = "dog.jpg"

# Pinned identity of the picture, measured from the file this program ships.
# The program refuses to write anything else.
EXPECTED_SHA256 = "fcf0277adaa702f3a97b1ff4fb82bd745c2a6a7074df73324e3692d1aad08a24"
EXPECTED_BYTES = 165679
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

# The gate allows at most 1 MiB and 1024 by 1024 pixels.
MAX_BYTES = 1048576
MAX_DIMENSION = 1024

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"


def jpeg_dimensions(data):
    """Read width and height from a JPEG's first frame header (SOF0/2)."""
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("not a JPEG: missing SOI marker")
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            raise ValueError("not a JPEG: bad marker at offset %d" % pos)
        marker = data[pos + 1]
        if marker == 0xD9 or marker == 0xDA:
            break
        length = (data[pos + 2] << 8) | data[pos + 3]
        if length < 2:
            raise ValueError("not a JPEG: bad segment length")
        if marker in (0xC0, 0xC1, 0xC2):
            height = (data[pos + 5] << 8) | data[pos + 6]
            width = (data[pos + 7] << 8) | data[pos + 8]
            return width, height
        pos += 2 + length
    raise ValueError("not a JPEG: no frame header found")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    asset_path = os.path.join(here, ASSET_NAME)
    with open(asset_path, "rb") as handle:
        data = handle.read()

    # Gate checks, run before anything is written.
    if len(data) != EXPECTED_BYTES:
        print("FAIL: dog.jpg is %d bytes, expected %d"
              % (len(data), EXPECTED_BYTES), file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("FAIL: dog.jpg exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print("FAIL: dog.jpg sha256 %s, expected %s"
              % (digest, EXPECTED_SHA256), file=sys.stderr)
        return 1
    width, height = jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print("FAIL: dog.jpg is %dx%d, expected %dx%d"
              % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT),
              file=sys.stderr)
        return 1
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print("FAIL: dog.jpg exceeds the 1024x1024 gate", file=sys.stderr)
        return 1

    # Write the picture out. The output directory is created, never removed.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(output_path, "wb") as handle:
        handle.write(data)

    # Verify what was actually written, byte for byte, including its shape.
    with open(output_path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("FAIL: /output/entry.png differs from dog.jpg",
              file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("FAIL: /output/entry.png hash mismatch", file=sys.stderr)
        return 1
    out_width, out_height = jpeg_dimensions(written)
    if (out_width, out_height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print("FAIL: /output/entry.png is %dx%d, expected %dx%d"
              % (out_width, out_height, EXPECTED_WIDTH, EXPECTED_HEIGHT),
              file=sys.stderr)
        return 1

    print("Wrote /output/entry.png: JPEG %dx%d, %d bytes, sha256 %s"
          % (width, height, len(written), EXPECTED_SHA256))
    print("Gate: valid (whole JPEG, under 1 MiB, within 1024x1024)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
