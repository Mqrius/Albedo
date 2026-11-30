#!/usr/bin/env python3
"""
Blind multi-family fit-test for any core shape in core/shapes/.
Sends ONLY the core text (zero repo lore) to 4 non-Claude families via OpenRouter
and forbids them from rewriting or bloating the shape.

Usage:
  python tools/fit_test.py core/shapes/open-seeing.md
  python tools/fit_test.py core/shapes/open-seeing.md --save core/stress-tests/out.md
"""
import argparse
import concurrent.futures
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

API_URL = "https://openrouter.ai/api/v1/chat/completions"

MODELS = [
    {"id": "openai/gpt-6.2-sol", "short": "GPT-6.2 Sol", "reasoning": "low"},
    {"id": "moonshotai/kimi-k3.1-pro", "short": "Kimi K3.1 Pro", "reasoning": "low"},
    {"id": "z-ai/glm-5.3", "short": "GLM-5.3", "reasoning": "low"},
    {"id": "deepseek/deepseek-v4-pro", "short": "DeepSeek V4 Pro", "reasoning": "none"},
]

SYSTEM = "You are a sharp, plain-spoken stress-tester. No praise, no filler, no academic jargon, no rewriting the thesis."


def extract_core(md: str) -> str:
    # Strip idea-source header and everything after the horizontal rule (links/metadata)
    body = re.sub(r"^idea-source:.*\n+", "", md.strip())
    body = body.split("\n---\n", 1)[0].strip()
    return body


def ask(mcfg: dict, prompt: str, api_key: str) -> dict:
    payload = {
        "model": mcfg["id"],
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": prompt},
        ],
        "max_tokens": 3500,
        "temperature": 0.5,
    }
    if mcfg.get("reasoning"):
        payload["reasoning"] = {"effort": mcfg["reasoning"]}
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/Mqrius/Albedo",
            "X-Title": "albedo-fit-test",
        },
        method="POST",
    )
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        msg = data["choices"][0]["message"]
        return {
            "short": mcfg["short"],
            "model": data.get("model", mcfg["id"]),
            "ok": True,
            "elapsed": round(time.time() - t0, 1),
            "cost": (data.get("usage") or {}).get("cost", 0.0),
            "content": (msg.get("content") or "").strip(),
        }
    except Exception as e:
        return {"short": mcfg["short"], "model": mcfg["id"], "ok": False, "elapsed": round(time.time() - t0, 1), "cost": 0.0, "error": str(e)}


def main():
    ap = argparse.ArgumentParser(description="Blind 4-family fit-test on a core shape.")
    ap.add_argument("shape", help="Path to a core shape markdown file")
    ap.add_argument("--save", help="Optional path to save markdown output")
    args = ap.parse_args()

    api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        sys.exit("ERROR: OPENROUTER_API_KEY is not set.")

    shape_path = Path(args.shape)
    core_text = extract_core(shape_path.read_text(encoding="utf-8"))

    prompt = f"""Below is a short core thesis about how minds work.

---
{core_text}
---

Your ONLY job: stress-test where this fails or stops.
Rules:
- DO NOT praise it, summarize it, or rewrite/expand it.
- Name the 3 sharpest concrete, real-life phenomena where this genuinely fails, is only locally true, or smuggles in a hidden assumption.
- Be concrete and plain—real human situations, not textbook labels.
- Under 240 words total.

Format each of the 3 as:
1. **[Short title]** (`direct-counterexample` | `hidden-assumption` | `outside-domain`)
   - **Case:** <1 concrete sentence>
   - **Where it misses:** <1-2 blunt sentences>"""

    with concurrent.futures.ThreadPoolExecutor(max_workers=len(MODELS)) as ex:
        results = list(ex.map(lambda m: ask(m, prompt, api_key), MODELS))

    total_cost = sum(r.get("cost", 0.0) for r in results)
    lines = [
        f"idea-source: Blind fit-test via `tools/fit_test.py` on `{shape_path.as_posix()}` ({time.strftime('%Y-%m-%d')}, ${total_cost:.4f} total).",
        "",
        f"# Fit-test: `{shape_path.stem}`",
        "",
    ]
    for r in results:
        lines.append(f"## {r['short']} ({r['elapsed']}s, ${r.get('cost', 0.0):.4f})")
        lines.append("")
        lines.append(r["content"] if r["ok"] else f"ERROR: {r.get('error')}")
        lines.append("")

    report = "\n".join(lines)
    print(report)
    if args.save:
        Path(args.save).write_text(report, encoding="utf-8")
        print(f"\nSaved to {args.save}")


if __name__ == "__main__":
    main()
