"""Vercel에서 /api/ask를 받습니다. 공개 주소에서는 읽는 일만 합니다."""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from service.harness import run  # noqa: E402
from service.providers import make  # noqa: E402


def provider():
    return make("api") if os.environ.get("LLM_API_KEY") else make("mock")


class handler(BaseHTTPRequestHandler):
    def reply(self, status, body):
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        size = int(self.headers.get("Content-Length") or 0)
        if size > 20_000:
            return self.reply(413, {"error": "요청이 너무 큼"})
        try:
            question = json.loads(self.rfile.read(size))["question"]
        except (ValueError, KeyError, TypeError):
            return self.reply(400, {"error": "요청 형식이 다름"})
        result = run(question, provider())
        if "pending" in result:  # 승인을 기억해 둘 곳이 없으므로, 바꾸는 일은 내 컴퓨터에서만 합니다
            result.pop("pending")
            result.update(status="needs_human", answer="공개 주소에서는 저장 같은 바꾸는 일을 하지 않습니다. 내 컴퓨터에서 실행해 주세요.", citations=[])
        self.reply(200, result)
