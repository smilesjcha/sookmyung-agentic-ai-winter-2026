"""Vercel에서 /api/config를 받습니다. 화면이 처음 열릴 때 읽습니다."""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from service.docs import load  # noqa: E402
from service.harness import config  # noqa: E402


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        name = "api" if os.environ.get("LLM_API_KEY") else "mock"
        body = {**config(), "provider": name, "documents": sorted({p["title"] for p in load()})}
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
