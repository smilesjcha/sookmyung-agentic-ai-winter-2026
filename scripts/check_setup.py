"""토요일 실습 전 설치 점검. 설치·로그인을 대신하지 않고 확인만 합니다.

python scripts/check_setup.py
"""
import shutil
import subprocess
import sys
from pathlib import Path


def version(command):
    path = shutil.which(command)
    if not path:
        return None
    result = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=30)
    return (result.stdout or result.stderr).strip().splitlines()[0] if result.returncode == 0 else None


def main():
    root = Path(__file__).resolve().parent.parent
    python_ok = sys.version_info >= (3, 10)
    git, claude, codex = version("git"), version("claude"), version("codex")
    tests = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=root, capture_output=True)
    rows = [("Python 3.10 이상", python_ok, sys.version.split()[0]),
            ("Git", bool(git), git or "설치 필요"),
            ("코딩 에이전트 (하나 이상)", bool(claude or codex), ", ".join(filter(None, [claude, codex])) or "설치 필요"),
            ("예제 테스트", tests.returncode == 0, "통과" if tests.returncode == 0 else "실패")]
    for name, ok, detail in rows:
        print(f"[{'완료' if ok else '확인'}] {name}: {detail}")
    raise SystemExit(0 if all(ok for _, ok, _ in rows) else 1)


if __name__ == "__main__":
    main()
