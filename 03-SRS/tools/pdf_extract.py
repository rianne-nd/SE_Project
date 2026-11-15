"""Extract text from a PDF page by page, for conversion into Markdown.

Usage: python 03-SRS/tools/pdf_extract.py <input.pdf> <output.txt>
"""

import io
import sys
from pypdf import PdfReader


def main():
    src = sys.argv[1]
    dst = sys.argv[2]
    reader = PdfReader(src)
    pages = list(reader.pages)
    with io.open(dst, "w", encoding="utf-8", newline="") as f:
        f.write("PAGES " + str(len(pages)))
        f.write(chr(10))
        for i, page in enumerate(pages, 1):
            f.write(chr(10) + "===== PAGE " + str(i) + " =====" + chr(10))
            try:
                f.write(page.extract_text() or "")
            except Exception as exc:
                f.write("[extract error: " + str(exc) + "]")
    print(src + " -> " + dst + " pages " + str(len(pages)))


if __name__ == "__main__":
    main()
