"""검토용 미리보기를 내 컴퓨터에서만 엽니다.  python3 serve_preview.py → http://localhost:8733/slides/"""
import os, re
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class H(SimpleHTTPRequestHandler):
    def send_head(self):                                  # 영상의 중간으로 이동하려면 Range 응답이 필요합니다
        m = re.match(r'bytes=(\d+)-(\d*)$', self.headers.get('Range', '')); path = self.translate_path(self.path)
        if not m or not os.path.isfile(path): return super().send_head()
        size = os.path.getsize(path); a = int(m[1]); z = min(int(m[2] or size - 1), size - 1)
        if a >= size: self.send_error(416); return None
        f = open(path, 'rb'); f.seek(a); self.left = z - a + 1
        self.send_response(206); self.send_header('Content-Type', self.guess_type(path)); self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Content-Range', f'bytes {a}-{z}/{size}'); self.send_header('Content-Length', str(self.left)); self.end_headers()
        return f

    def copyfile(self, src, dst):
        left = getattr(self, 'left', None); self.left = None
        try:
            if left is None: return super().copyfile(src, dst)
            while left > 0 and (b := src.read(min(left, 1 << 16))): dst.write(b); left -= len(b)
        except (BrokenPipeError, ConnectionResetError): pass

    def log_message(self, *a): pass


os.chdir(Path(__file__).resolve().parent / 'preview')
print('http://localhost:8733/slides/  (끝내려면 Ctrl+C)', flush=True)
ThreadingHTTPServer(('127.0.0.1', 8733), H).serve_forever()
