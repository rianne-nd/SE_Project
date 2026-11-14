"""Build D2.1, the detailed use case diagram, as .drawio and .svg.

One combined diagram. Main functions plus subfunctions.
Includes run from the main function to the subfunction.
Extends run from the subfunction back to the main function.
Style is the plain drawio default used in the class example:
white fill, black outline, black text, plain stick-figure actors.
"""

import os
import html

NL = chr(10)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DRAWIO = os.path.normpath(os.path.join(HERE, "..", "drawio"))
OUT_SVG = os.path.normpath(os.path.join(HERE, "..", "svg"))

FILL = "#ffffff"
STROKE = "#000000"
TEXT = "#000000"
BG = "#ffffff"

MAIN_X, MAIN_W, MAIN_H = 220, 190, 70
SUB_X0, SUB_W, SUB_H = 470, 180, 70
COL_STEP = SUB_W + 30
ROW_STEP = SUB_H + 30
COLS = 3
TOP = 150
BLOCK_GAP = 80
ACT_X, ACT_W, ACT_H = 40, 40, 80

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


def esc(t):
    return html.escape(t, quote=True)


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


def vertex(nid, value, style, x, y, w, h):
    return ('<mxCell id="%d" value="%s" style="%s" vertex="1" parent="1">'
            '<mxGeometry x="%d" y="%d" width="%d" height="%d" as="geometry"/></mxCell>'
            % (nid, esc(value), style, x, y, w, h))


def edge(nid, value, style, src, tgt):
    return ('<mxCell id="%d" value="%s" style="%s" edge="1" parent="1" source="%s" target="%s">'
            '<mxGeometry relative="1" as="geometry"/></mxCell>'
            % (nid, esc(value), style, src, tgt))


def canvas(pos, actor_pos, bottom):
    right = max(x + w for x, y, w, h in pos.values())
    width = max(right, SUB_X0 + COLS * COL_STEP) + 130
    height = bottom + 280
    return int(width), int(height)


def build():
    pos, actor_pos, bottom = layout()
    W, H = canvas(pos, actor_pos, bottom)
    cells = []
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

    # association lines, actor to main function
    cnt = {}
    for a, mains in ACTORS:
        for m in mains:
            cnt[m] = cnt.get(m, 0) + 1
    idx = {}
    for a, mains in ACTORS:
        for m in mains:
            k = idx.get(m, 0)
            idx[m] = k + 1
            fy = (k + 1.0) / (cnt[m] + 1.0)
            style = ("endArrow=open;endFill=1;endSize=12;html=1;rounded=0;"
                     "exitX=1;exitY=0.5;exitDx=0;exitDy=0;"
                     "entryX=0;entryY=%.3f;entryDx=0;entryDy=0;" % fy)
            cells.append(edge(nxt(), "", style, ids[a], ids[m]))

    # include and extend lines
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
             'style="text;html=1;fontSize=16;fontStyle=1;fontColor=%s;align=left;" '
             'vertex="1" parent="1"><mxGeometry x="40" y="30" width="1100" height="34" '
             'as="geometry"/></mxCell>' % TEXT)
    note = ('<mxCell id="t2" value="Draft for approval. The SRS use case diagram R-3 is unchanged and '
            'still shows five functions with Customer and Admin." '
            'style="text;html=1;fontSize=11;fontColor=%s;align=left;" '
            'vertex="1" parent="1"><mxGeometry x="40" y="60" width="1100" height="24" '
            'as="geometry"/></mxCell>' % TEXT)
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


def svg_doc(pos, actor_pos, W, H):
    p = []
    p.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (W, H, W, H))
    p.append('<rect width="%d" height="%d" fill="%s"/>' % (W, H, BG))
    p.append('<defs><marker id="arw" markerWidth="9" markerHeight="9" refX="8" refY="3" orient="auto">'
             '<path d="M0,0 L8,3 L0,6" fill="none" stroke="%s"/></marker></defs>' % STROKE)
    p.append('<text x="40" y="46" fill="%s" font-family="Helvetica,Arial" font-size="17" font-weight="bold">'
             'D2.1 Detailed use case diagram</text>' % TEXT)
    p.append('<text x="40" y="70" fill="%s" font-family="Helvetica,Arial" font-size="11">'
             'Six main functions, three actors. Includes run main to subfunction, extends run subfunction to main.</text>' % TEXT)

    def cx(box):
        return box[0] + box[2] / 2.0

    def cy(box):
        return box[1] + box[3] / 2.0

    # association lines
    for a, mains in ACTORS:
        ax, ay, aw, ah = actor_pos[a]
        for m in mains:
            mx, my, mw, mh = pos[m]
            p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.2" '
                     'marker-end="url(#arw)"/>' % (ax + aw, ay + ah / 2.0, mx, my + mh / 2.0, STROKE))

    # include and extend lines with labels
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
            lx = (x1 + x2) / 2.0
            ly = (y1 + y2) / 2.0 - 4
            p.append('<rect x="%d" y="%d" width="%d" height="13" fill="%s"/>' % (lx - 26, ly - 10, 52, BG))
            p.append('<text x="%d" y="%d" fill="%s" font-family="Helvetica,Arial" font-size="9" '
                     'text-anchor="middle">%s</text>' % (lx, ly, TEXT, lbl))

    # ellipses
    for name in [f[0] for f in FUNCTIONS] + [s for f in FUNCTIONS for s, r in f[1]]:
        x, y, w, h = pos[name]
        p.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" stroke="%s" stroke-width="1.4"/>'
                 % (x + w / 2.0, y + h / 2.0, w / 2.0, h / 2.0, FILL, STROKE))
        p.append('<text x="%d" y="%d" fill="%s" font-family="Helvetica,Arial" font-size="11" '
                 'text-anchor="middle">%s</text>' % (x + w / 2.0, y + h / 2.0 + 4, TEXT, esc(name)))

    # actors
    for a, box in actor_pos.items():
        x, y, w, h = box
        c = x + w / 2.0
        p.append('<circle cx="%d" cy="%d" r="10" fill="none" stroke="%s" stroke-width="1.6"/>' % (c, y + 10, STROKE))
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.6"/>' % (c, y + 20, c, y + 52, STROKE))
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.6"/>' % (c - 18, y + 32, c + 18, y + 32, STROKE))
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.6"/>' % (c, y + 52, c - 16, y + h, STROKE))
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.6"/>' % (c, y + 52, c + 16, y + h, STROKE))
        p.append('<text x="%d" y="%d" fill="%s" font-family="Helvetica,Arial" font-size="12" '
                 'text-anchor="middle">%s</text>' % (c, y + h + 18, TEXT, a))

    p.append('</svg>')
    return NL.join(p)


def markdown():
    L = []
    L.append("# D2.1 Detailed use case diagram")
    L.append("")
    L.append("**What this file is.** The written transcription of "
             "`drawio/D2.1-DetailedUseCaseDiagram.drawio`, the one combined detailed use case "
             "diagram for the SDD. It lists every bubble and every connector, so the diagram can be "
             "diffed, searched, and defended without opening draw.io.")
    L.append("")
    L.append("**How to regenerate.** Run `python 02-Diagrams/tools/build_d21.py`. It writes the "
             ".drawio, the .svg preview, and this file from one spec, so they cannot drift apart.")
    L.append("")
    L.append("**Style.** Plain drawio default, taken from the class example. White fill, black "
             "outline, black text, plain stick-figure actors. The pale-yellow and red theme stays "
             "on the R-5 activity diagrams.")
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
        L.append("| %s | %s |" % (a, ", ".join(mains)))
    L.append("")
    L.append("Admin is retired. The split restores the three user classes in "
             "`03-SRS/SRS.md` section 2.2.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 2. Main functions and subfunctions")
    L.append("")
    L.append("| Main function | Subfunction | Relationship |")
    L.append("|---|---|---|")
    for name, subs in FUNCTIONS:
        for sub, rel in subs:
            L.append("| %s | %s | %s |" % (name, sub, rel.capitalize()))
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
            L.append("| %s | %s |" % (a, m))
    L.append("")
    L.append("### 3.2 Includes, main function to subfunction")
    L.append("")
    L.append("| Source | Target |")
    L.append("|---|---|")
    for name, subs in FUNCTIONS:
        for sub, rel in subs:
            if rel == "include":
                L.append("| %s | %s |" % (name, sub))
    L.append("")
    L.append("### 3.3 Extends, subfunction to main function")
    L.append("")
    L.append("| Source | Target |")
    L.append("|---|---|")
    for name, subs in FUNCTIONS:
        for sub, rel in subs:
            if rel == "extend":
                L.append("| %s | %s |" % (sub, name))
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 4. Totals")
    L.append("")
    inc, ext, assoc = counts()
    nsub = sum(len(s) for _, s in FUNCTIONS)
    L.append("| Item | Count |")
    L.append("|---|---|")
    L.append("| Main functions | %d |" % len(FUNCTIONS))
    L.append("| Subfunctions | %d |" % nsub)
    L.append("| Bubbles | %d |" % (len(FUNCTIONS) + nsub))
    L.append("| Associations | %d |" % assoc)
    L.append("| Includes | %d |" % inc)
    L.append("| Extends | %d |" % ext)
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 5. Open items for the team")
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


def selfcheck(pos, W, H):
    problems = []
    boxes = sorted(pos.items())
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            n1, (x1, y1, w1, h1) = boxes[i]
            n2, (x2, y2, w2, h2) = boxes[j]
            if x1 < x2 + w2 and x2 < x1 + w1 and y1 < y2 + h2 and y2 < y1 + h1:
                problems.append("overlap %s / %s" % (n1, n2))
    for n, (x, y, w, h) in pos.items():
        if x < 0 or y < 0 or x + w > W or y + h > H:
            problems.append("outside canvas %s" % n)
    return problems


def counts():
    inc = sum(1 for _, subs in FUNCTIONS for _, r in subs if r == "include")
    ext = sum(1 for _, subs in FUNCTIONS for _, r in subs if r == "extend")
    assoc = sum(len(m) for _, m in ACTORS)
    return inc, ext, assoc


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
    mdp = os.path.normpath(os.path.join(HERE, "..", "D2.1-DetailedUseCaseDiagram.md"))
    with open(mdp, "w", encoding="utf-8", newline="") as f:
        f.write(markdown())
    problems = selfcheck(pos, W, H)
    inc, ext, assoc = counts()
    print("D2.1 written")
    print("canvas %dx%d" % (W, H))
    print("bubbles %d" % len(pos))
    print("includes %d extends %d associations %d" % (inc, ext, assoc))
    print("overlaps %d" % len(problems))
    for pr in problems:
        print("PROBLEM %s" % pr)
    print("drawio %s" % dp)
    print("svg %s" % sp)
    print("md %s" % mdp)


if __name__ == "__main__":
    main()
