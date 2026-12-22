"""세션 상태와 저장된 기억의 차이를 봅니다. 저장 파일은 artifacts/memory.json이며 Git에 올라가지 않습니다.

python -m examples.memory say "저는 교환학생이에요"     # 이번 실행에만 남는 세션 상태
python -m examples.memory save 신분=교환학생 --until 2027-02-28
python -m examples.memory show --today 2026-12-24
python -m examples.memory erase
"""
import argparse
import json
from datetime import date
from pathlib import Path

STORE = Path(__file__).resolve().parent.parent / "artifacts/memory.json"
ALLOWED = ("언어", "답변 형식", "신분")
PLACES = ("기억 저장소", "대화 기록", "요약본", "검색 색인", "실행 기록(trace)", "백업", "외부 서비스")


def load(path=STORE):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def write(data, path=STORE):
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def save(user, key, value, until, today, path=STORE):
    """허용한 항목만, 저장한 날짜와 만료일을 붙여 저장합니다. 같은 항목은 새 값으로 바꿉니다."""
    if key not in ALLOWED:
        return f"저장하지 않음: '{key}'은(는) 허용한 항목이 아님"
    data = load(path)
    old = data.setdefault(user, {}).get(key)
    data[user][key] = {"value": value, "saved": today, "until": until}
    write(data, path)
    return f"저장: {key}={value} (만료 {until})" + (f", 이전 값 '{old['value']}' 대체" if old and old["value"] != value else "")


def recall(user, today, path=STORE):
    """만료일이 지난 기억은 꺼내지 않습니다."""
    return {k: v for k, v in load(path).get(user, {}).items() if v["until"] >= today}


def erase(user, path=STORE):
    data = load(path)
    count = len(data.pop(user, {}))
    write(data, path)
    return count


def main():
    parser = argparse.ArgumentParser(description="Session state versus saved memory, on synthetic data")
    parser.add_argument("command", choices=("say", "save", "show", "erase"))
    parser.add_argument("text", nargs="?", default="")
    parser.add_argument("--user", default="s01")
    parser.add_argument("--today", default=date.today().isoformat())
    parser.add_argument("--until", default="2027-02-28")
    args = parser.parse_args()
    session = []  # 프로그램이 끝나면 사라지는 세션 상태
    if args.command == "say":
        session.append(args.text)
    elif args.command == "save":
        key, _, value = args.text.partition("=")
        print(save(args.user, key, value, args.until, args.today))
    elif args.command == "erase":
        print(f"기억 저장소에서 {erase(args.user)}건 삭제")
        print("아직 확인할 곳:", ", ".join(PLACES[1:]))
    kept = recall(args.user, args.today)
    print("세션 상태  :", session or "비어 있음")
    print("저장된 기억:", ", ".join(f"{k}={v['value']}" for k, v in kept.items()) or "비어 있음")


if __name__ == "__main__":
    main()
