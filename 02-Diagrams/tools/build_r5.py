"""Build the ten R-5 activity canvases from the Mermaid in R5-Steps-For-Aurora.md."""

import io, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import build_diagrams as bd
from mermaid_flow import parse_mermaid

SRC = os.path.join(os.path.dirname(__file__), "..", "..", "03-SRS", "R5-Steps-For-Aurora.md")
COL_W = 300
ROW_H = 176


def section_meta(text):
    def grab(key):
        m = re.search(r'\*\*' + key + r':\*\*\s*(.+)', text)
        return m.group(1).strip() if m else ""
    return grab("Title"), grab("Precondition"), grab("Postcondition")


def canvas_id(heading, idx):
    m = re.search(r'(R-5\.\d+[a-z]?)', heading)
    return m.group(1) if m else f"R-5.{idx}"


def layer_graph(nodes, edges):
    """Longest-path layering. Back edges are detected by DFS and excluded first,
    so a node always sits below every parent it can be reached from."""
    from collections import deque

    succ = {n: [] for n in nodes}
    for s_, t_, _ in edges:
        if s_ in succ and t_ in succ and t_ not in succ[s_]:
            succ[s_].append(t_)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = {n: WHITE for n in nodes}
    back = set()

    def dfs(u):
        color[u] = GRAY
        for v in list(succ[u]):
            if color[v] == GRAY:
                back.add((u, v))
            elif color[v] == WHITE:
                dfs(v)
        color[u] = BLACK

    for n in nodes:
        if color[n] == WHITE:
            dfs(n)

    dag = [(s_, t_) for s_, t_, _ in edges
           if (s_, t_) not in back and s_ in nodes and t_ in nodes]
    indeg = {n: 0 for n in nodes}
    for s_, t_ in dag:
        indeg[t_] += 1
    layer = {n: 0 for n in nodes}
    q = deque([n for n in nodes if indeg[n] == 0])
    seen = set()
    while q:
        u = q.popleft()
        if u in seen:
            continue
        seen.add(u)
        for s_, t_ in dag:
            if s_ == u:
                if layer[t_] < layer[s_] + 1:
                    layer[t_] = layer[s_] + 1
                indeg[t_] -= 1
                if indeg[t_] == 0:
                    q.append(t_)

    depth = {}
    for n in nodes:
        depth.setdefault(layer[n], []).append(n)
    pos = {}
    for d, ns in depth.items():
        for i, n in enumerate(ns):
            w, h = bd.size_of(nodes[n]["kind"])
            pos[n] = (60 + i * COL_W, 160 + d * ROW_H, w, h)

    # if any edge loops back upward, leave room on the left for its return path
    def has_back_edge():
        for s_, t_, _ in edges:
            if s_ in pos and t_ in pos and pos[t_][1] < pos[s_][1] - 5:
                return True
        return False
    if has_back_edge():
        pos = {k: (v[0] + 80, v[1], v[2], v[3]) for k, v in pos.items()}

    # stretch each bar to span the branches it splits into
    for nid, n in nodes.items():
        if n["kind"] not in ("bar", "merge"):
            continue
        kids = [t for s_, t, _ in edges if s_ == nid and t in pos]
        if not kids:
            continue
        cx = [(pos[k][0] + pos[k][2] / 2) for k in kids]
        left, right = min(cx) - 20, max(cx) + 20
        x, y, w, h = pos[nid]
        center = (left + right) / 2
        for other, (ox, oy, ow, oh) in pos.items():
            if other == nid or abs(oy - y) > 40:
                continue
            if ox + ow < left or ox > right:
                continue
            if ox + ow / 2 < center:
                left = max(left, ox + ow + 14)
            else:
                right = min(right, ox - 14)
        if right - left < 60:
            left, right = x, x + max(w, 60)
        pos[nid] = (left, y, right - left, h)
    return pos


def build():
    text = io.open(SRC, encoding="utf-8").read()
    made = []
    for idx, m in enumerate(re.finditer(r'```mermaid\s*(.*?)```', text, re.S), start=1):
        body = m.group(1)
        before = text[:m.start()]
        heads = list(re.finditer(r'^(#{2,3})\s+(.+)$', before, re.M))
        heading = heads[-1].group(2) if heads else f"Canvas {idx}"
        cid = canvas_id(heading, idx)
        # only the text between the nearest heading and this block
        sec = before[heads[-1].end():] if heads else before
        title, pre, post = section_meta(sec)
        title = title.replace("\\|", "|").replace("\\", "")
        pre = pre.replace("\\|", "|").replace("\\", "")
        post = post.replace("\\|", "|").replace("\\", "")
        if not title:
            title = re.sub(r'^\d+\.?\s*', '', heading).replace("\\|", "|")
        nodes, edges = parse_mermaid(body)
        if not nodes:
            continue
        pos = layer_graph(nodes, edges)
        diag = {
            "file": cid + "-" + re.sub(r'[^A-Za-z0-9]+', '', title.title())[:34],
            "title": title,
            "pre": pre,
            "post": post,
            "nodes": [{"id": k, "kind": v["kind"], "label": v["label"]} for k, v in nodes.items()],
            "edges": edges,
        }
        bd.write_drawio(diag, pos)
        bd.write_svg(diag, pos)
        made.append((cid, title, len(nodes), len(edges)))
    return made


if __name__ == "__main__":
    for cid, title, n, e in build():
        print(f"{cid:9} {title[:52]:52} nodes={n:3} edges={e:3}")
