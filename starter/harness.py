"""Bounded read-only teaching harness with cooperative elapsed-time checks."""

import json
import time
from dataclasses import dataclass
from pathlib import Path

from .providers import MockProvider


@dataclass(frozen=True)
class Policy:
    max_steps: int = 3
    max_retries: int = 1
    timeout_seconds: float = 2.0

    def __post_init__(self):
        if self.max_steps < 1 or self.max_retries < 0 or self.timeout_seconds <= 0:
            raise ValueError("Policy requires positive steps/time and nonnegative retries")


def search_documents(query):
    """Tiny lexical retriever; no embedding model, API or generated answer."""
    docs = json.loads(Path(__file__).with_name("fixtures").joinpath("documents.json").read_text(encoding="utf-8"))
    terms = [word for word in query.split() if len(word) >= 2]
    ranked = [(sum(word in (doc["title"] + doc["text"]) for word in terms), doc) for doc in docs]
    return [doc for score, doc in sorted(ranked, key=lambda pair: pair[0], reverse=True) if score > 0][:2]


def run(query, provider=None, policy=None, tools=None, clock=time.monotonic):
    provider = provider if provider is not None else MockProvider()
    policy = policy if policy is not None else Policy()
    tools = tools if tools is not None else {"search": search_documents}
    start = clock()
    trace = []
    state = {"query": query}
    retries = 0

    def event(kind, **fields):
        trace.append({"event": kind, "elapsed_ms": round((clock() - start) * 1000, 3), **fields})

    def finish(status, answer="", citations=None):
        event("finish", status=status)
        return {"status": status, "answer": answer, "citations": citations or [], "trace": trace,
                "provider": type(provider).__name__, "retry_count": retries}

    def timed_out():
        return clock() - start >= policy.timeout_seconds

    if not isinstance(query, str) or not query.strip() or len(query) > 2000:
        return finish("validation_error")

    for step in range(1, policy.max_steps + 1):
        if timed_out():
            return finish("timeout")
        event("step", step=step)
        try:
            action = provider.next_action(dict(state))
        except Exception as exc:
            event("provider_error", error_type=type(exc).__name__)
            return finish("provider_error")
        if timed_out():
            return finish("timeout")
        if not isinstance(action, dict):
            return finish("validation_error")
        if action.get("type") == "final":
            answer, citations = action.get("answer"), action.get("citations")
            known = {doc["id"] for doc in state.get("documents", [])}
            if (not isinstance(answer, str) or not isinstance(citations, list)
                    or any(not isinstance(item, str) or item not in known for item in citations)):
                return finish("validation_error")
            return finish("completed", answer, citations)
        if action.get("type") != "tool":
            return finish("validation_error")
        name = action.get("name")
        if not isinstance(name, str) or name not in tools:
            event("tool_denied")
            return finish("denied")
        args = action.get("arguments")
        if (not isinstance(args, dict) or set(args) != {"query"}
                or not isinstance(args["query"], str) or not args["query"].strip()
                or len(args["query"]) > 2000):
            return finish("validation_error")
        while True:
            if timed_out():
                return finish("timeout")
            try:
                event("tool_start", name=name)
                documents = tools[name](args["query"])
                if timed_out():
                    return finish("timeout")
                if (not isinstance(documents, list)
                        or any(not isinstance(doc, dict)
                               or not isinstance(doc.get("id"), str)
                               or not isinstance(doc.get("text"), str) for doc in documents)):
                    return finish("validation_error")
                state["documents"] = documents
                event("tool_end", name=name, source_ids=[doc["id"] for doc in documents])
                break
            except Exception as exc:
                event("tool_error", name=name, error_type=type(exc).__name__)
                if retries >= policy.max_retries:
                    return finish("tool_error")
                retries += 1
    return finish("step_limit")
