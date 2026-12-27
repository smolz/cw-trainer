#!/usr/bin/env python3
"""CW Trainer server: serves the app and keeps one shared copy of your progress.

Needs only Python 3.8 or later. Run:  python3 server.py
The first run makes a sync code and prints it. Enter that code in Settings on each device.

AI practice partner (optional): put an API key in data/ai-key.txt. It is read on each request, so no restart is
needed, and it is never sent to a device. The default is Google's Gemini. To use another provider that accepts the
OpenAI chat format, create data/ai.json, for example {"url": "https://.../v1", "model": "...", "extra": {}}.

It speaks plain HTTP on 127.0.0.1 so a TLS proxy (Caddy, nginx, tailscale serve) can sit in front.
Phones and tablets need HTTPS to install the app and run it offline.
"""
import argparse
import hmac
import json
import os
import secrets
import tempfile
import threading
import time
import urllib.error
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_BODY = 2_000_000                       # far more than a full history needs
PUBLIC = {"/", "/index.html", "/sw.js", "/manifest.webmanifest", "/icon-180.png", "/icon-192.png", "/icon-512.png", "/band-noise.m4a"}
MAX_AI_BODY = 60_000
AI_DEFAULT = {"url": "https://generativelanguage.googleapis.com/v1beta/openai", "model": "gemini-3.5-flash-lite",
              "extra": {"reasoning_effort": "minimal"}}
LOCK = threading.Lock()


class AiError(Exception):
    """A problem to show the learner. The text goes to the device, so it must never contain the key."""

    def __init__(self, status: int, text: str):
        super().__init__(text)
        self.status = status


def ask_ai(data: Path, messages: list) -> str:
    """Send one chat to the AI provider and return the reply text."""
    try:
        key = (data / "ai-key.txt").read_text(encoding="utf-8").strip()
    except OSError:
        key = ""
    if not key:
        raise AiError(503, "No AI key is saved on the server.")
    conf = dict(AI_DEFAULT)
    try:
        conf.update({"extra": {}, **json.loads((data / "ai.json").read_text(encoding="utf-8"))})
    except FileNotFoundError:
        pass
    except (OSError, ValueError):
        raise AiError(503, "The server's ai.json file is not valid.") from None
    body = json.dumps({"model": conf["model"], "messages": messages, **conf["extra"]}).encode()
    for attempt in (1, 2):
        req = urllib.request.Request(conf["url"].rstrip("/") + "/chat/completions", data=body, method="POST",
                                     headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                choice = json.load(resp)["choices"][0]
            text = (choice.get("message") or {}).get("content")
            if not text:
                raise AiError(502, "The AI provider blocked or skipped that reply.")
            return text
        except urllib.error.HTTPError as e:
            if e.code == 429:
                raise AiError(429, "The AI has reached its usage limit for now.") from None
            if e.code in (400, 401, 403, 404):
                raise AiError(502, f"The AI provider refused the request (error {e.code}). Check the key and model on the server.") from None
            if attempt == 2:
                raise AiError(502, "The AI provider is busy.") from None
        except (KeyError, IndexError, ValueError, TypeError):
            raise AiError(502, "The AI provider sent a reply this server could not read.") from None
        except OSError:                    # no internet, DNS failure or timeout
            if attempt == 2:
                raise AiError(504, "The server could not reach the AI provider.") from None
        time.sleep(1)
    raise AiError(502, "The AI provider is busy.")


def write_atomic(path: Path, text: str) -> None:
    """Write to a temporary file, then swap it in, so a power cut cannot leave half a file."""
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".tmp-")   # created readable by this user only
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


class Handler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".m4a": "audio/mp4"}      # the recorded band noise
    code = ""
    store = Path("progress.json")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(HERE), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        # Lets the single-file copy of the app sync too. The sync code is what protects the data.
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def reply(self, status: int, obj: dict) -> None:
        body = json.dumps(obj, separators=(",", ":")).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def route(self) -> str:
        return self.path.split("?", 1)[0]

    def allowed(self) -> bool:
        sent = self.headers.get("Authorization", "").encode()
        if hmac.compare_digest(sent, f"Bearer {self.code}".encode()):
            return True
        self.reply(401, {"error": "The server did not accept the sync code."})
        return False

    def load(self) -> dict:
        try:
            return json.loads(self.store.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return {"v": 0, "doc": None}

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Methods", "GET, PUT, POST")
        self.send_header("Access-Control-Allow-Headers", "Authorization, Content-Type")
        self.end_headers()

    def do_GET(self):
        if self.route() == "/sync":
            if self.allowed():
                try:
                    with LOCK:
                        data = self.load()
                except (OSError, ValueError) as e:
                    self.log_error("cannot read %s: %s", self.store, e)
                    return self.reply(500, {"error": "cannot read stored progress"})
                self.reply(200, data)
        elif self.route() in PUBLIC:       # never serve this script, the code or the data file
            super().do_GET()
        else:
            self.send_error(404)

    def do_HEAD(self):
        super().do_HEAD() if self.route() in PUBLIC else self.send_error(404)

    def do_POST(self):
        try:
            size = int(self.headers.get("Content-Length", ""))
        except ValueError:
            size = -1
        if not 0 < size <= MAX_AI_BODY:
            self.close_connection = True
            return self.reply(413, {"error": "That contact is too long for the AI."})
        body = self.rfile.read(size)
        if self.route() == "/log":
            return self.paddle_log(body)
        if self.route() != "/ai":
            return self.send_error(404)
        if not self.allowed():
            return
        try:
            messages = json.loads(body)["messages"]
            ok = isinstance(messages, list) and 0 < len(messages) <= 80 and all(
                isinstance(m, dict) and m.get("role") in ("system", "user", "assistant") and isinstance(m.get("content"), str)
                for m in messages)
            if not ok:
                raise ValueError("wrong shape")
        except (ValueError, KeyError, TypeError):
            return self.reply(400, {"error": "The server did not understand the request."})
        try:
            text = ask_ai(self.store.parent, [{"role": m["role"], "content": m["content"]} for m in messages])
        except AiError as e:
            self.log_error("ai: %s", e)
            return self.reply(e.status, {"error": str(e)})
        self.reply(200, {"text": text})

    def paddle_log(self, body: bytes) -> None:
        """Paddle timing sent by a device with troubleshooting turned on: one JSON line per character in data/paddle-log.jsonl."""
        if not self.allowed():
            return
        try:
            entry = json.loads(body)
            if not isinstance(entry, dict):
                raise ValueError("wrong shape")
        except ValueError:
            return self.reply(400, {"error": "The server did not understand the request."})
        entry["at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        log = self.store.parent / "paddle-log.jsonl"
        with LOCK:
            if log.exists() and log.stat().st_size > 1_000_000:      # keep about 2 MB in all
                log.replace(log.with_suffix(".old.jsonl"))
            with log.open("a", encoding="utf-8") as f:
                f.write(json.dumps(entry, separators=(",", ":")) + "\n")
        self.reply(200, {"ok": True})

    def do_PUT(self):
        try:
            size = int(self.headers.get("Content-Length", ""))
        except ValueError:
            size = -1
        if not 0 < size <= MAX_BODY:
            self.close_connection = True
            return self.reply(413, {"error": "missing or oversized body"})
        body = self.rfile.read(size)
        if self.route() != "/sync":
            return self.send_error(404)
        if not self.allowed():
            return
        try:
            msg = json.loads(body)
            version, doc = msg["v"], msg["doc"]
            if not isinstance(version, int) or not isinstance(doc, dict) or "stats" not in doc:
                raise ValueError("wrong shape")
        except (ValueError, KeyError, TypeError):
            return self.reply(400, {"error": "not a progress document"})
        try:
            with LOCK:
                current = self.load()["v"]
                if version != current:     # another device saved since this one read; it must merge and retry
                    return self.reply(409, {"v": current})
                if self.store.exists():
                    write_atomic(self.store.with_suffix(".bak.json"), self.store.read_text(encoding="utf-8"))
                write_atomic(self.store, json.dumps({"v": current + 1, "doc": doc}, separators=(",", ":")))
        except (OSError, ValueError) as e:
            self.log_error("cannot save %s: %s", self.store, e)
            return self.reply(500, {"error": "cannot save progress"})
        self.reply(200, {"v": current + 1})


def main() -> None:
    ap = argparse.ArgumentParser(description="Serve CW Trainer and sync progress between devices.")
    ap.add_argument("--host", default="127.0.0.1", help="address to listen on (default: 127.0.0.1)")
    ap.add_argument("--port", type=int, default=8075, help="port to listen on (default: 8075)")
    ap.add_argument("--data", type=Path, default=HERE / "data", help="folder for the progress file and sync code")
    args = ap.parse_args()

    args.data.mkdir(parents=True, exist_ok=True)
    code_file = args.data / "sync-code.txt"
    if not code_file.exists():
        write_atomic(code_file, secrets.token_urlsafe(12) + "\n")
    Handler.code = code_file.read_text(encoding="utf-8").strip()
    if not Handler.code:
        raise SystemExit(f"{code_file} is empty. Delete it to get a new code.")
    Handler.store = args.data / "progress.json"

    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"CW Trainer: http://{args.host}:{args.port}/   sync code: {Handler.code}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
