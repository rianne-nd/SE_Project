"""Build D2.1, the detailed use case diagram, as one .drawio with four pages.

Pages: Combined, Customer, Owner, and Staff.

The approved model, November 16, 2026. Six main functions: Authenticate Access,
Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs.
Login is a subfunction of Authenticate Access, not a main function.

A main function includes a View first. The other subfunctions extend that View.
A subfunction may carry its own subfunctions.

Style. Use case bubbles are white with a black outline. Association lines are black
in the .drawio deliverable and coloured by actor in the .svg preview.
"""

import os
import re
import html

NL = chr(10)
BT = chr(96)
FENCE = BT * 3
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DRAWIO = os.path.normpath(os.path.join(HERE, "..", "SDD", "drawio"))
OUT_SVG = os.path.normpath(os.path.join(HERE, "..", "SDD", "svg"))
OUT_MD = os.path.normpath(os.path.join(HERE, "..", "SDD", "mermaid", "D2.1-DetailedUseCaseDiagram.md"))

FILL = "#ffffff"
STROKE = "#000000"
TEXT = "#000000"
BG = "#ffffff"
ACTOR_COLOR = {"Customer": "#c05a00", "Owner": "#0b7a3b", "Staff": "#6a1fa2"}

X0 = 270
COLW = 280
ROW = 100
NW = 215
NH = 64
TOP = 185
BLOCK_GAP = 75
ACT_X, ACT_W, ACT_H = 30, 40, 80

ACTORS = [
    ("Customer", ["Authenticate Access", "Manage Services", "Manage Booking", "Manage Inquiries", "Manage Account"]),
    ("Owner", ["Authenticate Access", "Manage Services", "Manage Booking", "Manage Inquiries", "Manage Account", "Manage Logs"]),
    ("Staff", ["Authenticate Access", "Manage Services", "Manage Booking", "Manage Inquiries", "Manage Account"]),
]
AMAP = {"Customer": "C", "Owner": "O", "Staff": "S"}


def T(label, rel, *children):
    return {"label": label, "rel": rel, "children": list(children)}


# (main function, subfunction) -> the actors that reach it. Absent means all three.
RESTRICTED = {
    ("Authenticate Access", "Create an Account"): ["Customer"],
    ("Manage Services", "Add Service"): ["Owner", "Staff"],
    ("Manage Services", "Update Service"): ["Owner", "Staff"],
    ("Manage Services", "Remove Service"): ["Owner", "Staff"],
    ("Manage Booking", "Create Booking Request"): ["Customer"],
    ("Manage Booking", "Update Booking Request"): ["Customer"],
    ("Manage Booking", "Cancel Booking Request"): ["Customer"],
    ("Manage Booking", "Approve Booking Request"): ["Owner", "Staff"],
    ("Manage Booking", "Reject Booking Request"): ["Owner", "Staff"],
    ("Manage Booking", "Update Request"): ["Customer"],
    ("Manage Booking", "Cancel Request"): ["Customer"],
    ("Manage Booking", "Update Booking"): ["Owner", "Staff"],
    ("Manage Booking", "Cancel Booking"): ["Owner", "Staff"],
    ("Manage Inquiries", "Create Inquiry"): ["Customer"],
    ("Manage Inquiries", "Respond to Inquiry"): ["Owner", "Staff"],
    ("Manage Inquiries", "Delete Inquiry"): ["Owner", "Staff"],
    ("Manage Account", "Delete Account"): ["Customer"],
    ("Manage Account", "View User Accounts"): ["Owner"],
    ("Manage Account", "Register Staff Account"): ["Owner"],
    ("Manage Account", "Update Staff Details"): ["Owner"],
    ("Manage Account", "Delete Staff Account"): ["Owner"],
    ("Manage Logs", "View Staff Logs"): ["Owner"],
    ("Manage Logs", "Download Staff Logs"): ["Owner"],
}


MODEL = [
    T("Authenticate Access", None,
        T("Login", "include",
            T("Verify Email", "include")),
        T("Forgot Password", "extend",
            T("Verify Email", "include")),
        T("Create an Account", "extend",
            T("Verify Email", "include"))),
    T("Manage Services", None,
        T("View Services", "include",
            T("Add Service", "extend"),
            T("Update Service", "extend"),
            T("Remove Service", "extend"))),
    T("Manage Booking", None,
        T("View Booking Requests", "include",
            T("Create Booking Request", "extend"),
            T("Update Booking Request", "extend"),
            T("Cancel Booking Request", "extend"),
            T("Approve Booking Request", "extend"),
            T("Reject Booking Request", "extend")),
        T("View Bookings", "include",
            T("Update Request", "extend"),
            T("Cancel Request", "extend"),
            T("Update Booking", "extend"),
            T("Cancel Booking", "extend"))),
    T("Manage Inquiries", None,
        T("View Inquiries", "include",
            T("Create Inquiry", "extend"),
            T("Respond to Inquiry", "extend"),
            T("Delete Inquiry", "extend"))),
    T("Manage Account", None,
        T("View Personal Account", "include",
            T("Update Account Details", "extend"),
            T("Delete Account", "extend")),
        T("View User Accounts", "include",
            T("Register Staff Account", "extend"),
            T("Update Staff Details", "extend"),
            T("Delete Staff Account", "extend"))),
    T("Manage Logs", None,
        T("View Staff Logs", "include",
            T("Download Staff Logs", "extend"))),
]


def esc(t):
    return html.escape(t, quote=True)


def code(t):
    return BT + t + BT


def mm(s):
    return s.replace("(", "- ").replace(")", "").replace("  ", " ").strip()


def flatten(spec):
    flat = []
    roots = []

    def walk(n, parent, depth, root_label):
        node = {"id": "n" + str(len(flat)), "label": n["label"], "rel": n["rel"],
                "actors": RESTRICTED.get((root_label, n["label"])),
                "parent": parent, "depth": depth, "children": []}
        flat.append(node)
        if parent is None:
            roots.append(node)
        else:
            parent["children"].append(node)
        for c in n["children"]:
            walk(c, node, depth + 1, root_label)
        return node

    for n in spec:
        walk(n, None, 0, n["label"])
    return roots, flat


def collect(roots):
    out = []

    def walk(n):
        out.append(n)
        for c in n["children"]:
            walk(c)

    for r in roots:
        walk(r)
    return out


def filter_node(n, actor):
    if n["actors"] is not None and actor not in n["actors"]:
        return None
    kids = []
    for c in n["children"]:
        f = filter_node(c, actor)
        if f is not None:
            kids.append(f)
    return {"id": n["id"], "label": n["label"], "rel": n["rel"], "actors": n["actors"],
            "parent": n["parent"], "depth": n["depth"], "children": kids}


def filter_roots(roots, actor):
    mains = dict(ACTORS)[actor]
    out = []
    for r in roots:
        if r["label"] not in mains:
            continue
        f = filter_node(r, actor)
        if f is not None:
            out.append(f)
    return out


def layout(roots):
    pos = {}
    cursor = [TOP]

    def place(node):
        if not node["children"]:
            y = cursor[0]
            cursor[0] += ROW
        else:
            ys = [place(c) for c in node["children"]]
            y = (min(ys) + max(ys)) / 2.0
        pos[node["id"]] = (X0 + node["depth"] * COLW, y, NW, NH)
        return y

    for r in roots:
        place(r)
        cursor[0] += BLOCK_GAP
    return pos


def assoc_list(actor_names, roots):
    by_actor = dict(ACTORS)
    labels = [r["label"] for r in roots]
    cnt = {}
    for a in actor_names:
        for m in by_actor[a]:
            if m in labels:
                cnt[m] = cnt.get(m, 0) + 1
    idx = {}
    out = []
    for a in actor_names:
        for m in by_actor[a]:
            if m not in labels:
                continue
            k = idx.get(m, 0)
            idx[m] = k + 1
            fy = (k + 1.0) / (cnt[m] + 1.0)
            out.append((a, m, fy))
    return out


def vertex(nid, value, style, x, y, w, h):
    return ('<mxCell id="%d" value="%s" style="%s" vertex="1" parent="1">'
            '<mxGeometry x="%d" y="%d" width="%d" height="%d" as="geometry"/></mxCell>'
            % (nid, esc(value), style, int(x), int(y), w, h))


def edge(nid, value, style, src, tgt):
    return ('<mxCell id="%d" value="%s" style="%s" edge="1" parent="1" source="%s" target="%s">'
            '<mxGeometry relative="1" as="geometry"/></mxCell>'
            % (nid, esc(value), style, src, tgt))


def render_page(name, title, roots, actor_names):
    flat = collect(roots)
    pos = layout(roots)
    span = max(y + h for x, y, w, h in pos.values())
    actor_names = [a for a in actor_names if any(r["label"] in dict(ACTORS)[a] for r in roots)]
    if not actor_names:
        actor_names = ["Owner"]
    actor_pos = {}
    top = float(TOP + 10)
    bottom = float(span)
    if len(actor_names) == 1:
        actor_pos[actor_names[0]] = (ACT_X, int((top + bottom) / 2), ACT_W, ACT_H)
    else:
        step = (bottom - top - ACT_H) / float(len(actor_names) - 1)
        for i, a in enumerate(actor_names):
            actor_pos[a] = (ACT_X, int(top + i * step), ACT_W, ACT_H)

    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    nid = [2]
    ids = {}

    def nxt():
        v = nid[0]
        nid[0] += 1
        return v

    for a in actor_names:
        x, y, w, h = actor_pos[a]
        ids[a] = str(nxt())
        style = "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;labelPerimeter=1;"
        cells.append(vertex(int(ids[a]), a, style, x, y, w, h))

    for nd in flat:
        x, y, w, h = pos[nd["id"]]
        ids[nd["id"]] = str(nxt())
        cells.append(vertex(int(ids[nd["id"]]), nd["label"], "ellipse;whiteSpace=wrap;html=1;", x, y, w, h))

    for a, m, fy in assoc_list(actor_names, roots):
        tgt = [r["id"] for r in roots if r["label"] == m][0]
        style = ("endArrow=open;endFill=1;endSize=12;html=1;rounded=0;"
                 "exitX=1;exitY=0.5;exitDx=0;exitDy=0;"
                 "entryX=0;entryY=%.3f;entryDx=0;entryDy=0;" % fy)
        cells.append(edge(nxt(), "", style, ids[a], ids[tgt]))

    inc_i = {}
    ext_i = {}
    for nd in flat:
        for c in nd["children"]:
            if c["rel"] == "include":
                k = inc_i.get(nd["id"], 0)
                inc_i[nd["id"]] = k + 1
                fy = min(0.85, 0.25 + k * 0.16)
                style = ("endArrow=open;endSize=12;dashed=1;html=1;rounded=0;"
                         "exitX=1;exitY=%.3f;exitDx=0;exitDy=0;"
                         "entryX=0;entryY=0.5;entryDx=0;entryDy=0;" % fy)
                cells.append(edge(nxt(), "Includes", style, ids[nd["id"]], ids[c["id"]]))
            else:
                k = ext_i.get(nd["id"], 0)
                ext_i[nd["id"]] = k + 1
                fy = min(0.85, 0.3 + k * 0.16)
                style = ("endArrow=open;endSize=12;dashed=1;html=1;rounded=0;"
                         "exitX=0;exitY=0.5;exitDx=0;exitDy=0;"
                         "entryX=1;entryY=%.3f;entryDx=0;entryDy=0;" % fy)
                cells.append(edge(nxt(), "Extends", style, ids[c["id"]], ids[nd["id"]]))

    t1 = ('<mxCell id="t1" value="%s" style="text;html=1;fontSize=16;fontStyle=1;fontColor=%s;align=left;" '
          'vertex="1" parent="1"><mxGeometry x="40" y="30" width="1500" height="34" as="geometry"/></mxCell>'
          % (esc(title), TEXT))
    t2 = ('<mxCell id="t2" value="A main function includes a View first. The other subfunctions extend that View. '
          'Subfunctions may carry their own subfunctions." '
          'style="text;html=1;fontSize=11;fontColor=%s;align=left;" '
          'vertex="1" parent="1"><mxGeometry x="40" y="60" width="1500" height="24" as="geometry"/></mxCell>'
          % TEXT)
    cells.extend([t1, t2])

    right = max(x + w for x, y, w, h in pos.values())
    maxdepth = max(nd["depth"] for nd in flat)
    Wp = int(max(right, X0 + maxdepth * COLW + NW) + 170)
    Hp = int(span + 250)
    return {"name": name, "title": title, "cells": cells, "pos": pos, "actor_pos": actor_pos,
            "W": Wp, "H": Hp, "roots": roots, "flat": flat, "actors": actor_names}


def mxfile(pages):
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<mxfile host="app.diagrams.net">']
    for pg in pages:
        out.append('  <diagram name="%s" id="%s">' % (esc(pg["name"]), esc(pg["name"])))
        out.append('    <mxGraphModel dx="1600" dy="1200" grid="0" gridSize="10" guides="1" tooltips="1" '
                   'connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="%d" pageHeight="%d" '
                   'background="%s" math="0" shadow="0">' % (pg["W"], pg["H"], BG))
        out.append('      <root>')
        out.append(NL.join('        ' + c for c in pg["cells"]))
        out.append('      </root>')
        out.append('    </mxGraphModel>')
        out.append('  </diagram>')
    out.append('</mxfile>')
    return NL.join(out) + NL


def selfcheck_geometry(pg):
    problems = []
    boxes = sorted((nd["id"], pg["pos"][nd["id"]]) for nd in pg["flat"])
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            n1, (x1, y1, w1, h1) = boxes[i]
            n2, (x2, y2, w2, h2) = boxes[j]
            if x1 < x2 + w2 and x2 < x1 + w1 and y1 < y2 + h2 and y2 < y1 + h1:
                problems.append(pg["name"] + ": overlap " + n1 + " / " + n2)
    for nd in pg["flat"]:
        x, y, w, h = pg["pos"][nd["id"]]
        if x < 0 or y < 0 or x + w > pg["W"] or y + h > pg["H"]:
            problems.append(pg["name"] + ": outside canvas " + nd["label"])
    return problems


def selfcheck_page(pg):
    problems = []
    xml = NL.join(pg["cells"])
    ids = re.findall(r'<mxCell id="([^"]+)"', xml)
    if len(ids) != len(set(ids)):
        problems.append(pg["name"] + ": duplicate cell ids")
    if "0" not in ids:
        problems.append(pg["name"] + ": missing root cell 0")
    if "1" not in ids:
        problems.append(pg["name"] + ": missing root cell 1")
    known = set(ids)
    for m in re.finditer(r'source="([^"]+)"', xml):
        if m.group(1) not in known:
            problems.append(pg["name"] + ": edge source not found")
    for m in re.finditer(r'target="([^"]+)"', xml):
        if m.group(1) not in known:
            problems.append(pg["name"] + ": edge target not found")
    return problems


def counts(pg):
    inc = sum(1 for nd in pg["flat"] for c in nd["children"] if c["rel"] == "include")
    ext = sum(1 for nd in pg["flat"] for c in nd["children"] if c["rel"] == "extend")
    assoc = len(assoc_list(pg["actors"], pg["roots"]))
    return inc, ext, assoc


def svg_doc(pg):
    pos = pg["pos"]
    actor_pos = pg["actor_pos"]
    Wp, Hp = pg["W"], pg["H"]
    p = []
    p.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (Wp, Hp, Wp, Hp))
    p.append('<rect width="%d" height="%d" fill="%s"/>' % (Wp, Hp, BG))
    p.append('<defs><marker id="arw" markerWidth="9" markerHeight="9" refX="8" refY="3" orient="auto">'
             '<path d="M0,0 L8,3 L0,6" fill="none" stroke="' + STROKE + '"/></marker></defs>')
    p.append('<text x="40" y="46" fill="' + TEXT + '" font-family="Helvetica,Arial" font-size="17" '
             'font-weight="bold">' + esc(pg["title"]) + '</text>')
    p.append('<text x="40" y="70" fill="' + TEXT + '" font-family="Helvetica,Arial" font-size="11">'
             'Preview. Association lines are coloured by actor. The .drawio deliverable is black and white.</text>')
    lx = 40
    for a in pg["actors"]:
        col = ACTOR_COLOR[a]
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (lx, 96, lx + 26, 96, col))
        p.append('<text x="%d" y="%d" fill="%s" font-family="Helvetica,Arial" font-size="11">%s association</text>'
                 % (lx + 32, 100, TEXT, a))
        lx += 180

    for a, m, fy in assoc_list(pg["actors"], pg["roots"]):
        ax, ay, aw, ah = actor_pos[a]
        tgt = [r for r in pg["roots"] if r["label"] == m][0]
        mx, my, mw, mh = pos[tgt["id"]]
        p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.8" marker-end="url(#arw)"/>'
                 % (ax + aw, ay + ah / 2.0, mx, my + mh * fy, ACTOR_COLOR[a]))

    for nd in pg["flat"]:
        for c in nd["children"]:
            bx, by, bw, bh = pos[nd["id"]]
            cx, cy, cw, ch = pos[c["id"]]
            if c["rel"] == "include":
                ax1, ay1, ax2, ay2, lbl = bx + bw, by + bh / 2.0, cx, cy + ch / 2.0, "Includes"
            else:
                ax1, ay1, ax2, ay2, lbl = cx, cy + ch / 2.0, bx + bw, by + bh / 2.0, "Extends"
            p.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.1" '
                     'stroke-dasharray="5,4" marker-end="url(#arw)"/>' % (ax1, ay1, ax2, ay2, STROKE))
            mx2 = (ax1 + ax2) / 2.0
            my2 = (ay1 + ay2) / 2.0 - 4
            p.append('<rect x="%d" y="%d" width="%d" height="13" fill="%s"/>' % (mx2 - 26, my2 - 10, 52, BG))
            p.append('<text x="%d" y="%d" fill="%s" font-family="Helvetica,Arial" font-size="9" '
                     'text-anchor="middle">%s</text>' % (mx2, my2, TEXT, lbl))

    for nd in pg["flat"]:
        x, y, w, h = pos[nd["id"]]
        p.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" stroke="%s" stroke-width="1.4"/>'
                 % (x + w / 2.0, y + h / 2.0, w / 2.0, h / 2.0, FILL, STROKE))
        p.append('<text x="%d" y="%d" fill="%s" font-family="Helvetica,Arial" font-size="10" '
                 'text-anchor="middle">%s</text>' % (x + w / 2.0, y + h / 2.0 + 4, TEXT, esc(nd["label"])))

    for a in pg["actors"]:
        x, y, w, h = actor_pos[a]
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


def tree_lines(nodes, depth=0):
    L = []
    for n in nodes:
        rel = "" if n["rel"] is None else " (" + n["rel"] + ")"
        act = "" if n["actors"] is None else "  [" + ", ".join(n["actors"]) + "]"
        L.append("  " * depth + "- " + n["label"] + rel + act)
        L.extend(tree_lines(n["children"], depth + 1))
    return L


def edge_rows(nodes):
    rows = []
    for n in nodes:
        for c in n["children"]:
            if c["rel"] == "include":
                rows.append((n["label"], c["label"], "Includes"))
            else:
                rows.append((c["label"], n["label"], "Extends"))
        rows.extend(edge_rows(n["children"]))
    return rows


def mermaid_section(pg, heading):
    L = []
    assoc = assoc_list(pg["actors"], pg["roots"])
    L.append("### " + heading)
    L.append("")
    L.append(FENCE + "mermaid")
    L.append("flowchart LR")
    for a in pg["actors"]:
        L.append("    " + AMAP[a] + "([" + a + "])")
    mid = {}
    for i, r in enumerate(pg["roots"]):
        mid[r["label"]] = "M" + str(i)
        L.append("    M" + str(i) + "([" + mm(r["label"]) + "])")
    for a, m, fy in assoc:
        L.append("    " + AMAP[a] + " --- " + mid[m])
    L.append(FENCE)
    L.append("")
    for r in pg["roots"]:
        sub = collect([r])
        nid = {}
        for i, n in enumerate(sub):
            nid[n["id"]] = "N" + str(i)
        L.append("**" + r["label"] + "**")
        L.append("")
        L.append(FENCE + "mermaid")
        L.append("flowchart LR")
        for a in pg["actors"]:
            if any(am == r["label"] for ap, am, afy in assoc if ap == a):
                L.append("    " + AMAP[a] + "([" + a + "])")
        for n in sub:
            L.append("    " + nid[n["id"]] + "([" + mm(n["label"]) + "])")
        for a, m, fy in assoc:
            if m == r["label"]:
                L.append("    " + AMAP[a] + " --- " + nid[r["id"]])
        for n in sub:
            for c in n["children"]:
                if c["rel"] == "include":
                    L.append("    " + nid[n["id"]] + " -.->|Includes| " + nid[c["id"]])
                else:
                    L.append("    " + nid[c["id"]] + " -.->|Extends| " + nid[n["id"]])
        L.append(FENCE)
        L.append("")
    return L


def md_for_page(pg, level):
    L = []
    inc, ext, assoc = counts(pg)
    h = "##" if level == 2 else "###"
    L.append(h + " Actors")
    L.append("")
    L.append("| Actor | Main functions reached |")
    L.append("|---|---|")
    for a in pg["actors"]:
        L.append("| " + a + " | " + ", ".join(m for m in dict(ACTORS)[a] if m in [r["label"] for r in pg["roots"]]) + " |")
    L.append("")
    L.append(h + " Structure")
    L.append("")
    L.append("A main function includes a View first. The other subfunctions extend that View. Indentation is depth. "
             "A bracketed actor means only those actors reach that subfunction.")
    L.append("")
    for line in tree_lines(pg["roots"]):
        L.append(line)
    L.append("")
    L.append(h + " Connector table")
    L.append("")
    L.append("| Source | Target | Type |")
    L.append("|---|---|---|")
    for a, m, fy in assoc_list(pg["actors"], pg["roots"]):
        L.append("| " + a + " | " + m + " | Association |")
    for s, t, kind in edge_rows(pg["roots"]):
        L.append("| " + s + " | " + t + " | " + kind + " |")
    L.append("")
    L.append(h + " Totals")
    L.append("")
    L.append("| Item | Count |")
    L.append("|---|---|")
    L.append("| Main functions | " + str(len(pg["roots"])) + " |")
    L.append("| Bubbles | " + str(len(pg["flat"])) + " |")
    L.append("| Associations | " + str(assoc) + " |")
    L.append("| Includes | " + str(inc) + " |")
    L.append("| Extends | " + str(ext) + " |")
    L.append("")
    L.extend(mermaid_section(pg, "Mermaid"))
    return L


def markdown(pages):
    L = []
    L.append("# D2.1 Detailed use case diagram")
    L.append("")
    L.append("**What this file is.** The written transcription of " + code("drawio/D2.1-DetailedUseCaseDiagram.drawio") +
             ", which carries four pages: Combined, Customer, Owner, and Staff. Every bubble, every connector, "
             "and the same diagrams as Mermaid.")
    L.append("")
    L.append("**How to regenerate.** Run " + code("python 02-Diagrams/tools/build_d21.py") + ". It writes the "
             ".drawio, one .svg preview per page, and this file from one spec.")
    L.append("")
    L.append("**The nesting rule.** A main function includes a View first. The other subfunctions extend that "
             "View, not the main function. A subfunction may carry its own subfunctions.")
    L.append("")
    L.append("**Style.** White fill, black outline, black text, plain stick-figure actors. In the " + code(".svg") +
             " previews the association lines are coloured by actor. The " + code(".drawio") + " deliverable is black and white.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## The approved model, November 16, 2026")
    L.append("")
    L.append("**Six main functions.** Authenticate Access, Manage Services, Manage Booking, Manage Inquiries, "
             "Manage Account, and Manage Logs. **Login is a subfunction of Authenticate Access**, not a main function.")
    L.append("")
    L.append("**Requests against Bookings.** A Customer creates a Booking Request. Staff verify provider "
             "availability and confirm it into a Booking. The Activity and Sequence diagrams must show Pending "
             "before Confirmed.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## The team decisions")
    L.append("")
    L.append("**The main function count is six.** The max-5 rule in the class notes belongs to Activity Diagrams. "
             "Login and registration are combined under Authenticate Access, so six mains are used and no seventh "
             "is added. Keep this justification ready in case the professor applies the rule to use case diagrams.")
    L.append("")
    L.append("**The password term is Forgot Password**, standardized across all three actors. The Customer approved "
             "PNG still reads Reset Password and needs a re-export.")
    L.append("")
    L.append("**Authenticate User is renamed Verify Email.** The arrows are unchanged. This removes the backwards "
             "logic, matches the one-time passcode flow, and matches the professor's class example.")
    L.append("")
    L.append("**Deleting an account deletes the user and the personal data but keeps the logs**, and the logs are "
             "anonymized so a row reads User #123 and not a real name. Data Privacy action item.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 1. The Combined page")
    L.append("")
    L.append("All six main functions and all three actors on one canvas.")
    L.append("")
    L.extend(md_for_page(pages[0], 3))
    for i, pg in enumerate(pages[1:], 2):
        L.append("---")
        L.append("")
        L.append("## " + str(i) + ". The " + pg["name"] + " page")
        L.append("")
        L.append("Only the main functions and subfunctions reachable by this actor.")
        L.append("")
        L.extend(md_for_page(pg, 3))
    L.append("---")
    L.append("")
    L.append("## Open items")
    L.append("")
    L.append("1. **The Customer detailed PNG reads Reset Password**, against the Forgot Password standard. Re-export it.")
    L.append("2. **The Customer detailed PNG reads View Booking Request (singular).** This diagram uses the plural "
             "on all pages for consistency with Owner and Staff.")
    L.append("3. **Update Request and Cancel Request** sit close to Update Booking Request and Cancel Booking Request. "
             "Confirm the intended names.")
    L.append("4. **One combined page against three per-actor pages.** The class rule asks for one combined detailed "
             "use case diagram. Present the four pages as one D2.1 with captioned sub-figures.")
    L.append("5. **The approved PNGs have no editable drawio source.** This generated set is that source and should "
             "be checked against the PNGs before the defense.")
    L.append("")
    return NL.join(L) + NL


def main():
    os.makedirs(OUT_DRAWIO, exist_ok=True)
    os.makedirs(OUT_SVG, exist_ok=True)
    roots, flat = flatten(MODEL)
    all_actors = [x for x, y in ACTORS]
    pages = [render_page("Combined", "D2.1 Detailed use case diagram, Combined", roots, all_actors)]
    for a in all_actors:
        pages.append(render_page(a, "D2.1 Detailed use case diagram, " + a, filter_roots(roots, a), [a]))

    dp = os.path.join(OUT_DRAWIO, "D2.1-DetailedUseCaseDiagram.drawio")
    with open(dp, "w", encoding="utf-8", newline="") as f:
        f.write(mxfile(pages))
    svgs = []
    for pg in pages:
        sp = os.path.join(OUT_SVG, "D2.1-DetailedUseCaseDiagram-" + pg["name"] + ".svg")
        with open(sp, "w", encoding="utf-8", newline="") as f:
            f.write(svg_doc(pg))
        svgs.append(sp)
    with open(OUT_MD, "w", encoding="utf-8", newline="") as f:
        f.write(markdown(pages))

    problems = []
    for pg in pages:
        problems.extend(selfcheck_geometry(pg))
        problems.extend(selfcheck_page(pg))
    for pg in pages:
        inc, ext, assoc = counts(pg)
        print("%s: %dx%d bubbles %d includes %d extends %d assoc %d"
              % (pg["name"], pg["W"], pg["H"], len(pg["flat"]), inc, ext, assoc))
    print("pages %d problems %d" % (len(pages), len(problems)))
    for pr in problems:
        print("PROBLEM %s" % pr)
    print("drawio %s" % dp)
    for s in svgs:
        print("svg %s" % s)
    print("md %s" % OUT_MD)


if __name__ == "__main__":
    main()
