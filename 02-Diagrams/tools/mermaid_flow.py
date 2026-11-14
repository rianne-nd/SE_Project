"""Parse the Mermaid flowcharts in R5-Steps-For-Aurora.md into graph data."""

import re

NODE_PATTERNS = [
    (re.compile(r'^([A-Za-z0-9_]+)\(\[(.*?)\]\)$'), "start_end"),
    (re.compile(r'^([A-Za-z0-9_]+)\((.*?)\)$'), "start_end"),
    (re.compile(r'^([A-Za-z0-9_]+)\{(.*?)\}$'), "decision"),
    (re.compile(r'^([A-Za-z0-9_]+)\[(.*?)\]$'), "action"),
]


QUESTION_STARTS = ("is ", "are ", "did ", "does ", "do ", "can ", "has ", "have ",
                   "was ", "were ", "will ", "which ", "what ", "who ", "when ",
                   "should ", "would ", "could ", "must ")


def looks_like_question(label):
    t = label.strip().lower()
    if t.endswith("?"):
        return True
    return t.startswith(QUESTION_STARTS)


def detect_kind(label, node_id):
    t = label.strip().lower()
    if t.startswith("start") or node_id.upper() == "S":
        if "end" in t and "start" not in t:
            return "end"
        return "start"
    if t.startswith("end"):
        return "end"
    if "bar" in t or "join" in t or "fork" in t:
        return "bar"
    if looks_like_question(label):
        return "decision"
    return "action"


def parse_mermaid(text):
    nodes, edges = {}, []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("flowchart") or line.startswith("graph"):
            continue
        if line.startswith("subgraph") or line == "end" or line.startswith("%%"):
            continue
        # split on arrows, keeping labels
        parts = re.split(r'\s*-->\s*', line)
        if len(parts) < 2:
            # a bare node definition
            nid, kind, label = parse_node(parts[0])
            if nid:
                nodes.setdefault(nid, {"id": nid, "label": label, "kind": kind})
            continue
        chain = []
        for i, seg in enumerate(parts):
            seg = seg.strip()
            lbl = None
            m = re.match(r'^\|(.*?)\|\s*(.*)$', seg)
            if m:
                lbl = m.group(1).strip()
                seg = m.group(2).strip()
            nid, kind, label = parse_node(seg)
            if not nid:
                continue
            nodes.setdefault(nid, {"id": nid, "label": label, "kind": kind})
            chain.append((nid, lbl))
        for i in range(len(chain) - 1):
            src = chain[i][0]
            tgt = chain[i + 1][0]
            lbl = chain[i + 1][1]
            if src != tgt:
                edges.append((src, tgt, lbl))
    # second pass, clean labels and kinds
    for n in nodes.values():
        parsed = n["kind"]
        if parsed == "decision":
            n["kind"] = "decision"
        else:
            n["kind"] = detect_kind(n["label"], n["id"])
        if n["kind"] == "start":
            n["label"] = "Start"
        elif n["kind"] == "end":
            n["label"] = "End"
        elif n["kind"] == "bar":
            n["label"] = ""
    return nodes, edges


def parse_node(seg):
    seg = seg.strip().rstrip(';')
    for pat, kind in NODE_PATTERNS:
        m = pat.match(seg)
        if m:
            nid = m.group(1)
            label = m.group(2).strip().strip('"')
            return nid, kind, label
    if re.match(r'^[A-Za-z0-9_]+$', seg):
        return seg, "action", seg
    return None, None, None
