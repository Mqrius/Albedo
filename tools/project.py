#!/usr/bin/env python3
"""
Forward-project live core/shapes/*.md onto an audited library framework (or a named framework).
Strips legacy pre-refactor '## 7. Against the core' sections so old repo lore cannot leak in.

Usage:
  python tools/project.py library/frames/act.md
  python tools/project.py --named "Eugene Gendlin's Focusing" --note "felt sense, clearing a space, carrying forward"
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
API_URL = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL = "openai/gpt-6.2-sol"

SYSTEM = (
    "You are a blunt, precise comparative analyst. No praise, no filler, no forced metaphors. "
    "Saying NO HIT when a framework operates on a different axis is a success, not a failure."
)


def load_core_shapes() -> tuple[str, list[str]]:
    blocks, ids = [], []
    for p in sorted((REPO / "core" / "shapes").glob("*.md")):
        raw = p.read_text(encoding="utf-8", errors="replace").strip()
        body = re.sub(r"^idea-source:.*\n+", "", raw)
        body = body.split("\n---\n", 1)[0].strip()
        ids.append(p.stem)
        blocks.append(f"### CORE SHAPE `{p.stem}`\n{body}")
    return "\n\n".join(blocks), ids


def load_frame(path: Path) -> str:
    txt = path.read_text(encoding="utf-8", errors="replace")
    txt = re.sub(r"\n## 7\. Against the core.*?(?=\n## \d+\.|\Z)", "\n", txt, flags=re.S)
    return txt[:14000]


def main():
    ap = argparse.ArgumentParser(description="Forward-project live core shapes onto a framework.")
    ap.add_argument("frame", nargs="?", help="Path to a library audit file (e.g. library/frames/act.md)")
    ap.add_argument("--named", help="Project onto a named framework via model recall [recalled]")
    ap.add_argument("--note", default="", help="Optional 1-line scope note when using --named")
    ap.add_argument("--model", default=DEFAULT_MODEL, help=f"OpenRouter model (default: {DEFAULT_MODEL})")
    args = ap.parse_args()

    if not args.frame and not args.named:
        ap.error("Provide either a frame path or --named 'Framework Name'")

    api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        sys.exit("ERROR: OPENROUTER_API_KEY is not set.")

    cores_md, shape_ids = load_core_shapes()
    id_list = ", ".join(f"`{s}`" for s in shape_ids)

    if args.frame:
        p = Path(args.frame)
        if not p.is_absolute():
            p = REPO / p
        rel = p.relative_to(REPO).as_posix() if REPO in p.resolve().parents else p.name
        material = f"=== AUDITED FRAMEWORK ({rel}) ===\n{load_frame(p)}"
        grounding = "grounded in the audit text above"
        header = f"{rel} [opened]"
    else:
        scope = f" ({args.note})" if args.note else ""
        material = f"=== FRAMEWORK TO PROJECT ===\n{args.named}{scope}"
        grounding = "grounded in standard primary accounts of this framework (stay accurate; do not invent citations)"
        header = f"{args.named} [recalled]"

    prompt = f"""Below are short core theses about how minds and understanding work, followed by one framework.

=== CORE SHAPES ===
{cores_md}

{material}

=== YOUR TASK (FORWARD PROJECTION) ===
First, write a 2-3 sentence plain-English **Overview** of what this framework is (do NOT mention the core shapes here).

Then, for EACH core shape ({id_list}), decide strictly:
- `HIT`: This framework genuinely samples the same underlying mechanism in its own vocabulary/practice.
- `NO HIT`: This framework operates on a different axis/modality. Do NOT stretch metaphors to force a hit.

For each `NO HIT`, write ONLY:
- **`<shape-id>` — NO HIT:** <1 short sentence why it is a different axis>

For each `HIT`, write (under 110 words per hit, plain English, {grounding}):
- **`<shape-id>` — HIT:**
  - **Overlap:** How this framework names or samples this core mechanism.
  - **What it adds:** One concrete mechanism, practice, or edge case this frame sees that our core misses.
  - **Where it bends / clashes:** One assumption/distortion smuggled in by this frame's metaphor, or where its evidence/practice pushes back on our core.

Finally, add ONE short closing line:
- **Open edge (missing wedge):** What major mechanism in this framework sits outside all current core shapes? (1-2 concrete sentences.)"""

    payload = {
        "model": args.model,
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": prompt},
        ],
        "max_tokens": 2400,
        "temperature": 0.3,
        "reasoning": {"effort": "low"},
    }
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/Mqrius/Albedo",
            "X-Title": "albedo-project",
        },
        method="POST",
    )
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=90) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    elapsed = round(time.time() - t0, 1)
    cost = (data.get("usage") or {}).get("cost", 0.0)
    txt = (data["choices"][0]["message"].get("content") or "").strip()
    print(f"=== Projection: {header} ({args.model}, {elapsed}s, ${cost:.4f}) ===\n")
    print(txt)


if __name__ == "__main__":
    main()
