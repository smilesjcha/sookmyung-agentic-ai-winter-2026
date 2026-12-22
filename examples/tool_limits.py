"""읽기 전용 도구 하나를 등록하고, 실패할 때 어디서 멈추는지 봅니다. 모델은 Mock입니다.

python -m examples.tool_limits list
python -m examples.tool_limits ok once down slow loop write
"""
import argparse

from starter.harness import Policy, run, search_documents

REGISTRY = {
    "search": {
        "description": "학과 문서에서 질문과 관련된 문서를 최대 2건 찾는다. 문서에 없는 내용은 빈 목록으로 돌려준다.",
        "input": "query: 1~2000자 문자열",
        "output": "문서 목록: id, title, text",
        "read_only": True,
        "run": search_documents,
    },
}
FALLBACK = {
    "completed": "초안으로 보여 줌",
    "tool_error": "공고 목록 링크를 보여 주고 조교에게 넘김",
    "timeout": "공고 목록 링크를 보여 주고 조교에게 넘김",
    "step_limit": "여기까지의 기록과 함께 조교에게 넘김",
    "denied": "실행하지 않고 조교에게 알림",
}


class Always:
    """끝내지 않고 같은 도구만 계속 요청하는 모형. write=True이면 등록하지 않은 쓰기 도구를 요청합니다."""

    def __init__(self, write=False):
        self.name = "send_mail" if write else "search"

    def next_action(self, state):
        return {"type": "tool", "name": self.name, "arguments": {"query": state["query"]}}


def scenario(name, query="장학금 서류"):
    """제한: 3단계, 재시도 1회, 2초. slow의 시간은 실제로 기다리지 않고 시계를 앞당깁니다."""
    calls, now = [], [0.0]

    def tool(text):
        calls.append(text)
        if name == "down" or (name == "once" and len(calls) == 1):
            raise ConnectionError("검색 서버 응답 없음")
        now[0] += 5.0 if name == "slow" else 0.1
        return REGISTRY["search"]["run"](text)

    provider = Always(write=name == "write") if name in ("loop", "write") else None
    result = run(query, provider=provider, policy=Policy(3, 1, 2.0), tools={"search": tool}, clock=lambda: now[0])
    return {"status": result["status"], "calls": len(calls), "retries": result["retry_count"],
            "next": FALLBACK[result["status"]], "trace": result["trace"]}


def main():
    parser = argparse.ArgumentParser(description="Show how a bounded tool loop ends")
    parser.add_argument("names", nargs="+", choices=("list", "ok", "once", "down", "slow", "loop", "write"))
    for name in parser.parse_args().names:
        if name == "list":
            for tool, spec in REGISTRY.items():
                print(tool, "· 읽기 전용" if spec["read_only"] else "· 쓰기")
                print("  설명:", spec["description"])
                print("  입력:", spec["input"])
                print("  출력:", spec["output"])
            continue
        got = scenario(name)
        print(f"{name:<6}{got['status']:<11} 도구 실행 {got['calls']}회 · 재시도 {got['retries']}회 → {got['next']}")


if __name__ == "__main__":
    main()
