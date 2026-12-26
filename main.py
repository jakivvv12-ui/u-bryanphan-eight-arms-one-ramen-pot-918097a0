#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot.

Copies the square illustration of the headbanded octopus chef — eight arms
lifting noodles, ladling broth and serving steaming bowls — to the output
directory as entry.png.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    if os.path.abspath(source) != os.path.abspath(dest):
        shutil.copyfile(source, dest)


if __name__ == "__main__":
    main()
