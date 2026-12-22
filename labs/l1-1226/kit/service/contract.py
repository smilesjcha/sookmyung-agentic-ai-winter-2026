"""출력 계약: AI의 답을 화면에 보여 주기 전에 검사합니다. (V02 장 2)

통과하는 답의 모양
{"status": "answered", "answer": "...", "citations": [{"id": "문서#1", "quote": "문서에 그대로 있는 문장"}]}
{"status": "needs_human", "answer": "확인하지 못한 이유", "citations": []}
{"status": "done", "answer": "마친 일", "citations": []}   # 승인받은 도구를 실제로 실행했을 때만
"""
STATUSES = ("answered", "needs_human", "done")


def check(value, documents, acted=False):
    """어긋난 곳의 목록을 돌려줍니다. 빈 목록이면 통과입니다."""
    if not isinstance(value, dict):
        return ["답이 JSON 객체가 아님"]
    errors = []
    if value.get("status") not in STATUSES:
        errors.append(f"status는 {STATUSES} 중 하나여야 함")
    answer = value.get("answer")
    if not isinstance(answer, str) or not answer.strip():
        errors.append("answer가 비어 있음")
    elif len(answer) > 1200:
        errors.append("answer가 1200자를 넘음")
    citations = value.get("citations")
    if not isinstance(citations, list):
        return errors + ["citations가 목록이 아님"]
    known = {doc["id"]: doc["text"] for doc in documents}
    for item in citations:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not isinstance(item.get("quote"), str):
            errors.append("citation에는 id와 quote가 필요함")
        elif item["id"] not in known:
            errors.append(f"찾은 적 없는 문서: {item['id']}")
        elif not item["quote"].strip() or squash(item["quote"]) not in squash(known[item["id"]]):
            errors.append(f"{item['id']}에 없는 문장을 인용함: {item['quote'][:40]}")
    if value.get("status") == "answered" and not citations:
        errors.append("답변에 출처가 없음")
    if value.get("status") == "done" and not acted:
        errors.append("실행한 일이 없는데 마쳤다고 함")
    return errors


def squash(text):
    return "".join(text.split())
