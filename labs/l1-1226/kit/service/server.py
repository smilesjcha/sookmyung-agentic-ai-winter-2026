"""내 컴퓨터에서만 열리는 화면. python -m service.server [--provider mock|claude|codex] [--port 8123]"""
import argparse
import json
import secrets
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .docs import ROOT, load
from .harness import config, run, save_trace
from .providers import make

FILES = {"/": ("index.html", "text/html"), "/style.css": ("style.css", "text/css"), "/app.js": ("app.js", "text/javascript")}


def handler_for(provider):
    waiting = {}  # 승인을 기다리는 행동. 표 하나로 한 번만 쓸 수 있습니다.

    class Handler(BaseHTTPRequestHandler):
        def send(self, status, body, kind="application/json"):
            data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", f"{kind}; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path in FILES:
                name, kind = FILES[self.path]
                return self.send(200, (ROOT / "web" / name).read_bytes(), kind)
            if self.path == "/api/config":
                return self.send(200, {**config(), "provider": provider.name, "documents": sorted({p["title"] for p in load()})})
            self.send(404, {"error": "없는 주소"})

        def do_POST(self):
            if self.path != "/api/ask" or "application/json" not in self.headers.get("Content-Type", ""):
                return self.send(404, {"error": "없는 주소"})
            size = int(self.headers.get("Content-Length") or 0)
            if size > 20_000:
                return self.send(413, {"error": "요청이 너무 큼"})
            try:
                body = json.loads(self.rfile.read(size))
                question, approved = body["question"], waiting.pop(body.get("ticket"), None)
            except (ValueError, KeyError, TypeError):
                return self.send(400, {"error": "요청 형식이 다름"})
            result = run(question, provider, approved=approved)
            if "pending" in result:
                result["ticket"] = secrets.token_hex(8)
                waiting[result["ticket"]] = result["pending"]
            result["trace_file"] = save_trace(result).name
            self.send(200, result)

        def log_message(self, *args):
            pass

    return Handler


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--provider", default="mock", choices=["mock", "claude", "codex"])
    parser.add_argument("--port", type=int, default=8123)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), handler_for(make(args.provider)))
    print(f"http://localhost:{args.port} 에서 열렸습니다. 멈추려면 Ctrl+C (provider={args.provider})")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n멈췄습니다.")


if __name__ == "__main__":
    main()
