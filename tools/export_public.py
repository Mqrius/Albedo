#!/usr/bin/env python3
"""Build the public tree from the old private repository, and check it is safe to publish.

Used once, by `vault.py split`, to start the public repository; after that the public repo is
the live one and `vault.py check` guards it. The public tree is everything tracked in git, minus:
  1. raw texts whose work has public_decision = stand-in in library/source-texts/REGISTER.tsv
     (their stand-in, library/standins/<slug>.md, is published instead), and any raw text the
     register does not list (unknown means not public);
  2. paths listed in library/PUBLIC-EXCLUDE.txt (privacy holds and the like, decided by Mars).

Usage, from the repo root:
  python3 -I tools/export_public.py --out DIR      write the public tree into DIR (emptied first)
  python3 -I tools/export_public.py --report       list what would be left out, and why
  add --check to either: scan every published file for long passages copied from a
  stand-in source, and exit 1 if any are found (vault.py split runs this).

The overlap check finds the longest passage each published file (outside the raw texts) copies
from a stand-in source. Quotations of 60+ words are listed; 150+ words fails the check. Short
quotation for discussion is allowed (US fair use; German UrhG s.51); whole pages are not.
Publishers' abstracts in the stand-ins are exempt: they are quoted whole, with attribution, as
indexes and databases do (a best-effort call; build_standins.py --no-abstracts drops them).
"""
import argparse
import csv
import fnmatch
import hashlib
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ST_REL = "library/source-texts/"
REG = REPO / ST_REL / "REGISTER.tsv"
EXCLUDE = REPO / "library" / "PUBLIC-EXCLUDE.txt"
ABSTRACTS = "library/standins/_abstracts.jsonl"
SHINGLE, SAMPLE = 16, 8
NOTE_RUN, FAIL_RUN = 60, 150  # words: list quotes from 60 words, fail the check at 150
# files under source-texts/ that are not raw texts (registers, indexes, manifests) are published
META_RE = re.compile(r"\.(tsv|md)$|PDF-ON-DEVICE\.txt$|\.gitignore$|\.gitkeep$")
TEXT_EXT = (".md", ".txt", ".tsv", ".jsonl", ".json", ".html", ".csv", ".py", ".yml", ".yaml")


def tracked():
    out = subprocess.run(["git", "-C", str(REPO), "ls-files", "-z"], capture_output=True, check=True).stdout
    return [p for p in out.decode("utf-8").split("\0") if p]


def load_register():
    rows = list(csv.DictReader(open(REG, encoding="utf-8"), delimiter="\t"))
    return [r for r in rows if r["path"]]


def raw_owner(path, rows_by_path, rows_by_slug):
    """Map a raw-text path to its register row (chunk files map to their work)."""
    rel = path[len(ST_REL):]
    if rel in rows_by_path:
        return rows_by_path[rel]
    name = rel.rsplit("/", 1)[-1]
    m = re.match(r"^\d{3}-(.+?)(?:-p\d+)?\.txt$", name)
    if m and m.group(1) in rows_by_slug:
        return rows_by_slug[m.group(1)]
    stem = name[:-4] if name.endswith(".txt") else name
    stem = re.sub(r"(-p\d+|\.part\d+|-part\d+)$", "", stem)
    return rows_by_slug.get(stem)


def load_excludes():
    pats = []
    if EXCLUDE.exists():
        for line in EXCLUDE.read_text(encoding="utf-8").splitlines():
            line = line.split("#", 1)[0].strip()
            if line:
                pats.append(line)
    return pats


def plan():
    rows = load_register()
    by_path = {r["path"]: r for r in rows}
    by_slug = {r["slug"]: r for r in rows}
    excl = load_excludes()
    keep, drop = [], []  # drop: (path, reason, slug)
    for p in tracked():
        hit = next((x for x in excl if fnmatch.fnmatch(p, x) or p.startswith(x.rstrip("*"))), None)
        if hit:
            drop.append((p, f"PUBLIC-EXCLUDE: {hit}", ""))
            continue
        if p.startswith(ST_REL) and p.endswith(".txt") and not META_RE.search(p):
            r = raw_owner(p, by_path, by_slug)
            if r is None:
                drop.append((p, "raw text not in the register", ""))
                continue
            if r["public_decision"] != "raw-public":
                drop.append((p, f"stand-in: {r['decision_basis']}", r["slug"]))
                continue
        keep.append(p)
    return keep, drop, rows


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def h(ws):
    return int.from_bytes(hashlib.blake2b(" ".join(ws).encode(), digest_size=8).digest(), "big")


def overlap_check(keep, drop):
    """Return [(published_file, source_slug, longest_run_words)] for long copied passages.

    Pass 1 samples shingles to find candidate (file, source) pairs; pass 2 measures the longest
    contiguous run of shared 16-word shingles exactly. Raw texts are not checked against each
    other (sources share reference lists and quotations); only the corpus's own writing is."""
    index = {}
    texts = {}
    for p, _, slug in drop:
        if not slug:
            continue
        ws = words((REPO / p).read_text(encoding="utf-8", errors="replace"))
        texts.setdefault(slug, []).append(ws)
        for i in range(len(ws) - SHINGLE + 1):
            x = h(ws[i:i + SHINGLE])
            if x % SAMPLE == 0:
                index[x] = slug
    found = []
    for p in keep:
        if not p.endswith(TEXT_EXT) or (p.startswith(ST_REL) and p.endswith(".txt")):
            continue
        if p == ABSTRACTS:
            continue  # publishers' abstracts, quoted with attribution on purpose (see build_standins.py)
        try:
            text = (REPO / p).read_text(encoding="utf-8", errors="replace")
        except (IsADirectoryError, FileNotFoundError, UnicodeDecodeError):
            continue
        if p.startswith("library/standins/"):
            text = re.sub(r"\n## Abstract\n.*?(?=\n## )", "\n", text, flags=re.S)
        ws = words(text)
        hs = [h(ws[i:i + SHINGLE]) for i in range(len(ws) - SHINGLE + 1)]
        cand = defaultdict(int)
        for x in hs:
            if x % SAMPLE == 0 and x in index:
                cand[index[x]] += 1
        for slug, n in cand.items():
            if n < 2:
                continue
            full = {h(t[i:i + SHINGLE]) for t in texts[slug] for i in range(len(t) - SHINGLE + 1)}
            best = run = 0
            for x in hs:
                run = run + 1 if x in full else 0
                best = max(best, run)
            if best:
                found.append((p, slug, best + SHINGLE - 1))
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    keep, drop, rows = plan()
    if a.report or not a.out:
        reasons = defaultdict(int)
        for _, why, _ in drop:
            reasons[why.split(":")[0]] += 1
        print(f"published: {len(keep)} files; left out: {len(drop)}")
        for k, v in sorted(reasons.items(), key=lambda x: -x[1]):
            print(f"  {v:5d}  {k}")
        for p, why, _ in drop:
            if not why.startswith("stand-in"):
                print(f"    {p}  ({why})")
    if a.out:
        out = Path(a.out).resolve()
        if out == REPO or REPO in out.parents:
            sys.exit("refusing to write inside this repository; pick a directory outside it")
        if out.exists():
            for child in out.iterdir():
                if child.name == ".git":
                    continue
                shutil.rmtree(child) if child.is_dir() and not child.is_symlink() else child.unlink()
        out.mkdir(parents=True, exist_ok=True)
        for p in keep:
            src, dst = REPO / p, out / p
            dst.parent.mkdir(parents=True, exist_ok=True)
            if src.is_symlink() or not src.exists():
                continue
            shutil.copy2(src, dst)
        print(f"wrote {len(keep)} files to {out}")
    if a.check:
        found = overlap_check(keep, drop)
        bad = [f for f in found if f[2] >= FAIL_RUN]
        note = [f for f in found if NOTE_RUN <= f[2] < FAIL_RUN]
        for label, group in (("TOO LONG", bad), ("long quote (allowed, listed)", note)):
            if group:
                print(f"{label}: {len(group)} passages copied from stand-in sources")
                for p, slug, n in sorted(group, key=lambda x: -x[2]):
                    print(f"  {n:5d} words  {p}  <-  {slug}")
        if bad:
            sys.exit(1)
        print(f"overlap check: no copied passage of {FAIL_RUN}+ words")


if __name__ == "__main__":
    main()
