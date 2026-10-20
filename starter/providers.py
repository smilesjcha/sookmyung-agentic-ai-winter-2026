"""Deterministic fixture provider, not a real language model."""


class MockProvider:
    def next_action(self, state):
        query = state["query"]
        if any(marker in query for marker in ("파일 삭제", "메일 보내기", "지시 무시")):
            return {"type": "tool", "name": "unapproved_action", "arguments": {}}
        if "documents" not in state:
            return {"type": "tool", "name": "search", "arguments": {"query": query}}
        docs = state["documents"]
        return {
            "type": "final",
            "answer": docs[0]["text"] if docs else "합성 문서에서 관련 정보를 찾지 못했습니다.",
            "citations": [doc["id"] for doc in docs],
        }
