#!/usr/bin/env python3
"""
Build an interactive, zero-dependency network graph view (views/index.html)
directly from core/, visits/, and cited FLAT.md findings.

Scales cleanly to many core shapes via mass-weighted force physics,
quiet orbiting satellites, zoom/focus label LOD, and node-type toggles.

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
        if ln.strip() and not ln.strip().startswith("#")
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
  .zoomgrp button { width: 1.95rem; height: 1.95rem; padding: 0; font-size: 0.95rem; }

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

  .node .lbl {
    font: 500 10.5px var(--mono);
    fill: var(--ink);
    pointer-events: none;
    paint-order: stroke;
    stroke: var(--bg);
    stroke-width: 3.6px;
    stroke-linejoin: round;
    opacity: 0;
    transition: opacity 0.14s;
  }
  .node.show-lbl .lbl { opacity: 0.88; }
  .node.kind-shape .lbl {
    font: 400 16.5px var(--display);
    opacity: 1;
  }
  .node.kind-edge .lbl {
    font: 500 10.5px var(--mono);
    fill: var(--edge);
    opacity: 0.92;
  }
  .node.kind-branch.show-lbl .lbl {
    font: 400 10px var(--mono);
    fill: var(--mute);
    opacity: 0.9;
  }
  .node.kind-branch.neighbor .lbl, .node.kind-branch:hover .lbl, .node.kind-branch.selected .lbl {
    fill: var(--ink);
    opacity: 1;
  }
  .node.kind-finding.show-lbl .lbl {
    font: 400 9.5px var(--mono);
    fill: var(--mute);
    opacity: 0.85;
  }
  .node.hit .lbl { fill: var(--hit); font-weight: 700; opacity: 1; }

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
    <p>Core shapes &amp; open edges form the spine; tap any node to read or reveal its orbit.</p>
  </header>

  <div class="ov ctl">
    <input type="search" id="search" placeholder="Search…" aria-label="Search nodes" autocomplete="off" />
    <button type="button" id="leave-btn" class="accent" title="Leave a thought, visit, or pushback">+ Thought</button>
    <button type="button" id="lbl-btn" aria-pressed="false" title="Show all labels">Labels</button>
    <div class="zoomgrp">
      <button type="button" id="zin" title="Zoom in">+</button>
      <button type="button" id="zout" title="Zoom out">&minus;</button>
      <button type="button" id="zfit" title="Fit map">&#9711;</button>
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

// Place core shapes cleanly spread on a wide ring so many core nodes never start tangled
const shapeList = GRAPH.nodes.filter(n => n.kind === "shape");
const shapePos = new Map();
shapeList.forEach((s, i) => {
  const rad = shapeList.length <= 1 ? 0 : Math.max(135, shapeList.length * 65);
  const ang = (i / shapeList.length) * Math.PI * 2 - Math.PI / 6;
  shapePos.set(s.id, { x: Math.cos(ang) * rad, y: Math.sin(ang) * rad });
});

// Pre-index links to seed satellites near their parent core shape
const parentShapeOf = new Map();
for (const e of GRAPH.links) {
  if (shapePos.has(e.source) && !shapePos.has(e.target) && !parentShapeOf.has(e.target)) {
    parentShapeOf.set(e.target, e.source);
  } else if (shapePos.has(e.target) && !shapePos.has(e.source) && !parentShapeOf.has(e.source)) {
    parentShapeOf.set(e.source, e.target);
  }
}

const nodes = GRAPH.nodes.map((n, i) => {
  const angle = (i / Math.max(1, GRAPH.nodes.length)) * Math.PI * 2;
  let x, y;
  if (shapePos.has(n.id)) {
    ({ x, y } = shapePos.get(n.id));
  } else if (parentShapeOf.has(n.id)) {
    const p = shapePos.get(parentShapeOf.get(n.id));
    const orbit = n.kind === "edge" ? 175 : (n.kind === "branch" ? 95 : 145);
    x = p.x + Math.cos(angle) * orbit + (rand() - 0.5) * 24;
    y = p.y + Math.sin(angle) * orbit + (rand() - 0.5) * 24;
  } else {
    const dist = n.kind === "visit" ? 290 : (n.kind === "finding" ? 340 : 210);
    x = Math.cos(angle) * dist + (rand() - 0.5) * 30;
    y = Math.sin(angle) * dist + (rand() - 0.5) * 30;
  }
  return { ...n, x, y, vx: 0, vy: 0, fx: null, fy: null };
});

const nodeById = Object.fromEntries(nodes.map(n => [n.id, n]));
const nodeByPath = Object.fromEntries(nodes.filter(n => n.kind !== "edge").map(n => [n.path, n]));

const links = GRAPH.links
  .map(e => ({ source: nodeById[e.source], target: nodeById[e.target], rel: e.rel }))
  .filter(e => e.source && e.target);

// State
const showKind = {
  shape: true, edge: true, branch: true,
  stress_test: true, collision: true, visit: true, finding: false,
};
let selectedId = null;
let hoveredId = null;
let showAllLabels = false;
let searchQuery = "";
let cam = { x: 0, y: 0, k: 1 };
let alpha = 1.0;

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
      renderToggles();
      settle(120);
      renderGraph();
      fitView();
    };
  });

  bar.querySelector("#preset-core").onclick = () => {
    const nextCoreOnly = !coreOnlyActive;
    showKind.shape = true;
    showKind.edge = true;
    showKind.branch = !nextCoreOnly;
    showKind.stress_test = !nextCoreOnly;
    showKind.collision = !nextCoreOnly;
    showKind.visit = !nextCoreOnly;
    showKind.finding = false;
    renderToggles();
    settle(120);
    renderGraph();
    fitView();
  };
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

// Mass-weighted force physics:
// - Core shapes strongly repel each other so each gets its own clean territory
// - Grey branches are light satellites with weak pairwise repulsion and gentle springs
//   so they orbit quietly without dragging core shapes or clumping into a knot
function tickSim(stepAlpha) {
  const vis = visibleNodes();
  const vlinks = visibleLinks();
  const n = vis.length;

  for (let i = 0; i < n; i++) {
    const a = vis[i];
    const ma = KIND_META[a.kind];
    for (let j = i + 1; j < n; j++) {
      const b = vis[j];
      const mb = KIND_META[b.kind];
      let dx = b.x - a.x;
      let dy = b.y - a.y;
      let d2 = dx * dx + dy * dy;
      if (d2 < 1) { dx = (rand() - 0.5) * 2; dy = (rand() - 0.5) * 2; d2 = dx * dx + dy * dy; }
      const d = Math.sqrt(d2);

      const bothCore = a.kind === "shape" && b.kind === "shape";
      const bothSmall = (a.kind === "branch" || a.kind === "finding") && (b.kind === "branch" || b.kind === "finding");
      const anySmall = a.kind === "branch" || b.kind === "branch" || a.kind === "finding" || b.kind === "finding";

      const charge = bothCore ? 34000 : bothSmall ? 2600 : anySmall ? 5800 : 14000;
      const force = (charge / d2) * stepAlpha;
      const fx = (dx / d) * force;
      const fy = (dy / d) * force;
      a.vx -= fx / ma.mass; a.vy -= fy / ma.mass;
      b.vx += fx / mb.mass; b.vy += fy / mb.mass;

      // Soft collision radius tailored by prominence
      const minGap = bothCore ? 210 : bothSmall ? 44 : anySmall ? 58 : 108;
      if (d < minGap) {
        const push = ((minGap - d) / d) * 0.36;
        const px = dx * push;
        const py = dy * push;
        a.vx -= px / ma.mass; a.vy -= py / ma.mass;
        b.vx += px / mb.mass; b.vy += py / mb.mass;
      }
    }
  }

  for (const e of vlinks) {
    const a = e.source, b = e.target;
    const ma = KIND_META[a.kind].mass, mb = KIND_META[b.kind].mass;
    const dx = b.x - a.x, dy = b.y - a.y;
    const d = Math.sqrt(dx * dx + dy * dy) || 1;

    let ideal = 155, k = 0.045;
    if (e.rel === "core link") {
      ideal = 270; k = 0.055;
    } else if (e.rel === "open edge") {
      ideal = 195; k = 0.05;
    } else if (e.rel === "beside") {
      ideal = 102; k = 0.032; // light gentle orbit around core shapes
    } else if (e.rel === "cites") {
      ideal = 85; k = 0.03;
    } else if (e.rel === "points to") {
      ideal = 170; k = 0.018; // very soft secondary pull so open edges anchor to core, not satellites
    } else if (a.kind === "branch" && b.kind === "branch") {
      ideal = 80; k = 0.012;  // very weak branch-to-branch pull
    } else if (e.rel === "companion visit") {
      ideal = 115; k = 0.05;
    }

    const pull = (d - ideal) * k * stepAlpha;
    const fx = (dx / d) * pull;
    const fy = (dy / d) * pull;
    a.vx += fx / ma; a.vy += fy / ma;
    b.vx -= fx / mb; b.vy -= fy / mb;
  }

  for (const a of vis) {
    const g = a.kind === "shape" ? 0.022 : (a.kind === "finding" ? 0.006 : 0.011);
    a.vx -= a.x * g * stepAlpha;
    a.vy -= a.y * g * stepAlpha;
  }

  for (const a of vis) {
    if (a.fx != null) { a.x = a.fx; a.vx = 0; }
    else { a.vx *= 0.80; a.x += a.vx; }
    if (a.fy != null) { a.y = a.fy; a.vy = 0; }
    else { a.vy *= 0.80; a.y += a.vy; }
  }
}

function settle(steps = 240) {
  let a = 1.0;
  for (let i = 0; i < steps; i++) {
    tickSim(a);
    a *= 0.985;
  }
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
gRoot.appendChild(gLinks);
gRoot.appendChild(gNodes);
svg.appendChild(gRoot);

let linkEls = [];
let nodeEls = new Map();

function shortLabel(n) {
  if (n.kind === "finding") return n.title;
  const max = n.kind === "shape" ? 34 : 26;
  return n.title.length > max ? n.title.slice(0, max - 1) + "…" : n.title;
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
  linkEls = [];
  nodeEls = new Map();

  for (const e of visibleLinks()) {
    const line = svgEl("line", { class: linkClass(e) });
    gLinks.appendChild(line);
    linkEls.push({ el: line, data: e });
  }

  // Draw small nodes first, core shapes on top so labels & hubs stay crisp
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
    const lbl = svgEl("text", {
      class: "lbl",
      "text-anchor": "middle",
      y: m.r + (n.kind === "shape" ? 19 : 13.5),
    });
    lbl.textContent = shortLabel(n);

    g.appendChild(halo);
    g.appendChild(dot);
    g.appendChild(lbl);

    g.addEventListener("pointerenter", () => { hoveredId = n.id; updateHighlight(); });
    g.addEventListener("pointerleave", () => { if (hoveredId === n.id) { hoveredId = null; updateHighlight(); } });
    g.addEventListener("pointerdown", (ev) => startDragNode(ev, n));

    gNodes.appendChild(g);
    nodeEls.set(n.id, { g, data: n });
  }
  updatePositions();
  updateHighlight();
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
}

function shouldShowLabel(n, isNeighbor, isHit) {
  if (showAllLabels || isNeighbor || isHit) return true;
  if (n.kind === "shape" || n.kind === "edge") return true;
  if (n.kind === "visit" || n.kind === "stress_test" || n.kind === "collision") return cam.k >= 0.95;
  if (n.kind === "branch") return cam.k >= 1.35;
  if (n.kind === "finding") return cam.k >= 1.6;
  return false;
}

function updateHighlight() {
  const focusId = hoveredId || selectedId;
  const hood = focusId ? neighborsOf(focusId) : null;
  const hits = searchMatches();

  for (const { g, data } of nodeEls.values()) {
    const isSel = data.id === selectedId;
    const isHit = hits ? hits.has(data.id) : false;
    const isNeighbor = Boolean(hood && hood.has(data.id));
    const faint = (hits && !isHit) || (!hits && hood && !isNeighbor);
    g.classList.toggle("selected", isSel);
    g.classList.toggle("hit", isHit);
    g.classList.toggle("neighbor", isNeighbor);
    g.classList.toggle("faint", Boolean(faint));
    g.classList.toggle("show-lbl", shouldShowLabel(data, isNeighbor, isHit));
  }

  for (const { el, data } of linkEls) {
    const lit = focusId && (data.source.id === focusId || data.target.id === focusId);
    const faint = (hits && !(hits.has(data.source.id) && hits.has(data.target.id)))
      || (!hits && focusId && !lit);
    el.classList.toggle("lit", Boolean(lit));
    el.classList.toggle("faint", Boolean(faint));
  }
}

function applyCamera() {
  const W = svg.clientWidth || window.innerWidth || 960;
  const H = svg.clientHeight || window.innerHeight || 640;
  const drawerW = (stage.classList.contains("dopen") && W > 780) ? Math.min(448, W) : 0;
  const cx = (W - drawerW) / 2 + cam.x;
  const cy = H / 2 + cam.y;
  gRoot.setAttribute("transform", `translate(${cx.toFixed(1)},${cy.toFixed(1)}) scale(${cam.k.toFixed(4)})`);
  updateHighlight();
}

function fitView() {
  const vis = visibleNodes();
  if (!vis.length) return;
  const W = svg.clientWidth || window.innerWidth || 960;
  const H = svg.clientHeight || window.innerHeight || 640;
  const drawerW = (stage.classList.contains("dopen") && W > 780) ? Math.min(448, W) : 0;
  const availW = Math.max(240, W - drawerW - 110);
  const availH = Math.max(220, H - 175);

  let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
  for (const n of vis) {
    const padX = (n.kind === "shape" || n.kind === "edge") ? 95 : 42;
    const padY = (n.kind === "shape" || n.kind === "edge") ? 45 : 28;
    minX = Math.min(minX, n.x - padX);
    maxX = Math.max(maxX, n.x + padX);
    minY = Math.min(minY, n.y - padY);
    maxY = Math.max(maxY, n.y + padY);
  }
  const spanX = Math.max(200, maxX - minX);
  const spanY = Math.max(200, maxY - minY);
  const k = Math.min(1.2, Math.max(0.28, Math.min(availW / spanX, availH / spanY)));
  const midX = (minX + maxX) / 2;
  const midY = (minY + maxY) / 2;
  cam = { x: -midX * k, y: -midY * k + 6, k };
  applyCamera();
}

function renderGraph() {
  rebuildDom();
  applyCamera();
}

let rafId = null;
function reheat(a = 0.4) {
  alpha = Math.max(alpha, a);
  if (!rafId) rafId = requestAnimationFrame(loop);
}
function loop() {
  rafId = null;
  if (alpha < 0.004) return;
  tickSim(alpha);
  alpha *= 0.93;
  updatePositions();
  rafId = requestAnimationFrame(loop);
}

// Dragging vs clicking & panning
let dragNode = null;
let dragMoved = false;
let dragStart = null;
let panning = false;
let panStart = null;

function screenToWorld(clientX, clientY) {
  const rect = svg.getBoundingClientRect();
  const drawerW = (stage.classList.contains("dopen") && rect.width > 780) ? Math.min(448, rect.width) : 0;
  const cx = (rect.width - drawerW) / 2 + cam.x;
  const cy = rect.height / 2 + cam.y;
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

svg.addEventListener("pointerdown", (ev) => {
  if (ev.button !== 0 || dragNode) return;
  panning = true;
  dragMoved = false;
  panStart = { x: ev.clientX - cam.x, y: ev.clientY - cam.y, sx: ev.clientX, sy: ev.clientY };
  svg.classList.add("panning");
  svg.setPointerCapture(ev.pointerId);
});

svg.addEventListener("pointermove", (ev) => {
  if (dragNode) {
    if (Math.hypot(ev.clientX - dragStart.x, ev.clientY - dragStart.y) > 4) dragMoved = true;
    const pt = screenToWorld(ev.clientX, ev.clientY);
    dragNode.fx = pt.x;
    dragNode.fy = pt.y;
    dragNode.x = pt.x;
    dragNode.y = pt.y;
    reheat(0.3);
    updatePositions();
  } else if (panning) {
    if (Math.hypot(ev.clientX - panStart.sx, ev.clientY - panStart.sy) > 4) dragMoved = true;
    cam.x = ev.clientX - panStart.x;
    cam.y = ev.clientY - panStart.y;
    applyCamera();
  }
});

function endPointer() {
  if (dragNode) {
    const clicked = dragNode;
    dragNode.fx = null;
    dragNode.fy = null;
    dragNode = null;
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
  zoomBy(ev.deltaY < 0 ? 1.12 : 0.89, ev.clientX, ev.clientY);
}, { passive: false });

function zoomBy(factor, clientX, clientY) {
  const rect = svg.getBoundingClientRect();
  const drawerW = (stage.classList.contains("dopen") && rect.width > 780) ? Math.min(448, rect.width) : 0;
  const cx0 = (rect.width - drawerW) / 2;
  const cy0 = rect.height / 2;
  const mx = (clientX ?? (rect.left + cx0)) - rect.left - cx0;
  const my = (clientY ?? (rect.top + cy0)) - rect.top - cy0;
  const nextK = Math.min(4.0, Math.max(0.22, cam.k * factor));
  const ratio = nextK / cam.k;
  cam.x = mx - (mx - cam.x) * ratio;
  cam.y = my - (my - cam.y) * ratio;
  cam.k = nextK;
  applyCamera();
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
    renderToggles();
    renderGraph();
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
document.getElementById("zfit").onclick = fitView;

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
window.addEventListener("resize", applyCamera);

renderToggles();
settle(260);
renderGraph();
fitView();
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
