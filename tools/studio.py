#!/usr/bin/env python3
"""
Albedo Triadic Studio — local joint-attention server + agent CLI.

Lets Mars (in the browser) and any agent (via CLI or direct file reads/writes)
share the exact same live 3D map, highlight specific phrases inside nodes/links,
leave threaded text + voice notes, and see each other's live focus pointer.

Local studio state lives in studio/ (gitignored, never pushed to public Pages):
  studio/annotations.json  - pinned notes, phrase quotes, replies, status
  studio/audio/<id>.webm   - recorded voice notes (playable in UI + readable by agents)
  studio/focus.json        - live joint-attention focus for Mars & agent

Usage:
  python tools/studio.py                         # start local server on http://127.0.0.1:8765
  python tools/studio.py serve --port 8765
  python tools/studio.py list [--open] [--target shape:higher-levels]
  python tools/studio.py where                   # show Mars's and agent's current focus
  python tools/studio.py note --target shape:higher-levels --text "..." [--quote "..."]
  python tools/studio.py reply <ann-id> --text "..."
  python tools/studio.py resolve <ann-id>
  python tools/studio.py reopen <ann-id>
  python tools/studio.py focus --target shape:higher-levels [--quote "..."] [--note "..."]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import queue
import re
import sys
import threading
import time
import uuid
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

REPO = Path(__file__).resolve().parents[1]
TOOLS = REPO / "tools"
CORE = REPO / "core"
LAYOUT = REPO / "views" / "layout.json"
STUDIO_DIR = REPO / "studio"
AUDIO_DIR = STUDIO_DIR / "audio"
ANN_FILE = STUDIO_DIR / "annotations.json"
FOCUS_FILE = STUDIO_DIR / "focus.json"

UI_CSS = TOOLS / "studio_ui.css"
UI_JS = TOOLS / "studio_ui.js"

if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import build_view  # noqa: E402

DATA_LOCK = threading.RLock()
SSE_LOCK = threading.Lock()
SSE_CLIENTS: list[queue.Queue[str]] = []


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def ensure_studio_dirs() -> None:
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    if not ANN_FILE.exists():
        atomic_write_json(ANN_FILE, {"annotations": []})
    if not FOCUS_FILE.exists():
        atomic_write_json(FOCUS_FILE, {"mars": None, "agent": None})


def atomic_write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + f".{os.getpid()}.{uuid.uuid4().hex[:6]}.tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def read_annotations() -> list[dict]:
    with DATA_LOCK:
        ensure_studio_dirs()
        try:
            raw = json.loads(ANN_FILE.read_text(encoding="utf-8"))
            return raw.get("annotations", [])
        except Exception:
            return []


def save_annotations(items: list[dict]) -> None:
    with DATA_LOCK:
        ensure_studio_dirs()
        atomic_write_json(ANN_FILE, {"annotations": items})


def read_focus() -> dict:
    with DATA_LOCK:
        ensure_studio_dirs()
        try:
            raw = json.loads(FOCUS_FILE.read_text(encoding="utf-8"))
            return {"mars": raw.get("mars"), "agent": raw.get("agent")}
        except Exception:
            return {"mars": None, "agent": None}


def save_focus(data: dict) -> None:
    with DATA_LOCK:
        ensure_studio_dirs()
        atomic_write_json(FOCUS_FILE, {"mars": data.get("mars"), "agent": data.get("agent")})


def broadcast(event: str, payload: dict) -> None:
    msg = f"event: {event}\ndata: {json.dumps(payload, ensure_ascii=False)}\n\n"
    with SSE_LOCK:
        dead: list[queue.Queue[str]] = []
        for q in SSE_CLIENTS:
            try:
                q.put_nowait(msg)
            except queue.Full:
                dead.append(q)
        for q in dead:
            if q in SSE_CLIENTS:
                SSE_CLIENTS.remove(q)


def infer_target_type(target_id: str, quote: str) -> str:
    if quote:
        return "quote"
    if not target_id:
        return "general"
    if target_id.startswith("L:"):
        return "link"
    return "node"


def create_annotation(
    target_id: str = "",
    target_type: str = "",
    quote: str = "",
    quote_context: str = "",
    author: str = "mars",
    text: str = "",
    audio_url: str = "",
    audio_path: str = "",
    transcript: str = "",
    suggestion: str = "",
) -> dict:
    ann = {
        "id": f"ann-{int(time.time())}-{uuid.uuid4().hex[:6]}",
        "targetType": target_type or infer_target_type(target_id, quote),
        "targetId": target_id or "",
        "quote": (quote or "").strip(),
        "quoteContext": (quote_context or "").strip(),
        "author": author if author in ("mars", "agent") else "mars",
        "text": (text or "").strip(),
        "audioUrl": audio_url or "",
        "audioPath": audio_path or "",
        "transcript": (transcript or "").strip(),
        "suggestion": (suggestion or "").strip(),
        "status": "open",
        "createdAt": now_iso(),
        "updatedAt": now_iso(),
        "replies": [],
    }
    with DATA_LOCK:
        items = read_annotations()
        items.append(ann)
        save_annotations(items)
    broadcast("annotations", {"annotations": items})
    return ann


def add_reply(
    ann_id: str,
    author: str = "mars",
    text: str = "",
    audio_url: str = "",
    audio_path: str = "",
    transcript: str = "",
) -> dict | None:
    reply = {
        "id": f"rep-{int(time.time())}-{uuid.uuid4().hex[:5]}",
        "author": author if author in ("mars", "agent") else "mars",
        "text": (text or "").strip(),
        "audioUrl": audio_url or "",
        "audioPath": audio_path or "",
        "transcript": (transcript or "").strip(),
        "createdAt": now_iso(),
    }
    with DATA_LOCK:
        items = read_annotations()
        target = next((a for a in items if a["id"] == ann_id), None)
        if not target:
            return None
        target.setdefault("replies", []).append(reply)
        target["updatedAt"] = now_iso()
        save_annotations(items)
    broadcast("annotations", {"annotations": items})
    return target


def patch_annotation(ann_id: str, updates: dict) -> dict | None:
    allowed = {"status", "text", "transcript", "quote", "suggestion"}
    with DATA_LOCK:
        items = read_annotations()
        target = next((a for a in items if a["id"] == ann_id), None)
        if not target:
            return None
        for k, v in updates.items():
            if k in allowed and v is not None:
                target[k] = str(v).strip() if k != "status" else v
        target["updatedAt"] = now_iso()
        save_annotations(items)
    broadcast("annotations", {"annotations": items})
    return target


def delete_annotation(ann_id: str) -> bool:
    with DATA_LOCK:
        items = read_annotations()
        kept = [a for a in items if a["id"] != ann_id]
        if len(kept) == len(items):
            return False
        removed = next(a for a in items if a["id"] == ann_id)
        save_annotations(kept)
    # Remove orphaned audio files cleanly
    for path_str in [removed.get("audioPath", "")] + [r.get("audioPath", "") for r in removed.get("replies", [])]:
        if path_str:
            p = (REPO / path_str).resolve()
            if p.parent == AUDIO_DIR.resolve() and p.exists():
                try:
                    p.unlink()
                except OSError:
                    pass
    broadcast("annotations", {"annotations": kept})
    return True


def set_focus(who: str, target_id: str = "", kind: str = "", quote: str = "", note: str = "") -> dict:
    who_key = "agent" if who == "agent" else "mars"
    entry = None
    if target_id:
        entry = {
            "kind": kind or ("link" if target_id.startswith("L:") else "node"),
            "id": target_id,
            "quote": (quote or "").strip(),
            "note": (note or "").strip(),
            "updatedAt": now_iso(),
        }
    with DATA_LOCK:
        f = read_focus()
        f[who_key] = entry
        save_focus(f)
    broadcast("focus", f)
    return f


def render_studio_html() -> bytes:
    graph = build_view.build_graph()
    html = build_view.HTML.replace("__DATA_JSON__", json.dumps(graph, ensure_ascii=False))
    inject = (
        '\n<link rel="stylesheet" href="/studio/studio_ui.css" />\n'
        '<script src="/studio/studio_ui.js"></script>\n</body>'
    )
    html = html.replace("</body>", inject, 1)
    return html.encode("utf-8")


def content_signature(paths: list[Path]) -> tuple:
    sig = []
    for p in paths:
        try:
            st = p.stat()
            sig.append((str(p), st.st_mtime_ns, st.st_size))
        except OSError:
            pass
    return tuple(sig)


def core_signature() -> tuple:
    files = sorted(CORE.rglob("*.md"))
    if LAYOUT.exists():
        files.append(LAYOUT)
    return content_signature(files)


def start_watcher(stop_evt: threading.Event) -> threading.Thread:
    def loop() -> None:
        last_core = core_signature()
        last_ann = content_signature([ANN_FILE])
        last_focus = content_signature([FOCUS_FILE])
        last_ping = time.time()
        while not stop_evt.is_set():
            time.sleep(0.6)
            try:
                c = core_signature()
                if c != last_core:
                    last_core = c
                    graph = build_view.build_graph()
                    broadcast("graph", graph)

                a = content_signature([ANN_FILE])
                if a != last_ann:
                    last_ann = a
                    broadcast("annotations", {"annotations": read_annotations()})

                f = content_signature([FOCUS_FILE])
                if f != last_focus:
                    last_focus = f
                    broadcast("focus", read_focus())

                if time.time() - last_ping >= 20:
                    last_ping = time.time()
                    broadcast("ping", {"t": int(last_ping)})
            except Exception:
                pass

    t = threading.Thread(target=loop, name="albedo-studio-watcher", daemon=True)
    t.start()
    return t


AUDIO_EXT = {
    "audio/webm": ".webm",
    "audio/ogg": ".ogg",
    "audio/mp4": ".m4a",
    "audio/x-m4a": ".m4a",
    "audio/aac": ".aac",
    "audio/mpeg": ".mp3",
    "audio/wav": ".wav",
    "audio/x-wav": ".wav",
    "audio/3gpp": ".3gp",
}
AUDIO_MIME = {
    ".webm": "audio/webm",
    ".ogg": "audio/ogg",
    ".m4a": "audio/mp4",
    ".aac": "audio/aac",
    ".mp3": "audio/mpeg",
    ".wav": "audio/wav",
    ".3gp": "audio/3gpp",
}


class StudioHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt: str, *args) -> None:
        # Keep terminal quiet unless error
        if args and str(args[1]).startswith(("4", "5")):
            sys.stderr.write(f"[studio] {self.address_string()} {fmt % args}\n")

    def _send_bytes(self, data: bytes, ctype: str, status: int = 200, extra_headers: dict | None = None) -> None:
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        if extra_headers:
            for k, v in extra_headers.items():
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(data)

    def _send_json(self, obj: dict, status: int = 200) -> None:
        self._send_bytes(json.dumps(obj, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8", status)

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0 or length > 5 * 1024 * 1024:
            return {}
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        if path in ("/", "/index.html", "/views/", "/views/index.html"):
            self._send_bytes(render_studio_html(), "text/html; charset=utf-8")
            return

        if path == "/studio/studio_ui.css" and UI_CSS.exists():
            self._send_bytes(UI_CSS.read_bytes(), "text/css; charset=utf-8")
            return

        if path == "/studio/studio_ui.js" and UI_JS.exists():
            self._send_bytes(UI_JS.read_bytes(), "application/javascript; charset=utf-8")
            return

        if path.startswith("/studio/audio/"):
            fname = Path(path).name
            if not re.match(r"^[A-Za-z0-9._-]+$", fname):
                self._send_json({"error": "invalid filename"}, 400)
                return
            fpath = AUDIO_DIR / fname
            if not fpath.exists() or not fpath.is_file():
                self._send_json({"error": "not found"}, 404)
                return
            raw = fpath.read_bytes()
            ctype = AUDIO_MIME.get(fpath.suffix.lower(), "application/octet-stream")
            total = len(raw)
            rng = self.headers.get("Range")
            if rng and rng.startswith("bytes="):
                m = re.match(r"bytes=(\d*)-(\d*)", rng)
                if m:
                    start = int(m.group(1)) if m.group(1) else 0
                    end = int(m.group(2)) if m.group(2) else total - 1
                    end = min(end, total - 1)
                    if start <= end < total:
                        chunk = raw[start : end + 1]
                        self._send_bytes(
                            chunk,
                            ctype,
                            status=HTTPStatus.PARTIAL_CONTENT,
                            extra_headers={
                                "Accept-Ranges": "bytes",
                                "Content-Range": f"bytes {start}-{end}/{total}",
                            },
                        )
                        return
            self._send_bytes(raw, ctype, extra_headers={"Accept-Ranges": "bytes"})
            return

        if path == "/api/studio/ping":
            self._send_json({"ok": True, "mode": "studio", "repo": str(REPO)})
            return

        if path == "/api/graph":
            self._send_json(build_view.build_graph())
            return

        if path == "/api/annotations":
            self._send_json({"annotations": read_annotations()})
            return

        if path == "/api/focus":
            self._send_json(read_focus())
            return

        if path == "/api/events":
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Connection", "keep-alive")
            self.end_headers()

            q: queue.Queue[str] = queue.Queue(maxsize=64)
            with SSE_LOCK:
                SSE_CLIENTS.append(q)
            try:
                # Send initial hello snapshot
                init = f"event: hello\ndata: {json.dumps({'annotations': read_annotations(), 'focus': read_focus()}, ensure_ascii=False)}\n\n"
                self.wfile.write(init.encode("utf-8"))
                self.wfile.flush()
                while True:
                    msg = q.get(timeout=30)
                    self.wfile.write(msg.encode("utf-8"))
                    self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, OSError, queue.Empty):
                pass
            finally:
                with SSE_LOCK:
                    if q in SSE_CLIENTS:
                        SSE_CLIENTS.remove(q)
            return

        self._send_json({"error": "not found"}, 404)

    def do_POST(self) -> None:
        path = urlparse(self.path).path

        if path == "/api/annotations":
            try:
                body = self._read_json()
            except Exception:
                self._send_json({"error": "invalid json"}, 400)
                return
            ann = create_annotation(
                target_id=body.get("targetId", ""),
                target_type=body.get("targetType", ""),
                quote=body.get("quote", ""),
                quote_context=body.get("quoteContext", ""),
                author=body.get("author", "mars"),
                text=body.get("text", ""),
                audio_url=body.get("audioUrl", ""),
                audio_path=body.get("audioPath", ""),
                transcript=body.get("transcript", ""),
                suggestion=body.get("suggestion", ""),
            )
            self._send_json({"annotation": ann}, 201)
            return

        m = re.match(r"^/api/annotations/([A-Za-z0-9_-]+)/reply$", path)
        if m:
            try:
                body = self._read_json()
            except Exception:
                self._send_json({"error": "invalid json"}, 400)
                return
            updated = add_reply(
                m.group(1),
                author=body.get("author", "mars"),
                text=body.get("text", ""),
                audio_url=body.get("audioUrl", ""),
                audio_path=body.get("audioPath", ""),
                transcript=body.get("transcript", ""),
            )
            if not updated:
                self._send_json({"error": "not found"}, 404)
                return
            self._send_json({"annotation": updated})
            return

        if path == "/api/audio":
            length = int(self.headers.get("Content-Length", "0") or "0")
            if length <= 0 or length > 25 * 1024 * 1024:
                self._send_json({"error": "audio must be between 1B and 25MB"}, 400)
                return
            raw = self.rfile.read(length)
            ctype = (self.headers.get("Content-Type") or "audio/webm").split(";")[0].strip().lower()
            ext = AUDIO_EXT.get(ctype, ".webm")
            ensure_studio_dirs()
            fname = f"voice-{int(time.time())}-{uuid.uuid4().hex[:6]}{ext}"
            fpath = AUDIO_DIR / fname
            fpath.write_bytes(raw)
            self._send_json(
                {
                    "audioPath": f"studio/audio/{fname}",
                    "audioUrl": f"/studio/audio/{fname}",
                    "bytes": len(raw),
                    "mime": ctype,
                },
                201,
            )
            return

        if path == "/api/focus":
            try:
                body = self._read_json()
            except Exception:
                self._send_json({"error": "invalid json"}, 400)
                return
            f = set_focus(
                who=body.get("who", "mars"),
                target_id=body.get("id", ""),
                kind=body.get("kind", ""),
                quote=body.get("quote", ""),
                note=body.get("note", ""),
            )
            self._send_json(f)
            return

        self._send_json({"error": "not found"}, 404)

    def do_PATCH(self) -> None:
        path = urlparse(self.path).path
        m = re.match(r"^/api/annotations/([A-Za-z0-9_-]+)$", path)
        if not m:
            self._send_json({"error": "not found"}, 404)
            return
        try:
            body = self._read_json()
        except Exception:
            self._send_json({"error": "invalid json"}, 400)
            return
        updated = patch_annotation(m.group(1), body)
        if not updated:
            self._send_json({"error": "not found"}, 404)
            return
        self._send_json({"annotation": updated})

    def do_DELETE(self) -> None:
        path = urlparse(self.path).path
        m = re.match(r"^/api/annotations/([A-Za-z0-9_-]+)$", path)
        if not m:
            self._send_json({"error": "not found"}, 404)
            return
        ok = delete_annotation(m.group(1))
        if not ok:
            self._send_json({"error": "not found"}, 404)
            return
        self._send_json({"deleted": m.group(1)})


def cmd_serve(host: str, port: int) -> None:
    ensure_studio_dirs()
    stop_evt = threading.Event()
    start_watcher(stop_evt)
    httpd = ThreadingHTTPServer((host, port), StudioHandler)
    actual_port = httpd.server_address[1]
    print(f"Albedo Triadic Studio running at http://{host}:{actual_port}/", flush=True)
    print(f"Annotations: {ANN_FILE} | Audio: {AUDIO_DIR}", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        stop_evt.set()
        httpd.server_close()


def cmd_list(only_open: bool, target: str) -> None:
    items = read_annotations()
    if only_open:
        items = [a for a in items if a.get("status") == "open"]
    if target:
        items = [a for a in items if a.get("targetId") == target]
    if not items:
        print("(no matching studio annotations)")
        return
    for a in items:
        hdr = f"[{a['status'].upper()}] {a['id']} | {a['author']} -> {a.get('targetId') or 'general'}"
        print(hdr)
        if a.get("quote"):
            print(f'  Quote: "{a["quote"]}"')
        if a.get("text"):
            print(f"  Note:  {a['text']}")
        if a.get("suggestion"):
            print(f"  Suggest: {a['suggestion']}")
        if a.get("audioPath"):
            print(f"  Audio: {REPO / a['audioPath']}")
        if a.get("transcript"):
            print(f"  Transcript: {a['transcript']}")
        for r in a.get("replies", []):
            extra = f" [audio: {REPO / r['audioPath']}]" if r.get("audioPath") else ""
            tr = f" (transcript: {r['transcript']})" if r.get("transcript") else ""
            print(f"    -> {r['author']}: {r.get('text') or '(voice)'}{extra}{tr}")


def cmd_where() -> None:
    f = read_focus()
    for who in ("mars", "agent"):
        v = f.get(who)
        if not v:
            print(f"{who}: (none)")
        else:
            q = f' | quote="{v["quote"]}"' if v.get("quote") else ""
            n = f' | note="{v["note"]}"' if v.get("note") else ""
            print(f"{who}: {v.get('id')} ({v.get('kind')}){q}{n} @ {v.get('updatedAt')}")


def _mars_fingerprint(items: list[dict]) -> dict[str, tuple]:
    fp: dict[str, tuple] = {}
    for a in items:
        mars_reps = tuple(r["id"] for r in a.get("replies", []) if r.get("author") == "mars")
        fp[a["id"]] = (a.get("author"), a.get("status"), a.get("updatedAt"), mars_reps)
    return fp


def cmd_watch(timeout_sec: int) -> None:
    ensure_studio_dirs()
    baseline = _mars_fingerprint(read_annotations())
    deadline = time.time() + timeout_sec
    while time.time() < deadline:
        time.sleep(0.5)
        items = read_annotations()
        cur = _mars_fingerprint(items)
        if cur == baseline:
            continue
        changed = []
        for a in items:
            aid = a["id"]
            prev = baseline.get(aid)
            now_v = cur.get(aid)
            if prev is None and a.get("author") == "mars":
                changed.append(("NEW NOTE", a, None))
            elif prev is not None and now_v != prev:
                prev_reps = set(prev[3])
                new_reps = [r for r in a.get("replies", []) if r.get("author") == "mars" and r["id"] not in prev_reps]
                if new_reps:
                    for r in new_reps:
                        changed.append(("NEW REPLY", a, r))
                elif prev[1] != now_v[1]:
                    changed.append((f"STATUS -> {now_v[1].upper()}", a, None))
        if changed:
            for kind, a, r in changed:
                print(f"=== {kind} | {a['id']} | target={a.get('targetId') or 'general'} ===")
                if a.get("quote"):
                    print(f'Quote: "{a["quote"]}"')
                if r is None:
                    if a.get("text"):
                        print(f"Mars: {a['text']}")
                    if a.get("audioPath"):
                        print(f"Audio: {REPO / a['audioPath']}")
                    if a.get("transcript"):
                        print(f"Transcript: {a['transcript']}")
                else:
                    if r.get("text"):
                        print(f"Mars reply: {r['text']}")
                    if r.get("audioPath"):
                        print(f"Audio: {REPO / r['audioPath']}")
                    if r.get("transcript"):
                        print(f"Transcript: {r['transcript']}")
            return
        baseline = cur
    print("(watch timeout — no new notes from Mars)")


def main() -> None:
    ap = argparse.ArgumentParser(description="Albedo Triadic Studio server & CLI")
    sub = ap.add_subparsers(dest="cmd")

    p_srv = sub.add_parser("serve", help="Run local triadic studio server")
    p_srv.add_argument("--host", default="127.0.0.1")
    p_srv.add_argument("--port", type=int, default=8765)

    p_ls = sub.add_parser("list", help="List pinned annotations")
    p_ls.add_argument("--open", action="store_true", dest="only_open")
    p_ls.add_argument("--target", default="")

    sub.add_parser("where", help="Show Mars's and agent's current live focus")

    p_w = sub.add_parser("watch", help="Block until Mars posts a new note/reply/status change, then print it and exit")
    p_w.add_argument("--timeout", type=int, default=900)

    p_note = sub.add_parser("note", help="Pin a note on a node, link, or phrase")
    p_note.add_argument("--target", default="", help="Node id (e.g. shape:higher-levels) or link id")
    p_note.add_argument("--quote", default="", help="Exact phrase inside the node/link body")
    p_note.add_argument("--text", required=True)
    p_note.add_argument("--suggestion", default="", help="Optional suggested rephrasing")
    p_note.add_argument("--author", default="agent", choices=("mars", "agent"))

    p_rep = sub.add_parser("reply", help="Reply to an annotation")
    p_rep.add_argument("ann_id")
    p_rep.add_argument("--text", required=True)
    p_rep.add_argument("--author", default="agent", choices=("mars", "agent"))

    p_res = sub.add_parser("resolve", help="Mark annotation resolved")
    p_res.add_argument("ann_id")

    p_reo = sub.add_parser("reopen", help="Reopen a resolved annotation")
    p_reo.add_argument("ann_id")

    p_foc = sub.add_parser("focus", help="Set live joint-attention pointer")
    p_foc.add_argument("--target", default="", help="Node or link id (omit to clear)")
    p_foc.add_argument("--quote", default="")
    p_foc.add_argument("--note", default="")
    p_foc.add_argument("--who", default="agent", choices=("mars", "agent"))

    args = ap.parse_args()
    if args.cmd in (None, "serve"):
        cmd_serve(getattr(args, "host", "127.0.0.1"), getattr(args, "port", 8765))
    elif args.cmd == "list":
        cmd_list(args.only_open, args.target)
    elif args.cmd == "where":
        cmd_where()
    elif args.cmd == "watch":
        cmd_watch(args.timeout)
    elif args.cmd == "note":
        ann = create_annotation(
            target_id=args.target,
            quote=args.quote,
            text=args.text,
            suggestion=args.suggestion,
            author=args.author,
        )
        print(f"Created {ann['id']} on {ann['targetId'] or 'general'}")
    elif args.cmd == "reply":
        res = add_reply(args.ann_id, author=args.author, text=args.text)
        if not res:
            sys.exit(f"Annotation not found: {args.ann_id}")
        print(f"Replied to {args.ann_id}")
    elif args.cmd == "resolve":
        if not patch_annotation(args.ann_id, {"status": "resolved"}):
            sys.exit(f"Annotation not found: {args.ann_id}")
        print(f"Resolved {args.ann_id}")
    elif args.cmd == "reopen":
        if not patch_annotation(args.ann_id, {"status": "open"}):
            sys.exit(f"Annotation not found: {args.ann_id}")
        print(f"Reopened {args.ann_id}")
    elif args.cmd == "focus":
        set_focus(who=args.who, target_id=args.target, quote=args.quote, note=args.note)
        print(f"Focus ({args.who}) -> {args.target or '(cleared)'}")


if __name__ == "__main__":
    main()
