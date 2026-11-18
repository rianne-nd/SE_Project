"""Generate activity diagrams as .drawio and .svg from a compact spec.

No external dependencies. Output:
  02-Diagrams/SRS/drawio/<file>.drawio   open in draw.io, edit, export PNG
  02-Diagrams/SRS/svg/<file>.svg         preview in a browser or embed in docs
"""

import os, html

OUT_DRAWIO = os.path.join(os.path.dirname(__file__), "..", "SRS", "drawio")
OUT_SVG = os.path.join(os.path.dirname(__file__), "..", "SRS", "svg")

THEME = {
    "bg": "#ffffff",
    "box_fill": "#ffffc0",
    "box_stroke": "#ff0000",
    "text": "#000000",
    "diamond_fill": "#ffffc0",
    "diamond_stroke": "#ff0000",
    "bar": "#ff0000",
    "start": "#000000",
    "end_fill": "#000000",
    "end_stroke": "#ff0000",
    "edge": "#ff0000",
    "title": "#000000",
    "note": "#000000",
}

COL_X = [80, 400, 720]
ROW_H = 90
TOP = 150
W_ACTION, H_ACTION = 210, 56
W_DEC, H_DEC = 210, 96
W_BAR, H_BAR = 260, 10
D_SIZE = 36


def esc(t):
    return html.escape(t, quote=True)


def layout(diag):
    """Assign x,y to each node. Columns are filled top to bottom in spec order."""
    cols = {c: [n for n in diag["nodes"] if n.get("col", 0) == c] for c in range(len(COL_X))}
    pos = {}
    for c, nodes in cols.items():
        for i, n in enumerate(nodes):
            w, h = size_of(n["kind"])
            pos[n["id"]] = (COL_X[c], TOP + i * ROW_H, w, h)
    return pos


def size_of(kind):
    return {
        "action": (W_ACTION, H_ACTION),
        "decision": (W_DEC, H_DEC),
        "bar": (W_BAR, H_BAR),
        "merge": (W_BAR, H_BAR),
        "start": (D_SIZE, D_SIZE),
        "end": (D_SIZE, D_SIZE),
    }[kind]


def canvas_box(pos):
    right = max(x + w for x, y, w, h in pos.values())
    bottom = max(y + h for x, y, w, h in pos.values())
    return int(right + 90), int(bottom + 130)


def anchor(pos, nid, side, kind_lookup):
    x, y, w, h = pos[nid]
    k = kind_lookup[nid]
    cx, cy = x + w / 2, y + h / 2
    if side == "top":
        return (cx, y)
    if side == "bottom":
        return (cx, y + h)
    if side == "left":
        return (x, cy)
    if side == "right":
        return (x + w, cy)
    return (cx, cy)


def write_drawio(diag, pos):
    kind = {n["id"]: n["kind"] for n in diag["nodes"]}
    label = {n["id"]: n["label"] for n in diag["nodes"]}
    cells = []
    cells.append('<mxCell id="0"/>')
    cells.append('<mxCell id="1" parent="0"/>')
    nid = 2
    ids = {}
    from collections import defaultdict as _dd
    back_in = _dd(int)
    for n in diag["nodes"]:
        x, y, w, h = pos[n["id"]]
        ids[n["id"]] = str(nid)
        k = n["kind"]
        style = {
            "start": f"ellipse;fillColor={THEME['start']};strokeColor={THEME['end_stroke']};strokeWidth=2;",
            "end": f"shape=doubleEllipse;fillColor={THEME['end_fill']};strokeColor={THEME['end_stroke']};strokeWidth=2;",
            "action": "rounded=1;arcSize=28;whiteSpace=wrap;html=1;"
                      f"fillColor={THEME['box_fill']};strokeColor={THEME['box_stroke']};"
                      f"fontColor={THEME['text']};fontSize=11;",
            "decision": "rhombus;whiteSpace=wrap;html=1;"
                        f"fillColor={THEME['diamond_fill']};strokeColor={THEME['diamond_stroke']};"
                        f"fontColor={THEME['text']};fontSize=11;",
            "bar": f"rounded=0;fillColor={THEME['bar']};strokeColor={THEME['bar']};",
            "merge": f"rounded=0;fillColor={THEME['bar']};strokeColor={THEME['bar']};",
        }[k]
        txt = "" if k in ("start", "end", "bar", "merge") else esc(label[n["id"]])
        cells.append(
            f'<mxCell id="{nid}" value="{txt}" style="{style}" vertex="1" parent="1">'
            f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>'
        )
        nid += 1
    for e in diag["edges"]:
        src, tgt = e[0], e[1]
        lbl = e[2] if len(e) > 2 and e[2] else ""
        sx, sy, sw, sh = pos[src]
        tx, ty, tw, th = pos[tgt]
        back = ty <= sy
        if back:
            bc = back_in[tgt]
            back_in[tgt] += 1
            fr = 0.5 + ((bc + 1) // 2) * 0.26 * (1 if bc % 2 else -1)
            fr = min(0.85, max(0.15, fr))
            ports = ("exitX=0.5;exitY=1;exitDx=0;exitDy=0;"
                     f"entryX=1;entryY={fr:.2f};entryDx=0;entryDy=0;")
        else:
            ports = ("exitX=0.5;exitY=1;exitDx=0;exitDy=0;"
                     "entryX=0.5;entryY=0;entryDx=0;entryDy=0;")
        style = ("edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
                 f"strokeColor={THEME['edge']};endArrow=open;endSize=8;fontSize=11;"
                 f"fontFamily=Helvetica;fontColor={THEME['text']};"
                 "labelBackgroundColor=#ffffff;" + ports)
        cells.append(
            f'<mxCell id="{nid}" value="{esc(lbl)}" style="{style}" edge="1" parent="1" '
            f'source="{ids[src]}" target="{ids[tgt]}">'
            f'<mxGeometry relative="1" as="geometry"/></mxCell>'
        )
        nid += 1
    title = diag.get("title", "")
    pre = diag.get("pre", "")
    post = diag.get("post", "")
    width, height = canvas_box(pos)
    top_txt = (f'<mxCell id="t1" value="{esc(title)}" style="text;html=1;fontSize=16;fontStyle=1;'
               f'fontColor={THEME["title"]};" vertex="1" parent="1">'
               f'<mxGeometry x="40" y="20" width="800" height="30" as="geometry"/></mxCell>')
    pre_txt = (f'<mxCell id="t2" value="Precondition. {esc(pre)}" style="text;html=1;fontSize=11;'
               f'fontColor={THEME["note"]};align=left;" vertex="1" parent="1">'
               f'<mxGeometry x="40" y="60" width="900" height="40" as="geometry"/></mxCell>')
    post_txt = (f'<mxCell id="t3" value="Postcondition. {esc(post)}" style="text;html=1;fontSize=11;'
                f'fontColor={THEME["note"]};align=left;" vertex="1" parent="1">'
                f'<mxGeometry x="40" y="{height - 60}" width="900" height="40" as="geometry"/></mxCell>')
    xml = (
        '<mxfile host="app.diagrams.net" type="device">\n'
        f'  <diagram id="{diag["file"]}" name="{esc(title)}">\n'
        f'    <mxGraphModel dx="1400" dy="1000" grid="0" gridSize="10" guides="1" tooltips="1" '
        f'connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{width}" '
        f'pageHeight="{height}" background="{THEME["bg"]}" math="0" shadow="0">\n'
        '      <root>\n        '
        + "\n        ".join(cells + [top_txt, pre_txt, post_txt])
        + '\n      </root>\n    </mxGraphModel>\n  </diagram>\n</mxfile>\n'
    )
    path = os.path.join(OUT_DRAWIO, diag["file"] + ".drawio")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(xml)
    return path


def write_svg(diag, pos):
    kind = {n["id"]: n["kind"] for n in diag["nodes"]}
    label = {n["id"]: n["label"] for n in diag["nodes"]}
    rightmost = max((x + w for x, y, w, h in pos.values()), default=400)
    n_back = sum(1 for e in diag["edges"] if pos[e[1]][1] < pos[e[0]][1] - 5)
    n_bypass = sum(1 for e in diag["edges"]
                   if abs((pos[e[0]][0] + pos[e[0]][2] / 2) - (pos[e[1]][0] + pos[e[1]][2] / 2)) < 6
                   and (pos[e[1]][1] - (pos[e[0]][1] + pos[e[0]][3])) > 190)
    width, height = canvas_box(pos)
    width = max(width, int(rightmost + 80 + n_back * 30 + n_bypass * 26))
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
                 f'viewBox="0 0 {width} {height}">')
    parts.append(f'<rect width="{width}" height="{height}" fill="{THEME["bg"]}"/>')
    parts.append(f'<text x="40" y="45" fill="{THEME["title"]}" font-family="Segoe UI,Arial" '
                 f'font-size="19" font-weight="bold">{esc(diag.get("title",""))}</text>')
    parts.append(f'<text x="40" y="75" fill="{THEME["note"]}" font-family="Segoe UI,Arial" '
                 f'font-size="12">Precondition. {esc(diag.get("pre",""))}</text>')
    parts.append(f'<text x="40" y="{height-30}" fill="{THEME["note"]}" font-family="Segoe UI,Arial" '
                 f'font-size="12">Postcondition. {esc(diag.get("post",""))}</text>')

    # edges first so nodes sit on top
    from collections import defaultdict
    out_idx = defaultdict(list)
    for e in diag["edges"]:
        out_idx[e[0]].append(e)
    in_count = defaultdict(int)
    used_ym = defaultdict(list)
    rightmost = max((x + w for x, y, w, h in pos.values()), default=400)
    lane_k = 0
    back_in = defaultdict(int)
    bypass_k = 0
    used_h = []
    used_v = []

    for e in diag["edges"]:
        src, tgt = e[0], e[1]
        lbl = e[2] if len(e) > 2 and e[2] else ""
        sx, sy, sw, sh = pos[src]
        tx, ty, tw, th = pos[tgt]
        x1, y1 = sx + sw / 2, sy + sh
        x2, y2 = tx + tw / 2, ty
        sibs = out_idx[src]
        i = sibs.index(e)
        n = len(sibs)
        xs = x1 + (i - (n - 1) / 2) * 16
        if ty < sy - 5:
            # loop back: leave the bottom, run out to a right margin lane,
            # climb, then enter the TARGET from its right side
            lane_k += 1
            lane = rightmost + 50 + lane_k * 28
            bcount = back_in[tgt]
            back_in[tgt] += 1
            frac = 0.5 + ((bcount + 1) // 2) * 0.26 * (1 if bcount % 2 else -1)
            frac = min(0.85, max(0.15, frac))
            tcy = ty + th * frac
            ey = y1 + 22 + i * 9
            d = (f"M {xs} {y1} L {xs} {ey} L {lane} {ey} "
                 f"L {lane} {tcy} L {tx + tw} {tcy}")
            lab_x, lab_y = xs + 30, ey - 6
        elif abs(x1 - x2) < 6 and (ty - (sy + sh)) > 190:
            # long drop straight down the same column. Step out to the side so it
            # does not run along the spine on top of other connectors.
            bypass_k += 1
            rx = max(sx + sw, tx + tw) + 46 + bypass_k * 22
            ymid = sy + sh / 2
            tcy = ty + th / 2
            d = (f"M {sx + sw} {ymid} L {rx} {ymid} L {rx} {tcy} "
                 f"L {tx + tw} {tcy}")
            lab_x, lab_y = rx - 6, (ymid + tcy) / 2
        elif ty > sy + 5:
            k = in_count[tgt]
            in_count[tgt] += 1
            xa = x2 + (k * 26 if k else 0)
            band = round(y1)
            lo, hi = y1 + 8, y2 - 8
            ym = min(hi, max(lo, y1 + 14 + len(used_ym[band]) * 10))
            used_ym[band].append(ym)
            for _ in range(20):
                clash = any(abs(ym - uy) < 5 and not (max(xs, xa) < ulo + 2 or min(xs, xa) > uhi - 2)
                            for uy, ulo, uhi in used_h)
                if not clash:
                    break
                nxt = ym + 7
                if nxt > hi:
                    nxt = ym - 7
                if nxt < lo:
                    break
                ym = nxt
            used_h.append((ym, min(xs, xa), max(xs, xa)))
            # nudge the departure and arrival legs off any vertical already drawn
            def clear_x(vx, vlo, vhi):
                sh = 0
                for _ in range(8):
                    bad = any(abs(vx + sh - ux) < 5 and min(vhi, uhi) - max(vlo, ulo) > 2
                              for ux, ulo, uhi in used_v)
                    if not bad:
                        return vx + sh
                    sh = sh + 7 if sh >= 0 else sh - 7
                return vx + sh
            xs2 = clear_x(xs, y1, ym)
            xa2 = clear_x(xa, ym, y2)
            used_v.append((xs2, y1, ym))
            used_v.append((xa2, ym, y2))
            d = f"M {xs2} {y1} L {xs2} {ym} L {xa2} {ym} L {xa2} {y2}"
            lab_x, lab_y = (xs2 + xa2) / 2, ym - 7
        else:
            # side by side on the same row: drop below both, cross, come back up
            ym = y1 + 26 + round(y1) % 7
            xa = x2 + (in_count[tgt] * 26 if in_count[tgt] else 0)
            in_count[tgt] += 1
            yb = ty + th
            d = (f"M {xs} {y1} L {xs} {ym} L {xa} {ym} L {xa} {yb} "
                 f"L {x2} {yb} L {x2} {y2}")
            lab_x, lab_y = (xs + xa) / 2, ym - 7
        parts.append(f'<path d="{d}" fill="none" stroke="{THEME["edge"]}" stroke-width="1.6" '
                     f'stroke-linejoin="miter" marker-end="url(#arrow)"/>')
        if lbl:
            wbox = max(24, 7 * len(lbl))
            parts.append(f'<rect x="{lab_x-wbox/2-2}" y="{lab_y-12}" width="{wbox+4}" height="16" '
                         f'fill="{THEME["bg"]}"/>')
            parts.append(f'<text x="{lab_x}" y="{lab_y}" fill="{THEME["text"]}" '
                         f'font-family="Segoe UI,Arial" font-size="11" font-weight="bold" '
                         f'text-anchor="middle">{esc(lbl)}</text>')

    for n in diag["nodes"]:
        x, y, w, h = pos[n["id"]]
        k = n["kind"]
        t = esc(n["label"])
        if k == "start":
            parts.append(f'<circle cx="{x+w/2}" cy="{y+h/2}" r="{w/2}" fill="{THEME["start"]}" '
                         f'stroke="{THEME["end_stroke"]}" stroke-width="2"/>')
        elif k == "end":
            parts.append(f'<circle cx="{x+w/2}" cy="{y+h/2}" r="{w/2}" fill="{THEME["end_fill"]}" '
                         f'stroke="{THEME["end_stroke"]}" stroke-width="2"/>')
            parts.append(f'<circle cx="{x+w/2}" cy="{y+h/2}" r="{w/2+5}" fill="none" '
                         f'stroke="{THEME["end_stroke"]}" stroke-width="2"/>')
        elif k in ("bar", "merge"):
            parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{THEME["bar"]}"/>')
        elif k == "decision":
            cx, cy = x + w/2, y + h/2
            pts = f"{cx},{y} {x+w},{cy} {cx},{y+h} {x},{cy}"
            parts.append(f'<polygon points="{pts}" fill="{THEME["diamond_fill"]}" '
                         f'stroke="{THEME["diamond_stroke"]}" stroke-width="1.6"/>')
            parts.extend(wrap_text(cx, cy, n["label"], 24, THEME["text"], 10))
        else:
            parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" ry="14" '
                         f'fill="{THEME["box_fill"]}" stroke="{THEME["box_stroke"]}" stroke-width="1.4"/>')
            parts.extend(wrap_text(x + w/2, y + h/2, n["label"], 26, THEME["text"], 10))

    parts.append('<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" '
                 'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                 f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{THEME["edge"]}"/></marker></defs>')
    parts.append('</svg>')
    path = os.path.join(OUT_SVG, diag["file"] + ".svg")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(parts))
    return path


def wrap_text(cx, cy, text, maxchars, color, size):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= maxchars:
            cur = (cur + " " + w).strip()
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    out = []
    start_y = cy - (len(lines) - 1) * (size + 2) / 2 + size / 3
    for i, ln in enumerate(lines):
        out.append(f'<text x="{cx}" y="{start_y + i*(size+2)}" fill="{color}" '
                   f'font-family="Segoe UI,Arial" font-size="{size}" text-anchor="middle">{esc(ln)}</text>')
    return out


def build(diagrams):
    os.makedirs(OUT_DRAWIO, exist_ok=True)
    os.makedirs(OUT_SVG, exist_ok=True)
    for d in diagrams:
        pos = layout(d)
        write_drawio(d, pos)
        write_svg(d, pos)
    return len(diagrams)
