import json
import subprocess
import sys
import unittest

from service.contract import check
from service.docs import ROOT, search
from service.harness import Policy, run
from service.providers import MockProvider, parse

DOCS = [{"id": "a#1", "title": "가", "text": "예약은 7일 전부터 합니다."}]


class Script:
    """정해 둔 행동을 순서대로 내놓는 가짜 모델"""
    name = "script"

    def __init__(self, *actions):
        self.actions = list(actions)

    def next_action(self, state):
        return self.actions.pop(0)


def tool(run_, writes=False):
    return {"run": run_, "writes": writes, "args": {"text": ""}, "about": "시험용"}


class ContractTest(unittest.TestCase):
    def test_exact_quote_passes(self):
        self.assertEqual(check({"status": "answered", "answer": "7일 전", "citations": [{"id": "a#1", "quote": "7일 전부터"}]}, DOCS), [])

    def test_invented_quote_unknown_document_and_missing_source_fail(self):
        for citations in ([{"id": "a#1", "quote": "3일 전부터"}], [{"id": "b#1", "quote": "7일 전부터"}], []):
            self.assertTrue(check({"status": "answered", "answer": "답", "citations": citations}, DOCS))

    def test_done_needs_a_real_action(self):
        self.assertTrue(check({"status": "done", "answer": "했음", "citations": []}, DOCS))


class HarnessTest(unittest.TestCase):
    def test_answers_with_source(self):
        result = run("서비스 기획자 공고의 지원 마감일은 언제예요?", MockProvider())
        self.assertEqual(result["status"], "answered")
        self.assertTrue(result["citations"][0]["id"].startswith("planner"))

    def test_unknown_question_goes_to_a_person(self):
        self.assertEqual(run("천문대 입장권 가격", MockProvider())["status"], "needs_human")

    def test_write_runs_once_and_only_after_approval(self):
        saved = []
        tools = {"write": tool(lambda text: saved.append(text), writes=True)}
        action = {"name": "write", "arguments": {"text": "x"}}
        result = run("q", Script({"type": "tool", **action}), tools=tools)
        self.assertEqual((result["status"], saved), ("approval_required", []))
        again = run("q", Script({"type": "tool", **action}), tools=tools, approved=result["pending"])
        self.assertEqual((again["status"], saved), ("approval_required", ["x"]))

    def test_unregistered_tool_is_denied(self):
        self.assertEqual(run("q", Script({"type": "tool", "name": "delete_all", "arguments": {}}))["status"], "denied")

    def test_step_limit(self):
        search_action = {"type": "tool", "name": "search_documents", "arguments": {"query": "장학금"}}
        self.assertEqual(run("q", Script(*[search_action] * 3), Policy(max_steps=3))["status"], "step_limit")

    def test_failing_tool_stops_after_retry(self):
        calls = []

        def broken(text):
            calls.append(text)
            raise OSError("고장")

        result = run("q", Script({"type": "tool", "name": "t", "arguments": {"text": "x"}}), tools={"t": tool(broken)})
        self.assertEqual((result["status"], len(calls)), ("tool_error", 2))

    def test_bad_answer_is_not_shown(self):
        bad = {"type": "final", "status": "answered", "answer": "지어낸 답", "citations": []}
        result = run("q", Script(bad, bad))
        self.assertEqual(result["status"], "needs_human")
        self.assertNotIn("지어낸 답", result["answer"])


class PartsTest(unittest.TestCase):
    def test_search_ignores_unrelated(self):
        self.assertEqual(search("천문대 입장권 가격"), [])

    def test_parse_finds_json_inside_text(self):
        self.assertEqual(parse('답: {"type": "final"} 끝'), {"type": "final"})

    def test_mcp_lists_read_only_tools(self):
        lines = [{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}, {"jsonrpc": "2.0", "method": "notifications/initialized"},
                 {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
                 {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "save_memo", "arguments": {"text": "x"}}}]
        done = subprocess.run([sys.executable, "-m", "service.mcp_server"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
                              input="\n".join(map(json.dumps, lines)) + "\n")
        replies = [json.loads(line) for line in done.stdout.splitlines()]
        self.assertEqual(len(replies), 3)
        names = {t["name"] for t in replies[1]["result"]["tools"]}
        self.assertIn("search_documents", names)
        self.assertNotIn("save_memo", names)
        self.assertTrue(replies[2]["result"]["isError"])


if __name__ == "__main__":
    unittest.main()
