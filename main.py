#!/usr/bin/env python3
"""Shiba Barista Latte Art Sprint entry.

The entry image (entry.png, committed next to this file) is a photo
composite of two CC BY-SA 4.0 Wikimedia Commons photographs -- a Shiba
Inu portrait by Nancy Wong and a rosetta latte by Maxstein5 -- masked
and composited with a drawn apron, milk pitcher, paws and cafe
backdrop. See README.md for full source and licence disclosure.
It is not an AI-generated image.

This script simply copies the committed entry.png to every output
location the grader may read. Standard library only.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def candidate_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.path.join(os.getcwd(), "output"))
    dirs.append(os.path.join(HERE, "output"))
    # De-duplicate, keep order.
    seen = set()
    unique = []
    for d in dirs:
        key = os.path.normpath(d)
        if key not in seen:
            seen.add(key)
            unique.append(d)
    return unique


def check_source():
    """Fail loudly if the committed image is missing or not a PNG
    inside the gate limits (<=1024x1024, <=1 MiB), instead of
    copying a broken file to every output location."""
    if not os.path.isfile(SOURCE):
        return f"entry.png not found next to main.py: {SOURCE}"
    size = os.path.getsize(SOURCE)
    if size == 0 or size > 1024 * 1024:
        return f"entry.png is {size} bytes, outside the 1 MiB gate"
    with open(SOURCE, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        return "entry.png does not start with a PNG signature"
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if width > 1024 or height > 1024:
        return f"entry.png is {width}x{height}, over the 1024x1024 gate"
    print(f"entry.png ok: {width}x{height}, {size} bytes")
    return None


def main():
    problem = check_source()
    if problem:
        print(problem, file=sys.stderr)
        return 1
    written = []
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            dest = os.path.join(directory, "entry.png")
            if os.path.abspath(dest) != os.path.abspath(SOURCE):
                shutil.copyfile(SOURCE, dest)
            written.append(dest)
        except OSError as exc:
            # Guarded: one unwritable location (e.g. /output locally)
            # must not stop the others.
            print(f"skip {directory}: {exc}", file=sys.stderr)
    if not written:
        print("no output location was writable", file=sys.stderr)
        return 1
    for dest in written:
        print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
