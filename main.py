#!/usr/bin/env python3
"""The artwork is entry.png beside this file: a tiny fluffy golden retriever
puppy sitting in a small woven basket that is slightly too small for it,
head tilted, big dark eyes on the camera, pink tongue peeking out in a
happy smile, soft golden morning window light, cozy home background
gently blurred. The file holds JPEG bytes at 1024x1024 (the gate takes
a whole PNG or JPEG under 1 MiB).
Standard library only, no network, deterministic: the same bytes are
written on every run.

"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The gate reads exactly the bytes written: refuse a partial copy.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy incomplete")


if __name__ == "__main__":
    main()
