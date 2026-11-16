"""Convert the SRS Markdown document into a PDF with reportlab.

Headings, paragraphs, bold, bullet lists, tables, images, and rules are carried over.
Usage: python 03-SRS/tools/md_to_pdf.py
"""

import io
import os

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (HRFlowable, Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle)

NL = chr(10)
BT = chr(96)
HERE = os.path.dirname(os.path.abspath(__file__))
DOC_DIR = os.path.normpath(os.path.join(HERE, ".."))
SRC = os.path.join(DOC_DIR, "SRS-Document.md")
OUT = os.path.join(DOC_DIR, "SRS-Document.pdf")
FRAME_W = 6.6 * inch
FRAME_H = 9.0 * inch
EMBEDDABLE = (".png", ".jpg", ".jpeg")


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def markup(t):
    out = []
    bold = False
    for part in esc(t).split("**"):
        out.append("<b>" + part + "</b>" if bold else part)
        bold = not bold
    return "".join(out).replace(BT, "")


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
        return line[line.index("[") + 1:line.index("]")], line[line.index("(") + 1:line.rindex(")")]
    except ValueError:
        return None


def make_image(path):
    iw, ih = ImageReader(path).getSize()
    scale = min(FRAME_W / iw, FRAME_H / ih, 1.0)
    return Image(path, width=iw * scale, height=ih * scale, hAlign="CENTER")


def main():
    styles = getSampleStyleSheet()
    body = ParagraphStyle("body", parent=styles["BodyText"], fontSize=10, leading=14, spaceAfter=5)
    small = ParagraphStyle("small", parent=body, fontSize=8, leading=10)
    h1 = ParagraphStyle("h1", parent=styles["Title"], fontSize=20, spaceAfter=10)
    h2 = ParagraphStyle("h2", parent=styles["Heading1"], fontSize=15, spaceBefore=12, spaceAfter=6)
    h3 = ParagraphStyle("h3", parent=styles["Heading2"], fontSize=12.5, spaceBefore=9, spaceAfter=4)
    h4 = ParagraphStyle("h4", parent=styles["Heading3"], fontSize=11, spaceBefore=7, spaceAfter=3)
    bullet = ParagraphStyle("bullet", parent=body, leftIndent=16, bulletIndent=6)
    quote = ParagraphStyle("quote", parent=body, leftIndent=20, textColor=colors.HexColor("#333333"))
    caption = ParagraphStyle("caption", parent=small, alignment=1, textColor=colors.HexColor("#444444"), spaceAfter=8)

    lines = io.open(SRC, encoding="utf-8").read().split(NL)
    flow = []
    i = 0
    images_in = 0
    skipped = 0
    while i < len(lines):
        stripped = lines[i].strip()
        if not stripped:
            i += 1
            continue
        if stripped == "---":
            flow.append(HRFlowable(width="100%", color=colors.HexColor("#999999")))
            flow.append(Spacer(1, 6))
            i += 1
            continue
        img = parse_image(stripped)
        if img:
            caption_text, target = img
            path = os.path.normpath(os.path.join(DOC_DIR, target))
            if os.path.exists(path) and target.lower().endswith(EMBEDDABLE):
                try:
                    flow.append(make_image(path))
                    images_in += 1
                except Exception:
                    skipped += 1
            else:
                skipped += 1
            flow.append(Paragraph(esc(caption_text), caption))
            i += 1
            continue
        if stripped.startswith("#### "):
            flow.append(Paragraph(markup(stripped[5:]), h4)); i += 1; continue
        if stripped.startswith("### "):
            flow.append(Paragraph(markup(stripped[4:]), h3)); i += 1; continue
        if stripped.startswith("## "):
            flow.append(Paragraph(markup(stripped[3:]), h2)); i += 1; continue
        if stripped.startswith("# "):
            flow.append(Paragraph(markup(stripped[2:]), h1)); i += 1; continue
        if stripped.startswith("> "):
            flow.append(Paragraph(markup(stripped[2:]), quote)); i += 1; continue
        if is_table_row(stripped) and i + 1 < len(lines) and is_separator(lines[i + 1]):
            header = split_row(stripped)
            rows = []
            j = i + 2
            while j < len(lines) and is_table_row(lines[j].strip()):
                rows.append(split_row(lines[j].strip()))
                j += 1
            cols = len(header)
            width = FRAME_W / cols
            data = [[Paragraph("<b>" + markup(c) + "</b>", small) for c in header]]
            for row in rows:
                padded = (row + [""] * cols)[:cols]
                data.append([Paragraph(markup(c), small) for c in padded])
            table = Table(data, colWidths=[width] * cols, repeatRows=1)
            table.setStyle(TableStyle([
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#aaaaaa")),
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#eeeeee")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 3),
                ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                ("TOPPADDING", (0, 0), (-1, -1), 2),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
            ]))
            flow.append(table)
            flow.append(Spacer(1, 8))
            i = j
            continue
        if stripped.startswith("- "):
            flow.append(Paragraph(markup(stripped[2:]), bullet, bulletText=chr(8226))); i += 1; continue
        if stripped.startswith("*") and stripped.endswith("*") and not stripped.startswith("**"):
            flow.append(Paragraph("<i>" + esc(stripped.strip("*")) + "</i>", body)); i += 1; continue
        flow.append(Paragraph(markup(stripped), body))
        i += 1
    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=0.7 * inch, rightMargin=0.7 * inch,
                            topMargin=0.7 * inch, bottomMargin=0.7 * inch,
                            title="System Requirements Specification Sheet",
                            author="SE Group 4, Client A")
    doc.build(flow)
    print("wrote " + OUT)
    print("images embedded " + str(images_in) + " skipped " + str(skipped))


if __name__ == "__main__":
    main()
