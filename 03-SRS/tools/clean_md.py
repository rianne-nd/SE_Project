"""Strip embedded base64 images from a Markdown file so the text can be read.

Usage: python clean_md.py <input.md> <output.md>

Embedded images become [[IMAGE n]] markers. Very long lines are truncated.
"""

import io
import re
import sys

PAT = re.compile(r"data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+")


def main():
    src, dst = sys.argv[1], sys.argv[2]
    out = []
    n = [0]
    with io.open(src, encoding="utf-8") as f:
        for line in f:
            if "base64" in line:
                def repl(m):
                    n[0] += 1
                    return "[[IMAGE " + str(n[0]) + "]]"
                line = PAT.sub(repl, line)
            if len(line) > 1500:
                line = line[:1500] + " ...[[TRUNCATED]]" + chr(10)
            out.append(line)
    with io.open(dst, "w", encoding="utf-8", newline="") as f:
        f.write("".join(out))
    print("images stripped " + str(n[0]) + " lines " + str(len(out)))


if __name__ == "__main__":
    main()
