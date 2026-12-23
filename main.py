#!/usr/bin/env python3
"""Copy the Shiba barista picture to the output directory.

The image ships beside this file as entry.png. The grader runs this
program with python3 -P -s, so everything here is standard library
only and paths are resolved from this file, not the working directory.
"""

import os
import shutil
import sys


def output_candidates():
    """Yield output directories in priority order."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield os.path.join(os.getcwd(), "output")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1

    # The gate caps the picture at 1 MiB; fail loudly here rather than
    # handing the grader an oversized file.
    size = os.path.getsize(source)
    if size == 0 or size > 1024 * 1024:
        print(f"entry image size out of range: {size} bytes", file=sys.stderr)
        return 1
    with open(source, "rb") as handle:
        header = handle.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry image is not a PNG", file=sys.stderr)
        return 1
    # IHDR width/height sit at bytes 16-24; the gate caps both at 1024.
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if width == 0 or height == 0 or width > 1024 or height > 1024:
        print(f"entry image dimensions out of range: {width}x{height}",
              file=sys.stderr)
        return 1

    last_error = None
    for directory in output_candidates():
        try:
            os.makedirs(directory, exist_ok=True)
            destination = os.path.join(directory, "entry.png")
            shutil.copyfile(source, destination)
            print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")
            return 0
        except OSError as error:
            last_error = error
            continue

    print(f"could not write entry.png: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
