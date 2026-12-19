#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Writes the shipped picture (entry.jpg, a 1024x1024 JPEG) to the output
location as entry.png. The competition gate accepts a whole PNG or JPEG
at /output/entry.png, at most 1 MiB (1,048,576 bytes) and 1024x1024.

Destination resolution, in order:
  1. --output ending in .png/.jpg/.jpeg: that exact file
  2. --output otherwise: <output>/entry.png
  3. $MAKEFUN_OUTPUT_DIR/entry.png
  4. /output/entry.png

The image is written with a plain open('wb') and chmod 0o644 so the
grader (a different user) can always read it. No temp-file rename:
mkstemp creates 0600 files, which made a previous entry unreadable.

Verified 2026-12-19 from a neutral /tmp cwd in all three forms
(MAKEFUN_OUTPUT_DIR, --output <file>.png, --output <dir>): each output
is byte-identical to entry.jpg (257,114 bytes, sha256
98248fc7a871a83294209d7bbf569f6d3c6d4a04963c8259096bbf55f66a6def)
with mode 0644. Entry image unchanged in this revision.
"""

import argparse
import os
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate


def resolve_dest(output_arg):
    if output_arg:
        lower = output_arg.lower()
        if lower.endswith((".png", ".jpg", ".jpeg")):
            return output_arg
        return os.path.join(output_arg, "entry.png")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.png")
    return "/output/entry.png"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=None,
                        help="output file (.png/.jpg) or directory")
    parser.add_argument("--input", default=None,
                        help="accepted for harness compatibility, unused")
    args = parser.parse_args(argv)

    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    with open(src, "rb") as fh:
        data = fh.read()
    if not data:
        raise ValueError("shipped image is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(
            f"shipped image is {len(data)} bytes, over 1 MiB gate")

    dest = resolve_dest(args.output)
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    with open(dest, "wb") as fh:
        fh.write(data)
    os.chmod(dest, 0o644)
    print(f"wrote {dest} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
