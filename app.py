"""Local demonstration server. Run from an extracted release or a checkout."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from backend.data import COURSES, SCORES
from backend.catalog import search

ROOT = Path(__file__).resolve().parent
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
PAGES = {"/": ("web/index.html", "text/html"), "/style.css": ("web/style.css", "text/css")}
PAGES["/mobile"] = ("mobile/index.html", "text/html")


def route(path, params):
    if path == "/api/health":
        return {"status": "ok", "version": VERSION}
    if path == "/api/courses":
        return COURSES
    if path == "/api/questions":
        return search(params)
    if path == "/api/scores":
        course = params.get("course")
        return [r for r in SCORES if not course or r["course"] == course]
    if path == "/api/report":
        from backend.report import summarize
        return summarize(route("/api/scores", params))
    return None


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path in PAGES:
            filename, mime = PAGES[url.path]
            body = (ROOT / filename).read_bytes()
        else:
            payload = route(url.path, dict((k, v[0]) for k, v in parse_qs(url.query).items()))
            if payload is None:
                self.send_error(404)
                return
            mime = "application/json"
            body = json.dumps(payload, ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8080)
    server = ThreadingHTTPServer(("127.0.0.1", parser.parse_args().port), Handler)
    print(f"HEALTHY http://127.0.0.1:{server.server_port}/ v{VERSION}", flush=True)
    server.serve_forever()
