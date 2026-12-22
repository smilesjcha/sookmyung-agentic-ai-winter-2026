"""기준 문제를 모두 풀고, 지난번 결과와 비교합니다. (V02 장 3)

python -m service.evaluate [--provider mock|claude|codex]
"""
import argparse
import json

from .docs import ROOT
from .harness import run
from .providers import make


def judge(task, result):
    """통과하면 빈 목록, 아니면 이유의 목록입니다."""
    reasons = []
    if result["status"] != task["status"]:
        reasons.append(f"상태 {result['status']} (기대 {task['status']})")
    text = result["answer"] + " ".join(c["quote"] for c in result["citations"])
    reasons += [f"'{word}' 없음" for word in task.get("must", []) if word not in text]
    if task.get("source") and not any(c["id"].startswith(task["source"]) for c in result["citations"]):
        reasons.append(f"출처 {task['source']} 없음")
    return reasons


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--provider", default="mock", choices=["mock", "claude", "codex"])
    provider = make(parser.parse_args().provider)
    lines = (ROOT / "evals" / "golden.jsonl").read_text(encoding="utf-8").splitlines()
    tasks = [json.loads(line) for line in lines if line.strip()]
    saved = ROOT / "artifacts" / f"eval-{provider.name}.json"
    before = json.loads(saved.read_text(encoding="utf-8")) if saved.exists() else {}
    now = {}
    for task in tasks:
        reasons = judge(task, run(task["query"], provider))
        now[task["id"]] = not reasons
        change = " ← 지난번에는 통과" if reasons and before.get(task["id"]) else ""
        print(f"{'통과' if not reasons else '실패'}  {task['id']}  {task['query']}  {' / '.join(reasons)}{change}")
    print(f"\n{sum(now.values())}/{len(now)} 통과 · provider={provider.name}"
          + (" · 규칙으로 만든 답이라 모델 품질의 근거가 아님" if provider.name == "mock" else ""))
    saved.parent.mkdir(exist_ok=True)
    saved.write_text(json.dumps(now, ensure_ascii=False, indent=2), encoding="utf-8")
    raise SystemExit(0 if all(now.values()) else 1)


if __name__ == "__main__":
    main()
