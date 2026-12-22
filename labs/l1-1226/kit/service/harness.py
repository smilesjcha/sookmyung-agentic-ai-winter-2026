"""행동을 하나씩 확인하며 실행합니다. 한도와 승인은 모델이 아니라 이 코드가 지킵니다. (V01 장 2, V03 장 3)"""
import json
import time
from dataclasses import dataclass
from datetime import datetime

from .contract import check
from .docs import ROOT
from .my_tools import TOOLS


@dataclass(frozen=True)
class Policy:
    max_steps: int = 4        # 행동을 고를 수 있는 횟수
    max_retries: int = 1      # 도구나 계약이 실패했을 때 다시 해 보는 횟수
    timeout_seconds: float = 180.0


def config():
    return json.loads((ROOT / "my_service.json").read_text(encoding="utf-8"))


def run(question, provider, policy=None, tools=None, approved=None, clock=time.monotonic):
    """approved: 사람이 승인한 행동 {"name":..., "arguments":...}. 이 행동만, 한 번만 실행합니다."""
    policy = policy or Policy()
    tools = TOOLS if tools is None else tools
    started, trace, retries, acted = clock(), [], 0, False
    state = {"question": question, "instruction": config()["instruction"], "documents": [], "results": [], "errors": [], "tools": tools}

    def event(kind, **fields):
        trace.append({"event": kind, "elapsed_ms": round((clock() - started) * 1000, 1), **fields})

    def finish(status, answer="", citations=None, **extra):
        event("finish", status=status)
        return {"status": status, "answer": answer, "citations": citations or [], "question": question,
                "provider": provider.name, "retry_count": retries, "policy": vars(policy), "trace": trace, **extra}

    if not isinstance(question, str) or not question.strip() or len(question) > 1000:
        return finish("validation_error", "질문은 1자에서 1000자 사이로 적어 주세요.")

    for step in range(1, policy.max_steps + 1):
        if clock() - started >= policy.timeout_seconds:
            return finish("timeout", "시간 한도를 넘어 멈췄습니다.")
        event("step", step=step)
        try:
            action = {"type": "tool", **approved} if approved else provider.next_action(dict(state))
        except Exception as error:
            event("provider_error", error_type=type(error).__name__, message=str(error)[:200])
            if retries >= policy.max_retries:
                return finish("provider_error", f"모델을 부르지 못했습니다. mock으로 바꾸거나 원인을 확인하세요: {str(error)[:160]}")
            retries += 1
            continue
        if not isinstance(action, dict) or action.get("type") not in ("tool", "final"):
            action = {"type": "final"}

        if action["type"] == "final":
            answer = {key: action.get(key) for key in ("status", "answer", "citations")}
            errors = check(answer, state["documents"], acted)
            if not errors:
                return finish(answer["status"], answer["answer"], answer["citations"])
            event("contract_error", errors=errors)
            if retries >= policy.max_retries:
                return finish("needs_human", "답이 확인 기준을 통과하지 못해 보여 드리지 않습니다. 담당자에게 물어보세요.")
            retries += 1
            state["errors"] = errors
            continue

        name, arguments = action.get("name"), action.get("arguments")
        tool = tools.get(name) if isinstance(name, str) else None
        if tool is None:
            event("tool_denied", name=str(name)[:60])
            return finish("denied", "등록되지 않은 도구를 쓰려고 해서 멈췄습니다.")
        if (not isinstance(arguments, dict) or set(arguments) != set(tool["args"])
                or any(not isinstance(v, str) or not v.strip() or len(v) > 1000 for v in arguments.values())):
            event("validation_error", name=name)
            return finish("validation_error", "도구에 넘긴 값이 계약과 다릅니다.")
        wanted = {"name": name, "arguments": arguments}
        if tool["writes"] and approved != wanted:
            event("approval_required", name=name)
            return finish("approval_required", f"{tool['about']}. 실행하려면 승인이 필요합니다.", pending=wanted)
        while True:
            event("tool_start", name=name)
            try:
                result = tool["run"](**arguments)
                break
            except Exception as error:
                event("tool_error", name=name, error_type=type(error).__name__)
                if retries >= policy.max_retries:
                    return finish("tool_error", "도구가 실패했습니다.")
                retries += 1
        if tool["writes"]:
            approved, acted = None, True  # 승인 한 번에 실행도 한 번
        if name == "search_documents":
            known = {doc["id"] for doc in state["documents"]}
            state["documents"] += [doc for doc in result if doc["id"] not in known]
            event("tool_end", name=name, source_ids=[doc["id"] for doc in result])
        else:
            event("tool_end", name=name)
        state["results"].append({"tool": name, "arguments": arguments, "result": result})
    return finish("step_limit", "정해진 단계 안에 끝내지 못해 멈췄습니다.")


def save_trace(result):
    folder = ROOT / "traces"
    folder.mkdir(exist_ok=True)
    path = folder / f"{datetime.now():%m%d-%H%M%S-%f}.json"
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return path
