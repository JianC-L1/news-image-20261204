#!/usr/bin/env python3
"""Entrypoint for the 4 December 2026 world-news image entry.

Running ``python3 main.py`` copies the pre-rendered artwork
``entry.png`` (which lives next to this script) into the output
directory, byte for byte. The copy is exact and deterministic:
no re-encoding, no timestamps, no extra files.

The output directory comes from the ``MAKEFUN_OUTPUT_DIR``
environment variable when it is set and non-empty, and falls back
to ``/output`` otherwise.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


SOURCE_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"


def locate_source() -> Path:
    """Return the path of the artwork sitting beside this script."""
    here = Path(__file__).resolve().parent
    return here / SOURCE_NAME


def locate_output_dir() -> Path:
    """Return the destination directory, honouring the env override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if override:
        return Path(override)
    return Path(DEFAULT_OUTPUT_DIR)


def copy_artwork(source: Path, destination_dir: Path) -> Path:
    """Copy ``source`` into ``destination_dir`` as ``entry.png``."""
    if not source.is_file():
        print(f"error: source image not found: {source}", file=sys.stderr)
        raise SystemExit(1)

    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / SOURCE_NAME
    shutil.copyfile(source, target)
    return target


def digest(path: Path) -> str:
    """Return the SHA-256 hex digest of a file's bytes."""
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def main() -> int:
    source = locate_source()
    output_dir = locate_output_dir()
    target = copy_artwork(source, output_dir)
    print(
        f"Wrote {target} "
        f"({target.stat().st_size} bytes, sha256 {digest(target)})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
