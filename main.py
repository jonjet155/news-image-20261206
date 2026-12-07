#!/usr/bin/env python3
"""v5 entrypoint: copy the pre-built entry.png to the output directory.

Standard library only: no network, no drawing here, the image is built
offline by draw.py and shipped in the repository.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

os.makedirs(DST_DIR, exist_ok=True)
shutil.copyfile(SRC, os.path.join(DST_DIR, "entry.png"))
