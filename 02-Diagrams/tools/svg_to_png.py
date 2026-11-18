"""Rasterize the generated SVGs to PNG, using only the Python standard library and Pillow.

The SVG generator emits a small set of primitives, rect, circle, ellipse, line, path
with M and L, and text, so a full SVG engine is not needed. Marker arrowheads are drawn
as triangles at the end of each stroked path.

Usage: python 02-Diagrams/tools/svg_to_png.py [name ...]
With no arguments it converts every svg in 02-Diagrams/SRS/svg.
"""

import os
import sys
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SVG_DIR = os.path.normpath(os.path.join(HERE, "..", "SRS", "svg"))
NS = "http://www.w3.org/2000/svg"
FONT_CANDIDATES = [
    "C:/Windows/Fonts/arial.ttf",
    "C:/Windows/Fonts/segoeui.ttf",
    "C:/Windows/Fonts/calibri.ttf",
]


def font(size, bold):
    name = "C:/Windows/Fonts/arialbd.ttf" if bold else None
    for path in ([name] if name else []) + FONT_CANDIDATES:
        if path and os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


def tag(e):
    return e.tag.split("}")[-1] if "}" in e.tag else e.tag


def num(v, default=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


def color(v, default=None):
    if not v or v == "none":
        return default
    v = v.strip()
    if v.startswith("#") and len(v) == 4:
        return "#" + v[1] * 2 + v[2] * 2 + v[3] * 2
    return v


def parse_points(d):
    toks = d.replace("M", " M ").replace("L", " L ").replace("m", " M ").replace("l", " L ").split()
    pts = []
    cmd = None
    for t in toks:
        if t in ("M", "L"):
            cmd = t
            continue
        try:
            val = float(t)
        except ValueError:
            continue
        if cmd is None:
            continue
        if cmd == "M" and (len(pts) == 0 or len(pts[-1]) == 2):
            pts.append([val])
        elif len(pts) and len(pts[-1]) == 1:
            pts[-1].append(val)
        else:
            pts.append([val])
    out = []
    for p in pts:
        if len(p) == 2:
            out.append((p[0], p[1]))
    return out


def arrowhead(draw, pts, col, size=7):
    if len(pts) < 2:
        return
    x1, y1 = pts[-2]
    x2, y2 = pts[-1]
    dx, dy = x2 - x1, y2 - y1
    ln = (dx * dx + dy * dy) ** 0.5
    if ln == 0:
        return
    ux, uy = dx / ln, dy / ln
    px, py = -uy, ux
    a = (x2, y2)
    b = (x2 - ux * size + px * size * 0.5, y2 - uy * size + py * size * 0.5)
    c = (x2 - ux * size - px * size * 0.5, y2 - uy * size - py * size * 0.5)
    draw.polygon([a, b, c], outline=col)


def draw_text(draw, x, y, text, size, col, anchor, bold):
    f = font(size, bold)
    w = draw.textlength(text, font=f)
    if anchor == "middle":
        x = x - w / 2
    elif anchor == "end":
        x = x - w
    draw.text((x, y - size * 0.8), text, fill=col, font=f)


def convert(src, dst):
    tree = ET.parse(src)
    root = tree.getroot()
    W = int(num(root.get("width"), 800))
    H = int(num(root.get("height"), 600))
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    for e in root.iter():
        t = tag(e)
        if t == "svg" or t in ("defs", "marker"):
            continue
        fill = color(e.get("fill"), None)
        stroke = color(e.get("stroke"), None)
        sw = max(1, int(round(num(e.get("stroke-width"), 1))))
        if t == "rect":
            x = num(e.get("x")); y = num(e.get("y")); w = num(e.get("width")); h = num(e.get("height"))
            d.rectangle([x, y, x + w, y + h], fill=fill, outline=stroke, width=sw)
        elif t == "circle":
            cx = num(e.get("cx")); cy = num(e.get("cy")); r = num(e.get("r"))
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=stroke, width=sw)
        elif t == "ellipse":
            cx = num(e.get("cx")); cy = num(e.get("cy")); rx = num(e.get("rx")); ry = num(e.get("ry"))
            d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill, outline=stroke, width=sw)
        elif t == "line":
            d.line([num(e.get("x1")), num(e.get("y1")), num(e.get("x2")), num(e.get("y2"))],
                   fill=stroke or "#000000", width=sw)
        elif t == "path":
            pts = parse_points(e.get("d", ""))
            if len(pts) >= 2:
                d.line(pts, fill=stroke or "#000000", width=sw, joint="curve")
                if e.get("marker-end"):
                    arrowhead(d, pts, stroke or "#000000")
        elif t == "text":
            txt = "".join(e.itertext())
            if not txt.strip():
                continue
            draw_text(d, num(e.get("x")), num(e.get("y")), txt, int(num(e.get("font-size"), 11)),
                      color(e.get("fill"), "#000000"), e.get("text-anchor", "start"),
                      "bold" in (e.get("font-weight") or ""))
    img.save(dst)
    return W, H


def main():
    names = sys.argv[1:]
    if not names:
        names = sorted(n for n in os.listdir(SVG_DIR) if n.lower().endswith(".svg"))
    made = 0
    for name in names:
        src = name if os.path.isabs(name) else os.path.join(SVG_DIR, name)
        if not os.path.exists(src):
            print("missing " + src)
            continue
        dst = src[:-4] + ".png"
        W, H = convert(src, dst)
        made += 1
    print("converted " + str(made))


if __name__ == "__main__":
    main()
