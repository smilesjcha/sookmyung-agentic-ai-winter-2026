import json
import tempfile
import unittest
from pathlib import Path

from examples import memory
from examples.citations import check
from examples.direct_vs_mcp import META, definition_size, direct, over_mcp
from examples.mcp_server import handle
from examples.retrieval import search
from examples.tool_limits import scenario

OUTPUTS = Path(__file__).resolve().parent.parent / "examples/outputs"


def ids(query, method):
    return [key for key, _ in search(query, method)]


def ask(method, meta=META, **params):
    return handle({"jsonrpc": "2.0", "id": 7, "method": method, "params": {**params, "_meta": meta}})


class RetrievalTest(unittest.TestCase):
    def test_each_method_finds_what_the_other_misses(self):
        self.assertEqual((ids("포털 주소", "word"), ids("포털 주소", "meaning")), (["scholarship"], []))
        self.assertEqual((ids("빈방 있나요", "word"), ids("빈방 있나요", "meaning")), ([], ["lab"]))
        self.assertEqual((ids("포털 주소", "hybrid"), ids("빈방 있나요", "hybrid")), (["scholarship"], ["lab"]))
        self.assertEqual(ids("천문대 입장권", "hybrid"), [])

    def test_quote_must_exist_in_the_cited_document(self):
        load = lambda name: check(json.loads((OUTPUTS / f"{name}.json").read_text(encoding="utf-8"))["sentences"])
        self.assertTrue(all(row["ok"] for row in load("cited_pass")))
        wrong = load("cited_wrong")
        self.assertEqual([row["ok"] for row in wrong], [True, False, False])
        self.assertIn("scholarship", wrong[1]["reason"])


class MemoryTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "memory.json"

    def save(self, user, key, value):
        return memory.save(user, key, value, "2027-02-28", "2026-12-24", self.path)

    def test_allowlist_expiry_and_replacement(self):
        self.assertIn("저장하지 않음", self.save("s01", "질병", "비염"))
        self.save("s01", "신분", "교환학생")
        self.assertIn("대체", self.save("s01", "신분", "재학생"))
        self.assertEqual(memory.recall("s01", "2026-12-24", self.path)["신분"]["value"], "재학생")
        self.assertEqual(memory.recall("s01", "2027-03-02", self.path), {})

    def test_erase_touches_only_one_user(self):
        self.save("s01", "언어", "한국어")
        self.save("s02", "언어", "영어")
        self.assertEqual(memory.recall("s03", "2026-12-24", self.path), {})
        self.assertEqual(memory.erase("s01", self.path), 1)
        self.assertEqual(memory.recall("s01", "2026-12-24", self.path), {})
        self.assertEqual(memory.recall("s02", "2026-12-24", self.path)["언어"]["value"], "영어")


class ToolLimitsTest(unittest.TestCase):
    def test_every_scenario_ends_at_a_known_place(self):
        expected = {"ok": ("completed", 1, 0), "once": ("completed", 2, 1), "down": ("tool_error", 2, 1),
                    "slow": ("timeout", 1, 0), "loop": ("step_limit", 3, 0), "write": ("denied", 0, 0)}
        for name, want in expected.items():
            got = scenario(name)
            self.assertEqual((got["status"], got["calls"], got["retries"]), want, name)


class McpTest(unittest.TestCase):
    def test_direct_and_mcp_return_the_same_documents(self):
        for query in ("장학금 서류", "천문대 입장권"):
            self.assertEqual(direct(query), over_mcp(query))

    def test_server_rejects_bad_requests(self):
        self.assertEqual(ask("tools/call", name="send_mail", arguments={})["error"]["code"], -32602)
        self.assertTrue(ask("tools/call", name="search", arguments={"query": ""})["result"]["isError"])
        self.assertEqual(ask("resources/list")["error"]["code"], -32601)
        self.assertEqual(ask("tools/list", meta={})["error"]["code"], -32602)
        old = {**META, "io.modelcontextprotocol/protocolVersion": "2025-11-25"}
        self.assertEqual(ask("tools/list", meta=old)["error"]["data"]["supported"], ["2026-07-28"])
        self.assertIsNone(handle({"jsonrpc": "2.0", "method": "notifications/cancelled"}))

    def test_definitions_grow_with_the_tool_count(self):
        self.assertGreater(definition_size(20), 9 * definition_size(2))


if __name__ == "__main__":
    unittest.main()
