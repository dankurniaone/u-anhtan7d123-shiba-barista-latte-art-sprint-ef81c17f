#!/usr/bin/env python3
"""Shiba Barista Latte Art Sprint entry.

The picture itself is an original program-drawn illustration committed
next to this file as entry.png. At run time this script only has to put
a copy where the grader looks for it, using nothing outside the Python
standard library.

Grader contract: write /output/entry.png. We also honour
MAKEFUN_OUTPUT_DIR when it is set, and fall back to ./output for a
plain local run. Every destination is attempted on its own, so a
read-only or missing directory never stops the copies that can land.
"""

import os
import shutil
import sys
from pathlib import Path


def source_image() -> Path:
    """The committed picture, resolved from this file, not the cwd."""
    return Path(__file__).resolve().parent / "entry.png"


def destinations() -> list[Path]:
    """Output directories in the order the grader prefers them."""
    dirs: list[Path] = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        dirs.append(Path(env_dir))
    dirs.append(Path("/output"))
    dirs.append(Path.cwd() / "output")
    # Keep order, drop duplicates (MAKEFUN_OUTPUT_DIR may be /output).
    seen: set[str] = set()
    unique: list[Path] = []
    for d in dirs:
        key = str(d)
        if key not in seen:
            seen.add(key)
            unique.append(d)
    return unique


def copy_to(src: Path, out_dir: Path) -> bool:
    """Copy src to out_dir/entry.png. True when the copy is in place."""
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.png"
        if target.resolve() == src:
            return True
        shutil.copyfile(src, target)
        return target.is_file() and target.stat().st_size == src.stat().st_size
    except OSError:
        return False


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def looks_like_png(path: Path) -> bool:
    """Cheap sanity check on the committed file before copying it."""
    try:
        with path.open("rb") as fh:
            return fh.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE
    except OSError:
        return False


def main() -> int:
    src = source_image()
    if not src.is_file():
        print(f"missing committed image: {src}", file=sys.stderr)
        return 1
    if not looks_like_png(src):
        print(f"committed image is not a PNG: {src}", file=sys.stderr)
        return 1
    results = [copy_to(src, d) for d in destinations()]
    if not any(results):
        print("could not write entry.png to any output directory", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
