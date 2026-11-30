#!/usr/bin/env python3
"""
Clean 2-leg cross-family collision relay:
Pairs a live shape/intuition against a real lived voice drawn from library/readings/voices/
(stripping the coder's [reading] gloss so models meet the raw voice, not a Claude summary).
Forbids verdicts; requires a concrete everyday third case that neither side predicts alone.

Usage:
  python tools/collide.py --against "your live intuition or path to core/shapes/file.md"
  python tools/collide.py --against core/shapes/open-seeing.md --seed 42
"""
import argparse
import json
import os
import random
import re
import sys
import time
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
VOICES_DIR = REPO / "library" / "readings" / "voices"
API_URL = "https://openrouter.ai/api/v1/chat/completions"

LEG_PAIRS = [
    ("z-ai/glm-5.3", "openai/gpt-6.2-sol"),
    ("moonshotai/kimi-k3.1-pro", "deepseek/deepseek-v4-pro"),
]


def draw_voice(seed: int) -> dict:
    rng = random.Random(seed)
    files = sorted(VOICES_DIR.rglob("*.jsonl"))
    if not files:
        sys.exit(f"No voice jsonl files found under {VOICES_DIR}")
    for _ in range(40):
        f = rng.choice(files)
        rows = []
        for ln in f.read_text(encoding="utf-8", errors="replace").splitlines():
            ln = ln.strip()
            if not ln:
                continue
            try:
                rec = json.loads(ln)
            except Exception:
                continue
            q = (rec.get("quote") or "").strip()
            if len(q) >= 40 and rec.get("agency") in ("speaks", "acts", "refuses", None):
                rows.append(rec)
        if rows:
            rec = rng.choice(rows)
            return {
                "file": str(f.relative_to(REPO)),
                "category": f.parent.name,
                "speaker": rec.get("speaker") or "unknown",
                "about": rec.get("about") or "",
                "quote": rec.get("quote") or "",
                "ref": rec.get("ref") or "",
            }
    sys.exit("Could not draw a usable voice record.")


def call(model: str, prompt: str, api_key: str) -> tuple[str, float]:
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 2500,
        "temperature": 0.7,
    }
    if "deepseek" in model:
        payload["reasoning"] = {"effort": "none"}
    else:
        payload["reasoning"] = {"effort": "low"}
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/Mqrius/Albedo",
            "X-Title": "albedo-collide",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    txt = (data["choices"][0]["message"].get("content") or "").strip()
    cost = (data.get("usage") or {}).get("cost", 0.0)
    return txt, cost


def main():
    ap = argparse.ArgumentParser(description="Run a clean 2-leg cross-family collision.")
    ap.add_argument("--against", required=True, help="Path to a shape .md file, or a plain intuition string")
    ap.add_argument("--seed", type=int, default=int(time.time()), help="RNG seed for voice draw")
    args = ap.parse_args()

    api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        sys.exit("ERROR: OPENROUTER_API_KEY is not set.")

    p = Path(args.against)
    if p.exists():
        raw = p.read_text(encoding="utf-8")
        against = re.sub(r"^idea-source:.*\n+", "", raw.strip()).split("\n---\n", 1)[0].strip()
    else:
        against = args.against.strip()

    voice = draw_voice(args.seed)
    m1, m2 = random.Random(args.seed).choice(LEG_PAIRS)

    p1 = f"""Hold BOTH of these as true at the same time. Do NOT pick a winner, do NOT write a verdict, and do NOT write bittersweet literary fiction.

SIDE A (a lived historical voice, {voice['category']}, speaker: {voice['speaker']}, about: {voice['about']}):
"{voice['quote']}"

SIDE B (a live hypothesis):
{against}

In under 140 words:
1. **Spark (1 sentence):** What real mechanism becomes visible when BOTH A and B are true at once?
2. **Everyday third case (1–2 sentences):** Name ONE concrete, ordinary modern situation that neither A nor B predicts alone.
3. **What still refuses to fit (1 sentence):** Where does your own sketch still pinch?"""

    out1, c1 = call(m1, p1, api_key)

    p2 = f"""A previous thinker collided two things held as both true:

SIDE A (lived voice, {voice['speaker']}): "{voice['quote']}"
SIDE B (live hypothesis): {against}

Their sketch:
{out1}

Take ONLY what refused to fit—or sharpen the mechanism if they got the shape slightly backwards. No verdicts, no literary fluff, under 140 words:
1. **Sharper shape (1 sentence):**
2. **Concrete everyday case (1–2 sentences):**
3. **Honest edge (1 sentence):**"""

    out2, c2 = call(m2, p2, api_key)

    print(f"=== Seed {args.seed} | Voice: {voice['file']} ({voice['speaker']}) ===")
    print(f"Quote: \"{voice['quote']}\"")
    print(f"\n--- Leg 1: {m1} (${c1:.4f}) ---\n{out1}")
    print(f"\n--- Leg 2: {m2} (${c2:.4f}) ---\n{out2}")
    print(f"\nTotal cost: ${c1 + c2:.4f}")


if __name__ == "__main__":
    main()
