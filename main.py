#!/usr/bin/env python3
"""Shiba Barista Latte Art Sprint entry.

Copies the committed entry.png (an original program-drawn illustration)
to wherever the grader reads it. Standard library only.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(os.getcwd(), "output"))
    seen = set()
    for out_dir in targets:
        real = os.path.realpath(out_dir)
        if real in seen:
            continue
        seen.add(real)
        try:
            os.makedirs(out_dir, exist_ok=True)
            shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
        except OSError:
            pass


if __name__ == "__main__":
    main()
