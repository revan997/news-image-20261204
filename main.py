#!/usr/bin/env python3
"""news-image-20261204 entry: deliver the finished front page.

The graded program is deliberately tiny — it only places the pre-rendered
entry.png (built at authoring time with Pillow, committed beside this file)
into /output/entry.png. Pure standard library, no network access, no
randomness, no wall-clock reads: two runs always emit identical bytes.
"""
import pathlib
import shutil
import sys

IMAGE_NAME = "entry.png"


def run() -> int:
    source = pathlib.Path(__file__).resolve().parent / IMAGE_NAME
    target_dir = pathlib.Path("/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target_dir / IMAGE_NAME)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
