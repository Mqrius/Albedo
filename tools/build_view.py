#!/usr/bin/env python3
"""
Build an interactive, zero-dependency 3D stratified network graph view (views/index.html)
directly from core/ (shapes, frameworks, branches, stress-tests, collisions), visits/,
and cited FLAT.md findings.

- Stratified 3D z-planes: Core plane (z=+110), Frameworks plane (z=-110), Ground plane (z=-200).
- Focus presets: Core | 3D | Frameworks (dimming the background plane so cores never get crowded).
- views/layout.json gives the core shapes soft home positions on named axes (vibes, draggable),
  can put a shape on its own foundation layer, and weights links 1-3 (touches / informs / load-bearing).
- Frameworks sit on a ring around the core body at the angle of the cores they inform most;
  open edges sit just outside the core body, pointing outward. A soft outline draws the core as one figure.
- First-class clickable annotated links (e.g. Framework <-> Core overlap, additions, and lens bends).
- Smooth d3-force physics, greedy non-overlapping screen-space labels, and mobile pinch-zoom.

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
LAYOUT = REPO / "views" / "layout.json"

# Link weight when views/layout.json doesn't name the pair: 1 touches, 2 informs, 3 load-bearing
DEFAULT_WEIGHTS = {
    "core link": 2, "samples": 2, "open edge": 2, "points to": 2, "open wedge": 1,
    "beside": 2, "stress-tests": 2, "sparks": 2, "cites": 1, "companion visit": 2,
}

CLAIM_ID_RE = re.compile(r"\{#([RTK]\d{4})\}")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+?\.md)\)")
CODE_PATH_RE = re.compile(r"`([A-Za-z0-9_./-]+\.md)`")
ANNOTATED_BULLET_RE = re.compile(r"^-\s+\[[^\]]+\]\(([^)#]+?\.md)\)\s+\*\((.+?)\)\*\s*$", re.M)
FRAMEWORK_CONN_RE = re.compile(r"^###\s+\[([^\]]+)\]\(([^)#]+?\.md)\)\s*\n(.*?)(?=^###\s+|^##\s+|\Z)", re.M | re.S)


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
    if kind in ("shape", "framework"):
        body = body.split("\n---\n", 1)[0].strip()
    core_lines = [
        ln.strip() for ln in body.splitlines()
        if ln.strip() and not ln.strip().startswith("#") and not ln.strip().startswith("**Everyday example")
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
    if "framework" in pair and "shape" in pair:
        return "samples"
    if "framework" in pair and "edge" in pair:
        return "open wedge"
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
    frameworks = load_dir(CORE / "frameworks", "framework")
    branches = load_dir(CORE / "branches", "branch")
    stress_tests = load_dir(CORE / "stress-tests", "stress_test")
    collisions = load_dir(CORE / "collisions", "collision")
    visits = load_dir(VISITS, "visit")
    open_edges = extract_open_edges()

    primary_nodes = shapes + frameworks + branches + stress_tests + collisions + open_edges + visits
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
    edge_by_pair: dict[tuple[str, str], dict] = {}

    def add_edge(src_id: str, dst_id: str, rel: str, note: str = ""):
        if src_id == dst_id:
            return
        key = tuple(sorted((src_id, dst_id)))
        if key in edge_by_pair:
            existing = edge_by_pair[key]
            if note and len(note) > len(existing.get("note") or ""):
                existing["note"] = note
            return
        rec = {"id": f"link:{len(edges)}", "source": src_id, "target": dst_id, "rel": rel}
        if note:
            rec["note"] = note
        edge_by_pair[key] = rec
        edges.append(rec)

    # 0. Structured framework <-> core annotated connection sections (rich link notes!)
    for fw in frameworks:
        for m in FRAMEWORK_CONN_RE.finditer(fw["raw"]):
            ref, note_md = m.group(2), m.group(3).strip()
            target = resolve_ref(fw["path"], ref, by_path, by_stem)
            if target:
                add_edge(fw["id"], target["id"], infer_rel("framework", target["kind"]), note_md)

    # 1. Annotated bullets (e.g. core <-> core descriptions) and general markdown links
    for n in primary_nodes:
        if n["kind"] == "edge":
            continue
        for m in ANNOTATED_BULLET_RE.finditer(n["raw"]):
            target = resolve_ref(n["path"], m.group(1), by_path, by_stem)
            if target:
                add_edge(n["id"], target["id"], infer_rel(n["kind"], target["kind"]), m.group(2).strip())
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

    # 2. Match open attachment points from explicit pointer lines & promote to parent core shapes
    STOP = {"from", "with", "that", "this", "what", "when", "into", "over", "about", "handle", "hold"}
    edge_tokens = []
    for e in open_edges:
        head = re.sub(r"\*+", "", e["title"]).lower().strip()
        words = [w for w in re.findall(r"[a-z]+", head) if len(w) >= 4 and w not in STOP]
        edge_tokens.append((e, head, words))

    def matches_edge(chunk_low: str, head: str, words: list[str]) -> bool:
        if head in chunk_low:
            return True
        if not words:
            return False
        hits = sum(1 for w in words if re.search(rf"\b{re.escape(w)}\b", chunk_low))
        need = len(words) if len(words) <= 2 else 2
        return hits >= need

    for n in primary_nodes:
        for ln in n["raw"].splitlines():
            low_ln = ln.lower()
            if any(k in low_ln for k in ("links to:", "second core shape", "future shape", "attachment point")):
                paren_m = re.search(r"\*\((.+?)\)\*", ln)
                note = paren_m.group(1).strip() if paren_m else ""
                # Match edge targets only in the pointer text before the parenthetical note
                target_part = ln[:paren_m.start()] if paren_m else ln
                for seg in target_part.split("·"):
                    seg_low = seg.lower()
                    for e, head, words in edge_tokens:
                        if e["id"] == n["id"]:
                            continue
                        if matches_edge(seg_low, head, words):
                            rel = "open wedge" if n["kind"] == "framework" else ("open edge" if n["kind"] == "edge" else "points to")
                            add_edge(n["id"], e["id"], rel, note)
                            if n["kind"] not in ("framework", "edge"):
                                for sid in sorted(node_shapes.get(n["id"], ())):
                                    add_edge(sid, e["id"], "open edge")

    for e in open_edges:
        desc_low = (e["title"] + " " + e["body"]).lower()
        for s in shapes:
            if s["stem"].lower() in desc_low or s["title"].lower() in desc_low:
                add_edge(s["id"], e["id"], "open edge")

    # 3. Guarantee every open edge connects to at least one node (core shape or another open edge)
    if shapes:
        default_shape = shapes[0]["id"]
        connected_ids = {e["source"] for e in edges} | {e["target"] for e in edges}
        for oe in open_edges:
            if oe["id"] not in connected_ids:
                add_edge(default_shape, oe["id"], "open edge")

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

    # 5. Starting positions, layers and link weights from views/layout.json
    layout = json.loads(LAYOUT.read_text(encoding="utf-8")) if LAYOUT.exists() else {}
    shape_layout = layout.get("shapes", {})
    for n in clean_nodes:
        spec = shape_layout.get(n.get("stem")) if n["kind"] == "shape" else None
        if spec:
            if "x" in spec and "y" in spec:
                n["anchor"] = [float(spec["x"]), float(spec["y"])]
            if spec.get("layer"):
                n["layer"] = spec["layer"]
    stem_of = {n["id"]: n.get("stem", n["id"]) for n in clean_nodes}
    weights = {}
    for key, w in layout.get("weights", {}).items():
        a, _, b = key.partition("|")
        weights[frozenset((a.strip(), b.strip()))] = int(w)
    for e in edges:
        pair = frozenset((stem_of.get(e["source"]), stem_of.get(e["target"])))
        e["w"] = weights.get(pair, DEFAULT_WEIGHTS.get(e["rel"], 2))

    return {
        "counts": {
            "shapes": len(shapes),
            "frameworks": len(frameworks),
            "branches": len(branches),
            "tests": len(stress_tests) + len(collisions),
            "edges": len(open_edges),
            "visits": len(visits),
            "findings": len(flat_nodes_by_id),
        },
        "nodes": clean_nodes,
        "links": edges,
        "axes": layout.get("axes", {}),
    }


HTML = r"""<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Albedo — Multi-Layer Core Map</title>
<style>
  :root {
    --bg: #f3f4f8;
    --panel: #ffffff;
    --ink: #18212f;
    --mute: #5a6679;
    --line: #d4dae4;
    --glass: rgba(255, 255, 255, 0.88);
    --shape: #0f8c7d;
    --framework: #c26d18;
    --branch: #7b8798;
    --stress_test: #b45309;
    --collision: #c2493b;
    --edge: #5b4bd1;
    --visit: #2563eb;
    --finding: #94a3b8;
    --hit: #c2493b;
    --plane-core: rgba(15, 140, 125, 0.08);
    --plane-fw: rgba(194, 109, 24, 0.08);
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
    --framework: #f5b95b;
    --branch: #6e7f98;
    --stress_test: #e5a94c;
    --collision: #f08a7e;
    --edge: #a497f5;
    --visit: #60a5fa;
    --finding: #4e607c;
    --hit: #f08a7e;
    --plane-core: rgba(95, 211, 196, 0.055);
    --plane-fw: rgba(245, 185, 91, 0.055);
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
    max-width: min(23rem, calc(100% - 40px));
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
    font-size: 0.81rem;
    line-height: 1.38;
  }

  /* Stratum focus switcher (Core | 3D | Frameworks) */
  .strata {
    display: inline-flex;
    padding: 2px;
    border-radius: 99px;
    border: 1px solid var(--line);
    background: var(--glass);
    backdrop-filter: blur(8px);
    gap: 2px;
  }
  .strata button {
    border: 0;
    background: transparent;
    color: var(--mute);
    padding: 0.28rem 0.68rem;
    border-radius: 99px;
    font: 500 0.74rem var(--mono);
    cursor: pointer;
    transition: background 0.16s, color 0.16s;
  }
  .strata button:hover { color: var(--ink); }
  .strata button[aria-pressed="true"] {
    background: var(--ink);
    color: var(--bg);
  }

  /* Bottom node-type toggles */
  .toggles {
    left: 20px;
    bottom: 18px;
    display: flex;
    flex-wrap: wrap;
    gap: 0.36rem;
    max-width: calc(100% - 40px);
    transition: max-width 0.24s ease;
  }
  @media (min-width: 781px) {
    #stage.dopen .toggles { max-width: calc(100% - min(28rem, 100%) - 40px); }
  }
  .toggles button {
    display: inline-flex;
    align-items: center;
    gap: 0.36rem;
    padding: 0.32rem 0.68rem;
    border-radius: 99px;
    border: 1px solid var(--line);
    background: var(--glass);
    backdrop-filter: blur(8px);
    color: var(--ink);
    font: 500 0.73rem var(--mono);
    cursor: pointer;
    white-space: nowrap;
    transition: opacity 0.15s, border-color 0.15s, background 0.15s;
  }
  .toggles button:hover { border-color: var(--mute); }
  .toggles button[aria-pressed="false"] {
    opacity: 0.4;
    color: var(--mute);
    background: transparent;
  }
  .toggles button .cnt { color: var(--mute); font-size: 0.67rem; }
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
  .toggles i.diamond {
    border-radius: 2px;
    transform: rotate(45deg) scale(0.84);
  }
  .toggles .sep {
    width: 1px;
    background: var(--line);
    margin: 0.2rem 0.08rem;
  }

  .ctl {
    right: 20px;
    top: 16px;
    display: flex;
    flex-wrap: wrap;
    gap: 0.36rem;
    justify-content: flex-end;
    align-items: center;
    max-width: min(34rem, calc(100% - 40px));
    transition: right 0.24s ease;
  }
  @media (min-width: 781px) {
    #stage.dopen .ctl { right: calc(min(28rem, 100%) + 20px); }
  }
  .ctl > button, .ctl input[type="search"], .zoomgrp button {
    backdrop-filter: blur(8px);
    background: var(--glass);
    border: 1px solid var(--line);
    color: var(--ink);
    border-radius: 99px;
    font: 500 0.78rem var(--body);
  }
  .ctl > button, .zoomgrp button {
    padding: 0.32rem 0.66rem;
    cursor: pointer;
  }
  .ctl > button:hover, .zoomgrp button:hover { border-color: var(--mute); }
  .ctl > button[aria-pressed="true"] {
    background: var(--ink);
    color: var(--bg);
    border-color: var(--ink);
  }
  .ctl > button.accent {
    border-color: var(--shape);
    color: var(--shape);
  }
  .ctl > button.accent:hover {
    background: var(--shape);
    color: var(--bg);
  }
  .ctl input[type="search"] {
    width: min(11.5rem, 42vw);
    padding: 0.32rem 0.72rem;
    font-weight: 400;
  }
  .ctl input[type="search"]:focus {
    outline: 2px solid var(--hit);
    outline-offset: 1px;
  }
  .zoomgrp { display: inline-flex; gap: 0.2rem; }
  .zoomgrp button {
    width: 1.9rem;
    height: 1.9rem;
    padding: 0;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }

  .mode-hint {
    right: 20px;
    bottom: 20px;
    font: 400 0.7rem var(--mono);
    color: var(--mute);
    pointer-events: none;
    transition: right 0.24s ease;
  }
  @media (min-width: 781px) {
    #stage.dopen .mode-hint { right: calc(min(28rem, 100%) + 20px); }
  }

  /* 3D Plane guides */
  .plane-poly {
    stroke-width: 1;
    stroke-dasharray: 4 6;
    transition: opacity 0.25s;
  }
  .plane-lbl {
    font: 600 9.5px var(--mono);
    letter-spacing: 0.14em;
    text-transform: uppercase;
    pointer-events: none;
    transition: opacity 0.25s;
  }

  /* Links */
  .link-vis {
    stroke: var(--line);
    stroke-width: 1.15;
    pointer-events: none;
    transition: stroke 0.16s, stroke-width 0.16s, opacity 0.2s;
  }
  .link-vis.spine { stroke: var(--shape); stroke-width: 2.1; }
  .link-vis.samples { stroke: var(--framework); stroke-width: 1.05; }
  .link-vis.open-edge { stroke: var(--edge); stroke-width: 1.4; stroke-dasharray: 4 4; }
  .link-vis.open-wedge { stroke: var(--edge); stroke-width: 1.0; stroke-dasharray: 2.5 4.5; }
  .link-vis.branch-link { stroke: var(--branch); stroke-width: 0.95; }
  .link-vis.dashed { stroke-dasharray: 5 4; }
  .link-vis.dotted { stroke-dasharray: 2.5 4; }
  .link-vis.lit { stroke: var(--ink) !important; stroke-width: 2.2 !important; }
  .link-vis.selected { stroke: var(--shape) !important; stroke-width: 2.8 !important; }

  .link-hit {
    stroke: transparent;
    stroke-width: 14;
    fill: none;
    cursor: pointer;
  }
  .link-mid {
    pointer-events: none;
    transition: opacity 0.16s, r 0.16s;
  }

  /* Nodes */
  .node { cursor: pointer; }
  .node .halo { opacity: 0.16; transition: opacity 0.15s; }
  .node.kind-branch .halo, .node.kind-finding .halo { opacity: 0; }
  .node:hover .halo, .node.selected .halo { opacity: 0.38; }
  .node.selected .dot { stroke: var(--ink) !important; stroke-width: 2.4 !important; }
  .node.hit .dot { stroke: var(--hit) !important; stroke-width: 2.6 !important; }

  /* Screen-space labels */
  .lblg { pointer-events: none; opacity: 0; transition: opacity 0.14s; }
  .lblg.on { pointer-events: auto; cursor: pointer; opacity: 0.92; }
  .lblg.on.quiet { opacity: 0.14; }
  .lblg .lbl {
    font-family: var(--body);
    font-weight: 500;
    fill: var(--ink);
    paint-order: stroke;
    stroke: var(--bg);
    stroke-width: 3.6px;
    stroke-linejoin: round;
  }
  .lblg.kind-shape .lbl { font-weight: 600; }
  .lblg.kind-framework .lbl { font-weight: 600; fill: var(--framework); }
  .core-occluder { fill: var(--bg); fill-opacity: 0.72; pointer-events: none; transition: opacity 0.25s; }
  .core-body { fill: var(--shape); fill-opacity: 0.07; stroke: var(--shape); stroke-opacity: 0.35; stroke-width: 1.2; pointer-events: none; }
  .axis-lbl { font: 500 10.5px var(--body); letter-spacing: 0.14em; text-transform: uppercase; fill: var(--mute); pointer-events: none; }
  .lblg.kind-edge .lbl { fill: var(--edge); }
  .lblg.kind-branch .lbl { font-weight: 400; fill: var(--mute); }
  .lblg.kind-branch.neighbor .lbl, .lblg.kind-branch:hover .lbl, .lblg.kind-branch.selected .lbl { fill: var(--ink); }
  .lblg.kind-finding .lbl { font-weight: 400; fill: var(--mute); }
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
    font: 400 1.5rem/1.15 var(--display);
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
    font: 600 0.65rem var(--mono);
    letter-spacing: 0.07em;
    text-transform: uppercase;
    padding: 0.14rem 0.5rem;
    border-radius: 99px;
    color: var(--bg);
  }
  .path {
    font: 400 0.74rem/1.4 var(--mono);
    color: var(--mute);
    margin-bottom: 0.85rem;
    overflow-wrap: anywhere;
  }
  .md {
    font-size: 0.94rem;
    line-height: 1.62;
    overflow-wrap: anywhere;
  }
  .md h2, .md h3 {
    font: 600 0.78rem var(--mono);
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--mute);
    margin: 1.1rem 0 0.4rem;
  }
  .md p { margin: 0 0 0.72rem; }
  .md ul, .md ol { margin: 0 0 0.75rem; padding-left: 1.2rem; }
  .md li { margin-bottom: 0.45rem; }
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
  .link-endpoints {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.4rem;
    margin-bottom: 0.9rem;
  }
  .link-endpoints .arrow { color: var(--mute); font: 500 0.85rem var(--mono); }
  .conn-section {
    margin-top: 1.15rem;
    padding-top: 0.85rem;
    border-top: 1px solid var(--line);
  }
  .rel-label {
    font: 500 0.68rem var(--mono);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--mute);
    margin: 0 0 0.48rem;
  }
  .chips { display: flex; flex-wrap: wrap; gap: 0.36rem; }
  .chip-wrap {
    display: inline-flex;
    align-items: stretch;
    border-radius: 99px;
    border: 1px solid var(--line);
    overflow: hidden;
    max-width: 100%;
  }
  .chip-wrap:hover { border-color: var(--mute); }
  .chip {
    display: inline-flex;
    align-items: center;
    gap: 0.36rem;
    font: 400 0.78rem var(--body);
    padding: 0.24rem 0.58rem;
    border: 0;
    background: transparent;
    color: var(--ink);
    cursor: pointer;
    text-align: left;
  }
  .chip i { flex: none; width: 0.5rem; height: 0.5rem; border-radius: 50%; }
  .chip i.diamond { border-radius: 1.5px; transform: rotate(45deg) scale(0.84); }
  .chip .crel { font: 400 0.67rem var(--mono); color: var(--mute); }
  .chip-note-btn {
    border: 0;
    border-left: 1px solid var(--line);
    background: rgba(148, 163, 184, 0.08);
    color: var(--shape);
    font: 500 0.68rem var(--mono);
    padding: 0 0.52rem;
    cursor: pointer;
    white-space: nowrap;
  }
  .chip-note-btn:hover { background: var(--shape); color: var(--bg); }
  .meta-foot {
    margin-top: 1.1rem;
    padding-top: 0.7rem;
    border-top: 1px solid var(--line);
    font: 400 0.74rem/1.45 var(--mono);
    color: var(--mute);
  }
  .node-note-btn {
    margin-top: 0.95rem;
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
  .node-note-btn:hover { background: var(--shape); color: var(--bg); }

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
  .modal-head h2 { font: 400 1.55rem/1.1 var(--display); margin: 0; }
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
  .kind-row { display: flex; flex-wrap: wrap; gap: 0.35rem; margin-bottom: 0.8rem; }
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
  .modal-actions { display: flex; flex-wrap: wrap; gap: 0.5rem; align-items: center; }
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
  .copy-status { font: 400 0.74rem var(--mono); color: var(--shape); }

  @media (max-width: 780px) {
    .brand { left: 14px; top: 12px; }
    .brand p, .mode-hint { display: none; }
    .ctl { right: 12px; top: 12px; max-width: calc(100% - 110px); }
    .ctl input[type="search"] { width: 7.5rem; }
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
      height: 72%;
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
  <svg id="graph" role="img" aria-label="Interactive 3D multi-layer map of Albedo's core shapes, frameworks, branches, stress-tests, and visits."></svg>

  <header class="ov brand">
    <h1>Albedo</h1>
    <p>Different therapies, traditions, and sciences each see part of how minds work. Switch layers or click any node or glowing thread to inspect how they meet.</p>
  </header>

  <div class="ov ctl">
    <div class="strata" id="strata" role="group" aria-label="Layer focus">
      <button type="button" data-focus="core" aria-pressed="false" title="Focus on core shapes (frameworks ghosted below)">Core</button>
      <button type="button" data-focus="strata" aria-pressed="true" title="Tilted 3D view showing both layers (drag to orbit)">3D</button>
      <button type="button" data-focus="frameworks" aria-pressed="false" title="Focus on frameworks & worldviews (core shapes ghosted behind)">Frameworks</button>
    </div>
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
  <div class="ov mode-hint" id="mode-hint">Drag to orbit 3D · Shift-drag to pan · Hover a node or click a link to inspect</div>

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

// Three vertical 3D strata:
//   core plane (z = +110): core shapes, open edges, branches, tests, sparks
//   framework plane (z = -110): worldviews & frameworks
//   ground plane (z = -205): human visits & FLAT library citations
const LAYER_Z = {
  shape: 110, edge: 110, branch: 110, stress_test: 110, collision: 110,
  framework: -110,
  visit: -205, finding: -205,
  foundation: 300,
};

const STRATUM = {
  shape: "core", edge: "core", branch: "core", stress_test: "core", collision: "core",
  framework: "framework",
  visit: "ground", finding: "ground",
};

// Positions come from views/layout.json: axes from -1..1, scaled to world units.
const AXIS_SCALE = 300;
const AXES = GRAPH.axes || {};

const KIND_META = {
  shape:       { label: "Core",       full: "Core shape",    css: "var(--shape)",       r: 16.5, shape: "circle"  },
  framework:   { label: "Frameworks", full: "Framework",     css: "var(--framework)",   r: 13.5, shape: "diamond" },
  edge:        { label: "Open edges", full: "Open edge",     css: "var(--edge)",        r: 10.5, shape: "ring"    },
  branch:      { label: "Branches",   full: "Branch",        css: "var(--branch)",      r: 5.6,  shape: "circle"  },
  stress_test: { label: "Tests",      full: "Stress-test",   css: "var(--stress_test)", r: 8.2,  shape: "circle"  },
  collision:   { label: "Sparks",     full: "Collision",     css: "var(--collision)",   r: 8.2,  shape: "circle"  },
  visit:       { label: "Visits",     full: "Human visit",   css: "var(--visit)",       r: 9,    shape: "circle"  },
  finding:     { label: "FLAT",       full: "FLAT citation", css: "var(--finding)",     r: 4.2,  shape: "circle"  },
};

function mulberry32(seed) {
  return function() {
    let t = seed += 0x6D2B79F5;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rand = mulberry32(20261201);

// Seed core shapes cleanly on a wide ring; frameworks underneath their connected shapes
const shapeList = GRAPH.nodes.filter(n => n.kind === "shape");
const shapePos = new Map();
shapeList.forEach((s, i) => {
  const rad = shapeList.length <= 1 ? 0 : Math.max(135, shapeList.length * 58);
  const ang = (i / shapeList.length) * Math.PI * 2 - Math.PI / 6;
  shapePos.set(s.id, s.anchor
    ? { x: s.anchor[0] * AXIS_SCALE, y: s.anchor[1] * AXIS_SCALE }
    : { x: Math.cos(ang) * rad, y: Math.sin(ang) * rad });
});

const parentShapesOf = new Map();
for (const e of GRAPH.links) {
  if (shapePos.has(e.source) && !shapePos.has(e.target)) {
    if (!parentShapesOf.has(e.target)) parentShapesOf.set(e.target, []);
    parentShapesOf.get(e.target).push(e.source);
  } else if (shapePos.has(e.target) && !shapePos.has(e.source)) {
    if (!parentShapesOf.has(e.source)) parentShapesOf.set(e.source, []);
    parentShapesOf.get(e.source).push(e.target);
  }
}

const nodes = GRAPH.nodes.map((n) => {
  const ang = rand() * Math.PI * 2;
  let x, y;
  if (shapePos.has(n.id)) {
    ({ x, y } = shapePos.get(n.id));
  } else if (parentShapesOf.has(n.id)) {
    const ps = parentShapesOf.get(n.id).map(id => shapePos.get(id));
    const ax = ps.reduce((s, p) => s + p.x, 0) / ps.length;
    const ay = ps.reduce((s, p) => s + p.y, 0) / ps.length;
    const orbit = n.kind === "framework" ? (70 + rand() * 75) : (55 + rand() * 65);
    x = ax + Math.cos(ang) * orbit;
    y = ay + Math.sin(ang) * orbit;
  } else {
    const dist = 160 + rand() * 110;
    x = Math.cos(ang) * dist;
    y = Math.sin(ang) * dist;
  }
  const home = n.anchor ? { x: n.anchor[0] * AXIS_SCALE, y: n.anchor[1] * AXIS_SCALE } : null;
  if (home) { x = home.x; y = home.y; }
  const stratum = n.layer === "foundation" ? "foundation" : (STRATUM[n.kind] || "core");
  return {
    ...n,
    home, userHome: false, stratum,
    x, y, z: (n.layer === "foundation" ? LAYER_Z.foundation : LAYER_Z[n.kind]) ?? 0,
    vx: 0, vy: 0, fx: null, fy: null,
    seen: false,
    sx: 0, sy: 0, depth: 0, persp: 1,
  };
});

const nodeById = Object.fromEntries(nodes.map(n => [n.id, n]));
const nodeByPath = Object.fromEntries(nodes.filter(n => n.kind !== "edge").map(n => [n.path, n]));

const links = GRAPH.links
  .map(e => ({ id: e.id, source: nodeById[e.source], target: nodeById[e.target], rel: e.rel, note: e.note || "", w: e.w || 2 }))
  .filter(e => e.source && e.target);
const linkById = Object.fromEntries(links.map(l => [l.id, l]));

// State
const showKind = {
  shape: true, framework: true, edge: true, branch: true,
  stress_test: false, collision: false, visit: false, finding: false,
};
let focusLayer = "strata";   // "core" | "strata" | "frameworks"
let selectedId = null;       // node id
let selectedLinkId = null;   // link id
let hoveredId = null;
let hoveredLinkId = null;
let showAllLabels = false;
let searchQuery = "";

const FOCUS_ANGLES = {
  core:       { yaw: -0.09, pitch: 0.22 },
  strata:     { yaw: -0.46, pitch: 0.98 },
  frameworks: { yaw:  0.09, pitch: 0.22 },
};

let cam = { x: 0, y: 0, k: 1, yaw: FOCUS_ANGLES.strata.yaw, pitch: FOCUS_ANGLES.strata.pitch };
let camGoal = null;
let drawerOff = 0;
let pendingFit = false;

const stage = document.getElementById("stage");
const svg = document.getElementById("graph");
const drawer = document.getElementById("drawer");
const modeHint = document.getElementById("mode-hint");

function esc(s) {
  return String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

function plural(n, one, many) {
  return `${n} ${n === 1 ? one : many}`;
}

const kindCounts = {};
for (const n of nodes) kindCounts[n.kind] = (kindCounts[n.kind] || 0) + 1;

function layerDimFactor(kind) {
  const s = STRATUM[kind] || "core";
  if (focusLayer === "core") return s === "core" ? 1 : (s === "framework" ? 0.27 : 0.45);
  if (focusLayer === "frameworks") return s === "framework" ? 1 : (s === "core" ? 0.28 : 0.5);
  return 1; // "strata" 3D view: all layers vibrant
}

function setFocusLayer(mode) {
  fling = null;
  focusLayer = mode;
  if (mode === "frameworks" && !showKind.framework) {
    showKind.framework = true;
    visibilityChanged();
  }
  document.querySelectorAll("#strata button").forEach(b =>
    b.setAttribute("aria-pressed", String(b.dataset.focus === mode))
  );
  modeHint.textContent = mode === "strata"
    ? "Drag to orbit 3D · Shift-drag to pan · Click any glowing thread to inspect"
    : "Drag to pan · Shift-drag to orbit 3D · Click a link to inspect";
  const ang = FOCUS_ANGLES[mode];
  const fg = fitGoal(ang.yaw, ang.pitch);
  if (fg) camGoal = { ...fg, yaw: ang.yaw, pitch: ang.pitch };
  else camGoal = { ...cam, yaw: ang.yaw, pitch: ang.pitch };
  updateHighlight();
  kick();
}

document.querySelectorAll("#strata button").forEach(btn => {
  btn.onclick = () => setFocusLayer(btn.dataset.focus);
});

function renderToggles() {
  const order = ["shape", "framework", "edge", "branch", "stress_test", "collision", "visit", "finding"];
  const bar = document.getElementById("toggles");
  const spineOnly = showKind.shape && showKind.edge && !showKind.branch && !showKind.stress_test && !showKind.collision && !showKind.visit && !showKind.finding;

  const pills = order
    .filter(k => (kindCounts[k] || 0) > 0)
    .map(k => {
      const m = KIND_META[k];
      const cls = m.shape === "ring" ? "ring" : (m.shape === "diamond" ? "diamond" : "");
      const style = m.shape === "ring" ? "" : `style="background:${m.css}"`;
      return `<button type="button" data-kind="${k}" aria-pressed="${showKind[k]}"><i class="${cls}" ${style}></i>${m.label} <span class="cnt">${kindCounts[k]}</span></button>`;
    });

  bar.innerHTML = pills.join("") +
    `<span class="sep"></span>` +
    `<button type="button" id="preset-core" aria-pressed="${spineOnly}" title="Show only Core shapes, Frameworks, and Open edges">Spine only</button>`;

  bar.querySelectorAll("button[data-kind]").forEach(btn => {
    btn.onclick = () => {
      const k = btn.dataset.kind;
      showKind[k] = !showKind[k];
      visibilityChanged();
    };
  });

  bar.querySelector("#preset-core").onclick = () => {
    const nextSpine = !spineOnly;
    showKind.shape = true;
    showKind.framework = true;
    showKind.edge = true;
    showKind.branch = !nextSpine;
    showKind.stress_test = false;
    showKind.collision = false;
    showKind.visit = false;
    showKind.finding = false;
    visibilityChanged();
  };
}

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
      n.x = ax + Math.cos(ang) * 24;
      n.y = ay + Math.sin(ang) * 24;
    }
    n.vx = n.vy = 0;
  }
  for (const n of nodes) n.seen = showKind[n.kind];
}

function visibilityChanged() {
  renderToggles();
  placeNewcomers();
  renderGraph();
  reheat(0.55);
  pendingFit = true;
}

function visibleNodes() { return nodes.filter(n => showKind[n.kind]); }
function visibleLinks() { return links.filter(e => showKind[e.source.kind] && showKind[e.target.kind]); }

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
// Stratified d3-force layout:
// - Nodes on the SAME z-plane repel strongly so each layer stays spacious.
// - Nodes on DIFFERENT z-planes barely repel (0.14x), so frameworks sit cleanly
//   underneath the core shapes they sample without shoving the core plane around.
// ---------------------------------------------------------------------------
const SIM = {
  alpha: 1,
  alphaTarget: 0,
  alphaMin: 0.002,
  alphaDecay: 1 - Math.pow(0.002, 1 / 340),
  velocityDecay: 0.42,
};

const CHARGE = {
  shape: -540, framework: -420, edge: -260,
  visit: -170, stress_test: -150, collision: -150, branch: -92, finding: -45,
};
const ROOM = {
  shape: 36, framework: 34, edge: 20,
  visit: 14, stress_test: 13, collision: 13, branch: 9, finding: 6,
};
const CHARGE_MAX_D2 = 540 * 540;

function linkSpec(e) {
  switch (e.rel) {
    case "core link":       return [225, 0.55];
    case "samples":         return [55,  0.03]; // frameworks sit on their ring; this only nudges
    case "open edge":       return [155, 0.06];
    case "open wedge":      return [140, 0.02];
    case "points to":       return [190, 0.04];
    case "beside":          return [80,  0.80];
    case "cites":           return [44,  0.65];
    case "stress-tests":
    case "sparks":          return [95,  0.50];
    case "companion visit": return [95,  0.45];
    default:
      if (e.source.kind === "branch" && e.target.kind === "branch") return [70, 0.2];
      return [105, 0.4];
  }
}

// ---------------------------------------------------------------------------
// Homes: soft anchors each node is pulled toward, never pinned to.
// - Core shapes: their layout.json coordinates.
// - Frameworks: a ring around the core body on their own layer, each at the
//   angle of the cores it informs most (lenses looking in at the core).
// - Open edges: just outside the core body, in the direction of their cores.
// Dragging a node and letting go makes the drop point its new home.
// ---------------------------------------------------------------------------
const W_SPRING = { 1: 0.4, 2: 1, 3: 1.3 };
let coreCentre = { x: 0, y: 0 };
let coreRadius = 120;

function spreadAngles(items, minGap) {
  // items: [{ang}], keep order, push apart until every neighbour is >= minGap
  if (items.length < 2) return;
  items.sort((a, b) => a.ang - b.ang);
  for (let iter = 0; iter < 60; iter++) {
    let moved = false;
    for (let i = 0; i < items.length; i++) {
      const a = items[i], b = items[(i + 1) % items.length];
      let gap = b.ang - a.ang;
      if (i === items.length - 1) gap += Math.PI * 2;
      if (gap < minGap) {
        const push = (minGap - gap) / 2;
        a.ang -= push; b.ang += push;
        moved = true;
      }
    }
    if (!moved) break;
  }
}

function computeHomes() {
  const cores = nodes.filter(n => n.kind === "shape" && n.stratum === "core" && showKind.shape);
  const pos = n => (n.userHome || !n.home) ? { x: n.x, y: n.y } : n.home;
  if (cores.length) {
    coreCentre = {
      x: cores.reduce((s, n) => s + pos(n).x, 0) / cores.length,
      y: cores.reduce((s, n) => s + pos(n).y, 0) / cores.length,
    };
    coreRadius = Math.max(90, ...cores.map(n => Math.hypot(pos(n).x - coreCentre.x, pos(n).y - coreCentre.y)));
  }
  const ringFor = (kind, radius, gap) => {
    const items = [];
    for (const n of nodes) {
      if (n.kind !== kind || n.userHome) continue;
      let sx = 0, sy = 0, sw = 0;
      for (const e of links) {
        const o = e.source === n ? e.target : (e.target === n ? e.source : null);
        if (!o || o.kind !== "shape") continue;
        const p = pos(o);
        sx += (p.x - coreCentre.x) * e.w; sy += (p.y - coreCentre.y) * e.w; sw += e.w;
      }
      const has = sw > 0 && Math.hypot(sx, sy) > 1e-3;
      items.push({ n, ang: has ? Math.atan2(sy, sx) : rand() * Math.PI * 2 });
    }
    spreadAngles(items, Math.min(gap, (Math.PI * 2) / Math.max(1, items.length) * 0.9));
    for (const it of items) {
      it.n.home = { x: coreCentre.x + Math.cos(it.ang) * radius, y: coreCentre.y + Math.sin(it.ang) * radius };
    }
  };
  ringFor("framework", coreRadius + 130, 0.55);
  ringFor("edge", coreRadius + 150, 0.42);
}

let simNodes = [];
let simLinks = [];
function prepareSim() {
  computeHomes();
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
    // Cross-plane framework->shape spring moves the framework much more than the core shape
    let bias = ds / (ds + dt);
    if (e.source.kind === "framework" && e.target.kind === "shape") bias = 0.12;
    else if (e.source.kind === "shape" && e.target.kind === "framework") bias = 0.88;
    return {
      s: e.source, t: e.target, dist,
      strength: (stiff * (W_SPRING[e.w] || 1)) / Math.min(ds, dt),
      bias,
    };
  });
}

function tickSim() {
  const a = SIM.alpha;
  for (const l of simLinks) {
    const s = l.s, t = l.t;
    let dx = t.x + t.vx - s.x - s.vx;
    let dy = t.y + t.vy - s.y - s.vy;
    const d = Math.sqrt(dx * dx + dy * dy) || 1e-3;
    const k = ((d - l.dist) / d) * a * l.strength;
    dx *= k; dy *= k;
    t.vx -= dx * l.bias;       t.vy -= dy * l.bias;
    s.vx += dx * (1 - l.bias); s.vy += dy * (1 - l.bias);
  }

  const n = simNodes.length;
  for (let i = 0; i < n; i++) {
    const p = simNodes[i];
    const sp = p.stratum;
    for (let j = i + 1; j < n; j++) {
      const q = simNodes[j];
      const samePlane = sp === q.stratum;
      let dx = q.x - p.x, dy = q.y - p.y;
      let d2 = dx * dx + dy * dy;
      if (d2 < 1e-6) { dx = (rand() - 0.5) * 1e-2; dy = (rand() - 0.5) * 1e-2; d2 = dx * dx + dy * dy; }
      if (d2 < CHARGE_MAX_D2) {
        const planeScale = samePlane ? 1 : 0.14;
        const w = (a * planeScale) / Math.max(d2, 100);
        p.vx += dx * CHARGE[q.kind] * w; p.vy += dy * CHARGE[q.kind] * w;
        q.vx -= dx * CHARGE[p.kind] * w; q.vy -= dy * CHARGE[p.kind] * w;
      }
      if (samePlane) {
        const room = ROOM[p.kind] + ROOM[q.kind];
        if (d2 < room * room) {
          const d = Math.sqrt(d2);
          const push = ((room - d) / d) * 0.52;
          const rp = ROOM[p.kind] ** 2, rq = ROOM[q.kind] ** 2;
          const share = rq / (rp + rq);
          p.vx -= dx * push * share;       p.vy -= dy * push * share;
          q.vx += dx * push * (1 - share); q.vy += dy * push * (1 - share);
        }
      }
    }
  }

  for (const p of simNodes) {
    if (p.flying) continue;   // a thrown node ignores its anchor until it lands
    if (p.home) {
      const h = p.kind === "shape" ? 0.09 : 0.06;
      p.vx += (p.home.x - p.x) * h * a;
      p.vy += (p.home.y - p.y) * h * a;
      continue;
    }
    const g = p.kind === "shape" ? 0.028 : (p.kind === "framework" ? 0.024 : 0.016);
    p.vx += (coreCentre.x - p.x) * g * a;
    p.vy += (coreCentre.y - p.y) * g * a;
  }

  const keep = 1 - SIM.velocityDecay;
  for (const p of simNodes) {
    if (p.flying) {
      // Thrown: glide on the throw's own speed, deaf to the other forces
      // (the rest of the graph still reacts to it), then settle where it lands
      p.flying.vx *= THROW_KEEP; p.flying.vy *= THROW_KEEP;
      p.vx = p.flying.vx; p.vy = p.flying.vy;
      p.x += p.vx; p.y += p.vy;
      if (Math.hypot(p.vx, p.vy) < 0.3) { p.vx = p.vy = 0; land(p); }
      continue;
    }
    if (p.fx != null) { p.x = p.fx; p.vx = 0; } else { p.vx *= keep; p.x += p.vx; }
    if (p.fy != null) { p.y = p.fy; p.vy = 0; } else { p.vy *= keep; p.y += p.vy; }
  }
  SIM.alpha += (SIM.alphaTarget - SIM.alpha) * SIM.alphaDecay;
}

function simActive() { return SIM.alpha >= SIM.alphaMin || SIM.alphaTarget > 0 || simNodes.some((p) => p.flying); }

// ---------------------------------------------------------------------------
// True 3D perspective projection (horizontal strata at z = +110, -110, -205)
// ---------------------------------------------------------------------------
const FOCAL = 1150;

function viewOrigin() {
  const W = svg.clientWidth || window.innerWidth || 960;
  const H = svg.clientHeight || window.innerHeight || 640;
  return { W, H, cx: (W - drawerOff) / 2 + cam.x, cy: H / 2 + cam.y };
}

function projectPoint(px, py, pz, yaw = cam.yaw, pitch = cam.pitch, k = cam.k, origin = null) {
  const cy = Math.cos(yaw), sy = Math.sin(yaw);
  const rx = px * cy - py * sy;
  const ry = px * sy + py * cy;
  const cp = Math.cos(pitch), sp = Math.sin(pitch);
  const py2 = ry * cp - pz * sp;
  const depth = ry * sp + pz * cp;
  const persp = FOCAL / Math.max(300, FOCAL - depth);
  const o = origin || viewOrigin();
  return {
    sx: o.cx + rx * k * persp,
    sy: o.cy + py2 * k * persp,
    depth,
    persp,
  };
}

// Inverse-project screen coords onto horizontal plane z = planeZ (for smooth 3D node dragging)
function screenToPlane(clientX, clientY, planeZ) {
  const rect = svg.getBoundingClientRect();
  const o = viewOrigin();
  const u = (clientX - rect.left - o.cx) / cam.k;
  const v = (clientY - rect.top - o.cy) / cam.k;
  const cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
  // Solve: v = (ry*cp - planeZ*sp) * FOCAL / (FOCAL - (ry*sp + planeZ*cp))
  const denom = FOCAL * cp + v * sp;
  const ry = Math.abs(denom) < 1e-4 ? 0 : (v * (FOCAL - planeZ * cp) + FOCAL * planeZ * sp) / denom;
  const depth = ry * sp + planeZ * cp;
  const persp = FOCAL / Math.max(300, FOCAL - depth);
  const rx = u / persp;
  const cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw);
  return {
    x: rx * cy + ry * sy,
    y: -rx * sy + ry * cy,
  };
}

// Build persistent SVG layers
const NS = "http://www.w3.org/2000/svg";
function svgEl(tag, attrs = {}) {
  const el = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, String(v));
  return el;
}

const gPlanes = svgEl("g", { class: "planes" });
const gLinks = svgEl("g");
const gNodes = svgEl("g");
const gLabels = svgEl("g", { class: "labels" });
// Draw order follows the layers: everything under the core plane, then the core
// outline (which partly covers what lies beneath it), then the core and above.
const gLinksBelow = svgEl("g");
const gNodesBelow = svgEl("g");
const gBody = svgEl("g", { class: "body-layer" });
svg.appendChild(gPlanes);
svg.appendChild(gLinksBelow);
svg.appendChild(gNodesBelow);
svg.appendChild(gBody);
svg.appendChild(gLinks);
svg.appendChild(gNodes);
svg.appendChild(gLabels);
const isBelowCore = n => n.stratum === "framework" || n.stratum === "ground";

// Translucent 3D stratum plane guides (visible when tilted)
function makePlaneGuide(z, fillVar, strokeVar, label) {
  const poly = svgEl("polygon", { class: "plane-poly", fill: fillVar, stroke: strokeVar });
  const text = svgEl("text", { class: "plane-lbl", fill: strokeVar });
  text.textContent = label;
  gPlanes.appendChild(poly);
  gPlanes.appendChild(text);
  return { z, poly, text };
}
const planeCore = makePlaneGuide(110, "var(--plane-core)", "var(--shape)", "CORE LAYER");
const planeFw = makePlaneGuide(-110, "var(--plane-fw)", "var(--framework)", "FRAMEWORKS LAYER");
const hasFoundation = nodes.some(n => n.stratum === "foundation");
const planeFound = hasFoundation ? makePlaneGuide(LAYER_Z.foundation, "var(--plane-core)", "var(--shape)", "FOUNDATION") : null;

// Axis names written along the edges of the core layer
const axisLabels = [];
if (AXES.show_labels && AXES.x) {
  axisLabels.push({ text: AXES.x[0], x: -1.12, y: 0 }, { text: AXES.x[1], x: 1.12, y: 0 });
}
if (AXES.show_labels && AXES.y) {
  axisLabels.push({ text: AXES.y[0], x: 0, y: -1.12 }, { text: AXES.y[1], x: 0, y: 1.12 });
}
for (const a of axisLabels) {
  a.el = svgEl("text", { class: "axis-lbl", "text-anchor": "middle" });
  a.el.textContent = a.text;
  gPlanes.appendChild(a.el);
}

// The core body: one soft outline around all core shapes, so the thesis reads as a single figure
const coreOccluder = svgEl("path", { class: "core-occluder" });
const coreBody = svgEl("path", { class: "core-body" });
gBody.appendChild(coreOccluder);
gBody.appendChild(coreBody);

function convexHull(pts) {
  const p = [...pts].sort((a, b) => a.x - b.x || a.y - b.y);
  if (p.length < 3) return p;
  const cross = (o, a, b) => (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x);
  const lower = [], upper = [];
  for (const q of p) { while (lower.length >= 2 && cross(lower[lower.length - 2], lower[lower.length - 1], q) <= 0) lower.pop(); lower.push(q); }
  for (const q of [...p].reverse()) { while (upper.length >= 2 && cross(upper[upper.length - 2], upper[upper.length - 1], q) <= 0) upper.pop(); upper.push(q); }
  return lower.slice(0, -1).concat(upper.slice(0, -1));
}

let coreHullScreen = [];   // projected core outline, used to keep framework labels off it

function pointInPoly(x, y, poly) {
  let inside = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const a = poly[i], b = poly[j];
    if ((a.sy > y) !== (b.sy > y) && x < ((b.sx - a.sx) * (y - a.sy)) / (b.sy - a.sy) + a.sx) inside = !inside;
  }
  return inside;
}

function boxTouchesCore(box) {
  const P = coreHullScreen;
  if (P.length < 3) return false;
  const xs = [box.x0, (box.x0 + box.x1) / 2, box.x1], ys = [box.y0, (box.y0 + box.y1) / 2, box.y1];
  for (const x of xs) for (const y of ys) if (pointInPoly(x, y, P)) return true;
  return P.some(q => q.sx > box.x0 && q.sx < box.x1 && q.sy > box.y0 && q.sy < box.y1);
}

function updateCoreBody(o) {
  coreHullScreen = [];
  const cores = [...nodeEls.values()].map(r => r.data).filter(n => n.kind === "shape" && n.stratum === "core");
  if (!cores.length) { coreBody.setAttribute("d", ""); coreOccluder.setAttribute("d", ""); return; }
  const pts = [];
  const pad = 78;
  for (const n of cores) {
    for (let i = 0; i < 64; i++) {
      const a = (i / 64) * Math.PI * 2;
      pts.push({ x: n.x + Math.cos(a) * pad, y: n.y + Math.sin(a) * pad });
    }
  }
  const hull = convexHull(pts).map(q => projectPoint(q.x, q.y, LAYER_Z.shape, cam.yaw, cam.pitch, cam.k, o));
  coreHullScreen = hull;
  // The hull of padded circles is already round at the corners and straight between them,
  // so a plain polyline through dense points gives a smooth outline without spline kinks
  const d = "M" + hull.map(q => `${q.sx.toFixed(1)},${q.sy.toFixed(1)}`).join("L");
  coreBody.setAttribute("d", d + "Z");
  coreOccluder.setAttribute("d", d + "Z");
  coreBody.style.opacity = (focusLayer === "frameworks" ? 0.35 : 1).toFixed(2);
  // When the Frameworks layer is brought forward it should not be covered by the core
  coreOccluder.style.opacity = focusLayer === "frameworks" ? "0" : "";
}

let linkEls = [];
let nodeEls = new Map();

const LABEL_FONT = { shape: 14.5, framework: 14, edge: 11.5, visit: 11.5, stress_test: 11, collision: 11, branch: 10.5, finding: 10 };
const LABEL_PRIORITY = { shape: 100, framework: 95, edge: 78, visit: 58, collision: 54, stress_test: 50, branch: 28, finding: 10 };

function wrapTitle(title, kind) {
  const width = (kind === "shape" || kind === "framework") ? 24 : 22;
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
  if (e.rel === "core link") return "link-vis spine";
  if (e.rel === "samples") return "link-vis samples";
  if (e.rel === "open edge") return "link-vis open-edge";
  if (e.rel === "open wedge") return "link-vis open-wedge";
  if (e.rel === "beside" || (e.source.kind === "branch" && e.target.kind === "branch")) return "link-vis branch-link";
  if (e.rel === "points to") return "link-vis dotted";
  if (e.rel === "stress-tests" || e.rel === "sparks") return "link-vis dashed";
  return "link-vis";
}

function rebuildDom() {
  gLinks.innerHTML = "";
  gNodes.innerHTML = "";
  gLinksBelow.innerHTML = "";
  gNodesBelow.innerHTML = "";
  gLabels.innerHTML = "";
  linkEls = [];
  nodeEls = new Map();

  for (const e of visibleLinks()) {
    const grp = svgEl("g", { "data-link-id": e.id });
    const vis = svgEl("line", { class: linkClass(e) });
    vis.style.strokeWidth = ((BASE_WIDTH[e.rel] || 1.15) * (W_WIDTH[e.w] || 1)).toFixed(2);
    grp.appendChild(vis);
    let mid = null;
    if (e.note) {
      const hit = svgEl("line", { class: "link-hit" });
      mid = svgEl("circle", {
        class: "link-mid",
        r: 3.4,
        fill: e.rel === "samples" ? "var(--framework)" : "var(--shape)",
        stroke: "var(--bg)",
        "stroke-width": 1.2,
      });

      hit.addEventListener("pointerdown", (ev) => {
        if (ev.button !== 0) return;
        pendingLinkId = e.id;
      });
      grp.appendChild(hit);
      grp.appendChild(mid);
    }
    (isBelowCore(e.source) || isBelowCore(e.target) ? gLinksBelow : gLinks).appendChild(grp);
    linkEls.push({ grp, vis, hit: grp.querySelector(".link-hit"), mid, data: e });
  }

  for (const n of visibleNodes()) {
    const m = KIND_META[n.kind];
    const g = svgEl("g", { class: `node kind-${n.kind}`, "data-id": n.id });
    let halo, dot;
    if (m.shape === "diamond") {
      const hr = m.r + 7;
      halo = svgEl("rect", {
        class: "halo", x: -hr, y: -hr, width: hr * 2, height: hr * 2, rx: 4,
        fill: m.css, transform: "rotate(45)",
      });
      dot = svgEl("rect", {
        class: "dot", x: -m.r * 0.85, y: -m.r * 0.85, width: m.r * 1.7, height: m.r * 1.7, rx: 3,
        fill: m.css, transform: "rotate(45)",
      });
    } else {
      halo = svgEl("circle", { class: "halo", r: m.r + (n.kind === "shape" ? 11 : 6), fill: m.css });
      dot = svgEl("circle", {
        class: "dot", r: m.r,
        fill: m.shape === "ring" ? "var(--bg)" : m.css,
        stroke: m.shape === "ring" ? m.css : "none",
        "stroke-width": m.shape === "ring" ? 2.4 : 0,
        "stroke-dasharray": m.shape === "ring" ? "4 3" : "",
      });
    }
    g.appendChild(halo);
    g.appendChild(dot);

    const lg = svgEl("g", { class: `lblg kind-${n.kind}`, "data-id": n.id });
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

      el.addEventListener("pointerdown", (ev) => startDragNode(ev, n));
    }

    (isBelowCore(n) ? gNodesBelow : gNodes).appendChild(g);
    nodeEls.set(n.id, { g, lg, data: n, lines, fs, w: 0, h: lines.length * fs * 1.18, shown: false, want: false });
  }

  for (const rec of nodeEls.values()) {
    let w = 0;
    rec.lg.querySelectorAll("tspan").forEach(ts => { w = Math.max(w, ts.getComputedTextLength()); });
    rec.w = w || rec.lines.reduce((m, l) => Math.max(m, l.length), 0) * rec.fs * 0.55;
  }
  updateHighlight();
}

function updatePlanes(o) {
  updateCoreBody(o);
  const tilt = cam.pitch > 0.34 ? Math.min(1, (cam.pitch - 0.34) / 0.35) : 0;

  const span = AXIS_SCALE * 1.05;
  for (const pl of [planeCore, planeFw, planeFound]) {
    if (!pl) continue;
    if (pl !== planeFw) {   // the core body outline already marks the core; no second teal zone
      pl.poly.style.opacity = "0";
      pl.text.style.opacity = "0";
      continue;
    }
    let cx = 0, cy = 0, s = span;
    if (pl === planeFw) { cx = coreCentre.x; cy = coreCentre.y; s = coreRadius + 190; }
    if (pl === planeFound) {
      const f = nodes.find(n => n.stratum === "foundation");
      cx = f ? f.x : 0; cy = f ? f.y : 0; s = 120;
    }
    const corners = [
      projectPoint(cx - s, cy - s, pl.z, cam.yaw, cam.pitch, cam.k, o),
      projectPoint(cx + s, cy - s, pl.z, cam.yaw, cam.pitch, cam.k, o),
      projectPoint(cx + s, cy + s, pl.z, cam.yaw, cam.pitch, cam.k, o),
      projectPoint(cx - s, cy + s, pl.z, cam.yaw, cam.pitch, cam.k, o),
    ];
    pl.poly.setAttribute("points", corners.map(c => `${c.sx.toFixed(1)},${c.sy.toFixed(1)}`).join(" "));
    const lblPt = corners[3];
    pl.text.setAttribute("x", (lblPt.sx + 8).toFixed(1));
    pl.text.setAttribute("y", (lblPt.sy - 6).toFixed(1));
    let dim = 0.85;
    if (pl === planeCore && focusLayer === "frameworks") dim = 0.35;
    if (pl === planeFw && (focusLayer === "core" || !showKind.framework)) dim = showKind.framework ? 0.35 : 0;
    pl.poly.style.opacity = (dim * tilt).toFixed(3);
    pl.text.style.opacity = (dim * tilt).toFixed(3);
  }
  for (const a of axisLabels) {
    const p = projectPoint(a.x * AXIS_SCALE, a.y * AXIS_SCALE, LAYER_Z.shape, cam.yaw, cam.pitch, cam.k, o);
    a.el.setAttribute("x", p.sx.toFixed(1));
    a.el.setAttribute("y", p.sy.toFixed(1));
    a.el.style.opacity = focusLayer === "frameworks" ? "0.3" : "1";
  }
}

function updatePositions() {
  const o = viewOrigin();
  updatePlanes(o);

  for (const rec of nodeEls.values()) {
    const n = rec.data;
    const p = projectPoint(n.x, n.y, n.z, cam.yaw, cam.pitch, cam.k, o);
    n.sx = p.sx; n.sy = p.sy; n.depth = p.depth; n.persp = p.persp;
    const sc = cam.k * p.persp;
    rec.g.setAttribute("transform", `translate(${p.sx.toFixed(1)},${p.sy.toFixed(1)}) scale(${sc.toFixed(4)})`);
  }

  // Painter's algorithm z-sort so front strata draw over back strata cleanly
  // (when focused top-down on Frameworks, bring the Frameworks stratum forward like focal-plane focus)
  const fwForward = focusLayer === "frameworks" && cam.pitch < 0.45;
  const sortKey = (rec) => rec.data.depth + (fwForward && rec.data.stratum === "framework" ? 400 : 0);
  const sortedNodes = [...nodeEls.values()].sort((a, b) => sortKey(a) - sortKey(b));
  for (const rec of sortedNodes) (isBelowCore(rec.data) ? gNodesBelow : gNodes).appendChild(rec.g);

  for (const item of linkEls) {
    const s = item.data.source, t = item.data.target;
    item.vis.setAttribute("x1", s.sx.toFixed(1));
    item.vis.setAttribute("y1", s.sy.toFixed(1));
    item.vis.setAttribute("x2", t.sx.toFixed(1));
    item.vis.setAttribute("y2", t.sy.toFixed(1));
    if (item.hit) {
      item.hit.setAttribute("x1", s.sx.toFixed(1));
      item.hit.setAttribute("y1", s.sy.toFixed(1));
      item.hit.setAttribute("x2", t.sx.toFixed(1));
      item.hit.setAttribute("y2", t.sy.toFixed(1));
    }
    if (item.mid) {
      item.mid.setAttribute("cx", ((s.sx + t.sx) / 2).toFixed(1));
      item.mid.setAttribute("cy", ((s.sy + t.sy) / 2).toFixed(1));
    }
  }
  placeLabels(o);
  if (window._albedoOnPositions) window._albedoOnPositions(o);
}

// Non-overlapping screen-space labels
let labelState = { focus: null, hood: null, hits: null, activeLink: null };

function labelCandidate(n, rec) {
  const { focus, hood, hits, activeLink } = labelState;
  if (activeLink) {
    if (n.id === activeLink.source.id || n.id === activeLink.target.id) return 10000;
    return -1;
  }
  if (focus) {
    if (n.id === focus) return 10000;
    if (hood.has(n.id)) return 3000 + LABEL_PRIORITY[n.kind];
    if (n.kind !== "shape" && n.kind !== "framework") return -1;
  }
  if (hits) {
    if (hits.has(n.id)) return 2000 + LABEL_PRIORITY[n.kind];
    return -1;
  }
  // Respect stratum focus: when focused on Core, hide background framework labels unless zoomed/hovered
  const dim = layerDimFactor(n.kind);
  if (!showAllLabels && dim < 0.5 && cam.k < 1.25) return -1;
  if (showAllLabels) return LABEL_PRIORITY[n.kind] * dim;

  const k = cam.k;
  const minZoom = { shape: 0, framework: 0, edge: 0.52, visit: 0.8, stress_test: 0.85, collision: 0.85, branch: 1.3, finding: 1.9 }[n.kind] ?? 1;
  if (k < minZoom) return -1;
  return LABEL_PRIORITY[n.kind] * dim + (rec.shown ? 5 : 0);
}

function placeLabels(o) {
  const { W, H } = o || viewOrigin();
  const k = cam.k;
  const ls = Math.max(0.76, Math.min(1, 0.62 + 0.4 * k));
  const cands = [];
  const blockers = [];
  for (const rec of nodeEls.values()) {
    const n = rec.data;
    const r = KIND_META[n.kind].r * k * n.persp;
    if ((n.kind === "shape" || n.kind === "framework" || n.kind === "edge") && layerDimFactor(n.kind) > 0.5) {
      const rb = r + 4;
      blockers.push({ x0: n.sx - rb, x1: n.sx + rb, y0: n.sy - rb, y1: n.sy + rb, id: n.id, kind: n.kind });
    }
    const p = labelCandidate(n, rec);
    rec.want = false;
    if (p < 0) continue;
    // Two spots to try: below the node, then above it
    const lh = rec.h * ls + 2;
    const spots = [n.sy + r + 3, n.sy - r - 3 - lh].map(top => ({
      top, box: { x0: n.sx - rec.w * ls / 2 - 3, x1: n.sx + rec.w * ls / 2 + 3, y0: top, y1: top + lh },
    }));
    const b0 = spots[0].box;
    if (b0.x1 < 0 || b0.x0 > W || spots[1].box.y0 > H || b0.y1 < 0) continue;
    cands.push({ rec, p, spots });
  }
  cands.sort((a, b) => b.p - a.p);
  const placed = [];
  const overlaps = (a, b) => a.x0 < b.x1 && a.x1 > b.x0 && a.y0 < b.y1 && a.y1 > b.y0;
  for (const c of cands) {
    // Only the focused node (and search hits) always get a label; its neighbours still must not overlap
    const forced = c.p >= 10000 || (labelState.hits && c.p >= 2000 && c.p < 3000) || (showAllLabels && !labelState.focus && !labelState.activeLink);
    const kind = c.rec.data.kind;
    // Which dots a label must keep clear of: core captions only yield to labels;
    // framework captions keep off core dots (outside the Frameworks view); the rest avoid all hub dots.
    const blocks = b => {
      if (b.id === c.rec.data.id) return false;
      if (kind === "shape") return false;
      if (kind === "framework") return b.kind === "shape" && focusLayer !== "frameworks";
      return true;
    };
    let spot = null;
    for (const s of c.spots) {
      if (forced) { spot = s; break; }
      if (placed.some(b => overlaps(b, s.box))) continue;
      if (blockers.some(b => blocks(b) && overlaps(b, s.box))) continue;
      // Keep the layers visually apart: no framework caption over the core outline
      if (kind === "framework" && focusLayer !== "frameworks" && boxTouchesCore(s.box)) continue;
      spot = s; break;
    }
    if (!spot) continue;
    placed.push(spot.box);
    c.rec.want = true;
    c.rec.top = spot.top;
  }
  for (const rec of nodeEls.values()) {
    if (rec.want) rec.lg.setAttribute("transform", `translate(${rec.data.sx.toFixed(1)},${rec.top.toFixed(1)}) scale(${ls.toFixed(3)})`);
    if (rec.want !== rec.shown) {
      rec.shown = rec.want;
      rec.lg.classList.toggle("on", rec.want);
    }
  }
}

// Link weight (1 touches, 2 informs, 3 load-bearing) sets how loud a link is at rest
const W_OPACITY = { 1: 0.4, 2: 1, 3: 1.9 };
const W_WIDTH = { 1: 0.7, 2: 1, 3: 1.75 };
const BASE_WIDTH = { "core link": 2.1, samples: 1.05, "open edge": 1.4, "open wedge": 1.0, beside: 0.95 };

function updateHighlight() {
  const activeLink = (hoveredLinkId && linkById[hoveredLinkId]) || (selectedLinkId && linkById[selectedLinkId]) || null;
  const focusId = activeLink ? null : (hoveredId || selectedId);
  const hood = focusId ? neighborsOf(focusId) : null;
  const hits = searchMatches();
  labelState = { focus: focusId, hood, hits, activeLink };

  for (const { g, lg, data } of nodeEls.values()) {
    const isSel = data.id === selectedId;
    const isHit = hits ? hits.has(data.id) : false;
    const inLink = Boolean(activeLink && (data.id === activeLink.source.id || data.id === activeLink.target.id));
    const isNeighbor = inLink || Boolean(hood && hood.has(data.id));
    const baseOp = data.kind === "branch" ? 0.68 : (data.kind === "finding" ? 0.55 : 1);
    const layerOp = layerDimFactor(data.kind);

    let op = baseOp * layerOp;
    if (activeLink) op = inLink ? 1 : 0.12;
    else if (hits) op = isHit ? 1 : 0.12;
    else if (hood) op = isNeighbor ? 1 : 0.13;

    g.style.opacity = op.toFixed(3);
    // Quiet labels outside the focus; a class (not inline opacity) so hidden labels stay hidden
    lg.classList.toggle("quiet", Boolean((activeLink || hits || hood) && !isNeighbor && !isHit));
    for (const el of [g, lg]) {
      el.classList.toggle("selected", isSel || inLink);
      el.classList.toggle("hit", isHit);
      el.classList.toggle("neighbor", isNeighbor);
    }
  }

  for (const item of linkEls) {
    const e = item.data;
    const isSelLink = e.id === selectedLinkId;
    const isHovLink = e.id === hoveredLinkId;
    const lit = isSelLink || isHovLink || (focusId && (e.source.id === focusId || e.target.id === focusId));
    const bothHit = hits && hits.has(e.source.id) && hits.has(e.target.id);

    const lsA = layerDimFactor(e.source.kind);
    const lsB = layerDimFactor(e.target.kind);
    let baseOp = e.rel === "core link" ? 0.72
      : (e.rel === "samples" ? 0.2
      : (e.rel === "open wedge" ? 0.18
      : (e.rel === "beside" ? 0.28 : 0.45)));
    // Inter-layer threads stay whisper-quiet at rest and light up when a connected node or thread is active
    const layerMul = (e.rel === "samples" || e.rel === "open wedge")
      ? Math.max(0.5, Math.min(lsA, lsB))
      : Math.min(lsA, lsB);
    let op = Math.min(0.9, baseOp * layerMul * (W_OPACITY[e.w] || 1));

    if (activeLink) op = (isSelLink || isHovLink) ? 0.96 : 0.05;
    else if (hits) op = bothHit ? 0.85 : 0.05;
    else if (focusId) op = lit ? 0.92 : 0.05;

    // Framework threads and the foundation's links stay hidden (and unhoverable)
    // until a node at one of their ends is hovered or selected, or the link itself is opened.
    const quiet = e.rel === "samples" || e.rel === "open wedge" ||
      e.source.stratum === "foundation" || e.target.stratum === "foundation";
    const shown = !quiet || isSelLink || isHovLink || (lit && !activeLink) || (hits && bothHit);
    if (!shown) op = 0;
    if (item.hit) item.hit.style.pointerEvents = shown ? "" : "none";

    item.vis.style.opacity = op.toFixed(3);
    item.vis.classList.toggle("lit", Boolean(lit && !isSelLink));
    item.vis.classList.toggle("selected", Boolean(isSelLink));
    if (item.mid) {
      const midOp = !shown ? 0 : (isSelLink || isHovLink) ? 1 : (lit ? 0.92 : (e.rel === "core link" ? 0.35 : 0.14));
      item.mid.style.opacity = midOp.toFixed(3);
      item.mid.setAttribute("r", (isSelLink || isHovLink) ? "5.2" : (lit ? "3.8" : "2.6"));
    }
  }
  placeLabels();
}

function drawerTarget() {
  const W = svg.clientWidth || window.innerWidth || 960;
  return (stage.classList.contains("dopen") && W > 780) ? Math.min(448, W) : 0;
}

function fitGoal(yaw = cam.yaw, pitch = cam.pitch) {
  const vis = visibleNodes();
  if (!vis.length) return null;
  // Prioritize active stratum when fitting so ghosted back-layer doesn't shrink the view
  const activeVis = focusLayer === "strata"
    ? vis
    : vis.filter(n => layerDimFactor(n.kind) >= 0.5);
  const targetSet = activeVis.length ? activeVis : vis;

  const W = svg.clientWidth || window.innerWidth || 960;
  const H = svg.clientHeight || window.innerHeight || 640;
  const dW = drawerTarget();
  const availW = Math.max(240, W - dW - 110);
  const availH = Math.max(220, H - 185);
  const zeroOrigin = { W, H, cx: 0, cy: 0 };

  let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
  for (const n of targetSet) {
    const p = projectPoint(n.x, n.y, n.z, yaw, pitch, 1, zeroOrigin);
    const padX = (n.kind === "shape" || n.kind === "framework" || n.kind === "edge") ? 72 : 30;
    const padY = (n.kind === "shape" || n.kind === "framework" || n.kind === "edge") ? 50 : 26;
    minX = Math.min(minX, p.sx - padX);
    maxX = Math.max(maxX, p.sx + padX);
    minY = Math.min(minY, p.sy - padY);
    maxY = Math.max(maxY, p.sy + padY);
  }
  const spanX = Math.max(200, maxX - minX);
  const spanY = Math.max(200, maxY - minY);
  const k = Math.min(1.5, Math.max(0.15, Math.min(availW / spanX, availH / spanY)));
  const midX = (minX + maxX) / 2;
  const midY = (minY + maxY) / 2;
  return { x: -midX * k, y: -midY * k + 8, k, yaw, pitch };
}

function fitView(immediate = false) {
  fling = null;
  const g = fitGoal();
  if (!g) return;
  if (immediate) { cam = g; camGoal = null; updatePositions(); return; }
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

let rafId = null;
function kick() { if (!rafId) { rafId = requestAnimationFrame(frame); } }

let lastFrameT = 0;
function frame(now) {
  rafId = null;
  let busy = false;
  now = now || performance.now();
  // Time since the previous frame of this run of animation (16 ms after an idle pause)
  const dt = lastFrameT && now - lastFrameT < 200 ? Math.min(50, Math.max(1, now - lastFrameT)) : 16;
  lastFrameT = now;
  if (fling && !bgMode && !dragNode && !pinch) {
    cam.yaw += fling.yaw * dt;
    const np = cam.pitch + fling.pitch * dt;
    cam.pitch = Math.max(0.0, Math.min(1.36, np));
    if (cam.pitch !== np) fling.pitch = 0;
    cam.x += fling.x * dt;
    cam.y += fling.y * dt;
    const decay = Math.exp(-FLING_FRICTION * dt);
    fling.yaw *= decay; fling.pitch *= decay; fling.x *= decay; fling.y *= decay;
    if (Math.abs(fling.yaw) + Math.abs(fling.pitch) < 2e-6 && Math.hypot(fling.x, fling.y) < 0.004) fling = null;
    busy = true;
  }
  if (simActive()) { tickSim(); busy = true; }
  if (pendingFit && SIM.alpha < 0.12 && !dragNode) { pendingFit = false; fitView(); }

  const dT = drawerTarget();
  if (Math.abs(dT - drawerOff) > 0.5) { drawerOff += (dT - drawerOff) * 0.18; busy = true; }
  else drawerOff = dT;

  if (camGoal) {
    const f = 0.14;
    cam.x += (camGoal.x - cam.x) * f;
    cam.y += (camGoal.y - cam.y) * f;
    cam.k *= Math.pow(camGoal.k / cam.k, f);
    cam.yaw += (camGoal.yaw - cam.yaw) * f;
    cam.pitch += (camGoal.pitch - cam.pitch) * f;
    if (
      Math.abs(camGoal.x - cam.x) < 0.5 &&
      Math.abs(camGoal.y - cam.y) < 0.5 &&
      Math.abs(camGoal.k / cam.k - 1) < 0.002 &&
      Math.abs(camGoal.yaw - cam.yaw) < 0.002 &&
      Math.abs(camGoal.pitch - cam.pitch) < 0.002
    ) {
      cam = { ...camGoal };
      camGoal = null;
    } else busy = true;
  }

  updatePositions();
  if (busy) kick();
}

// Interactions: drag node on its z-plane, pan or 3D orbit background, pinch zoom
let dragNode = null;
let dragMoved = false;
let dragStart = null;
let pendingLinkId = null;
let bgMode = null; // "pan" | "orbit"

// Momentum: the camera keeps the speed of the last bit of an orbit or pan drag
// after release and coasts to a stop. Velocities are per millisecond.
let fling = null;                 // { yaw, pitch, x, y } while coasting
let dragVel = { yaw: 0, pitch: 0, x: 0, y: 0, t: 0 };
const FLING_FRICTION = 0.0035;    // larger = stops sooner
function trackDragVelocity(dYaw, dPitch, dx, dy) {
  const now = performance.now();
  const dt = Math.max(1, now - (dragVel.t || now - 16));
  const a = Math.min(1, dt / 40);  // smooth over roughly the last 40 ms
  dragVel = {
    yaw: dragVel.yaw + (dYaw / dt - dragVel.yaw) * a,
    pitch: dragVel.pitch + (dPitch / dt - dragVel.pitch) * a,
    x: dragVel.x + (dx / dt - dragVel.x) * a,
    y: dragVel.y + (dy / dt - dragVel.y) * a,
    t: now,
  };
}
let bgStart = null;

// Throwing nodes: the dragged node keeps the speed of the last bit of the drag
// (world units per ms), then glides on its plane and makes its landing spot home.
let nodeVel = { x: 0, y: 0, t: 0, px: 0, py: 0 };
const THROW_KEEP = 0.95;          // per tick; closer to 1 = longer glide
const THROW_MAX = 60;             // world units per tick
function trackNodeVelocity(x, y) {
  const now = performance.now();
  const dt = Math.max(1, now - (nodeVel.t || now - 16));
  const a = Math.min(1, dt / 40);
  nodeVel = {
    x: nodeVel.x + ((x - nodeVel.px) / dt - nodeVel.x) * a,
    y: nodeVel.y + ((y - nodeVel.py) / dt - nodeVel.y) * a,
    t: now, px: x, py: y,
  };
}
function setLandingHome(n) {
  if (n.home || n.kind === "framework" || n.kind === "edge") {
    n.home = { x: n.x, y: n.y };
    n.userHome = true;
    if (n.kind === "shape") computeHomes();   // the rings follow the core body
  }
}
function land(n) {
  n.flying = false;
  setLandingHome(n);
}

function startDragNode(ev, n) {
  if (ev.button !== 0) return;
  ev.stopPropagation();
  dragNode = n;
  n.flying = false;
  dragMoved = false;
  nodeVel = { x: 0, y: 0, t: performance.now(), px: n.x, py: n.y };
  dragStart = { x: ev.clientX, y: ev.clientY };
  n.fx = n.x; n.fy = n.y;
  svg.setPointerCapture(ev.pointerId);
}

const pointers = new Map();
let pinch = null;
function pinchInfo() {
  const [p, q] = [...pointers.values()];
  return { d: Math.hypot(q.x - p.x, q.y - p.y) || 1, mx: (p.x + q.x) / 2, my: (p.y + q.y) / 2 };
}

svg.addEventListener("contextmenu", (ev) => ev.preventDefault());

svg.addEventListener("pointerdown", (ev) => {
  pointers.set(ev.pointerId, { x: ev.clientX, y: ev.clientY });
  if (pointers.size === 2) {
    if (dragNode) { dragNode.fx = null; dragNode.fy = null; dragNode = null; SIM.alphaTarget = 0; }
    bgMode = null;
    pendingLinkId = null;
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
  if (dragNode || pinch) return;
  if (ev.button !== 0 && ev.button !== 2) return;
  const wantOrbit = (focusLayer === "strata") ? !(ev.shiftKey || ev.button === 2) : (ev.shiftKey || ev.button === 2);
  bgMode = wantOrbit ? "orbit" : "pan";
  dragMoved = false;
  camGoal = null;
  fling = null;
  dragVel = { yaw: 0, pitch: 0, x: 0, y: 0, t: performance.now() };
  bgStart = {
    x: ev.clientX - cam.x, y: ev.clientY - cam.y,
    sx: ev.clientX, sy: ev.clientY,
    yaw: cam.yaw, pitch: cam.pitch,
  };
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
      SIM.alphaTarget = 0.25;
      pendingFit = false;
      camGoal = null;
    }
    if (dragMoved) {
      const pt = screenToPlane(ev.clientX, ev.clientY, dragNode.z);
      dragNode.fx = pt.x;
      dragNode.fy = pt.y;
      trackNodeVelocity(pt.x, pt.y);
      kick();
    }
  } else if (bgMode === "pan") {
    if (Math.hypot(ev.clientX - bgStart.sx, ev.clientY - bgStart.sy) > 4) dragMoved = true;
    const nx = ev.clientX - bgStart.x, ny = ev.clientY - bgStart.y;
    trackDragVelocity(0, 0, nx - cam.x, ny - cam.y);
    cam.x = nx;
    cam.y = ny;
    kick();
  } else if (bgMode === "orbit") {
    const dx = ev.clientX - bgStart.sx;
    const dy = ev.clientY - bgStart.sy;
    if (Math.hypot(dx, dy) > 4) dragMoved = true;
    const nyaw = bgStart.yaw - dx * 0.0075;
    const npitch = Math.max(0.0, Math.min(1.36, bgStart.pitch - dy * 0.0065));
    trackDragVelocity(nyaw - cam.yaw, npitch - cam.pitch, 0, 0);
    cam.yaw = nyaw;
    cam.pitch = npitch;
    kick();
  }
});

function endPointer(ev) {
  pointers.delete(ev.pointerId);
  if (pinch) {
    if (pointers.size < 2) {
      pinch = null;
      if (pointers.size === 1) {
        const [p] = pointers.values();
        bgMode = "pan";
        bgStart = { x: p.x - cam.x, y: p.y - cam.y, sx: p.x, sy: p.y, yaw: cam.yaw, pitch: cam.pitch };
      }
    }
    return;
  }
  if (pointers.size > 0) return;
  if (dragNode) {
    const clicked = dragNode;
    dragNode.fx = null; dragNode.fy = null; dragNode = null;
    SIM.alphaTarget = 0;
    let thrown = false;
    if (dragMoved && performance.now() - nodeVel.t < 70) {
      let vx = nodeVel.x * 16, vy = nodeVel.y * 16;   // per ms -> per tick
      const sp = Math.hypot(vx, vy);
      if (sp > 2) {
        if (sp > THROW_MAX) { vx *= THROW_MAX / sp; vy *= THROW_MAX / sp; }
        clicked.flying = { vx, vy };
        SIM.alpha = Math.max(SIM.alpha, 0.2);
        thrown = true;
      }
    }
    if (dragMoved && !thrown) setLandingHome(clicked);
    kick();
    if (!dragMoved) openNode(clicked.id);
  } else if (bgMode) {
    // Hand the drag's speed to the camera unless the pointer had come to rest
    const still = performance.now() - dragVel.t > 70;
    if (dragMoved && !still) {
      const v = bgMode === "orbit"
        ? { yaw: dragVel.yaw, pitch: dragVel.pitch, x: 0, y: 0 }
        : { yaw: 0, pitch: 0, x: dragVel.x, y: dragVel.y };
      if (Math.abs(v.yaw) + Math.abs(v.pitch) > 1e-4 || Math.hypot(v.x, v.y) > 0.05) { fling = v; kick(); }
    }
    bgMode = null;
    svg.classList.remove("panning");
    if (!dragMoved) {
      if (pendingLinkId) openLink(pendingLinkId);
      else closeDrawer();
    }
    pendingLinkId = null;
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
  const nextK = Math.min(4.0, Math.max(0.1, cam.k * factor));
  const ratio = nextK / cam.k;
  cam.x = mx - (mx - cam.x) * ratio;
  cam.y = my - (my - cam.y) * ratio;
  cam.k = nextK;
  kick();
}

function boot() {
  renderToggles();
  for (const n of nodes) n.seen = showKind[n.kind];
  computeHomes();
  for (const n of nodes) {
    if (n.home && n.kind !== "shape") { n.x = n.home.x + (rand() - 0.5) * 10; n.y = n.home.y + (rand() - 0.5) * 10; }
  }
  prepareSim();
  for (let i = 0; i < 180; i++) tickSim();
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

function chipMarkup(other, rel, linkRec) {
  const om = KIND_META[other.kind];
  const dotCls = om.shape === "diamond" ? "diamond" : "";
  const noteBtn = linkRec && linkRec.note
    ? `<button type="button" class="chip-note-btn" data-link="${esc(linkRec.id)}" title="Inspect how these connect">link</button>`
    : "";
  return `<span class="chip-wrap"><button type="button" class="chip" data-jump="${esc(other.id)}">
    <i class="${dotCls}" style="background:${om.css}"></i>
    <span>${esc(other.title)}</span>
    <span class="crel">${esc(rel)}</span>
  </button>${noteBtn}</span>`;
}

function openNode(id) {
  const n = nodeById[id];
  if (!n) return;
  if (!showKind[n.kind]) {
    showKind[n.kind] = true;
    visibilityChanged();
  }
  selectedId = id;
  selectedLinkId = null;
  stage.classList.add("dopen");
  drawer.classList.add("open");
  updateHighlight();
  kick();

  const m = KIND_META[n.kind];
  const connected = links
    .filter(e => e.source.id === id || e.target.id === id)
    .map(e => ({
      other: e.source.id === id ? e.target : e.source,
      rel: e.rel,
      linkRec: e,
    }));

  const subtitle = n.kind === "shape"
    ? `${m.full} · ${plural(n.lineCount, "line", "lines")}`
    : m.full;

  const chipsHtml = connected.length
    ? `<div class="conn-section"><div class="rel-label">Connected (${connected.length})</div><div class="chips">` +
      connected.map(({ other, rel, linkRec }) => chipMarkup(other, rel, linkRec)).join("") +
      `</div></div>`
    : "";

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
  wireDrawerButtons(n);
  window.dispatchEvent(new CustomEvent("albedo:drawer", { detail: { kind: "node", id, node: n } }));
}

// First-class Link Inspector: inspect overlap, additions, and lens bends on any annotated link
function openLink(linkId) {
  const e = linkById[linkId];
  if (!e) return;
  selectedLinkId = linkId;
  selectedId = null;
  stage.classList.add("dopen");
  drawer.classList.add("open");
  updateHighlight();
  kick();

  const a = e.source, b = e.target;
  const ma = KIND_META[a.kind], mb = KIND_META[b.kind];
  const tagColor = e.rel === "samples" ? "var(--framework)" : "var(--shape)";
  const linkTitle = `${a.title} ↔ ${b.title}`;

  drawer.innerHTML = `
    <div class="dhead">
      <div>
        <span class="tag" style="background:${tagColor}">Link · ${esc(e.rel)}</span>
        <h2>${esc(linkTitle)}</h2>
      </div>
      <button type="button" class="closebtn" id="close-drawer" aria-label="Close">&times;</button>
    </div>
    <div class="link-endpoints">
      <span class="chip-wrap"><button type="button" class="chip" data-jump="${esc(a.id)}"><i class="${ma.shape==='diamond'?'diamond':''}" style="background:${ma.css}"></i><span>${esc(a.title)}</span></button></span>
      <span class="arrow">&harr;</span>
      <span class="chip-wrap"><button type="button" class="chip" data-jump="${esc(b.id)}"><i class="${mb.shape==='diamond'?'diamond':''}" style="background:${mb.css}"></i><span>${esc(b.title)}</span></button></span>
    </div>
    <div class="md">${mdLite(e.note || "Connected in the Albedo graph.", a.path)}</div>
    <button type="button" class="node-note-btn" id="link-thought-btn">Leave a thought on this connection &rarr;</button>
  `;
  drawer.scrollTop = 0;

  drawer.querySelector("#close-drawer").onclick = closeDrawer;
  drawer.querySelector("#link-thought-btn").onclick = () =>
    openThoughtModal({ title: linkTitle, path: `${a.path} <-> ${b.path}` });
  drawer.querySelectorAll("[data-jump]").forEach(el => {
    el.onclick = () => openNode(el.dataset.jump);
  });
  window.dispatchEvent(new CustomEvent("albedo:drawer", { detail: { kind: "link", id: linkId, link: e } }));
}

function wireDrawerButtons(n) {
  drawer.querySelector("#close-drawer").onclick = closeDrawer;
  const noteBtn = drawer.querySelector("#node-thought-btn");
  if (noteBtn) noteBtn.onclick = () => openThoughtModal(n);
  drawer.querySelectorAll("[data-jump]").forEach(el => {
    el.onclick = () => openNode(el.dataset.jump);
  });
  drawer.querySelectorAll("[data-link]").forEach(el => {
    el.onclick = () => openLink(el.dataset.link);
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

function openThoughtModal(target = null) {
  thoughtTarget = target;
  copyStatusEl.textContent = "";
  renderModalTarget();
  modalBg.classList.add("open");
  setTimeout(() => thoughtTextEl.focus(), 40);
}

function closeThoughtModal() { modalBg.classList.remove("open"); }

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
    `**Target:** ${targetStr}`,
    `**Credit preference:** ${credit}`,
    "",
    "---",
    "",
    text || "*(write your thought here)*",
  ].join("\n");
  return { title: titleBase, body, labels: `visitor-thought,${thoughtKind}` };
}

document.getElementById("leave-btn").onclick = () => {
  if (selectedId) openThoughtModal(nodeById[selectedId]);
  else if (selectedLinkId && linkById[selectedLinkId]) {
    const e = linkById[selectedLinkId];
    openThoughtModal({ title: `${e.source.title} <-> ${e.target.title}`, path: `${e.source.path} <-> ${e.target.path}` });
  } else openThoughtModal(null);
};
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

// Hover is worked out from what is under the pointer on every move, instead of
// enter/leave events: nodes are re-ordered in the DOM as the view turns, and
// browsers drop leave events for moved elements, which left highlights stuck.
function hoverFromEvent(ev) {
  if (dragNode || bgMode || pinch) return;
  const t = ev.target && ev.target.closest ? ev.target : null;
  const nodeEl = t && t.closest("[data-id]");
  const linkEl = !nodeEl && t && t.closest(".link-hit") ? t.closest("[data-link-id]") : null;
  const nextNode = nodeEl ? nodeEl.getAttribute("data-id") : null;
  const nextLink = linkEl ? linkEl.getAttribute("data-link-id") : null;
  if (nextNode !== hoveredId || nextLink !== hoveredLinkId) {
    hoveredId = nextNode;
    hoveredLinkId = nextLink;
    updateHighlight();
  }
}
svg.addEventListener("pointermove", hoverFromEvent);
svg.addEventListener("pointerleave", () => {
  if (hoveredId || hoveredLinkId) { hoveredId = null; hoveredLinkId = null; updateHighlight(); }
});

function closeDrawer() {
  selectedId = null;
  selectedLinkId = null;
  hoveredId = null;
  hoveredLinkId = null;
  stage.classList.remove("dopen");
  drawer.classList.remove("open");
  updateHighlight();
  kick();
  window.dispatchEvent(new CustomEvent("albedo:drawer", { detail: { kind: null, id: null } }));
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
window.addEventListener("resize", () => updatePositions());

window.ALBEDO = {
  svg, drawer, stage,
  nodes, nodeById, links, linkById,
  getNodeEls: () => nodeEls,
  getState: () => ({ selectedId, selectedLinkId, focusLayer }),
  openNode, openLink, closeDrawer,
  setFocusLayer, fitView, updatePositions,
  onPositions: (fn) => { window._albedoOnPositions = fn; },
  applyGraphUpdate: (nextGraph) => {
    const prevById = new Map(nodes.map(n => [n.id, n]));
    const nextNodesArr = (nextGraph.nodes || []).map((n) => {
      const old = prevById.get(n.id);
      const home = n.anchor ? { x: n.anchor[0] * AXIS_SCALE, y: n.anchor[1] * AXIS_SCALE } : null;
      const stratum = n.layer === "foundation" ? "foundation" : (STRATUM[n.kind] || "core");
      const z = (n.layer === "foundation" ? LAYER_Z.foundation : LAYER_Z[n.kind]) ?? 0;
      if (old) {
        return {
          ...old,
          ...n,
          home: old.userHome ? old.home : home,
          userHome: old.userHome,
          stratum,
          z,
        };
      }
      const ang = rand() * Math.PI * 2;
      const dist = 140 + rand() * 90;
      return {
        ...n,
        home, userHome: false, stratum,
        x: home ? home.x : Math.cos(ang) * dist,
        y: home ? home.y : Math.sin(ang) * dist,
        z,
        vx: 0, vy: 0, fx: null, fy: null,
        seen: false,
        sx: 0, sy: 0, depth: 0, persp: 1,
      };
    });

    const structural =
      nextNodesArr.length !== nodes.length ||
      nextNodesArr.some(n => !prevById.has(n.id)) ||
      (nextGraph.links || []).length !== links.length ||
      (nextGraph.links || []).some(e => !linkById[e.id]);

    nodes.length = 0;
    nodes.push(...nextNodesArr);

    for (const k of Object.keys(nodeById)) delete nodeById[k];
    for (const k of Object.keys(nodeByPath)) delete nodeByPath[k];
    for (const k of Object.keys(kindCounts)) delete kindCounts[k];
    for (const n of nodes) {
      nodeById[n.id] = n;
      if (n.kind !== "edge") nodeByPath[n.path] = n;
      kindCounts[n.kind] = (kindCounts[n.kind] || 0) + 1;
    }

    links.length = 0;
    for (const k of Object.keys(linkById)) delete linkById[k];
    for (const e of (nextGraph.links || [])) {
      const s = nodeById[e.source], t = nodeById[e.target];
      if (!s || !t) continue;
      const rec = { id: e.id, source: s, target: t, rel: e.rel, note: e.note || "", w: e.w || 2 };
      links.push(rec);
      linkById[rec.id] = rec;
    }

    if (structural) {
      renderToggles();
      placeNewcomers();
      prepareSim();
      rebuildDom();
      reheat(0.32);
    } else {
      updatePositions();
      updateHighlight();
    }

    // Update open drawer cleanly without wiping any active Studio composer/input
    const hasStudioDraft = Boolean(drawer.querySelector(".st-composer"));
    if (selectedId) {
      const n = nodeById[selectedId];
      if (!n) {
        closeDrawer();
      } else if (hasStudioDraft) {
        const h2 = drawer.querySelector(".dhead h2");
        const md = drawer.querySelector(".md");
        if (h2) h2.textContent = n.title;
        if (md) md.innerHTML = mdLite(n.body, n.path);
      } else {
        const stTop = drawer.scrollTop;
        openNode(selectedId);
        drawer.scrollTop = stTop;
      }
    } else if (selectedLinkId) {
      const l = linkById[selectedLinkId];
      if (!l) {
        closeDrawer();
      } else if (hasStudioDraft) {
        const md = drawer.querySelector(".md");
        if (md) md.innerHTML = mdLite(l.note || "Connected in the Albedo graph.", l.source.path);
      } else {
        const stTop = drawer.scrollTop;
        openLink(selectedLinkId);
        drawer.scrollTop = stTop;
      }
    }
    return true;
  },
};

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
    annotated = sum(1 for e in graph["links"] if e.get("note"))
    print(
        f"Wrote {OUT} ({OUT.stat().st_size} bytes) — "
        f"{c['shapes']} shapes, {c['frameworks']} frameworks, {c['branches']} branches, "
        f"{c['tests']} tests/sparks, {c['edges']} open edges, {c['visits']} visits, "
        f"{c['findings']} FLAT citations, {len(graph['links'])} links ({annotated} annotated)"
    )


if __name__ == "__main__":
    main()
