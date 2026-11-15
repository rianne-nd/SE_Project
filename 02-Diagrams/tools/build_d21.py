"""Build D2.1, the detailed use case diagram, as .drawio and .svg, plus the transcription.

One combined diagram. Main functions plus subfunctions.
Includes run from the main function to the subfunction.
Extends run from the subfunction back to the main function.
Use case bubbles are white with a black outline. Association lines are black in the
.drawio deliverable and coloured by actor in the .svg preview so crossing lines can
still be traced.
"""

import os
import re
import html

NL = chr(10)
BT = chr(96)
FENCE = BT * 3
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DRAWIO = os.path.normpath(os.path.join(HERE, "..", "drawio"))
OUT_SVG = os.path.normpath(os.path.join(HERE, "..", "svg"))
OUT_MD = os.path.normpath(os.path.join(HERE, "..", "D2.1-DetailedUseCaseDiagram.md"))

FILL = "#ffffff"
STROKE = "#000000"
TEXT = "#000000"
BG = "#ffffff"
ACTOR_COLOR = {"Customer": "#c05a00", "Owner": "#0b7a3b", "Staff": "#6a1fa2"}

MAIN_X, MAIN_W, MAIN_H = 240, 190, 70
SUB_X0, SUB_W, SUB_H = 500, 180, 70
COL_STEP = SUB_W + 30
ROW_STEP = SUB_H + 30
COLS = 3
TOP = 170
BLOCK_GAP = 80
ACT_X, ACT_W, ACT_H = 30, 40, 80

# (main function, [(subfunction, relationship)])
# include = the base path the function always performs
# extend  = an optional or follow-on path
FUNCTIONS = [
    ("Login", [
        ("Log in to Account", "include"),
        ("Forgot Password", "extend"),
        ("Register Account", "extend"),
    ]),
    ("Manage Services", [
        ("View Services", "include"),
        ("Add Service", "extend"),
        ("Update Service", "extend"),
        ("Remove Service", "extend"),
    ]),
    ("Manage Booking", [
        ("Create Booking Request", "include"),
        ("View Booking Request", "include"),
        ("View Booking", "include"),
        ("View Bookings", "include"),
        ("Update Booking Request", "extend"),
        ("Cancel Booking Request", "extend"),
        ("Update Booking", "extend"),
        ("Cancel Booking", "extend"),
        ("Approve Booking Request", "extend"),
        ("Reject Booking Request", "extend"),
        ("Edit Booking", "extend"),
    ]),
    ("Manage Inquiries", [
        ("View Inquiries", "include"),
        ("Create Inquiry", "include"),
        ("Respond to Inquiry", "extend"),
        ("Delete Inquiry", "extend"),
    ]),
    ("Manage Account", [
        ("View Personal Account", "include"),
        ("Update Account Details", "extend"),
        ("View User Accounts", "extend"),
        ("Register Staff", "extend"),
        ("Update Staff Details", "extend"),
        ("Delete Staff", "extend"),
    ]),
    ("Manage Logs", [
        ("View Staff Logs", "include"),
        ("Download Staff Logs", "extend"),
    ]),
]

ACTORS = [
    ("Customer", ["Login", "Manage Services", "Manage Booking", "Manage Inquiries", "Manage Account"]),
    ("Owner", ["Login", "Manage Services", "Manage Booking", "Manage Inquiries", "Manage Account", "Manage Logs"]),
    ("Staff", ["Login", "Manage Services", "Manage Booking", "Manage Inquiries", "Manage Account"]),
]

AMAP = {"Customer": "C", "Owner": "O", "Staff": "S"}


def esc(t):
    return html.escape(t, quote=True)


def code(t):
    return BT + t + BT


def layout():
    pos = {}
    y = TOP
    for name, subs in FUNCTIONS:
        rows = (len(subs) + COLS - 1) // COLS
        h = rows * ROW_STEP - 30
        pos[name] = (MAIN_X, y + (h - MAIN_H) // 2, MAIN_W, MAIN_H)
        for i, item in enumerate(subs):
            r = i // COLS
            c = i % COLS
            pos[item[0]] = (SUB_X0 + c * COL_STEP, y + r * ROW_STEP, SUB_W, SUB_H)
        y += h + BLOCK_GAP
    bottom = y - BLOCK_GAP
    actor_pos = {
        "Customer": (ACT_X, TOP + 30, ACT_W, ACT_H),
        "Owner": (ACT_X, (TOP + bottom) // 2 - 40, ACT_W, ACT_H),
        "Staff": (ACT_X, bottom - ACT_H - 60, ACT_W, ACT_H),
    }
    return pos, actor_pos, bottom


def assoc_entries():
    cnt = {}
    for a, mains in ACTORS:
        for m in mains:
            cnt[m] = cnt.get(m, 0) + 1
    idx = {}
    out = []
    for a, mains in ACTORS:
        for m in mains:
            k = idx.get(m, 0)
            idx[m] = k + 1
            fy = (k + 1.0) / (cnt[m] + 1.0)
            out.append((a, m, fy))
    return out


def vertex(nid, value, style, x, y, w, h):
    return ('<mxCell id="%d" value="%s" style="%s" vertex="1" parent="1">'
            '<mxGeometry x="%d" y="%d" width="%d" height="%d" as="geometry"/></mxCell>'
            % (nid, esc(value), style, x, y, w, h))


def edge(nid, value, style, src, tgt):
    return ('<mxCell id="%d" value="%s" style="%s" edge="1" parent="1" source="%s" target="%s">'
            '<mxGeometry relative="1" as="geometry"/></mxCell>'
            % (nid, esc(value), style, src, tgt))


def canvas(pos, bottom):
    right = max(x + w for x, y, w, h in pos.values())
    width = max(right, SUB_X0 + COLS * COL_STEP) + 130
    height = bottom + 300
    return int(width), int(height)


def build():
    pos, actor_pos, bottom = layout()
    W, H = canvas(pos, bottom)
    # The two mandatory root cells come first. draw.io needs cell 1 as the parent.
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    nid = [2]
    ids = {}

    def nxt():
        v = nid[0]
        nid[0] += 1
        return v

    for a in actor_pos:
        x, y, w, h = actor_pos[a]
        ids[a] = str(nxt())
        style = "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;labelPerimeter=1;"
        cells.append(vertex(int(ids[a]), a, style, x, y, w, h))

    for name, subs in FUNCTIONS:
        x, y, w, h = pos[name]
        ids[name] = str(nxt())
        cells.append(vertex(int(ids[name]), name, "ellipse;whiteSpace=wrap;html=1;", x, y, w, h))
        for sub, rel in subs:
            x, y, w, h = pos[sub]
            ids[sub] = str(nxt())
            cells.append(vertex(int(ids[sub]), sub, "ellipse;whiteSpace=wrap;html=1;", x, y, w, h))

    for a, m, fy in assoc_entries():
        style = ("endArrow=open;endFill=1;endSize=12;html=1;rounded=0;"
                 "exitX=1;exitY=0.5;exitDx=0;exitDy=0;"
                 "entryX=0;entryY=%.3f;entryDx=0;entryDy=0;" % fy)
        cells.append(edge(nxt(), "", style, ids[a], ids[m]))

    ext_cnt = {}
    for name, subs in FUNCTIONS:
        for sub, rel in subs:
            if rel == "extend":
                ext_cnt[name] = ext_cnt.get(name, 0) + 1
    ext_i = {}
    for name, subs in FUNCTIONS:
        inc_i = 0
        for sub, rel in subs:
            if rel == "include":
                fy = 0.25 + (inc_i * 0.12)
                inc_i += 1
                style = ("endArrow=open;endSize=12;dashed=1;html=1;rounded=0;"
                         "exitX=1;exitY=%.3f;exitDx=0;exitDy=0;"
                         "entryX=0;entryY=0.5;entryDx=0;entryDy=0;" % fy)
                cells.append(edge(nxt(), "Includes", style, ids[name], ids[sub]))
            else:
                k = ext_i.get(name, 0)
                ext_i[name] = k + 1
                fy = 0.55 + (k * 0.12)
                if fy > 0.9:
                    fy = 0.9
                style = ("endArrow=open;endSize=12;dashed=1;html=1;rounded=0;"
                         "exitX=0;exitY=0.5;exitDx=0;exitDy=0;"
                         "entryX=1;entryY=%.3f;entryDx=0;entryDy=0;" % fy)
                cells.append(edge(nxt(), "Extends", style, ids[sub], ids[name]))

    title = ('<mxCell id="t1" value="D2.1 Detailed use case diagram. Six main functions, '
             'three actors. Includes run main to subfunction, extends run subfunction to main." '
             'style="text;html=1;fontSize=16;fontStyle=1;fontColor=' + TEXT + ';align=left;" '
             'vertex="1" parent="1"><mxGeometry x="40" y="30" width="1100" height="34" '
             'as="geometry"/></mxCell>')
    note = ('<mxCell id="t2" value="Draft for approval. The SRS use case diagram R-3 is unchanged and '
            'still shows five functions with Customer and Admin." '
            'style="text;html=1;fontSize=11;fontColor=' + TEXT + ';align=left;" '
            'vertex="1" parent="1"><mxGeometry x="40" y="60" width="1100" height="24" '
            'as="geometry"/></mxCell>')
    cells.extend([title, note])

    xml = NL.join([
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<mxfile host="app.diagrams.net">',
        '  <diagram name="D2.1 Detailed Use Case" id="D2.1">',
        ('    <mxGraphModel dx="1600" dy="1200" grid="0" gridSize="10" guides="1" tooltips="1" '
         'connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="%d" pageHeight="%d" '
         'background="%s" math="0" shadow="0">' % (W, H, BG)),
        '      <root>',
        NL.join('        ' + c for c in cells),
        '      </root>',
        '    </mxGraphModel>',
        '  </diagram>',
        '</mxfile>',
    ]) + NL
    return xml, pos, actor_pos, W, H


def selfcheck_geometry(pos, W, H):
    problems = []
    boxes = sorted(pos.items())
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            n1, (x1, y1, w1, h1) = boxes[i]
            n2, (x2, y2, w2, h2) = boxes[j]
            if x1 < x2 + w2 and x2 < x1 + w1 and y1 < y2 + h2 and y2 < y1 + h1:
                problems.append("overlap " + n1 + " / " + n2)
    for n, (x, y, w, h) in pos.items():
        if x < 0 or y < 0 or x + w > W or y + h > H:
            problems.append("outside canvas " + n)
    return problems


def selfcheck_xml(xml):
    problems = []
    if not xml.startswith('<?xml'):
        problems.append("missing xml declaration")
    if '<mxfile' not in xml:
        problems.append("missing mxfile root")
    ids = re.findall(r'<mxCell id="([^"]+)"', xml)
    if len(ids) != len(set(ids)):
        problems.append("duplicate cell ids")
    if "0" not in ids:
        problems.append("missing root cell 0")
    if "1" not in ids:
        problems.append("missing root cell 1")
    known = set(ids)
    for m in re.finditer(r'source="([^"]+)"', xml):
        if m.group(1) not in known:
            problems.append("edge source not found: " + m.group(1))
    for m in re.finditer(r'target="([^"]+)"', xml):
        if m.group(1) not in known:
            problems.append("edge target not found: " + m.group(1))
    return problems


def counts():
    inc = sum(1 for _, subs in FUNCTIONS for _, r in subs if r == "include")
    ext = sum(1 for _, subs in FUNCTIONS for _, r in subs if r == "extend")
    assoc = sum(len(m) for _, m in ACTORS)
    return inc, ext, assoc


def mermaid():
    L = []
    L.append("## 5. Mermaid")
    L.append("")
    L.append("Renders in Obsidian. Mermaid has no native use case notation, so these use plain "
             "flowchart nodes. An oval is an actor or a use case. A solid line is an association. "
             "A dashed arrow is an include or an extend.")
    L.append("")
    L.append("### 5.1 Overview, actors and main functions")
    L.append("")
    L.append(FENCE + "mermaid")
    L.append("flowchart LR")
    L.append("    C([Customer])")
    L.append("    O([Owner])")
    L.append("    S([Staff])")
    idx = {}
    for i, (name, subs) in enumerate(FUNCTIONS, 1):
        idx[name] = i
        L.append("    M" + str(i) + "([" + name + "])")
    for a, mains in ACTORS:
        for m in mains:
            L.append("    " + AMAP[a] + " --- M" + str(idx[m]))
    L.append(FENCE)
    L.append("")
    L.append("### 5.2 One block per main function")
    L.append("")
    for name, subs in FUNCTIONS:
        reached = [a for a, mains in ACTORS if name in mains]
        L.append("**" + name + "**")
        L.append("")
        L.append(FENCE + "mermaid")
        L.append("flowchart LR")
        for a in reached:
            L.append("    " + AMAP[a] + "([" + a + "])")
        L.append("    M([" + name + "])")
        for j, (sub, rel) in enumerate(subs, 1):
            L.append("    S" + str(j) + "([" + sub + "])")
        for a in reached:
            L.append("    " + AMAP[a] + " --- M")
        for j, (sub, rel) in enumerate(subs, 1):
            if rel == "include":
                L.append("    M -.->|Includes| S" + str(j))
            else:
                L.append("    S" + str(j) + " -.->|Extends| M")
        L.append(FENCE)
        L.append("")
    return L


def markdown():
    L = []
    L.append("# D2.1 Detailed use case diagram")
    L.append("")
    L.append("**What this file is.** The written transcription of " + code("drawio/D2.1-DetailedUseCaseDiagram.drawio") +
             ", the one combined detailed use case diagram for the SDD. It lists every bubble and every "
             "connector, and it carries the same diagram as Mermaid, so it can be diffed, searched, "
             "rendered, and defended without opening draw.io.")
    L.append("")
    L.append("**How to regenerate.** Run " + code("python 02-Diagrams/tools/build_d21.py") + ". It writes the "
             ".drawio, the .svg preview, and this file from one spec, so they cannot drift apart.")
    L.append("")
    L.append("**Style.** Plain drawio default, taken from the class example. White fill, black outline, "
             "black text, plain stick-figure actors. The pale-yellow and red theme stays on the R-5 "
             "activity diagrams. In the " + code(".svg") + " preview only, association lines are coloured by "
             "actor so crossing lines can be traced. The " + code(".drawio") + " deliverable itself is black and white.")
    L.append("")
    L.append("**Status.** Draft for team approval. The SRS use case diagram R-3 is unchanged and "
             "still shows five functions with Customer and Admin.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 1. Actors")
    L.append("")
    L.append("| Actor | Main functions reached |")
    L.append("|---|---|")
    for a, mains in ACTORS:
        L.append("| " + a + " | " + ", ".join(mains) + " |")
    L.append("")
    L.append("Admin is retired. The split restores the three user classes in " +
             code("03-SRS/SRS.md") + " section 2.2.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 2. Main functions and subfunctions")
    L.append("")
    L.append("| Main function | Subfunction | Relationship |")
    L.append("|---|---|---|")
    for name, subs in FUNCTIONS:
        for sub, rel in subs:
            L.append("| " + name + " | " + sub + " | " + rel.capitalize() + " |")
    L.append("")
    L.append("Includes runs from the main function to the subfunction, the base path the function "
             "always performs. Extends runs from the subfunction back to the main function, an "
             "optional or follow-on path.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 3. Connector table")
    L.append("")
    L.append("One row per arrow.")
    L.append("")
    L.append("### 3.1 Associations, actor to main function")
    L.append("")
    L.append("| Source | Target |")
    L.append("|---|---|")
    for a, mains in ACTORS:
        for m in mains:
            L.append("| " + a + " | " + m + " |")
    L.append("")
    L.append("### 3.2 Includes, main function to subfunction")
    L.append("")
    L.append("| Source | Target |")
    L.append("|---|---|")
    for name, subs in FUNCTIONS:
        for sub, rel in subs:
            if rel == "include":
                L.append("| " + name + " | " + sub + " |")
    L.append("")
    L.append("### 3.3 Extends, subfunction to main function")
    L.append("")
    L.append("| Source | Target |")
    L.append("|---|---|")
    for name, subs in FUNCTIONS:
        for sub, rel in subs:
            if rel == "extend":
                L.append("| " + sub + " | " + name + " |")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 4. Totals")
    L.append("")
    inc, ext, assoc = counts()
    nsub = sum(len(s) for _, s in FUNCTIONS)
    L.append("| Item | Count |")
    L.append("|---|---|")
    L.append("| Main functions | " + str(len(FUNCTIONS)) + " |")
    L.append("| Subfunctions | " + str(nsub) + " |")
    L.append("| Bubbles | " + str(len(FUNCTIONS) + nsub) + " |")
    L.append("| Associations | " + str(assoc) + " |")
    L.append("| Includes | " + str(inc) + " |")
    L.append("| Extends | " + str(ext) + " |")
    L.append("")
    L.append("---")
    L.append("")
    L.extend(mermaid())
    L.append("---")
    L.append("")
    L.append("## 6. Open items for the team")
    L.append("")
    L.append("1. **Six main functions.** The weekly-notes rule caps main functions at five including "
             "Login. The updated diagram shows six. Confirm with the PM or merge before the defense.")
    L.append("2. **Manage Payments.** The updated diagram drops it as a main function. Its five "
             "requirements and two canvases stay in the SRS. Decide to drop it, fold it into Manage "
             "Booking, or restore it.")
    L.append("3. **Register Account.** The Customer legend adds it. The SRS has no requirement for "
             "it. Add a requirement or remove the bubble.")
    L.append("4. **Booking subfunction overlap.** View Booking, View Bookings, and View Booking "
             "Request overlap, as do Update Booking and Edit Booking. Confirm the intended split.")
    L.append("5. **Log in to Account.** The Login main function already names this action. The "
             "bubble is kept for fidelity to the uploaded diagram.")
    L.append("")
    return NL.join(L) + NL


def svg_doc(pos, actor_pos, W, H):
    p = []
    p.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (W, H, W, H))
    p.append('<rect width="%d" height="%d" fill="%s"/>' % (W, H, BG))
    p.append('<defs><marker id="arw" markerWidth="9" markerHeight="9" refX="8" refY="3" orient="auto">'
             '<path d="M0,0 L8,3 L0,6" fill="none" stroke="' + STROKE + '"/></marker>'
             '<marker id="arwc" markerWidth="9" markerHeight="9" refX="8" refY="3" orient="auto">'
             '<path d="M0,0 L8,3 L0,6" fill="none" stroke="' + STROKE + '"/></marker></defs>')
    p.append('<text x="40" y="46" fill="' + TEXT + '" font-family="Helvetica,Arial" font-size="17" '
             'font-weight="bold">D2.1 Detailed use case diagram</text>')
    p.append('<text x="40" y="70" fill="' + TEXT + '" font-family="Helvetica,Arial" font-size="11">'
             'Preview. Association lines are coloured by actor so crossing lines can be traced. '
             'The .drawio deliverable is black and white.</text>')
    lx = 40
    for a in ["Customer", "Owner", "Staff"]:
        col = ACTOR_COLOR[a]
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (lx, 96, lx + 26, 96, col))
        p.append('<text x="%d" y="%d" fill="%s" font-family="Helvetica,Arial" font-size="11">%s association</text>'
                 % (lx + 32, 100, TEXT, a))
        lx += 180

    for a, m, fy in assoc_entries():
        ax, ay, aw, ah = actor_pos[a]
        mx, my, mw, mh = pos[m]
        col = ACTOR_COLOR[a]
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.8" marker-end="url(#arwc)"/>'
                 % (ax + aw, ay + ah / 2.0, mx, my + mh * fy, col))

    for name, subs in FUNCTIONS:
        mx, my, mw, mh = pos[name]
        for sub, rel in subs:
            sx, sy, sw, sh = pos[sub]
            if rel == "include":
                x1, y1 = mx + mw, my + mh / 2.0
                x2, y2 = sx, sy + sh / 2.0
                lbl = "Includes"
            else:
                x1, y1 = sx, sy + sh / 2.0
                x2, y2 = mx + mw, my + mh / 2.0
                lbl = "Extends"
            p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.1" '
                     'stroke-dasharray="5,4" marker-end="url(#arw)"/>' % (x1, y1, x2, y2, STROKE))
            lx2 = (x1 + x2) / 2.0
            ly2 = (y1 + y2) / 2.0 - 4
            p.append('<rect x="%d" y="%d" width="%d" height="13" fill="%s"/>' % (lx2 - 26, ly2 - 10, 52, BG))
            p.append('<text x="%d" y="%d" fill="%s" font-family="Helvetica,Arial" font-size="9" '
                     'text-anchor="middle">%s</text>' % (lx2, ly2, TEXT, lbl))

    for name in [f[0] for f in FUNCTIONS] + [s for f in FUNCTIONS for s, r in f[1]]:
        x, y, w, h = pos[name]
        p.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" stroke="%s" stroke-width="1.4"/>'
                 % (x + w / 2.0, y + h / 2.0, w / 2.0, h / 2.0, FILL, STROKE))
        p.append('<text x="%d" y="%d" fill="%s" font-family="Helvetica,Arial" font-size="11" '
                 'text-anchor="middle">%s</text>' % (x + w / 2.0, y + h / 2.0 + 4, TEXT, esc(name)))

    for a, box in actor_pos.items():
        x, y, w, h = box
        c = x + w / 2.0
        col = ACTOR_COLOR[a]
        p.append('<circle cx="%d" cy="%d" r="10" fill="none" stroke="%s" stroke-width="1.8"/>' % (c, y + 10, col))
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.8"/>' % (c, y + 20, c, y + 52, col))
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.8"/>' % (c - 18, y + 32, c + 18, y + 32, col))
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.8"/>' % (c, y + 52, c - 16, y + h, col))
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.8"/>' % (c, y + 52, c + 16, y + h, col))
        p.append('<text x="%d" y="%d" fill="%s" font-family="Helvetica,Arial" font-size="12" '
                 'text-anchor="middle">%s</text>' % (c, y + h + 18, TEXT, a))

    p.append('</svg>')
    return NL.join(p)


def main():
    os.makedirs(OUT_DRAWIO, exist_ok=True)
    os.makedirs(OUT_SVG, exist_ok=True)
    xml, pos, actor_pos, W, H = build()
    dp = os.path.join(OUT_DRAWIO, "D2.1-DetailedUseCaseDiagram.drawio")
    sp = os.path.join(OUT_SVG, "D2.1-DetailedUseCaseDiagram.svg")
    with open(dp, "w", encoding="utf-8", newline="") as f:
        f.write(xml)
    with open(sp, "w", encoding="utf-8", newline="") as f:
        f.write(svg_doc(pos, actor_pos, W, H))
    with open(OUT_MD, "w", encoding="utf-8", newline="") as f:
        f.write(markdown())
    geom = selfcheck_geometry(pos, W, H)
    stru = selfcheck_xml(xml)
    inc, ext, assoc = counts()
    print("D2.1 written")
    print("canvas %dx%d" % (W, H))
    print("bubbles %d" % len(pos))
    print("includes %d extends %d associations %d" % (inc, ext, assoc))
    print("geometry problems %d" % len(geom))
    print("structure problems %d" % len(stru))
    for pr in geom + stru:
        print("PROBLEM %s" % pr)
    print("drawio %s" % dp)
    print("svg %s" % sp)
    print("md %s" % OUT_MD)


if __name__ == "__main__":
    main()
