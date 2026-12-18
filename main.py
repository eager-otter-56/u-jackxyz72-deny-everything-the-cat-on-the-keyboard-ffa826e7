#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Copies the shipped picture (entry.jpg, a 1024x1024 JPEG) to the output
location as entry.png. The competition gate accepts a whole PNG or JPEG
at /output/entry.png, at most 1 MiB and 1024 by 1024 pixels.

Output directory resolution, in order:
  1. --output <dir> command-line argument
  2. $MAKEFUN_OUTPUT_DIR
  3. /output
"""

import argparse
import os
import struct
import sys
import tempfile

MAX_BYTES = 1_048_576  # 1 MiB gate
EXPECTED_SIZE = (1024, 1024)


def jpeg_size(data):
    """Return (width, height) parsed from JPEG SOF markers, or None."""
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry dimensions
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seg_len = struct.unpack(">H", data[i + 2:i + 4])[0]
        if seg_len < 2:
            return None
        i += 2 + seg_len
    return None


def validate(data):
    """Raise ValueError unless data passes the picture gate."""
    if not data:
        raise ValueError("shipped image is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(f"shipped image is {len(data)} bytes, over 1 MiB")
    size = jpeg_size(data)
    if size is None:
        raise ValueError("shipped image is not a whole JPEG")
    if size != EXPECTED_SIZE:
        raise ValueError(f"shipped image is {size[0]}x{size[1]}, want 1024x1024")


def output_dir(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=None,
                        help="directory to write entry.png into")
    parser.add_argument("--input", default=None,
                        help="accepted for harness compatibility; unused")
    args, _unknown = parser.parse_known_args(argv)
    if args.output:
        return args.output
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output"


def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.isfile(source):
        print(f"missing shipped image: {source}", file=sys.stderr)
        return 1
    with open(source, "rb") as fh:
        data = fh.read()
    try:
        validate(data)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    dest_dir = output_dir(sys.argv[1:] if argv is None else argv)
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    # Atomic write: stage beside the destination, then rename over it, so
    # a reader never sees a half-written entry.png.
    fd, tmp = tempfile.mkstemp(dir=dest_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.replace(tmp, dest)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
