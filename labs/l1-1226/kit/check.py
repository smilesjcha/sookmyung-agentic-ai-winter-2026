"""시작 점검. python3 check.py"""
import shutil
import socket
import subprocess
import sys
from pathlib import Path


def version(name):
    path = shutil.which(name)
    if not path:
        return None
    try:
        done = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return (done.stdout or done.stderr).strip().splitlines()[0] if done.returncode == 0 else None


def port_free(port=8123):
    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", port)) != 0


root = Path(__file__).resolve().parent
tests = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=root, capture_output=True, text=True)
agents = ", ".join(filter(None, [version("claude"), version("codex")]))
rows = [
    ("필수", "Python 3.10 이상", sys.version_info >= (3, 10), sys.version.split()[0]),
    ("필수", "Git", bool(version("git")), version("git") or "설치 필요"),
    ("필수", "스타터 테스트", tests.returncode == 0, "통과" if tests.returncode == 0 else tests.stderr.strip().splitlines()[-1]),
    ("필수", "화면 주소 8123", port_free(), "사용 가능" if port_free() else "다른 프로그램이 사용 중. --port 8124로 실행"),
    ("선택", "Claude Code 또는 Codex", bool(agents), agents or "없어도 mock으로 진행 가능"),
]
for need, name, ok, detail in rows:
    print(f"[{'완료' if ok else '확인'}] {need} · {name}: {detail}")
raise SystemExit(0 if all(ok for need, _, ok, _ in rows if need == "필수") else 1)
