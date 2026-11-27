#!/usr/bin/env python3
"""Entry program for news-image-20261127.

Copies the pre-rendered image (entry.png, committed in this repository)
to $MAKEFUN_OUTPUT_DIR/entry.png. Standard library only, no network,
deterministic: the same bytes every run.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    # Confirm the copy is complete: same size as the committed image.
    if os.path.getsize(dst) != os.path.getsize(src):
        print("copied entry.png size mismatch", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
