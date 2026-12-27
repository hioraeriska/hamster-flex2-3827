"""Emit the bundled wordless-rescue image as the bounty entry.

The artwork ships beside this file as picture.jpg. Running the
program places a byte-for-byte copy at entry.png inside the
output directory chosen by the grader environment. The kit
names that file entry.png even though the bytes stay JPEG.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "picture.jpg"
MAX_BYTES = 1024 * 1024
JPEG_MAGIC = b"\xff\xd8\xff"


def check_source(path):
    """Fail loudly unless path is a non-empty JPEG within the cap."""
    if not path.is_file():
        raise SystemExit(f"missing bundled image: {path}")
    size = path.stat().st_size
    if size == 0:
        raise SystemExit("bundled image is empty")
    if size > MAX_BYTES:
        raise SystemExit(f"bundled image too large: {size} bytes")
    with path.open("rb") as handle:
        head = handle.read(len(JPEG_MAGIC))
    if head != JPEG_MAGIC:
        raise SystemExit("bundled image is not a JPEG")
    return size


def output_dir():
    """Grader sets MAKEFUN_OUTPUT_DIR; local runs fall back to /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(chosen) if chosen else Path("/output")


def main():
    size = check_source(SOURCE)
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    written = dest.stat().st_size
    if written != size:
        raise SystemExit(f"copy truncated: {written} != {size} bytes")
    print(f"wrote {dest} ({written} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
