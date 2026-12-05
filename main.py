#!/usr/bin/env python3
"""Entrypoint for the 4 December 2026 world news image entry.

Running this script copies the bundled news image ``entry.png`` into the
output directory required by the make.fun harness, byte for byte, so the
submitted image is reproduced exactly on every run.
"""

import hashlib
import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.png"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    destination = Path(output_dir) / "entry.png"

    if not source.is_file():
        print(f"error: source image not found: {source}", file=sys.stderr)
        return 1

    destination.parent.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    destination.write_bytes(data)

    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {destination} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
