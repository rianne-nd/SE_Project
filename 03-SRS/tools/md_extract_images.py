"""Extract base64 images embedded in a Markdown file into real image files.

Usage: python md_extract_images.py <input.md> <output-dir>
"""

import base64
import io
import os
import re
import sys

PAT = re.compile(r"data:image/([a-zA-Z0-9+.-]+);base64,([A-Za-z0-9+/=]+)")


def main():
    src, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    text = io.open(src, encoding="utf-8").read()
    n = 0
    for m in PAT.finditer(text):
        ext = m.group(1).lower()
        if ext == "jpeg":
            ext = "jpg"
        n += 1
        blob = base64.b64decode(m.group(2))
        path = os.path.join(outdir, "figure-" + str(n) + "." + ext)
        with open(path, "wb") as f:
            f.write(blob)
        print(path + " bytes " + str(len(blob)))
    print("extracted " + str(n))


if __name__ == "__main__":
    main()
