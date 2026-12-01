#!/usr/bin/env python3
"""
Build an interactive, zero-dependency network graph view (views/index.html)
directly from core/, visits/, and cited FLAT.md findings.

Layout is a d3-force-style simulation (cooling alpha, damped velocities,
degree-normalised soft springs, distance-capped repulsion), so it eases into
place and stays loose when dragged. Labels sit in a screen-space layer and are
placed greedily by priority without overlapping, so zooming in reveals more
of them and hovering lifts a node's neighbourhood. Tests, Sparks and Visits
start hidden.

Run: python tools/build_view.py
"""
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CORE = REPO / "core"
VISITS = REPO / "visits"
FLAT = REPO / "library" / "synthesis" / "FLAT.md"
OUT = REPO / "views" / "index.html"

CLAIM_ID_RE = re.compile(r"\{#([RTK]\d{4})\}")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+?\.md)\)")
CODE_PATH_RE = re.compile(r"`([A-Za-z0-9_./-]+\.md)`")


def clean_title(text: str) -> str:
    return re.sub(r"[`*]+", "", text).strip()


def prettify_stem(stem: str) -> str:
    m = re.match(r"^(\d{4}-\d{2}-\d{2})-(.+)$", stem)
    if m:
        parts = m.group(2).split("-")
        who = parts[0]
        rest = " ".join(parts[1:])
        return f"{who}: {rest}" if rest else who
    return stem.replace("-", " ")


def parse_md(path: Path, kind: str) -> dict:
    raw = path.read_text(encoding="utf-8", errors="replace").strip()
    meta = ""
    rest = raw
    if rest.startswith("idea-source:"):
        meta, _, rest = rest.partition("\n")
        meta = meta.replace("idea-source:", "").strip()
        rest = rest.lstrip()
    title_m = re.search(r"^#\s+(.+)$", rest, re.M)
    title = clean_title(title_m.group(1)) if title_m else prettify_stem(path.stem)
    body = re.sub(r"^#\s+.+\n+", "", rest, count=1).strip()
    if kind == "shape":
        body = body.split("\n---\n", 1)[0].strip()
    core_lines = [
        ln.strip() for ln in body.splitlines()
        if ln.strip() and not ln.strip().startswith("#") and not ln.strip().startswith("**Everyday example:")
    ]
    return {
        "id": f"{kind}:{path.stem}",
        "stem": path.stem,
        "kind": kind,
        "path": path.relative_to(REPO).as_posix(),
        "title": title,
        "meta": meta,
        "body": body,
        "raw": raw,
        "lineCount": len(core_lines),
    }


def load_dir(folder: Path, kind: str) -> list[dict]:
    if not folder.exists():
        return []
    return [
        parse_md(p, kind)
        for p in sorted(folder.glob("*.md"))
        if p.name.lower() != "readme.md"
    ]


def extract_open_edges() -> list[dict]:
    idx = CORE / "INDEX.md"
    if not idx.exists():
        return []
    txt = idx.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"^## Open attachment points.*?\n(.*?)(?=^## |\Z)", txt, re.M | re.S)
    if not m:
        return []
    out = []
    for i, ln in enumerate(m.group(1).splitlines(), 1):
        mm = re.match(r"^\d+\.\s+\*\*(.+?):\*\*\s*(.+)$", ln.strip())
        if mm:
            title = clean_title(mm.group(1))
            slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
            out.append({
                "id": f"edge:{slug or i}",
                "stem": slug or str(i),
                "kind": "edge",
                "path": "core/INDEX.md",
                "title": title,
                "meta": "Open attachment point (future shape)",
                "body": mm.group(2).strip(),
                "raw": ln.strip(),
                "lineCount": 1,
            })
    return out


def load_flat_lookup(needed_ids: set[str]) -> dict[str, dict]:
    if not needed_ids or not FLAT.exists():
        return {}
    found = {}
    for ln_no, line in enumerate(FLAT.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if "{#" not in line:
            continue
        for cid in CLAIM_ID_RE.findall(line):
            if cid in needed_ids and cid not in found:
                clean = re.sub(r"^\s*(?:\d+\.\s+|-\s+)", "", line.strip())
                clean = re.sub(r"\s*\{#[RTK]\d{4}\}\s*$", "", clean).strip()
                kind_label = {"R": "Research finding", "T": "Tradition claim", "K": "Tradition record"}.get(cid[0], "FLAT entry")
                found[cid] = {
                    "id": f"finding:{cid}",
                    "stem": cid,
                    "kind": "finding",
                    "path": f"library/synthesis/FLAT.md#L{ln_no}",
                    "title": f"#{cid}",
                    "meta": f"{kind_label} in library/synthesis/FLAT.md (line {ln_no})",
                    "body": clean,
                }
        if len(found) == len(needed_ids):
            break
    return found


def resolve_ref(src_path: str, ref: str, by_path: dict[str, dict], by_stem: dict[str, dict]) -> dict | None:
    ref = ref.strip().lstrip("./")
    if ref in by_path:
        return by_path[ref]
    try:
        resolved = (REPO / src_path).parent.joinpath(ref).resolve()
        rel = resolved.relative_to(REPO.resolve()).as_posix()
        if rel in by_path:
            return by_path[rel]
    except Exception:
        pass
    if f"core/{ref}" in by_path:
        return by_path[f"core/{ref}"]
    stem = Path(ref).stem
    return by_stem.get(stem)


def infer_rel(src_kind: str, dst_kind: str) -> str:
    pair = (src_kind, dst_kind)
    if pair == ("shape", "shape"):
        return "core link"
    if pair == ("shape", "branch") or pair == ("branch", "shape"):
        return "beside"
    if "stress_test" in pair:
        return "stress-tests"
    if "collision" in pair:
        return "sparks"
    if "edge" in pair:
        return "open edge"
    if "finding" in pair:
        return "cites"
    if pair == ("visit", "visit"):
        return "companion visit"
    return "links"


def build_graph() -> dict:
    shapes = load_dir(CORE / "shapes", "shape")
    branches = load_dir(CORE / "branches", "branch")
    stress_tests = load_dir(CORE / "stress-tests", "stress_test")
    collisions = load_dir(CORE / "collisions", "collision")
    visits = load_dir(VISITS, "visit")
    open_edges = extract_open_edges()

    primary_nodes = shapes + branches + stress_tests + collisions + open_edges + visits
    by_path = {n["path"]: n for n in primary_nodes if n["kind"] != "edge"}
    stem_counts: dict[str, int] = {}
    for n in primary_nodes:
        if n["kind"] != "edge":
            stem_counts[n["stem"]] = stem_counts.get(n["stem"], 0) + 1
    by_stem = {
        n["stem"]: n for n in primary_nodes
        if n["kind"] != "edge" and stem_counts.get(n["stem"]) == 1
    }

    edges: list[dict] = []
    seen_pairs: set[tuple[str, str]] = set()

    def add_edge(src_id: str, dst_id: str, rel: str):
        if src_id == dst_id:
            return
        key = tuple(sorted((src_id, dst_id)))
        if key in seen_pairs:
            return
        seen_pairs.add(key)
        edges.append({"source": src_id, "target": dst_id, "rel": rel})

    # 1. Explicit markdown links and backticked .md references
    for n in primary_nodes:
        if n["kind"] == "edge":
            continue
        refs = MD_LINK_RE.findall(n["raw"]) + CODE_PATH_RE.findall(n["raw"])
        for ref in refs:
            target = resolve_ref(n["path"], ref, by_path, by_stem)
            if target:
                add_edge(n["id"], target["id"], infer_rel(n["kind"], target["kind"]))

    # Map each non-shape node to the core shape(s) it belongs to
    shape_ids = {s["id"] for s in shapes}
    node_shapes: dict[str, set[str]] = {n["id"]: set() for n in primary_nodes}
    for e in edges:
        if e["source"] in shape_ids and e["target"] not in shape_ids:
            node_shapes[e["target"]].add(e["source"])
        elif e["target"] in shape_ids and e["source"] not in shape_ids:
            node_shapes[e["source"]].add(e["target"])

    # 2. Match open attachment points from explicit pointer lines & promote directly to parent core shapes
    edge_tokens = []
    for e in open_edges:
        head = re.sub(r"\*+", "", e["title"]).lower()
        words = [w for w in re.findall(r"[a-z]+", head) if len(w) >= 4]
        edge_tokens.append((e, words))

    for n in primary_nodes:
        if n["kind"] == "edge":
            continue
        for ln in n["raw"].splitlines():
            low_ln = ln.lower()
            if any(k in low_ln for k in ("links to:", "second core shape", "future shape", "attachment point")):
                for e, words in edge_tokens:
                    if any(w in low_ln for w in words[:2]):
                        add_edge(n["id"], e["id"], "points to")
                        # Also connect the open edge directly to the parent core shape(s)
                        for sid in sorted(node_shapes.get(n["id"], ())):
                            add_edge(sid, e["id"], "open edge")

    # Also inspect each open edge's own description for references to core shapes/concepts
    for e in open_edges:
        desc_low = (e["title"] + " " + e["body"]).lower()
        for s in shapes:
            stem_words = [w for w in re.findall(r"[a-z]+", s["stem"] + " " + s["title"].lower()) if len(w) >= 4]
            if any(w in desc_low for w in stem_words):
                add_edge(s["id"], e["id"], "open edge")

    # 3. Guarantee every open edge connects directly to at least one core shape
    if shapes:
        default_shape = shapes[0]["id"]
        edge_has_shape = set()
        for e in edges:
            if e["source"] in shape_ids and e["target"].startswith("edge:"):
                edge_has_shape.add(e["target"])
            elif e["target"] in shape_ids and e["source"].startswith("edge:"):
                edge_has_shape.add(e["source"])
        for oe in open_edges:
            if oe["id"] not in edge_has_shape:
                add_edge(default_shape, oe["id"], "open edge")

        connected_ids = {e["source"] for e in edges} | {e["target"] for e in edges}
        for n in branches + stress_tests:
            if n["id"] not in connected_ids:
                add_edge(default_shape, n["id"], infer_rel("shape", n["kind"]))

    # 4. Extract cited FLAT.md finding IDs ({#R...}, {#T...}, {#K...})
    needed_flat: set[str] = set()
    node_cites: list[tuple[str, list[str]]] = []
    for n in primary_nodes:
        cids = list(dict.fromkeys(CLAIM_ID_RE.findall(n["raw"])))
        if cids:
            needed_flat.update(cids)
            node_cites.append((n["id"], cids))

    flat_nodes_by_id = load_flat_lookup(needed_flat)
    for src_id, cids in node_cites:
        for cid in cids:
            if cid in flat_nodes_by_id:
                add_edge(src_id, flat_nodes_by_id[cid]["id"], "cites")

    clean_nodes = [{k: v for k, v in n.items() if k != "raw"} for n in primary_nodes]
    clean_nodes.extend(flat_nodes_by_id.values())

    return {
        "counts": {
            "shapes": len(shapes),
            "branches": len(branches),
            "tests": len(stress_tests) + len(collisions),
            "edges": len(open_edges),
            "visits": len(visits),
            "findings": len(flat_nodes_by_id),
        },
        "nodes": clean_nodes,
        "links": edges,
    }


HTML = r"""<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Albedo — Living Core Map</title>
<style>
  :root {
    --bg: #f3f4f8;
    --panel: #ffffff;
    --ink: #18212f;
    --mute: #5a6679;
    --line: #d6dbe5;
    --glass: rgba(255, 255, 255, 0.88);
    --shape: #0f8c7d;
    --branch: #7b8798;
    --stress_test: #b45309;
    --collision: #c2493b;
    --edge: #5b4bd1;
    --visit: #2563eb;
    --finding: #94a3b8;
    --hit: #c2493b;
    --display: "Instrument Serif", "Iowan Old Style", Georgia, serif;
    --body: "Inter", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
    --mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Consolas, monospace;
  }
  :root[data-theme="dark"] {
    --bg: #070d19;
    --panel: #0f1a2e;
    --ink: #e4ebf4;
    --mute: #8fa2b8;
    --line: #20304c;
    --glass: rgba(10, 18, 34, 0.84);
    --shape: #5fd3c4;
    --branch: #6e7f98;
    --stress_test: #f2c46b;
    --collision: #f08a7e;
    --edge: #a497f5;
    --visit: #60a5fa;
    --finding: #4e607c;
    --hit: #f08a7e;
    color-scheme: dark;
  }
  * { box-sizing: border-box; }
  html, body { margin: 0; height: 100%; overflow: hidden; }
  body {
    background: var(--bg);
    color: var(--ink);
    font: 15px/1.55 var(--body);
    transition: background 0.2s, color 0.2s;
  }
  #stage {
    position: relative;
    width: 100%;
    height: 100vh;
    height: 100svh;
    overflow: hidden;
  }
  svg#graph {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    display: block;
    cursor: grab;
    user-select: none;
    touch-action: none;
  }
  svg#graph.panning { cursor: grabbing; }

  .ov { position: absolute; z-index: 2; }
  .brand {
    left: 20px;
    top: 16px;
    max-width: min(24rem, calc(100% - 40px));
    pointer-events: none;
  }
  .brand h1 {
    font: 400 clamp(1.85rem, 4.5vw, 2.7rem)/1 var(--display);
    margin: 0;
    letter-spacing: -0.01em;
  }
  .brand p {
    margin: 0.35rem 0 0;
    color: var(--mute);
    font-size: 0.82rem;
    line-height: 1.38;
  }

  /* Prominent node-type toggle bar */
  .toggles {
    left: 20px;
    bottom: 18px;
    display: flex;
    flex-wrap: wrap;
    gap: 0.38rem;
    max-width: calc(100% - 40px);
    transition: max-width 0.24s ease;
  }
  @media (min-width: 781px) {
    #stage.dopen .toggles { max-width: calc(100% - min(28rem, 100%) - 40px); }
  }
  .toggles button {
    display: inline-flex;
    align-items: center;
    gap: 0.38rem;
    padding: 0.34rem 0.72rem;
    border-radius: 99px;
    border: 1px solid var(--line);
    background: var(--glass);
    backdrop-filter: blur(8px);
    color: var(--ink);
    font: 500 0.74rem var(--mono);
    cursor: pointer;
    white-space: nowrap;
    transition: opacity 0.15s, border-color 0.15s, background 0.15s;
  }
  .toggles button:hover { border-color: var(--mute); }
  .toggles button[aria-pressed="false"] {
    opacity: 0.42;
    color: var(--mute);
    background: transparent;
  }
  .toggles button .cnt {
    color: var(--mute);
    font-size: 0.68rem;
  }
  .toggles i {
    width: 0.56rem;
    height: 0.56rem;
    border-radius: 50%;
    display: inline-block;
    flex: none;
  }
  .toggles i.ring {
    background: transparent !important;
    border: 1.8px dashed var(--edge);
  }
  .toggles .sep {
    width: 1px;
    background: var(--line);
    margin: 0.2rem 0.1rem;
  }

  .ctl {
    right: 20px;
    top: 16px;
    display: flex;
    flex-wrap: wrap;
    gap: 0.38rem;
    justify-content: flex-end;
    align-items: center;
    max-width: min(26rem, calc(100% - 40px));
    transition: right 0.24s ease;
  }
  @media (min-width: 781px) {
    #stage.dopen .ctl { right: calc(min(28rem, 100%) + 20px); }
  }
  .ctl button, .ctl input[type="search"] {
    backdrop-filter: blur(8px);
    background: var(--glass);
    border: 1px solid var(--line);
    color: var(--ink);
    border-radius: 99px;
    font: 500 0.78rem var(--body);
  }
  .ctl button {
    padding: 0.34rem 0.68rem;
    cursor: pointer;
  }
  .ctl button:hover { border-color: var(--mute); }
  .ctl button[aria-pressed="true"] {
    background: var(--ink);
    color: var(--bg);
    border-color: var(--ink);
  }
  .ctl input[type="search"] {
    width: min(13.5rem, 48vw);
    padding: 0.34rem 0.75rem;
    font-weight: 400;
  }
  .ctl input[type="search"]:focus {
    outline: 2px solid var(--hit);
    outline-offset: 1px;
  }
  .zoomgrp { display: inline-flex; gap: 0.22rem; }
  .zoomgrp button { width: 1.95rem; height: 1.95rem; padding: 0; display: inline-flex; align-items: center; justify-content: center; }
  .zoomgrp button svg { display: block; }

  /* Graph elements */
  .link {
    stroke: var(--line);
    stroke-width: 1.1;
    opacity: 0.45;
    transition: opacity 0.15s, stroke 0.15s;
  }
  .link.spine {
    stroke: var(--shape);
    stroke-width: 2.2;
    opacity: 0.72;
  }
  .link.open-edge {
    stroke: var(--edge);
    stroke-width: 1.5;
    stroke-dasharray: 4 4;
    opacity: 0.65;
  }
  .link.branch-link {
    stroke: var(--branch);
    stroke-width: 1;
    opacity: 0.28;
  }
  .link.dashed { stroke-dasharray: 5 4; opacity: 0.48; }
  .link.dotted { stroke-dasharray: 2.5 4; opacity: 0.38; }
  .link.faint { opacity: 0.08; }
  .link.lit { stroke: var(--ink); stroke-width: 1.9; opacity: 0.92; }

  .node { cursor: pointer; transition: opacity 0.15s; }
  .node.faint { opacity: 0.14; }
  .node.kind-branch { opacity: 0.66; }
  .node.kind-branch:hover, .node.kind-branch.neighbor, .node.kind-branch.selected, .node.kind-branch.hit { opacity: 1; }
  .node.kind-finding { opacity: 0.55; }
  .node.kind-finding:hover, .node.kind-finding.neighbor, .node.kind-finding.selected, .node.kind-finding.hit { opacity: 1; }

  .node .halo { opacity: 0.16; transition: opacity 0.15s; }
  .node.kind-branch .halo, .node.kind-finding .halo { opacity: 0; }
  .node:hover .halo, .node.selected .halo { opacity: 0.36; }
  .node.selected .dot { stroke: var(--ink); stroke-width: 2.5; }
  .node.hit .dot { stroke: var(--hit); stroke-width: 2.6; }

  /* Labels live in their own screen-space layer above every node */
  .lblg {
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.22s ease;
  }
  .lblg.on { opacity: 0.82; pointer-events: auto; cursor: pointer; }
  .lblg .lbl {
    font-family: var(--body);
    font-weight: 450;
    fill: var(--ink);
    paint-order: stroke;
    stroke: var(--bg);
    stroke-width: 3.2px;
    stroke-linejoin: round;
    letter-spacing: 0.005em;
  }
  .lblg.kind-shape.on { opacity: 1; }
  .lblg.kind-shape .lbl { font-weight: 600; letter-spacing: 0; }
  .lblg.kind-edge .lbl { fill: var(--edge); font-weight: 500; }
  .lblg.kind-branch .lbl, .lblg.kind-finding .lbl { fill: var(--mute); }
  .lblg.on.neighbor, .lblg.on.selected { opacity: 1; }
  .lblg.kind-branch.neighbor .lbl, .lblg.kind-branch.selected .lbl,
  .lblg.kind-finding.neighbor .lbl, .lblg.kind-finding.selected .lbl { fill: var(--ink); }
  .lblg.on.faint { opacity: 0.3; }
  .lblg.hit .lbl { fill: var(--hit); font-weight: 700; }

  /* Slide-over drawer */
  .drawer {
    position: absolute;
    z-index: 3;
    top: 0;
    right: 0;
    height: 100%;
    width: min(28rem, 100%);
    background: var(--panel);
    border-left: 1px solid var(--line);
    box-shadow: -8px 0 32px rgba(0, 0, 0, 0.3);
    overflow-y: auto;
    padding: 1.15rem 1.3rem 2.4rem;
    transform: translateX(104%);
    transition: transform 0.24s ease;
  }
  .drawer.open { transform: none; }
  .dhead {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 0.75rem;
    position: sticky;
    top: -1.15rem;
    background: var(--panel);
    padding: 0.4rem 0 0.65rem;
    margin-top: -0.4rem;
    z-index: 1;
    border-bottom: 1px solid var(--line);
    margin-bottom: 0.8rem;
  }
  .dhead h2 {
    font: 400 1.55rem/1.15 var(--display);
    margin: 0.15rem 0 0;
    overflow-wrap: anywhere;
  }
  .closebtn {
    flex: none;
    width: 2rem;
    height: 2rem;
    border-radius: 99px;
    border: 1px solid var(--line);
    background: transparent;
    color: var(--ink);
    font-size: 1.15rem;
    line-height: 1;
    cursor: pointer;
  }
  .closebtn:hover { border-color: var(--mute); }
  .tag {
    display: inline-block;
    font: 600 0.66rem var(--mono);
    letter-spacing: 0.07em;
    text-transform: uppercase;
    padding: 0.14rem 0.5rem;
    border-radius: 99px;
    color: var(--bg);
  }
  .path {
    font: 400 0.74rem/1.4 var(--mono);
    color: var(--mute);
    margin-bottom: 0.9rem;
    overflow-wrap: anywhere;
  }
  .md {
    font-size: 0.95rem;
    line-height: 1.62;
    overflow-wrap: anywhere;
  }
  .md h2, .md h3 {
    font: 600 0.78rem var(--mono);
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--mute);
    margin: 1.15rem 0 0.4rem;
  }
  .md p { margin: 0 0 0.75rem; }
  .md ul, .md ol { margin: 0 0 0.75rem; padding-left: 1.2rem; }
  .md li { margin-bottom: 0.42rem; }
  .md blockquote {
    margin: 0.65rem 0;
    padding: 0.2rem 0 0.2rem 0.85rem;
    border-left: 3px solid var(--line);
    color: var(--mute);
  }
  .md code {
    font: 0.84em var(--mono);
    background: rgba(148, 163, 184, 0.16);
    padding: 0.08em 0.35em;
    border-radius: 4px;
  }
  .md a.nodelink {
    color: var(--shape);
    text-decoration: underline;
    cursor: pointer;
  }
  .conn-section {
    margin-top: 1.2rem;
    padding-top: 0.85rem;
    border-top: 1px solid var(--line);
  }
  .rel-label {
    font: 500 0.68rem var(--mono);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--mute);
    margin: 0 0 0.45rem;
  }
  .chips {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
  }
  .chip {
    display: inline-flex;
    align-items: center;
    gap: 0.38rem;
    font: 400 0.78rem var(--body);
    padding: 0.24rem 0.6rem;
    border-radius: 99px;
    border: 1px solid var(--line);
    background: transparent;
    color: var(--ink);
    cursor: pointer;
    max-width: 100%;
    text-align: left;
  }
  .chip:hover { border-color: var(--ink); }
  .chip i {
    flex: none;
    width: 0.52rem;
    height: 0.52rem;
    border-radius: 50%;
  }
  .chip .crel {
    font: 400 0.68rem var(--mono);
    color: var(--mute);
  }
  .meta-foot {
    margin-top: 1.1rem;
    padding-top: 0.7rem;
    border-top: 1px solid var(--line);
    font: 400 0.74rem/1.45 var(--mono);
    color: var(--mute);
  }
  .node-note-btn {
    margin-top: 1rem;
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.42rem 0.85rem;
    border-radius: 99px;
    border: 1px solid var(--shape);
    background: transparent;
    color: var(--shape);
    font: 500 0.8rem var(--body);
    cursor: pointer;
    transition: background 0.15s, color 0.15s;
  }
  .node-note-btn:hover {
    background: var(--shape);
    color: var(--bg);
  }
  .ctl button.accent {
    border-color: var(--shape);
    color: var(--shape);
  }
  .ctl button.accent:hover {
    background: var(--shape);
    color: var(--bg);
  }

  /* Leave-a-thought modal */
  .modal-bg {
    position: fixed;
    inset: 0;
    z-index: 10;
    background: rgba(4, 8, 16, 0.65);
    backdrop-filter: blur(4px);
    display: none;
    align-items: center;
    justify-content: center;
    padding: 16px;
  }
  .modal-bg.open { display: flex; }
  .modal {
    width: min(32rem, 100%);
    max-height: 90vh;
    overflow-y: auto;
    background: var(--panel);
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 1.2rem 1.35rem 1.35rem;
    box-shadow: 0 18px 48px rgba(0, 0, 0, 0.45);
  }
  .modal-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 0.75rem;
    margin-bottom: 0.65rem;
  }
  .modal-head h2 {
    font: 400 1.55rem/1.1 var(--display);
    margin: 0;
  }
  .modal-target {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.45rem;
    font: 400 0.76rem var(--mono);
    color: var(--mute);
    margin-bottom: 0.8rem;
  }
  .modal-target strong { color: var(--ink); font-weight: 500; }
  .modal-target button {
    border: 0;
    background: transparent;
    color: var(--shape);
    font: inherit;
    text-decoration: underline;
    cursor: pointer;
    padding: 0;
  }
  .kind-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
    margin-bottom: 0.8rem;
  }
  .kind-row button {
    font: 500 0.74rem var(--mono);
    padding: 0.28rem 0.65rem;
    border-radius: 99px;
    border: 1px solid var(--line);
    background: transparent;
    color: var(--mute);
    cursor: pointer;
  }
  .kind-row button[aria-pressed="true"] {
    background: var(--ink);
    color: var(--bg);
    border-color: var(--ink);
  }
  .modal textarea, .modal input[type="text"] {
    width: 100%;
    background: var(--bg);
    color: var(--ink);
    border: 1px solid var(--line);
    border-radius: 10px;
    padding: 0.65rem 0.8rem;
    font: 400 0.92rem/1.5 var(--body);
  }
  .modal textarea { min-height: 7.5rem; resize: vertical; }
  .modal input[type="text"] { margin-top: 0.6rem; font-size: 0.84rem; }
  .modal textarea:focus, .modal input[type="text"]:focus {
    outline: 2px solid var(--shape);
    outline-offset: 1px;
  }
  .modal-note {
    font: 400 0.74rem/1.45 var(--mono);
    color: var(--mute);
    margin: 0.6rem 0 0.9rem;
  }
  .modal-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    align-items: center;
  }
  .modal-actions button {
    padding: 0.48rem 0.95rem;
    border-radius: 99px;
    border: 1px solid var(--line);
    background: transparent;
    color: var(--ink);
    font: 500 0.84rem var(--body);
    cursor: pointer;
  }
  .modal-actions button.primary {
    background: var(--shape);
    border-color: var(--shape);
    color: var(--bg);
    font-weight: 600;
  }
  .modal-actions button:hover { filter: brightness(1.08); }
  .copy-status {
    font: 400 0.74rem var(--mono);
    color: var(--shape);
  }

  @media (max-width: 780px) {
    .brand { left: 14px; top: 12px; }
    .brand p { display: none; }
    .ctl { right: 12px; top: 12px; max-width: calc(100% - 130px); }
    .ctl input[type="search"] { width: 8.5rem; }
    .toggles {
      left: 12px;
      right: 12px;
      bottom: 12px;
      max-width: none;
      flex-wrap: nowrap;
      overflow-x: auto;
      padding-bottom: 2px;
      scrollbar-width: none;
    }
    .toggles::-webkit-scrollbar { display: none; }
    .drawer {
      top: auto;
      bottom: 0;
      height: 70%;
      width: 100%;
      border-left: 0;
      border-top: 1px solid var(--line);
      border-radius: 16px 16px 0 0;
      transform: translateY(104%);
    }
    .drawer.open { transform: none; }
  }
</style>
</head>
<body>
<div id="stage">
  <svg id="graph" role="img" aria-label="Interactive network map of Albedo's living core, branches, stress-tests, collisions, open attachment points, and human visits."></svg>

  <header class="ov brand">
    <h1>Albedo</h1>
    <p>Different therapies, traditions, and sciences each see part of how minds work. This map looks for the shared patterns underneath them—tap any node to read.</p>
  </header>

  <div class="ov ctl">
    <input type="search" id="search" placeholder="Search…" aria-label="Search nodes" autocomplete="off" />
    <button type="button" id="leave-btn" class="accent" title="Leave a thought, visit, or pushback">+ Thought</button>
    <button type="button" id="lbl-btn" aria-pressed="false" title="Show all labels">Labels</button>
    <div class="zoomgrp">
      <button type="button" id="zin" title="Zoom in" aria-label="Zoom in"><svg viewBox="0 0 16 16" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M8 3v10M3 8h10"/></svg></button>
      <button type="button" id="zout" title="Zoom out" aria-label="Zoom out"><svg viewBox="0 0 16 16" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M3 8h10"/></svg></button>
      <button type="button" id="zfit" title="Fit map" aria-label="Fit map"><svg viewBox="0 0 16 16" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M2.5 6V2.5H6M10 2.5h3.5V6M13.5 10v3.5H10M6 13.5H2.5V10"/><circle cx="8" cy="8" r="1.4" fill="currentColor" stroke="none"/></svg></button>
    </div>
    <button type="button" id="theme-btn" title="Switch light / dark theme">Light</button>
  </div>

  <nav class="ov toggles" id="toggles" aria-label="Filter node types"></nav>

  <aside class="drawer" id="drawer" aria-live="polite"></aside>

  <div class="modal-bg" id="thought-modal" role="dialog" aria-modal="true" aria-labelledby="modal-title">
    <div class="modal">
      <div class="modal-head">
        <h2 id="modal-title">Leave a thought</h2>
        <button type="button" class="closebtn" id="close-modal" aria-label="Close">&times;</button>
      </div>
      <div class="modal-target" id="modal-target"></div>
      <div class="kind-row" id="modal-kinds">
        <button type="button" data-tkind="musing" aria-pressed="true">Musing / spark</button>
        <button type="button" data-tkind="pushback" aria-pressed="false">Pushback / discrepancy</button>
        <button type="button" data-tkind="visit" aria-pressed="false">Lived case / visit</button>
        <button type="button" data-tkind="question" aria-pressed="false">Open question</button>
      </div>
      <textarea id="thought-text" placeholder="What sparked, pushed back, didn't fit, or came to mind?"></textarea>
      <input type="text" id="thought-credit" placeholder="How to credit you in the repo (name, pseudonym, or blank for anonymous)" />
      <div class="modal-note">
        Opens a pre-filled public GitHub Issue on <strong>Mqrius/Albedo</strong> (treated as material to think with, not rules). No GitHub account? Use "Copy as Markdown" below.
      </div>
      <div class="modal-actions">
        <button type="button" class="primary" id="thought-github">Open on GitHub &rarr;</button>
        <button type="button" id="thought-copy">Copy as Markdown</button>
        <span class="copy-status" id="copy-status"></span>
      </div>
    </div>
  </div>
</div>

<script>
const GRAPH = __DATA_JSON__;

const KIND_META = {
  shape:       { label: "Core",       full: "Core shape",    css: "var(--shape)",       r: 17,   mass: 4.5, ring: false },
  edge:        { label: "Open edges", full: "Open edge",     css: "var(--edge)",        r: 11,   mass: 2.2, ring: true  },
  branch:      { label: "Branches",   full: "Branch",        css: "var(--branch)",      r: 5.8,  mass: 0.7, ring: false },
  stress_test: { label: "Tests",      full: "Stress-test",   css: "var(--stress_test)", r: 8.5,  mass: 1.2, ring: false },
  collision:   { label: "Sparks",     full: "Collision",     css: "var(--collision)",   r: 8.5,  mass: 1.2, ring: false },
  visit:       { label: "Visits",     full: "Human visit",   css: "var(--visit)",       r: 9,    mass: 1.4, ring: false },
  finding:     { label: "FLAT",       full: "FLAT citation", css: "var(--finding)",     r: 4.2,  mass: 0.5, ring: false },
};

function mulberry32(seed) {
  return function() {
    let t = seed += 0x6D2B79F5;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rand = mulberry32(20261130);

// Seed positions: core shapes on a ring, everything else near the core shape it hangs off.
// Only a starting guess; the simulation below does the real layout.
const shapeList = GRAPH.nodes.filter(n => n.kind === "shape");
const shapePos = new Map();
shapeList.forEach((s, i) => {
  const rad = shapeList.length <= 1 ? 0 : Math.max(120, shapeList.length * 55);
  const ang = (i / shapeList.length) * Math.PI * 2 - Math.PI / 6;
  shapePos.set(s.id, { x: Math.cos(ang) * rad, y: Math.sin(ang) * rad });
});

const parentShapeOf = new Map();
for (const e of GRAPH.links) {
  if (shapePos.has(e.source) && !shapePos.has(e.target) && !parentShapeOf.has(e.target)) {
    parentShapeOf.set(e.target, e.source);
  } else if (shapePos.has(e.target) && !shapePos.has(e.source) && !parentShapeOf.has(e.source)) {
    parentShapeOf.set(e.source, e.target);
  }
}

const nodes = GRAPH.nodes.map((n, i) => {
  const angle = rand() * Math.PI * 2;
  let x, y;
  if (shapePos.has(n.id)) {
    ({ x, y } = shapePos.get(n.id));
  } else if (parentShapeOf.has(n.id)) {
    const p = shapePos.get(parentShapeOf.get(n.id));
    const orbit = 60 + rand() * 60;
    x = p.x + Math.cos(angle) * orbit;
    y = p.y + Math.sin(angle) * orbit;
  } else {
    const dist = 160 + rand() * 120;
    x = Math.cos(angle) * dist;
    y = Math.sin(angle) * dist;
  }
  return { ...n, x, y, vx: 0, vy: 0, fx: null, fy: null, seen: false };
});

const nodeById = Object.fromEntries(nodes.map(n => [n.id, n]));
const nodeByPath = Object.fromEntries(nodes.filter(n => n.kind !== "edge").map(n => [n.path, n]));

const links = GRAPH.links
  .map(e => ({ source: nodeById[e.source], target: nodeById[e.target], rel: e.rel }))
  .filter(e => e.source && e.target);

// State
const showKind = {
  shape: true, edge: true, branch: true,
  stress_test: false, collision: false, visit: false, finding: false,
};
let selectedId = null;
let hoveredId = null;
let showAllLabels = false;
let searchQuery = "";
let cam = { x: 0, y: 0, k: 1 };
let camGoal = null;          // smooth camera target, cleared by any manual pan/zoom
let drawerOff = 0;           // animated width taken by the drawer
let pendingFit = false;      // fit the camera once a reheated layout has calmed down

const stage = document.getElementById("stage");
const svg = document.getElementById("graph");
const drawer = document.getElementById("drawer");

function esc(s) {
  return String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

function plural(n, one, many) {
  return `${n} ${n === 1 ? one : many}`;
}

const kindCounts = {};
for (const n of nodes) kindCounts[n.kind] = (kindCounts[n.kind] || 0) + 1;

function renderToggles() {
  const order = ["shape", "edge", "branch", "stress_test", "collision", "visit", "finding"];
  const bar = document.getElementById("toggles");
  const coreOnlyActive = showKind.shape && showKind.edge && !showKind.branch && !showKind.stress_test && !showKind.collision && !showKind.visit && !showKind.finding;

  const pills = order
    .filter(k => (kindCounts[k] || 0) > 0)
    .map(k => {
      const m = KIND_META[k];
      const dot = m.ring ? `<i class="ring"></i>` : `<i style="background:${m.css}"></i>`;
      return `<button type="button" data-kind="${k}" aria-pressed="${showKind[k]}">${dot}${m.label} <span class="cnt">${kindCounts[k]}</span></button>`;
    });

  bar.innerHTML = pills.join("") +
    `<span class="sep"></span>` +
    `<button type="button" id="preset-core" aria-pressed="${coreOnlyActive}" title="Show only Core shapes and Open edges">Spine only</button>`;

  bar.querySelectorAll("button[data-kind]").forEach(btn => {
    btn.onclick = () => {
      const k = btn.dataset.kind;
      showKind[k] = !showKind[k];
      visibilityChanged();
    };
  });

  bar.querySelector("#preset-core").onclick = () => {
    const nextCoreOnly = !coreOnlyActive;
    showKind.shape = true;
    showKind.edge = true;
    showKind.branch = !nextCoreOnly;
    showKind.stress_test = false;
    showKind.collision = false;
    showKind.visit = false;
    showKind.finding = false;
    visibilityChanged();
  };
}

// Nodes that just became visible start beside what they connect to, so they drift
// out of their neighbourhood instead of flying in from wherever they were last.
function placeNewcomers() {
  for (const n of nodes) {
    if (!showKind[n.kind] || n.seen) continue;
    const anchors = [];
    for (const e of links) {
      const o = e.source === n ? e.target : e.target === n ? e.source : null;
      if (o && o.seen && showKind[o.kind]) anchors.push(o);
    }
    if (anchors.length) {
      const ax = anchors.reduce((s, o) => s + o.x, 0) / anchors.length;
      const ay = anchors.reduce((s, o) => s + o.y, 0) / anchors.length;
      const ang = rand() * Math.PI * 2;
      n.x = ax + Math.cos(ang) * 18;
      n.y = ay + Math.sin(ang) * 18;
    }
    n.vx = n.vy = 0;
  }
  for (const n of nodes) n.seen = showKind[n.kind];
}

function visibilityChanged() {
  renderToggles();
  placeNewcomers();
  renderGraph();
  reheat(0.6);
  pendingFit = true;
}

function visibleNodes() {
  return nodes.filter(n => showKind[n.kind]);
}

function visibleLinks() {
  return links.filter(e => showKind[e.source.kind] && showKind[e.target.kind]);
}

function neighborsOf(id) {
  const set = new Set([id]);
  for (const e of visibleLinks()) {
    if (e.source.id === id) set.add(e.target.id);
    if (e.target.id === id) set.add(e.source.id);
  }
  return set;
}

function searchMatches() {
  const q = searchQuery.trim().toLowerCase();
  if (!q) return null;
  const terms = q.split(/\s+/).filter(Boolean);
  const hits = new Set();
  for (const n of visibleNodes()) {
    const hay = `${n.title} ${n.path} ${n.meta || ""} ${n.body || ""}`.toLowerCase();
    if (terms.every(t => hay.includes(t))) hits.add(n.id);
  }
  return hits;
}

// ---------------------------------------------------------------------------
// Physics, in the manner of d3-force (the engine behind the old front door):
// - every force is scaled by a cooling "alpha", and velocities are damped, so
//   motion eases in and glides to rest instead of snapping;
// - springs are soft and each one's strength is divided by the smaller degree of
//   its two ends, and the pull is shared out by degree: a hub with twenty
//   satellites barely feels any one of them, while a leaf follows its hub;
// - repulsion fades beyond a distance, so far clusters stop shoving each other;
// - dragging holds the simulation warm (alphaTarget) so neighbours follow
//   loosely, then it cools back down on release.
// ---------------------------------------------------------------------------
const SIM = {
  alpha: 1,
  alphaTarget: 0,
  alphaMin: 0.002,
  alphaDecay: 1 - Math.pow(0.002, 1 / 340),
  velocityDecay: 0.42,
};

// Repulsion each kind exerts (negative pushes away) and its personal space.
const CHARGE = { shape: -520, edge: -260, visit: -170, stress_test: -150, collision: -150, branch: -95, finding: -45 };
const ROOM   = { shape: 34, edge: 20, visit: 14, stress_test: 13, collision: 13, branch: 9, finding: 6 };
const CHARGE_MAX_D2 = 520 * 520;

// Rest length and relative stiffness per relation.
function linkSpec(e) {
  switch (e.rel) {
    case "core link":       return [210, 0.55];
    case "open edge":       return [150, 0.45];
    case "points to":       return [190, 0.12];
    case "beside":          return [78, 0.8];
    case "cites":           return [42, 0.7];
    case "stress-tests":
    case "sparks":          return [95, 0.5];
    case "companion visit": return [95, 0.45];
    default:
      if (e.source.kind === "branch" && e.target.kind === "branch") return [70, 0.2];
      return [105, 0.4];
  }
}

let simNodes = [];
let simLinks = [];
function prepareSim() {
  simNodes = visibleNodes();
  const deg = new Map();
  const vl = visibleLinks();
  for (const e of vl) {
    deg.set(e.source, (deg.get(e.source) || 0) + 1);
    deg.set(e.target, (deg.get(e.target) || 0) + 1);
  }
  simLinks = vl.map(e => {
    const [dist, stiff] = linkSpec(e);
    const ds = deg.get(e.source), dt = deg.get(e.target);
    return {
      s: e.source, t: e.target, dist,
      strength: stiff / Math.min(ds, dt),
      bias: ds / (ds + dt),   // share of the correction the target takes
    };
  });
}

function tickSim() {
  const a = SIM.alpha;

  // Springs
  for (const l of simLinks) {
    const s = l.s, t = l.t;
    let dx = t.x + t.vx - s.x - s.vx;
    let dy = t.y + t.vy - s.y - s.vy;
    let d = Math.sqrt(dx * dx + dy * dy) || 1e-3;
    const k = ((d - l.dist) / d) * a * l.strength;
    dx *= k; dy *= k;
    t.vx -= dx * l.bias;       t.vy -= dy * l.bias;
    s.vx += dx * (1 - l.bias); s.vy += dy * (1 - l.bias);
  }

  // Repulsion (inverse distance, fading out past CHARGE_MAX_D2) and soft collision
  const n = simNodes.length;
  for (let i = 0; i < n; i++) {
    const p = simNodes[i];
    for (let j = i + 1; j < n; j++) {
      const q = simNodes[j];
      let dx = q.x - p.x, dy = q.y - p.y;
      let d2 = dx * dx + dy * dy;
      if (d2 < 1e-6) { dx = (rand() - 0.5) * 1e-2; dy = (rand() - 0.5) * 1e-2; d2 = dx * dx + dy * dy; }
      if (d2 < CHARGE_MAX_D2) {
        const w = a / Math.max(d2, 100);
        p.vx += dx * CHARGE[q.kind] * w; p.vy += dy * CHARGE[q.kind] * w;
        q.vx -= dx * CHARGE[p.kind] * w; q.vy -= dy * CHARGE[p.kind] * w;
      }
      const room = ROOM[p.kind] + ROOM[q.kind];
      if (d2 < room * room) {
        const d = Math.sqrt(d2);
        const push = ((room - d) / d) * 0.5;
        const rp = ROOM[p.kind] ** 2, rq = ROOM[q.kind] ** 2;
        const share = rq / (rp + rq);
        p.vx -= dx * push * share;       p.vy -= dy * push * share;
        q.vx += dx * push * (1 - share); q.vy += dy * push * (1 - share);
      }
    }
  }

  // Gentle gravity toward the middle so loose pieces don't wander off
  for (const p of simNodes) {
    const g = p.kind === "shape" ? 0.03 : 0.018;
    p.vx -= p.x * g * a;
    p.vy -= p.y * g * a;
  }

  // Integrate with damping
  const keep = 1 - SIM.velocityDecay;
  for (const p of simNodes) {
    if (p.fx != null) { p.x = p.fx; p.vx = 0; } else { p.vx *= keep; p.x += p.vx; }
    if (p.fy != null) { p.y = p.fy; p.vy = 0; } else { p.vy *= keep; p.y += p.vy; }
  }

  SIM.alpha += (SIM.alphaTarget - SIM.alpha) * SIM.alphaDecay;
}

function simActive() {
  return SIM.alpha >= SIM.alphaMin || SIM.alphaTarget > 0;
}

// Build persistent SVG layers
const NS = "http://www.w3.org/2000/svg";
function svgEl(tag, attrs = {}) {
  const el = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, String(v));
  return el;
}

const gRoot = svgEl("g");
const gLinks = svgEl("g");
const gNodes = svgEl("g");
const gLabels = svgEl("g", { class: "labels" });   // screen space: constant size, drawn above every node
gRoot.appendChild(gLinks);
gRoot.appendChild(gNodes);
svg.appendChild(gRoot);
svg.appendChild(gLabels);

let linkEls = [];
let nodeEls = new Map();

// Labels: full titles, wrapped onto a few short lines rather than cut off.
const LABEL_FONT = { shape: 14, edge: 11.5, visit: 11.5, stress_test: 11, collision: 11, branch: 11, finding: 10 };
const LABEL_PRIORITY = { shape: 100, edge: 80, visit: 60, collision: 55, stress_test: 50, branch: 30, finding: 10 };

function wrapTitle(title, kind) {
  const width = kind === "shape" ? 24 : 22;
  const words = String(title).split(/\s+/).filter(Boolean);
  const lines = [];
  let cur = "";
  for (const w of words) {
    if (cur && (cur + " " + w).length > width) { lines.push(cur); cur = w; }
    else cur = cur ? cur + " " + w : w;
  }
  if (cur) lines.push(cur);
  if (lines.length > 3) {
    const rest = lines.slice(2).join(" ");
    lines.length = 2;
    lines.push(rest.length > width + 8 ? rest.slice(0, width + 7) + "…" : rest);
  }
  return lines;
}

function linkClass(e) {
  if (e.rel === "core link") return "link spine";
  if (e.rel === "open edge") return "link open-edge";
  if (e.rel === "beside" || (e.source.kind === "branch" && e.target.kind === "branch")) return "link branch-link";
  if (e.rel === "points to") return "link dotted";
  if (e.rel === "stress-tests" || e.rel === "sparks") return "link dashed";
  return "link";
}

function rebuildDom() {
  gLinks.innerHTML = "";
  gNodes.innerHTML = "";
  gLabels.innerHTML = "";
  linkEls = [];
  nodeEls = new Map();

  for (const e of visibleLinks()) {
    const line = svgEl("line", { class: linkClass(e) });
    gLinks.appendChild(line);
    linkEls.push({ el: line, data: e });
  }

  // Draw small nodes first, core shapes on top so hubs stay crisp
  const zOrder = { finding: 0, branch: 1, stress_test: 2, collision: 2, visit: 3, edge: 4, shape: 5 };
  const sortedVis = [...visibleNodes()].sort((a, b) => (zOrder[a.kind] || 0) - (zOrder[b.kind] || 0));

  for (const n of sortedVis) {
    const m = KIND_META[n.kind];
    const g = svgEl("g", { class: `node kind-${n.kind}`, "data-id": n.id });
    const halo = svgEl("circle", {
      class: "halo",
      r: m.r + (n.kind === "shape" ? 12 : 6),
      fill: m.css,
    });
    const dot = svgEl("circle", {
      class: "dot",
      r: m.r,
      fill: m.ring ? "var(--bg)" : m.css,
      stroke: m.ring ? m.css : "none",
      "stroke-width": m.ring ? 2.4 : 0,
      "stroke-dasharray": m.ring ? "4 3" : "",
    });
    g.appendChild(halo);
    g.appendChild(dot);

    const lg = svgEl("g", { class: `lblg kind-${n.kind}` });
    const fs = LABEL_FONT[n.kind];
    const text = svgEl("text", { class: "lbl", "text-anchor": "middle", "font-size": fs });
    const lines = wrapTitle(n.title, n.kind);
    lines.forEach((ln, i) => {
      const ts = svgEl("tspan", { x: 0, dy: i === 0 ? fs : fs * 1.18 });
      ts.textContent = ln;
      text.appendChild(ts);
    });
    lg.appendChild(text);
    gLabels.appendChild(lg);

    for (const el of [g, lg]) {
      el.addEventListener("pointerenter", () => { hoveredId = n.id; updateHighlight(); });
      el.addEventListener("pointerleave", () => { if (hoveredId === n.id) { hoveredId = null; updateHighlight(); } });
      el.addEventListener("pointerdown", (ev) => startDragNode(ev, n));
    }

    gNodes.appendChild(g);
    nodeEls.set(n.id, { g, lg, data: n, lines, fs, w: 0, h: lines.length * fs * 1.18, shown: false, want: false });
  }

  // Measure each label once (the font size never changes with zoom)
  for (const rec of nodeEls.values()) {
    let w = 0;
    rec.lg.querySelectorAll("tspan").forEach(ts => { w = Math.max(w, ts.getComputedTextLength()); });
    rec.w = w || rec.lines.reduce((m, l) => Math.max(m, l.length), 0) * rec.fs * 0.55;
  }
  updateHighlight();
}

function viewOrigin() {
  const W = svg.clientWidth || window.innerWidth || 960;
  const H = svg.clientHeight || window.innerHeight || 640;
  return { W, H, cx: (W - drawerOff) / 2 + cam.x, cy: H / 2 + cam.y };
}

function updatePositions() {
  for (const { el, data } of linkEls) {
    el.setAttribute("x1", data.source.x.toFixed(1));
    el.setAttribute("y1", data.source.y.toFixed(1));
    el.setAttribute("x2", data.target.x.toFixed(1));
    el.setAttribute("y2", data.target.y.toFixed(1));
  }
  for (const { g, data } of nodeEls.values()) {
    g.setAttribute("transform", `translate(${data.x.toFixed(1)},${data.y.toFixed(1)})`);
  }
  placeLabels();
}

// Decide which labels show: candidates by priority, then greedily skip any that
// would overlap a label already placed or a core dot. Zooming in opens space, so
// more labels appear; hovering a node lifts its neighbourhood to the front.
let labelState = { focus: null, hood: null, hits: null };

function labelCandidate(n, rec) {
  const { focus, hood, hits } = labelState;
  if (focus) {
    if (n.id === focus) return 10000;
    if (hood.has(n.id)) return 3000 + LABEL_PRIORITY[n.kind];
    if (n.kind !== "shape") return -1;           // quiet everything outside the focus
  }
  if (hits) {
    if (hits.has(n.id)) return 2000 + LABEL_PRIORITY[n.kind];
    if (n.kind !== "shape") return -1;
  }
  if (showAllLabels) return LABEL_PRIORITY[n.kind];
  const k = cam.k;
  const minZoom = { shape: 0, edge: 0.55, visit: 0.8, stress_test: 0.8, collision: 0.8, branch: 1.3, finding: 1.9 }[n.kind] ?? 1;
  if (k < minZoom) return -1;
  return LABEL_PRIORITY[n.kind] + (rec.shown ? 5 : 0);   // a little stickiness stops flicker
}

function placeLabels() {
  const { W, H, cx, cy } = viewOrigin();
  const k = cam.k;
  // Captions shrink a little when zoomed far out, so more of them fit
  const ls = Math.max(0.78, Math.min(1, 0.62 + 0.4 * k));
  const cands = [];
  const blockers = [];
  for (const rec of nodeEls.values()) {
    const n = rec.data;
    const sx = cx + n.x * k, sy = cy + n.y * k;
    rec.sx = sx; rec.sy = sy;
    const r = KIND_META[n.kind].r * k;
    if (n.kind === "shape" || n.kind === "edge") blockers.push({ x0: sx - r, x1: sx + r, y0: sy - r, y1: sy + r, id: n.id });
    const p = labelCandidate(n, rec);
    rec.want = false;
    if (p < 0) continue;
    const top = sy + r + 3;
    const box = { x0: sx - rec.w * ls / 2 - 3, x1: sx + rec.w * ls / 2 + 3, y0: top, y1: top + rec.h * ls + 2 };
    if (box.x1 < 0 || box.x0 > W || box.y1 < 0 || box.y0 > H) continue;
    cands.push({ rec, p, box, top });
  }
  cands.sort((a, b) => b.p - a.p);
  const placed = [];
  const overlaps = (a, b) => a.x0 < b.x1 && a.x1 > b.x0 && a.y0 < b.y1 && a.y1 > b.y0;
  for (const c of cands) {
    const forced = c.p >= 2000 || (showAllLabels && !labelState.focus);
    if (!forced) {
      if (placed.some(b => overlaps(b, c.box))) continue;
      // Core captions only yield to each other; everything else also keeps clear of core and edge dots
      if (c.rec.data.kind !== "shape" && blockers.some(b => b.id !== c.rec.data.id && overlaps(b, c.box))) continue;
    }
    placed.push(c.box);
    c.rec.want = true;
    c.rec.top = c.top;
  }
  for (const rec of nodeEls.values()) {
    if (rec.want) rec.lg.setAttribute("transform", `translate(${rec.sx.toFixed(1)},${rec.top.toFixed(1)}) scale(${ls.toFixed(3)})`);
    if (rec.want !== rec.shown) {
      rec.shown = rec.want;
      rec.lg.classList.toggle("on", rec.want);
    }
  }
}

function updateHighlight() {
  const focusId = hoveredId || selectedId;
  const hood = focusId ? neighborsOf(focusId) : null;
  const hits = searchMatches();
  labelState = { focus: focusId, hood, hits };

  for (const { g, lg, data } of nodeEls.values()) {
    const isSel = data.id === selectedId;
    const isHit = hits ? hits.has(data.id) : false;
    const isNeighbor = Boolean(hood && hood.has(data.id));
    const faint = (hits && !isHit) || (!hits && hood && !isNeighbor);
    for (const el of [g, lg]) {
      el.classList.toggle("selected", isSel);
      el.classList.toggle("hit", isHit);
      el.classList.toggle("neighbor", isNeighbor);
      el.classList.toggle("faint", Boolean(faint));
    }
  }

  for (const { el, data } of linkEls) {
    const lit = focusId && (data.source.id === focusId || data.target.id === focusId);
    const faint = (hits && !(hits.has(data.source.id) && hits.has(data.target.id)))
      || (!hits && focusId && !lit);
    el.classList.toggle("lit", Boolean(lit));
    el.classList.toggle("faint", Boolean(faint));
  }
  placeLabels();
}

function drawerTarget() {
  const W = svg.clientWidth || window.innerWidth || 960;
  return (stage.classList.contains("dopen") && W > 780) ? Math.min(448, W) : 0;
}

function writeCamera() {
  const { cx, cy } = viewOrigin();
  gRoot.setAttribute("transform", `translate(${cx.toFixed(1)},${cy.toFixed(1)}) scale(${cam.k.toFixed(4)})`);
}

// Called whenever the view may need to move (drawer, resize, highlight).
function applyCamera() {
  kick();
}

function fitGoal() {
  const vis = visibleNodes();
  if (!vis.length) return null;
  const W = svg.clientWidth || window.innerWidth || 960;
  const H = svg.clientHeight || window.innerHeight || 640;
  const dW = drawerTarget();
  const availW = Math.max(240, W - dW - 110);
  const availH = Math.max(220, H - 190);

  let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
  for (const n of vis) {
    const padX = (n.kind === "shape" || n.kind === "edge") ? 70 : 30;
    const padY = (n.kind === "shape" || n.kind === "edge") ? 50 : 26;
    minX = Math.min(minX, n.x - padX);
    maxX = Math.max(maxX, n.x + padX);
    minY = Math.min(minY, n.y - padY);
    maxY = Math.max(maxY, n.y + padY);
  }
  const spanX = Math.max(200, maxX - minX);
  const spanY = Math.max(200, maxY - minY);
  const k = Math.min(1.6, Math.max(0.25, Math.min(availW / spanX, availH / spanY)));
  const midX = (minX + maxX) / 2;
  const midY = (minY + maxY) / 2;
  return { x: -midX * k, y: -midY * k + 10, k };
}

function fitView(immediate = false) {
  const g = fitGoal();
  if (!g) return;
  if (immediate) { cam = g; camGoal = null; writeCamera(); updatePositions(); return; }
  camGoal = g;
  kick();
}

function renderGraph() {
  prepareSim();
  rebuildDom();
  kick();
}

function reheat(a = 0.3) {
  SIM.alpha = Math.max(SIM.alpha, a);
  kick();
}

// One animation loop drives the simulation, the camera glide and the drawer slide.
let rafId = null;
function kick() {
  if (!rafId) rafId = requestAnimationFrame(frame);
}
function frame() {
  rafId = null;
  let busy = false;

  if (simActive()) {
    tickSim();
    busy = true;
  }
  if (pendingFit && SIM.alpha < 0.12 && !dragNode) {
    pendingFit = false;
    fitView();
  }

  const dT = drawerTarget();
  if (Math.abs(dT - drawerOff) > 0.5) {
    drawerOff += (dT - drawerOff) * 0.18;
    busy = true;
  } else drawerOff = dT;

  if (camGoal) {
    const f = 0.12;
    cam.x += (camGoal.x - cam.x) * f;
    cam.y += (camGoal.y - cam.y) * f;
    cam.k *= Math.pow(camGoal.k / cam.k, f);
    if (Math.abs(camGoal.x - cam.x) < 0.5 && Math.abs(camGoal.y - cam.y) < 0.5 && Math.abs(camGoal.k / cam.k - 1) < 0.002) {
      cam = { ...camGoal };
      camGoal = null;
    } else busy = true;
  }

  writeCamera();
  updatePositions();
  if (busy) kick();
}

// Dragging vs clicking & panning
let dragNode = null;
let dragMoved = false;
let dragStart = null;
let panning = false;
let panStart = null;

function screenToWorld(clientX, clientY) {
  const rect = svg.getBoundingClientRect();
  const { cx, cy } = viewOrigin();
  return {
    x: (clientX - rect.left - cx) / cam.k,
    y: (clientY - rect.top - cy) / cam.k,
  };
}

function startDragNode(ev, n) {
  if (ev.button !== 0) return;
  ev.stopPropagation();
  dragNode = n;
  dragMoved = false;
  dragStart = { x: ev.clientX, y: ev.clientY };
  n.fx = n.x;
  n.fy = n.y;
  svg.setPointerCapture(ev.pointerId);
}

// Pinch zoom: track every pointer on the map. A second finger cancels any node
// drag or pan and turns the gesture into zoom-around-the-midpoint plus pan.
const pointers = new Map();
let pinch = null;
function pinchInfo() {
  const [p, q] = [...pointers.values()];
  return { d: Math.hypot(q.x - p.x, q.y - p.y) || 1, mx: (p.x + q.x) / 2, my: (p.y + q.y) / 2 };
}
svg.addEventListener("pointerdown", (ev) => {
  pointers.set(ev.pointerId, { x: ev.clientX, y: ev.clientY });
  if (pointers.size === 2) {
    if (dragNode) { dragNode.fx = null; dragNode.fy = null; dragNode = null; SIM.alphaTarget = 0; }
    panning = false;
    svg.classList.remove("panning");
    dragMoved = true;
    camGoal = null;
    pinch = pinchInfo();
    try { svg.setPointerCapture(ev.pointerId); } catch (_) {}
    ev.stopPropagation();
    ev.preventDefault();
  }
}, { capture: true });

svg.addEventListener("pointerdown", (ev) => {
  if (ev.button !== 0 || dragNode || pinch) return;
  panning = true;
  dragMoved = false;
  camGoal = null;
  panStart = { x: ev.clientX - cam.x, y: ev.clientY - cam.y, sx: ev.clientX, sy: ev.clientY };
  svg.classList.add("panning");
  svg.setPointerCapture(ev.pointerId);
});

svg.addEventListener("pointermove", (ev) => {
  if (pointers.has(ev.pointerId)) pointers.set(ev.pointerId, { x: ev.clientX, y: ev.clientY });
  if (pinch) {
    if (pointers.size < 2) return;
    const now = pinchInfo();
    zoomBy(now.d / pinch.d, now.mx, now.my);
    cam.x += now.mx - pinch.mx;
    cam.y += now.my - pinch.my;
    pinch = now;
    kick();
    return;
  }
  if (dragNode) {
    if (!dragMoved && Math.hypot(ev.clientX - dragStart.x, ev.clientY - dragStart.y) > 4) {
      dragMoved = true;
      SIM.alphaTarget = 0.25;   // keep the neighbourhood warm while held
      pendingFit = false;
      camGoal = null;
    }
    if (dragMoved) {
      const pt = screenToWorld(ev.clientX, ev.clientY);
      dragNode.fx = pt.x;
      dragNode.fy = pt.y;
      kick();
    }
  } else if (panning) {
    if (Math.hypot(ev.clientX - panStart.sx, ev.clientY - panStart.sy) > 4) dragMoved = true;
    cam.x = ev.clientX - panStart.x;
    cam.y = ev.clientY - panStart.y;
    kick();
  }
});

function endPointer(ev) {
  pointers.delete(ev.pointerId);
  if (pinch) {
    if (pointers.size < 2) {
      pinch = null;
      if (pointers.size === 1) {
        // carry on panning with the finger that is still down
        const [p] = pointers.values();
        panning = true;
        panStart = { x: p.x - cam.x, y: p.y - cam.y, sx: p.x, sy: p.y };
      }
    }
    return;
  }
  if (pointers.size > 0) return;
  if (dragNode) {
    const clicked = dragNode;
    dragNode.fx = null;
    dragNode.fy = null;
    dragNode = null;
    SIM.alphaTarget = 0;        // let it cool and glide to rest
    kick();
    if (!dragMoved) openNode(clicked.id);
  } else if (panning) {
    panning = false;
    svg.classList.remove("panning");
    if (!dragMoved) closeDrawer();
  }
}
svg.addEventListener("pointerup", endPointer);
svg.addEventListener("pointercancel", endPointer);

svg.addEventListener("wheel", (ev) => {
  ev.preventDefault();
  const step = Math.max(-0.5, Math.min(0.5, -ev.deltaY * (ev.deltaMode === 1 ? 0.05 : 0.0018)));
  zoomBy(Math.exp(step), ev.clientX, ev.clientY);
}, { passive: false });

function zoomBy(factor, clientX, clientY) {
  camGoal = null;
  const rect = svg.getBoundingClientRect();
  const cx0 = (rect.width - drawerOff) / 2;
  const cy0 = rect.height / 2;
  const mx = (clientX ?? (rect.left + cx0)) - rect.left - cx0;
  const my = (clientY ?? (rect.top + cy0)) - rect.top - cy0;
  const nextK = Math.min(4.0, Math.max(0.2, cam.k * factor));
  const ratio = nextK / cam.k;
  cam.x = mx - (mx - cam.x) * ratio;
  cam.y = my - (my - cam.y) * ratio;
  cam.k = nextK;
  kick();
}

function boot() {
  renderToggles();
  for (const n of nodes) n.seen = showKind[n.kind];
  prepareSim();
  // Settle most of the way off-screen, then let the last stretch play out live
  for (let i = 0; i < 160; i++) tickSim();
  rebuildDom();
  drawerOff = drawerTarget();
  fitView(true);
  pendingFit = true;
  kick();
}

// Markdown renderer
function resolveClientLink(srcPath, href) {
  const clean = href.replace(/^\.\//, "");
  if (nodeByPath[clean]) return nodeByPath[clean];
  const stem = clean.split("/").pop().replace(/\.md$/, "");
  return nodes.find(n => n.stem === stem) || null;
}

function mdLite(text, srcPath) {
  const lines = String(text || "").split("\n");
  let html = "", inUl = false, inOl = false, inBq = false;
  const inline = s => esc(s)
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, (_, lbl, href) => {
      const target = resolveClientLink(srcPath, href);
      if (target) return `<a class="nodelink" data-jump="${esc(target.id)}">${lbl}</a>`;
      return `<span>${lbl}</span>`;
    })
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
    .replace(/\*(.+?)\*/g, "<em>$1</em>")
    .replace(/`([^`]+)`/g, "<code>$1</code>");
  const closeAll = () => {
    if (inUl) { html += "</ul>"; inUl = false; }
    if (inOl) { html += "</ol>"; inOl = false; }
    if (inBq) { html += "</blockquote>"; inBq = false; }
  };
  for (const raw of lines) {
    const ln = raw.trim();
    if (!ln || ln === "---") { closeAll(); continue; }
    if (ln.startsWith("## ") || ln.startsWith("### ")) {
      closeAll();
      html += `<h2>${inline(ln.replace(/^#+\s+/, ""))}</h2>`;
    } else if (ln.startsWith("> ")) {
      if (inUl || inOl) closeAll();
      if (!inBq) { html += "<blockquote>"; inBq = true; }
      html += `<p>${inline(ln.slice(2))}</p>`;
    } else if (ln.startsWith("- ")) {
      if (inOl || inBq) closeAll();
      if (!inUl) { html += "<ul>"; inUl = true; }
      html += `<li>${inline(ln.slice(2))}</li>`;
    } else if (/^\d+\.\s+/.test(ln)) {
      if (inUl || inBq) closeAll();
      if (!inOl) { html += "<ol>"; inOl = true; }
      html += `<li>${inline(ln.replace(/^\d+\.\s+/, ""))}</li>`;
    } else {
      closeAll();
      html += `<p>${inline(ln)}</p>`;
    }
  }
  closeAll();
  return html;
}

function openNode(id) {
  const n = nodeById[id];
  if (!n) return;
  if (!showKind[n.kind]) {
    showKind[n.kind] = true;
    visibilityChanged();
  }
  selectedId = id;
  stage.classList.add("dopen");
  drawer.classList.add("open");
  applyCamera();

  const m = KIND_META[n.kind];
  const connected = links
    .filter(e => e.source.id === id || e.target.id === id)
    .map(e => ({
      other: e.source.id === id ? e.target : e.source,
      rel: e.rel,
    }));

  const subtitle = n.kind === "shape"
    ? `${m.full} · ${plural(n.lineCount, "line", "lines")}`
    : m.full;

  const chipsHtml = connected.length
    ? `<div class="conn-section"><div class="rel-label">Connected (${connected.length})</div><div class="chips">` +
      connected.map(({ other, rel }) => {
        const om = KIND_META[other.kind];
        return `<button type="button" class="chip" data-jump="${esc(other.id)}">
          <i style="background:${om.css}"></i>
          <span>${esc(other.title)}</span>
          <span class="crel">${esc(rel)}</span>
        </button>`;
      }).join("") + `</div></div>`
    : "";

  // Body text comes FIRST, then a direct "Leave a thought" CTA, then connections below
  drawer.innerHTML = `
    <div class="dhead">
      <div>
        <span class="tag" style="background:${m.css}">${esc(subtitle)}</span>
        <h2>${esc(n.title)}</h2>
      </div>
      <button type="button" class="closebtn" id="close-drawer" aria-label="Close">&times;</button>
    </div>
    <div class="path">${esc(n.path)}</div>
    <div class="md">${mdLite(n.body, n.path)}</div>
    <button type="button" class="node-note-btn" id="node-thought-btn">Leave a thought on this node &rarr;</button>
    ${chipsHtml}
    ${n.meta ? `<div class="meta-foot">${esc(n.meta)}</div>` : ""}
  `;
  drawer.scrollTop = 0;

  drawer.querySelector("#close-drawer").onclick = closeDrawer;
  drawer.querySelector("#node-thought-btn").onclick = () => openThoughtModal(n);
  drawer.querySelectorAll("[data-jump]").forEach(el => {
    el.onclick = () => openNode(el.dataset.jump);
  });
}

// Visitor thought composer (pre-filled GitHub Issue + Markdown copy)
const REPO_ISSUES_NEW = "https://github.com/Mqrius/Albedo/issues/new";
const modalBg = document.getElementById("thought-modal");
const modalTargetEl = document.getElementById("modal-target");
const thoughtTextEl = document.getElementById("thought-text");
const thoughtCreditEl = document.getElementById("thought-credit");
const copyStatusEl = document.getElementById("copy-status");
let thoughtTarget = null;
let thoughtKind = "musing";

function renderModalTarget() {
  if (thoughtTarget) {
    modalTargetEl.innerHTML = `About: <strong>${esc(thoughtTarget.title)}</strong> <span>(${esc(thoughtTarget.path)})</span> <button type="button" id="clear-target">make general</button>`;
    modalTargetEl.querySelector("#clear-target").onclick = () => { thoughtTarget = null; renderModalTarget(); };
  } else {
    modalTargetEl.innerHTML = `About: <strong>Albedo (general)</strong>`;
  }
}

function openThoughtModal(node = null) {
  thoughtTarget = node;
  copyStatusEl.textContent = "";
  renderModalTarget();
  modalBg.classList.add("open");
  setTimeout(() => thoughtTextEl.focus(), 40);
}

function closeThoughtModal() {
  modalBg.classList.remove("open");
}

function buildThoughtPayload() {
  const kindLabels = {
    musing: "musing",
    pushback: "pushback / discrepancy",
    visit: "lived case / visit",
    question: "open question",
  };
  const text = thoughtTextEl.value.trim();
  const credit = thoughtCreditEl.value.trim() || "anonymous";
  const targetStr = thoughtTarget
    ? `${thoughtTarget.title} (\`${thoughtTarget.path}\`)`
    : "General / whole map";
  const titleBase = thoughtTarget
    ? `[${thoughtKind}] ${thoughtTarget.title}`
    : `[${thoughtKind}] ${text.split("\n")[0].slice(0, 56) || "Visitor thought"}`;
  const body = [
    `**Kind:** ${kindLabels[thoughtKind] || thoughtKind}`,
    `**Target node:** ${targetStr}`,
    `**Credit preference:** ${credit}`,
    "",
    "---",
    "",
    text || "*(write your thought here)*",
  ].join("\n");
  return { title: titleBase, body, labels: `visitor-thought,${thoughtKind}` };
}

document.getElementById("leave-btn").onclick = () => openThoughtModal(selectedId ? nodeById[selectedId] : null);
document.getElementById("close-modal").onclick = closeThoughtModal;
modalBg.addEventListener("click", (ev) => { if (ev.target === modalBg) closeThoughtModal(); });

document.querySelectorAll("#modal-kinds button").forEach(btn => {
  btn.onclick = () => {
    thoughtKind = btn.dataset.tkind;
    document.querySelectorAll("#modal-kinds button").forEach(b =>
      b.setAttribute("aria-pressed", String(b === btn))
    );
  };
});

document.getElementById("thought-github").onclick = () => {
  const { title, body, labels } = buildThoughtPayload();
  const url = `${REPO_ISSUES_NEW}?title=${encodeURIComponent(title)}&labels=${encodeURIComponent(labels)}&body=${encodeURIComponent(body)}`;
  window.open(url, "_blank", "noopener,noreferrer");
};

document.getElementById("thought-copy").onclick = async () => {
  const { title, body } = buildThoughtPayload();
  const md = `# ${title}\n\n${body}\n`;
  try {
    await navigator.clipboard.writeText(md);
    copyStatusEl.textContent = "Copied!";
  } catch {
    copyStatusEl.textContent = "Copy failed (select text manually)";
  }
};

function closeDrawer() {
  selectedId = null;
  stage.classList.remove("dopen");
  drawer.classList.remove("open");
  applyCamera();
}

// Controls
document.getElementById("zin").onclick = () => zoomBy(1.25);
document.getElementById("zout").onclick = () => zoomBy(0.8);
document.getElementById("zfit").onclick = () => fitView();

const lblBtn = document.getElementById("lbl-btn");
lblBtn.onclick = () => {
  showAllLabels = !showAllLabels;
  lblBtn.setAttribute("aria-pressed", String(showAllLabels));
  updateHighlight();
};

const searchEl = document.getElementById("search");
searchEl.addEventListener("input", () => {
  searchQuery = searchEl.value;
  updateHighlight();
});
searchEl.addEventListener("keydown", (ev) => {
  if (ev.key === "Enter") {
    const hits = searchMatches();
    if (hits && hits.size) openNode([...hits][0]);
  }
});

const themeBtn = document.getElementById("theme-btn");
themeBtn.onclick = () => {
  const root = document.documentElement;
  const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
  root.setAttribute("data-theme", next);
  themeBtn.textContent = next === "dark" ? "Light" : "Dark";
};

window.addEventListener("keydown", (ev) => {
  if (ev.key === "Escape") {
    if (modalBg.classList.contains("open")) closeThoughtModal();
    else if (searchQuery) { searchEl.value = ""; searchQuery = ""; updateHighlight(); }
    else closeDrawer();
  } else if (ev.key === "/" && !modalBg.classList.contains("open") && document.activeElement !== searchEl && document.activeElement.tagName !== "TEXTAREA" && document.activeElement.tagName !== "INPUT") {
    ev.preventDefault();
    searchEl.focus();
  }
});
window.addEventListener("resize", () => { writeCamera(); updatePositions(); });

boot();
</script>
</body>
</html>
"""


def main():
    graph = build_graph()
    OUT.write_text(
        HTML.replace("__DATA_JSON__", json.dumps(graph, ensure_ascii=False)),
        encoding="utf-8",
    )
    c = graph["counts"]
    print(
        f"Wrote {OUT} ({OUT.stat().st_size} bytes) — "
        f"{c['shapes']} shapes, {c['branches']} branches, {c['tests']} tests/sparks, "
        f"{c['edges']} open edges, {c['visits']} visits, {c['findings']} FLAT citations, "
        f"{len(graph['links'])} links"
    )


if __name__ == "__main__":
    main()
