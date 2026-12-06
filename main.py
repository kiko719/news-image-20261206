#!/usr/bin/env python3
"""news-image-20261206 entrypoint: copy entry.png to the grader output.

Standard library only. No network, no Pillow. Deterministic: both runs
write the same bytes. The entry image was drawn at build time by draw.py
and is shipped in this repository as entry.png.
"""
import hashlib
import os
import shutil
import sys

# sha256 of entry.png as shipped in this repository (fingerprint check).
EXPECTED_SHA256 = "b1366fe5f7f966855b285c48a6264c2ca122fb232106d116159e4ed2d6a16941"
EXPECTED_SIZE = 153267


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote:", dst)
    with open(dst, "rb") as fh:
        data = fh.read()
    digest = hashlib.sha256(data).hexdigest()
    print("entry.png sha256:", digest)
    print("entry.png bytes:", len(data))
    if digest != EXPECTED_SHA256 or len(data) != EXPECTED_SIZE:
        print("fingerprint mismatch: entry.png is not the shipped image",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
