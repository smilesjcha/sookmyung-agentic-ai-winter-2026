"""내 서비스의 도구. 여기에 함수를 더하고 TOOLS에 등록합니다. (V03 장 3)

writes=False  읽기만 하는 도구. 에이전트가 바로 실행합니다.
writes=True   무언가를 바꾸는 도구. 사람이 승인해야 실행됩니다.
"""
import json
from datetime import date, datetime

from .docs import ROOT, load, search


def search_documents(query):
    return search(query)


def list_documents():
    return sorted({piece["title"] for piece in load()})


def days_left(day):
    """'2026-12-31'까지 남은 날 수. 지났으면 음수입니다."""
    return {"day": day, "days_left": (date.fromisoformat(day) - date.today()).days}


def save_memo(text):
    path = ROOT / "artifacts" / "memo.jsonl"
    path.parent.mkdir(exist_ok=True)
    with path.open("a", encoding="utf-8") as file:
        file.write(json.dumps({"at": datetime.now().isoformat(timespec="seconds"), "text": text}, ensure_ascii=False) + "\n")
    return {"saved": text}


TOOLS = {
    "search_documents": {"run": search_documents, "writes": False, "args": {"query": "찾을 내용"},
                         "about": "내 문서에서 관련 조각을 찾는다"},
    "list_documents": {"run": list_documents, "writes": False, "args": {}, "about": "문서 제목 목록을 본다"},
    "days_left": {"run": days_left, "writes": False, "args": {"day": "YYYY-MM-DD"}, "about": "그날까지 남은 날 수를 센다"},
    "save_memo": {"run": save_memo, "writes": True, "args": {"text": "남길 메모"}, "about": "메모를 파일에 저장한다"},
}
