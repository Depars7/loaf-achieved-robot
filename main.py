"""Write the entry picture to entry.png in the output directory.

The picture (a flour-dusted kitchen robot hoisting a sagging
sourdough loaf, generated for this entry) ships beside this file
as loaf.jpg, 1024x1024 JPEG. No input, no randomness, no network:
running this twice produces byte-identical output.
The output directory comes from MAKEFUN_OUTPUT_DIR when set,
and defaults to /output, where the grader reads entry.png.
"""

import os
import shutil


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "loaf.jpg")
    shutil.copyfile(src, os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
