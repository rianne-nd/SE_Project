"""Convert the SRS Markdown document into a Word .docx file.

Headings, paragraphs, bold, bullet lists, tables, images, and rules are carried over.
Images in a format Word can embed are inserted. SVG images are named in a caption,
because Word cannot embed them without a raster export.

Usage: python 03-SRS/tools/md_to_docx.py
"""

import io
import os

from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

NL = chr(10)
BT = chr(96)
HERE = os.path.dirname(os.path.abspath(__file__))
DOC_DIR = os.path.normpath(os.path.join(HERE, ".."))
SRC = os.path.join(DOC_DIR, "SRS-Document.md")
OUT = os.path.join(DOC_DIR, "SRS-Document.docx")
EMBEDDABLE = (".png", ".jpg", ".jpeg", ".gif", ".bmp")


def add_runs(paragraph, text):
    bold = False
    for part in text.split("**"):
        run = paragraph.add_run(part.replace(BT, ""))
        run.bold = bold
        bold = not bold


def is_table_row(line):
    return line.startswith("|") and line.count("|") >= 2


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_separator(line):
    body = line.strip().strip("|").replace("|", "").replace("-", "").replace(":", "").strip()
    return body == ""


def parse_image(line):
    if not line.startswith("!["):
        return None
    try:
        caption = line[line.index("[") + 1:line.index("]")]
        target = line[line.index("(") + 1:line.rindex(")")]
        return caption, target
    except ValueError:
        return None


def main():
    lines = io.open(SRC, encoding="utf-8").read().split(NL)
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    i = 0
    images_in = 0
    images_skipped = []
    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if stripped == "---":
            doc.add_paragraph("")
            i += 1
            continue
        img = parse_image(stripped)
        if img:
            caption, target = img
            path = os.path.normpath(os.path.join(DOC_DIR, target))
            if os.path.exists(path) and target.lower().endswith(EMBEDDABLE):
                try:
                    doc.add_picture(path, width=Inches(6.2))
                    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
                    images_in += 1
                except Exception:
                    images_skipped.append(target)
            else:
                images_skipped.append(target)
            p = doc.add_paragraph()
            run = p.add_run(caption)
            run.italic = True
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            i += 1
            continue
        if stripped.startswith("#### "):
            doc.add_heading(stripped[5:], level=4)
            i += 1
            continue
        if stripped.startswith("### "):
            doc.add_heading(stripped[4:], level=3)
            i += 1
            continue
        if stripped.startswith("## "):
            doc.add_heading(stripped[3:], level=2)
            i += 1
            continue
        if stripped.startswith("# "):
            doc.add_heading(stripped[2:], level=1)
            i += 1
            continue
        if stripped.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.4)
            add_runs(p, stripped[2:])
            for r in p.runs:
                r.italic = True
            i += 1
            continue
        if is_table_row(stripped) and i + 1 < len(lines) and is_separator(lines[i + 1]):
            header = split_row(stripped)
            rows = []
            j = i + 2
            while j < len(lines) and is_table_row(lines[j].strip()):
                rows.append(split_row(lines[j].strip()))
                j += 1
            table = doc.add_table(rows=1, cols=len(header))
            table.style = "Light Grid Accent 1"
            for k, cell in enumerate(table.rows[0].cells):
                add_runs(cell.paragraphs[0], header[k])
                for r in cell.paragraphs[0].runs:
                    r.bold = True
            for row in rows:
                cells = table.add_row().cells
                for k in range(min(len(row), len(cells))):
                    add_runs(cells[k].paragraphs[0], row[k])
            doc.add_paragraph("")
            i = j
            continue
        if stripped.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            add_runs(p, stripped[2:])
            i += 1
            continue
        if stripped.startswith("*") and stripped.endswith("*") and not stripped.startswith("**"):
            p = doc.add_paragraph()
            run = p.add_run(stripped.strip("*"))
            run.italic = True
            i += 1
            continue
        p = doc.add_paragraph()
        add_runs(p, stripped)
        i += 1
    doc.save(OUT)
    print("wrote " + OUT)
    print("images embedded " + str(images_in))
    print("images skipped " + str(len(images_skipped)))
    for s in images_skipped:
        print("  skipped " + s)


if __name__ == "__main__":
    main()
