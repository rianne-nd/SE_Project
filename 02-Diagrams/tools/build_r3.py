"""Build Figure R-3, the main use case diagram, as .drawio and .svg."""

import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import build_diagrams as bd

THEME = bd.THEME
UCS = ["Login", "Manage Services", "Manage Booking", "Manage Inquiries", "Manage Payments"]
ACTORS = ["Customer", "Admin"]
UC_X, UC_Y0, UC_W, UC_H, UC_GAP = 430, 110, 240, 60, 40
ACT_W, ACT_H = 70, 90
ACT_X = {"Customer": 120, "Admin": 120}
ACT_Y = {"Customer": 120, "Admin": 470}


def usecase_pos():
    return {u: (UC_X, UC_Y0 + i * (UC_H + UC_GAP), UC_W, UC_H) for i, u in enumerate(UCS)}


def actor_pos():
    return {a: (ACT_X[a], ACT_Y[a], ACT_W, ACT_H) for a in ACTORS}


def write_drawio(path):
    uc, ac = usecase_pos(), actor_pos()
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    nid = 2
    ids = {}
    for a in ACTORS:
        x, y, w, h = ac[a]
        ids[a] = str(nid)
        cells.append(
            f'<mxCell id="{nid}" value="{a}" style="shape=umlActor;verticalLabelPosition=bottom;'
            f'verticalAlign=top;html=1;outlineConnect=0;fillColor={THEME["box_fill"]};'
            f'strokeColor={THEME["box_stroke"]};fontColor={THEME["text"]};fontSize=13;'
            f'fontStyle=1;" vertex="1" parent="1">'
            f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>'
        )
        nid += 1
    for u in UCS:
        x, y, w, h = uc[u]
        ids[u] = str(nid)
        cells.append(
            f'<mxCell id="{nid}" value="{u}" style="ellipse;whiteSpace=wrap;html=1;'
            f'fillColor={THEME["box_fill"]};strokeColor={THEME["box_stroke"]};'
            f'fontColor={THEME["text"]};fontSize=12;" vertex="1" parent="1">'
            f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>'
        )
        nid += 1
    for a in ACTORS:
        for u in UCS:
            cells.append(
                f'<mxCell id="{nid}" style="endArrow=none;html=1;strokeColor={THEME["edge"]};" '
                f'edge="1" parent="1" source="{ids[a]}" target="{ids[u]}">'
                f'<mxGeometry relative="1" as="geometry"/></mxCell>'
            )
            nid += 1
    title = ('<mxCell id="t1" value="Figure R-3. Use case diagram. Five main functions, '
             'Customer and Admin." style="text;html=1;fontSize=17;fontStyle=1;'
             f'fontColor={THEME["title"]};" vertex="1" parent="1">'
             '<mxGeometry x="60" y="30" width="900" height="34" as="geometry"/></mxCell>')
    note = ('<mxCell id="t2" value="Admin covers both the owner and the staff for now. '
            'No subfunctions on this diagram. No include or extend arrows." '
            f'style="text;html=1;fontSize=11;fontColor={THEME["note"]};align=left;" '
            'vertex="1" parent="1">'
            '<mxGeometry x="60" y="640" width="900" height="40" as="geometry"/></mxCell>')
    xml = ('<mxfile host="app.diagrams.net" type="device">\n'
           '  <diagram id="R-3" name="Figure R-3 Use case">\n'
           '    <mxGraphModel dx="1200" dy="900" grid="0" gridSize="10" guides="1" tooltips="1" '
           'connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="860" '
           f'pageHeight="720" background="{THEME["bg"]}" math="0" shadow="0">\n'
           '      <root>\n        ' + "\n        ".join(cells + [title, note]) +
           '\n      </root>\n    </mxGraphModel>\n  </diagram>\n</mxfile>\n')
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(xml)


def write_svg(path):
    uc, ac = usecase_pos(), actor_pos()
    W, H = 860, 720
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="{THEME["bg"]}"/>',
         f'<text x="60" y="50" fill="{THEME["title"]}" font-family="Segoe UI,Arial" font-size="18" '
         f'font-weight="bold">Figure R-3. Use case diagram</text>']
    for a in ACTORS:
        x, y, w, h = ac[a]
        cx = x + w / 2
        stroke = THEME["box_stroke"]
        p.append(f'<circle cx="{cx}" cy="{y+14}" r="13" fill="none" stroke="{stroke}" stroke-width="2"/>')
        p.append(f'<line x1="{cx}" y1="{y+27}" x2="{cx}" y2="{y+62}" stroke="{stroke}" stroke-width="2"/>')
        p.append(f'<line x1="{cx-22}" y1="{y+40}" x2="{cx+22}" y2="{y+40}" stroke="{stroke}" stroke-width="2"/>')
        p.append(f'<line x1="{cx}" y1="{y+62}" x2="{cx-20}" y2="{y+h}" stroke="{stroke}" stroke-width="2"/>')
        p.append(f'<line x1="{cx}" y1="{y+62}" x2="{cx+20}" y2="{y+h}" stroke="{stroke}" stroke-width="2"/>')
        p.append(f'<text x="{cx}" y="{y+h+20}" fill="{THEME["text"]}" font-family="Segoe UI,Arial" '
                 f'font-size="13" font-weight="bold" text-anchor="middle">{a}</text>')
    for a in ACTORS:
        ax, ay, aw, ah = ac[a]
        for u in UCS:
            ux, uy, uw, uh = uc[u]
            d = f"M {ax+aw} {ay+ah/2} L {ux} {uy+uh/2}"
            p.append(f'<path d="{d}" stroke="{THEME["edge"]}" stroke-width="1.2" fill="none"/>')
    for u in UCS:
        x, y, w, h = uc[u]
        p.append(f'<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" '
                 f'fill="{THEME["box_fill"]}" stroke="{THEME["box_stroke"]}" stroke-width="1.5"/>')
        p.append(f'<text x="{x+w/2}" y="{y+h/2+5}" fill="{THEME["text"]}" font-family="Segoe UI,Arial" '
                 f'font-size="12" text-anchor="middle">{u}</text>')
    p.append(f'<text x="60" y="670" fill="{THEME["note"]}" font-family="Segoe UI,Arial" font-size="11">'
             f'Admin covers both the owner and the staff for now. No subfunctions. No include or extend arrows.</text>')
    p.append('</svg>')
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(p))


if __name__ == "__main__":
    os.makedirs(bd.OUT_DRAWIO, exist_ok=True)
    os.makedirs(bd.OUT_SVG, exist_ok=True)
    write_drawio(os.path.join(bd.OUT_DRAWIO, "R-3-UseCaseDiagram.drawio"))
    write_svg(os.path.join(bd.OUT_SVG, "R-3-UseCaseDiagram.svg"))
    print("R-3 written")
