"""Emit the flour-dusted robot picture as entry.png.

The robot hoists its sagging sourdough overhead, one amber eye
squinting with pride, flour handprint still on its cheek.
The JPEG ships beside this file as loaf.jpg at 1024x1024;
copying it is deterministic and needs no network whatsoever.
"""

from os import environ, makedirs
from os.path import abspath, dirname, join
from shutil import copyfile


def present() -> None:
    target_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(target_dir, exist_ok=True)
    here = dirname(abspath(__file__))
    copyfile(join(here, "loaf.jpg"), join(target_dir, "entry.png"))


if __name__ == "__main__":
    present()
