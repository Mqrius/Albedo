#!/usr/bin/env python3
"""The public repository and the private vault.

The public repository is the live one: everyone works there, outsiders through pull requests.
The raw texts that may not be published (public_decision = stand-in in
library/source-texts/REGISTER.tsv) and the privacy holds (library/PUBLIC-EXCLUDE.txt) live in a
small private repository, the vault, at the same paths. A clone of the public repo works
without the vault (stand-ins stand in); with it, `fill` lays the vault's files into the working
tree, where library/source-texts/.gitignore keeps them out of commits.

The vault is found at $ALBEDO_VAULT (or $EXISTENCE_VAULT), else at ../Albedo-vault next to the repo.

  vault.py split --public DIR --vault DIR   one-time: build both trees from the old private repo
  vault.py fill                             copy the vault's files into this working tree
  vault.py store                            copy closed raw texts present here into the vault
  vault.py fingerprints                     rebuild library/standins/_fingerprints/ from local texts
  vault.py ignore                           rewrite the allow-list block in source-texts/.gitignore
  vault.py check                            what the public repo's pull-request check runs
  vault.py status                           what is here, what is missing

The fingerprints let the public repo's check catch a long passage copied from a closed text
without holding the text: for each closed text, a winnowed sample of its 16-word shingles
(32-bit hash and position; one per 40 shingles at most apart). A copied passage hits several of
them at one offset, and the check estimates its length from the first and last hit; it fails at
an estimated 100 words, which catches nearly every copy of 150 words and every copy of 200.
Scattered short quotes do not add up. Hashes cannot be turned back into text.

Run with python3 -I from anywhere.
"""
import argparse
import array
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))  # for export_public (our own module, same folder)
import export_public as ep  # noqa: E402

REPO = ep.REPO
ST = REPO / ep.ST_REL
FP_DIR = REPO / "library" / "standins" / "_fingerprints"
GITIGNORE = ST / ".gitignore"
BEGIN, END = "# --- allow-list (vault.py ignore) ---", "# --- end allow-list ---"
RAW_DIRS = ("modern", "traditions", "ideologies", "_mismatched", "_not-the-source")
WINDOW, FAIL_WORDS = 40, 100


def vault_dir(arg=None):
    v = (
        arg
        or os.environ.get("ALBEDO_VAULT")
        or os.environ.get("EXISTENCE_VAULT")
        or str(REPO.parent / "Albedo-vault")
    )
    return Path(v).resolve()


def run_git(*args, cwd=REPO):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout


def register_rows():
    return ep.load_register()


def closed_paths(rows=None):
    """Repo-relative paths of raw texts that belong in the vault (chunk files included)."""
    rows = rows if rows is not None else register_rows()
    by_path = {r["path"]: r for r in rows}
    by_slug = {r["slug"]: r for r in rows}
    out = set()
    for p in sorted(ST.rglob("*.txt")):
        rel = p.relative_to(REPO).as_posix()
        if ep.META_RE.search(rel):
            continue
        r = ep.raw_owner(rel, by_path, by_slug)
        if r is not None and r["public_decision"] != "raw-public":
            out.add(rel)
    for r in rows:
        if r["public_decision"] != "raw-public":
            out.add(ep.ST_REL + r["path"])
    return sorted(out)


def excluded_paths():
    pats = ep.load_excludes()
    return [p for p in run_git("ls-files").splitlines()
            if any(p == x or p.startswith(x.rstrip("*")) for x in pats)]


# --- fingerprints ------------------------------------------------------------------------

def shingle_hashes(ws):
    return [ep.h(ws[i:i + ep.SHINGLE]) for i in range(len(ws) - ep.SHINGLE + 1)]


def winnow(hs, w=WINDOW):
    """Robust winnowing: (hash32, position) of the minimum of every window of w hashes."""
    picked, last = [], -1
    for i in range(0, max(1, len(hs) - w + 1)):
        win = hs[i:i + w]
        if not win:
            break
        m = min(win)
        j = i + max(k for k, x in enumerate(win) if x == m)
        if j != last:
            picked.append((hs[j] >> 32, j))
            last = j
    return picked


def build_fingerprints(rows):
    FP_DIR.mkdir(parents=True, exist_ok=True)
    texts = defaultdict(list)
    by_path = {r["path"]: r for r in rows}
    by_slug = {r["slug"]: r for r in rows}
    for rel in closed_paths(rows):
        p = REPO / rel
        if p.exists():
            r = ep.raw_owner(rel, by_path, by_slug)
            texts[r["slug"]].append(ep.words(p.read_text(encoding="utf-8", errors="replace")))
    n = 0
    for slug, parts in texts.items():
        a, offset = array.array("I"), 0
        for ws in parts:  # chunk files of one work are laid end to end
            for x, pos in winnow(shingle_hashes(ws)):
                a.extend((x, pos + offset))
            offset += len(ws) + 1000
        if sys.byteorder != "little":
            a.byteswap()
        (FP_DIR / f"{slug}.fp").write_bytes(a.tobytes())
        n += len(a) // 2
    missing = sorted({r["slug"] for r in rows if r["public_decision"] != "raw-public"} - set(texts))
    print(f"fingerprints: {len(texts)} closed texts, {n} hashes, in {FP_DIR.relative_to(REPO)}")
    if missing:
        print(f"  {len(missing)} closed texts not present here, their old fingerprints kept (run `fill` first to rebuild them)")


def load_fingerprints():
    index = defaultdict(list)
    for f in sorted(FP_DIR.glob("*.fp")):
        a = array.array("I")
        a.frombytes(f.read_bytes())
        if sys.byteorder != "little":
            a.byteswap()
        for k in range(0, len(a), 2):
            index[a[k]].append((f.stem, a[k + 1]))
    return index


def fingerprint_check(paths):
    """[(file, source, words)] for passages that look copied from a closed source.

    A copied passage hits the source's sampled shingles at the same offset (position in the
    file minus position in the source), at most WINDOW shingles apart. Scattered short quotes
    from one source sit at different offsets, so they do not add up."""
    index = load_fingerprints()
    found = []
    for p in paths:
        if not p.endswith(ep.TEXT_EXT) or p == ep.ABSTRACTS or p.startswith("library/standins/_fingerprints/"):
            continue
        if p.startswith(ep.ST_REL) and p.endswith(".txt"):
            continue
        try:
            text = (REPO / p).read_text(encoding="utf-8", errors="replace")
        except (IsADirectoryError, FileNotFoundError, UnicodeDecodeError):
            continue
        if p.startswith("library/standins/"):
            text = re.sub(r"\n## Abstract\n.*?(?=\n## )", "\n", text, flags=re.S)
        diag = defaultdict(list)
        for i, x in enumerate(shingle_hashes(ep.words(text))):
            for s, pos in index.get(x >> 32, ()):
                diag[(s, i - pos)].append(i)
        best = {}
        for (s, _), pos in diag.items():
            start = prev = pos[0]
            for q in pos[1:] + [None]:
                if q is None or q - prev > WINDOW:
                    run = prev - start + ep.SHINGLE
                    if len(pos) > 1 and run > best.get(s, 0):
                        best[s] = run
                    if q is not None:
                        start = q
                if q is not None:
                    prev = q
        for s, run in best.items():
            if run >= FAIL_WORDS:
                found.append((p, s, run))
    return found


# --- .gitignore allow-list -----------------------------------------------------------------

def write_ignore(rows, target=None):
    """Ignore every raw text in the raw folders, then allow back the raw-public ones.

    A new source is therefore kept out of commits until the register says it may be public."""
    public = sorted({(ST / r["path"]).relative_to(ST).as_posix() for r in rows if r["public_decision"] == "raw-public"})
    chunks = sorted(p.relative_to(ST).as_posix() for p in ST.rglob("*.txt") if not ep.META_RE.search(p.name))
    lines = [BEGIN, "# Raw texts are private unless the register says raw-public. Rebuild with vault.py ignore."]
    lines += [f"/{d}/**/*.txt" for d in RAW_DIRS] + ["/[0-9][0-9][0-9]-*.txt"]
    by_slug = {r["slug"]: r for r in rows}
    by_path = {r["path"]: r for r in rows}
    for c in chunks:
        r = ep.raw_owner(ep.ST_REL + c, by_path, by_slug)
        if r and r["public_decision"] == "raw-public":
            public.append(c)
    lines += [f"!/{p}" for p in sorted(set(public))] + [END]
    target = target or GITIGNORE
    old = target.read_text(encoding="utf-8") if target.exists() else ""
    if BEGIN in old:
        head = old.split(BEGIN, 1)[0].rstrip("\n")
        tail = old.split(END, 1)[1].lstrip("\n") if END in old else ""
    else:
        # the old per-file list of in-copyright texts is replaced by the allow-list
        head = re.split(r"\n# in copyright: kept on disk only", old, maxsplit=1)[0].rstrip("\n")
        tail = ""
    target.write_text(head + "\n\n" + "\n".join(lines) + "\n" + (("\n" + tail) if tail else ""), encoding="utf-8")
    print(f"allow-list: {len(set(public))} raw texts may be committed; every other raw text is ignored")
    root = target.parents[2] / ".gitignore"
    holds = ep.load_excludes()
    old = root.read_text(encoding="utf-8") if root.exists() else ""
    keep = old.split(BEGIN, 1)[0].rstrip("\n") if BEGIN in old else old.rstrip("\n")
    block = [BEGIN, "# privacy holds from library/PUBLIC-EXCLUDE.txt (kept in the vault)"] + [f"/{x}" for x in holds] + [END]
    root.write_text((keep + "\n\n" if keep else "") + "\n".join(block) + "\n", encoding="utf-8")


# --- commands ------------------------------------------------------------------------------

def cmd_split(a):
    pub, vlt = Path(a.public).resolve(), Path(a.vault).resolve()
    for d in (pub, vlt):
        if d == REPO or REPO in d.parents:
            sys.exit("pick directories outside this repository")
    rows = register_rows()
    subprocess.run([sys.executable, "-I", str(HERE / "export_public.py"), "--out", str(pub), "--check"], check=True)
    vlt.mkdir(parents=True, exist_ok=True)
    moved = 0
    for rel in closed_paths(rows) + excluded_paths():
        src = REPO / rel
        if src.exists():
            dst = vlt / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            moved += 1
    (vlt / "README.md").write_text(VAULT_README, encoding="utf-8")
    # the public tree gets the allow-list .gitignore (the fingerprints are tracked, so already there)
    write_ignore(rows, target=pub / GITIGNORE.relative_to(REPO))
    print(f"vault: {moved} files in {vlt}")


def cmd_fill(a):
    v = vault_dir(a.vault)
    if not v.exists():
        sys.exit(f"no vault at {v}; clone it there or set EXISTENCE_VAULT")
    n = 0
    for src in v.rglob("*"):
        if src.is_file() and ".git" not in src.parts and src.name != "README.md":
            dst = REPO / src.relative_to(v)
            if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
                n += 1
    print(f"filled {n} files from {v}")
    tracked = set(run_git("ls-files").splitlines())
    leaked = [p.relative_to(v).as_posix() for p in v.rglob("*")
              if p.is_file() and ".git" not in p.parts and p.name != "README.md" and p.relative_to(v).as_posix() in tracked]
    if leaked:
        print("WARNING: these vault files are tracked in this repo:", *leaked, sep="\n  ")


def cmd_store(a):
    v = vault_dir(a.vault)
    v.mkdir(parents=True, exist_ok=True)
    n = 0
    for rel in closed_paths() + excluded_paths():
        src = REPO / rel
        if src.exists():
            dst = v / rel
            if not dst.exists() or dst.read_bytes() != src.read_bytes():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
                n += 1
    print(f"stored {n} new or changed files in {v}; commit and push the vault repo")


def cmd_check(a):
    rows = register_rows()
    by_path = {r["path"]: r for r in rows}
    by_slug = {r["slug"]: r for r in rows}
    tracked = run_git("ls-files").splitlines()
    bad = []
    excl = ep.load_excludes()
    for p in tracked:
        if any(p == x or p.startswith(x.rstrip("*")) for x in excl):
            bad.append((p, "listed in PUBLIC-EXCLUDE.txt"))
        elif p.startswith(ep.ST_REL) and p.endswith(".txt") and not ep.META_RE.search(p):
            r = ep.raw_owner(p, by_path, by_slug)
            if r is None:
                bad.append((p, "raw text not in the register (add it, then rebuild)"))
            elif r["public_decision"] != "raw-public":
                bad.append((p, f"closed source ({r['decision_basis']}); it belongs in the vault"))
    for p, why in bad:
        print(f"NOT PUBLIC: {p}  ({why})")
    found = fingerprint_check(tracked)
    for p, s, n in sorted(found, key=lambda x: -x[2]):
        print(f"COPIED: {p} has a passage of at least {n} words from closed source {s}")
    if bad or found:
        print("\nThe public repo cannot hold closed raw texts or long passages from them. Quote briefly instead, "
              "and see library/standins/README.md.")
        sys.exit(1)
    print(f"public check: {len(tracked)} tracked files, no closed raw text, no long copied passage")


def cmd_status(a):
    rows = register_rows()
    cl = closed_paths(rows)
    here = sum((REPO / p).exists() for p in cl)
    v = vault_dir(a.vault)
    print(f"closed raw texts: {len(cl)} files, {here} present in this working tree")
    print(f"vault: {v} ({'present' if v.exists() else 'absent'})")
    print(f"fingerprints: {len(list(FP_DIR.glob('*.fp')))} files")


VAULT_README = """# Albedo-vault (private)

Raw texts the public repository may not hold: sources that are not openly licensed, at the same
paths as in the public repo, plus the privacy holds in its library/PUBLIC-EXCLUDE.txt. Nothing
else lives here.

In a clone of the public repo, with this repo cloned next to it as ../Albedo-vault:

    python3 -I tools/vault.py fill      # copy these files into the working tree
    python3 -I tools/vault.py store     # after adding a closed source there, copy it here

then commit and push here. Do not make this repository public.
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("split")
    s.add_argument("--public", required=True)
    s.add_argument("--vault", required=True)
    for name in ("fill", "store", "status"):
        sub.add_parser(name).add_argument("--vault")
    sub.add_parser("fingerprints")
    sub.add_parser("ignore")
    sub.add_parser("check")
    a = ap.parse_args()
    if a.cmd == "split":
        cmd_split(a)
    elif a.cmd == "fill":
        cmd_fill(a)
    elif a.cmd == "store":
        cmd_store(a)
    elif a.cmd == "fingerprints":
        build_fingerprints(register_rows())
    elif a.cmd == "ignore":
        write_ignore(register_rows())
    elif a.cmd == "check":
        cmd_check(a)
    elif a.cmd == "status":
        cmd_status(a)


if __name__ == "__main__":
    main()
