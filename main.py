#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Sum up 4 December's world news in one image'.

Copies the entry image (entry.png, stored in this repository) to the
output directory as entry.png. Standard library only, no network,
no randomness, no timestamps: every run writes the same bytes.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("Missing entry image: " + src, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("Wrote " + dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
