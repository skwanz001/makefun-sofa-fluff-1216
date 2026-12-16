#!/usr/bin/env python3
"""Sofa Fluff Denial: Pairwise Image Judge.

Writes the pre-rendered editorial cartoon (entry.png, shipped in this
repository) to /output/entry.png. Standard library only.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print("wrote /output/entry.png (%d bytes)" % os.path.getsize(src))


if __name__ == "__main__":
    main()
