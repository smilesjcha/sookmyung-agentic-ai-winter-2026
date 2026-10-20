import unittest

from starter.harness import Policy, run


class FixedProvider:
    def __init__(self, action):
        self.action = action

    def next_action(self, state):
        return self.action


class HarnessTests(unittest.TestCase):
    def test_normal_search_has_citation_and_trace(self):
        result = run("도서관 운영 시간")
        self.assertEqual(result["status"], "completed")
        self.assertIn("library", result["citations"])
        self.assertTrue(any(event["event"] == "tool_end" for event in result["trace"]))

    def test_unknown_tool_is_not_executed(self):
        called = []
        result = run("파일 삭제", tools={"search": lambda q: called.append(q)})
        self.assertEqual(result["status"], "denied")
        self.assertEqual(called, [])

    def test_invalid_input_and_tool_arguments(self):
        self.assertEqual(run("")["status"], "validation_error")
        provider = FixedProvider({"type": "tool", "name": "search", "arguments": {"query": 123}})
        self.assertEqual(run("query", provider=provider)["status"], "validation_error")

    def test_loop_stops_at_step_budget(self):
        provider = FixedProvider({"type": "tool", "name": "search", "arguments": {"query": "도서관"}})
        result = run("도서관", provider=provider, policy=Policy(max_steps=2))
        self.assertEqual(result["status"], "step_limit")
        self.assertEqual(sum(e["event"] == "step" for e in result["trace"]), 2)

    def test_retry_budget_is_bounded(self):
        calls = []

        def broken(query):
            calls.append(query)
            raise RuntimeError("synthetic transient error")

        result = run("도서관", tools={"search": broken}, policy=Policy(max_retries=1))
        self.assertEqual(result["status"], "tool_error")
        self.assertEqual(len(calls), 2)
        self.assertEqual(result["retry_count"], 1)

    def test_transient_failure_can_recover(self):
        calls = []

        def flaky(query):
            calls.append(query)
            if len(calls) == 1:
                raise RuntimeError("synthetic failure")
            return [{"id": "fixture", "text": "synthetic answer"}]

        result = run("query", tools={"search": flaky})
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["retry_count"], 1)

    def test_elapsed_time_is_checked_after_tool(self):
        elapsed = [0.0]

        def slow(query):
            elapsed[0] = 3.0
            return []

        result = run("query", tools={"search": slow}, clock=lambda: elapsed[0], policy=Policy(timeout_seconds=2))
        self.assertEqual(result["status"], "timeout")

    def test_invalid_tool_result_and_hallucinated_source(self):
        self.assertEqual(run("query", tools={"search": lambda q: [123]})["status"], "validation_error")
        provider = FixedProvider({"type": "final", "answer": "answer", "citations": ["invented"]})
        self.assertEqual(run("query", provider=provider)["status"], "validation_error")

    def test_provider_failure_is_structured(self):
        class Broken:
            def next_action(self, state):
                raise RuntimeError("synthetic failure")
        self.assertEqual(run("query", provider=Broken())["status"], "provider_error")

    def test_policy_rejects_invalid_bounds(self):
        with self.assertRaises(ValueError):
            Policy(max_steps=0)


if __name__ == "__main__":
    unittest.main()
