"""답변의 문장마다 출처와 근거 문장이 맞는지 확인합니다.

python -m examples.citations examples/outputs/cited_wrong.json
"""
import json
import sys
from pathlib import Path

from .retrieval import DOCS


def check(sentences):
    docs = {d["id"]: d["text"] for d in DOCS}
    rows = []
    for item in sentences:
        source, quote = item.get("source"), item.get("quote", "")
        if not source:
            reason = "출처 없음"
        elif source not in docs:
            reason = f"없는 문서 '{source}'"
        elif not quote or quote not in docs[source]:
            real = [k for k, t in docs.items() if quote and quote in t]
            reason = f"'{source}'에 근거 문장 없음" + (f", 실제 위치는 '{real[0]}'" if real else "")
        else:
            reason = ""
        rows.append({"text": item["text"], "source": source, "ok": not reason, "reason": reason})
    return rows


def main():
    rows = check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["sentences"])
    for i, row in enumerate(rows, 1):
        print(f"{i}. {'통과' if row['ok'] else '거절'} [{row['source'] or '-'}] {row['text']}")
        if row["reason"]:
            print(f"   - {row['reason']}")
    print(f"근거가 확인된 문장 {sum(r['ok'] for r in rows)}/{len(rows)}")


if __name__ == "__main__":
    main()
