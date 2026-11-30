#!/usr/bin/env python3
"""
Fast zero-dependency lookup into library/ (FLAT.md permanent IDs, frames/, ideologies/).

Usage:
  python tools/lookup.py "reconsolidation"
  python tools/lookup.py "R0318"
  python tools/lookup.py "loneliness" --frames
"""
import argparse
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
FLAT = REPO / "library" / "synthesis" / "FLAT.md"
FRAMES = [REPO / "library" / "frames", REPO / "library" / "ideologies"]


def search_file(path: Path, rx: re.Pattern, limit: int) -> list[tuple[int, str]]:
    hits = []
    for i, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if rx.search(line):
            hits.append((i, line.strip()))
            if len(hits) >= limit:
                break
    return hits


def main():
    ap = argparse.ArgumentParser(description="Search library/FLAT.md and optionally frames/ideologies.")
    ap.add_argument("query", help="Substring or regex (case-insensitive)")
    ap.add_argument("--frames", action="store_true", help="Also search library/frames/ and library/ideologies/")
    ap.add_argument("--limit", type=int, default=15, help="Max hits per section")
    args = ap.parse_args()

    rx = re.compile(args.query, re.I)

    if FLAT.exists():
        hits = search_file(FLAT, rx, args.limit)
        print(f"=== library/synthesis/FLAT.md ({len(hits)} shown) ===")
        for ln, txt in hits:
            print(f"  L{ln}: {txt[:220]}")
    else:
        print("FLAT.md not found.")

    if args.frames:
        shown = 0
        print("\n=== library/frames/ & library/ideologies/ ===")
        for folder in FRAMES:
            if not folder.exists():
                continue
            for p in sorted(folder.glob("*.md")):
                hits = search_file(p, rx, 3)
                for ln, txt in hits:
                    print(f"  {p.relative_to(REPO)}:L{ln}: {txt[:200]}")
                    shown += 1
                    if shown >= args.limit:
                        return


if __name__ == "__main__":
    main()
