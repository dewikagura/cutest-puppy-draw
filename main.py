#!/usr/bin/env python3
"""Entry for make.fun "Draw the Cutest Puppy".

The picture was drawn in code at build time (draw.py, Pillow) and is held
in this repo as entry.png; this program only copies it to the output
directory, so both runs write byte-identical output and no network is
needed at runtime.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"),
                os.path.join(OUT_DIR, "entry.png"))
