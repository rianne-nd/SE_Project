"""Build Figure R-3, the main use case diagram, as .drawio and .svg.

Six main functions and three actors. No subfunctions and no include or extend arrows,
because the course rule keeps those for the detailed use case diagram in the SDD.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import build_diagrams as bd

NL = chr(10)
BT = chr(96)
THEME = bd.THEME

FUNCS = [
    "Authenticate Access",
    "Manage Services",
    "Manage Booking",
    "Manage Inquiries",
    "Manage Account",
    "Manage Logs",
]
ACTORS = [
    ("Customer", ["Authenticate Access", "Manage Services", "Manage Booking", "Manage Inquiries", "Manage Account"]),
    ("Owner", list(FUNCS)),
    ("Staff", ["Authenticate Access", "Manage Services", "Manage Booking", "Manage Inquiries", "Manage Account"]),
]

UC_X, UC_Y0, UC_W, UC_H, UC_GAP = 430, 120, 270, 60, 40
ACT_W, ACT_H = 70, 90
ACT_X = 110
ACT_Y = {"Customer": 130, "Owner": 430, "Staff": 720}


def usecase_pos():
    return {u: (UC_X, UC_Y0 + i * (UC_H + UC_GAP), UC_W, UC_H) for i, u in enumerate(FUNCS)}


def actor_pos():
    return {a: (ACT_X, ACT_Y[a], ACT_W, ACT_H) for a, m in ACTORS}


def write_drawio(path):
    uc, ac = usecase_pos(), actor_pos()
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    nid = 2
    ids = {}
    for a, mains in ACTORS:
        x, y, w, h = ac[a]
        ids[a] = str(nid)
        cells.append(
            '<mxCell id="%d" value="%s" style="shape=umlActor;verticalLabelPosition=bottom;'
            'verticalAlign=top;html=1;outlineConnect=0;fillColor=%s;strokeColor=%s;fontColor=%s;'
            'fontSize=13;fontStyle=1;" vertex="1" parent="1">'
            '<mxGeometry x="%d" y="%d" width="%d" height="%d" as="geometry"/></mxCell>'
            % (nid, a, THEME["box_fill"], THEME["box_stroke"], THEME["text"], x, y, w, h))
        nid += 1
    for u in FUNCS:
        x, y, w, h = uc[u]
        ids[u] = str(nid)
        cells.append(
            '<mxCell id="%d" value="%s" style="ellipse;whiteSpace=wrap;html=1;fillColor=%s;'
            'strokeColor=%s;fontColor=%s;fontSize=12;" vertex="1" parent="1">'
            '<mxGeometry x="%d" y="%d" width="%d" height="%d" as="geometry"/></mxCell>'
            % (nid, u, THEME["box_fill"], THEME["box_stroke"], THEME["text"], x, y, w, h))
        nid += 1
    for a, mains in ACTORS:
        for i, u in enumerate(mains):
            fy = (i + 1.0) / (len(mains) + 1.0)
            cells.append(
                '<mxCell id="%d" style="endArrow=none;html=1;strokeColor=%s;exitX=1;exitY=0.5;'
                'exitDx=0;exitDy=0;entryX=0;entryY=%.3f;entryDx=0;entryDy=0;" edge="1" parent="1" '
                'source="%s" target="%s"><mxGeometry relative="1" as="geometry"/></mxCell>'
                % (nid, THEME["edge"], fy, ids[a], ids[u]))
            nid += 1
    title = ('<mxCell id="t1" value="Figure R-3. Use case diagram. Six main functions, '
             'Customer, Owner, and Staff." style="text;html=1;fontSize=17;fontStyle=1;'
             'fontColor=' + THEME["title"] + ';" vertex="1" parent="1">'
             '<mxGeometry x="60" y="30" width="900" height="34" as="geometry"/></mxCell>')
    note = ('<mxCell id="t2" value="No subfunctions on this diagram. No include or extend arrows. '
            'Owner reaches all six functions. Customer and Staff reach five." '
            'style="text;html=1;fontSize=11;fontColor=' + THEME["note"] + ';align=left;" '
            'vertex="1" parent="1"><mxGeometry x="60" y="890" width="900" height="40" as="geometry"/></mxCell>')
    cells.extend([title, note])
    xml = NL.join([
        '<mxfile host="app.diagrams.net" type="device">',
        '  <diagram id="R-3" name="Figure R-3 Use case">',
        '    <mxGraphModel dx="1200" dy="900" grid="0" gridSize="10" guides="1" tooltips="1" '
        'connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="900" pageHeight="980" '
        'background="' + THEME["bg"] + '" math="0" shadow="0">',
        '      <root>',
        NL.join('        ' + c for c in cells),
        '      </root>',
        '    </mxGraphModel>',
        '  </diagram>',
        '</mxfile>',
    ]) + NL
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(xml)


def write_svg(path):
    uc, ac = usecase_pos(), actor_pos()
    W, H = 900, 980
    p = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (W, H, W, H),
         '<rect width="%d" height="%d" fill="%s"/>' % (W, H, THEME["bg"]),
         '<text x="60" y="50" fill="%s" font-family="Segoe UI,Arial" font-size="18" font-weight="bold">'
         'Figure R-3. Use case diagram</text>' % THEME["title"]]
    for a, mains in ACTORS:
        ax, ay, aw, ah = ac[a]
        for u in mains:
            ux, uy, uw, uh = uc[u]
            p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.2"/>'
                     % (ax + aw, ay + ah / 2.0, ux, uy + uh / 2.0, THEME["edge"]))
    for a, mains in ACTORS:
        x, y, w, h = ac[a]
        c = x + w / 2.0
        col = THEME["box_stroke"]
        p.append('<circle cx="%d" cy="%d" r="13" fill="none" stroke="%s" stroke-width="2"/>' % (c, y + 14, col))
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (c, y + 27, c, y + 62, col))
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (c - 22, y + 40, c + 22, y + 40, col))
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (c, y + 62, c - 20, y + h, col))
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (c, y + 62, c + 20, y + h, col))
        p.append('<text x="%d" y="%d" fill="%s" font-family="Segoe UI,Arial" font-size="13" '
                 'font-weight="bold" text-anchor="middle">%s</text>' % (c, y + h + 20, THEME["text"], a))
    for u in FUNCS:
        x, y, w, h = uc[u]
        p.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" stroke="%s" stroke-width="1.5"/>'
                 % (x + w / 2.0, y + h / 2.0, w / 2.0, h / 2.0, THEME["box_fill"], THEME["box_stroke"]))
        p.append('<text x="%d" y="%d" fill="%s" font-family="Segoe UI,Arial" font-size="12" '
                 'text-anchor="middle">%s</text>' % (x + w / 2.0, y + h / 2.0 + 5, THEME["text"], u))
    p.append('<text x="60" y="930" fill="%s" font-family="Segoe UI,Arial" font-size="11">'
             'No subfunctions. No include or extend arrows. Owner reaches all six functions.</text>' % THEME["note"])
    p.append('</svg>')
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(NL.join(p))


if __name__ == "__main__":
    os.makedirs(bd.OUT_DRAWIO, exist_ok=True)
    os.makedirs(bd.OUT_SVG, exist_ok=True)
    write_drawio(os.path.join(bd.OUT_DRAWIO, "R-3-UseCaseDiagram.drawio"))
    write_svg(os.path.join(bd.OUT_SVG, "R-3-UseCaseDiagram.svg"))
    print("R-3 written with " + str(len(FUNCS)) + " functions and " + str(len(ACTORS)) + " actors")
