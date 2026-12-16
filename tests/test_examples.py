import unittest
from pathlib import Path

from examples.compare_prompts import compare
from examples.context_parts import build_context, mock_model
from examples.contract import accept, check
from examples.fixed_flow import answer
from examples.limits import summarize


def sample(name):
    return (Path(__file__).resolve().parent.parent / f"examples/outputs/{name}.json").read_text(encoding="utf-8")


class ExamplesTest(unittest.TestCase):
    def test_fixed_flow_always_runs_the_same_two_steps(self):
        found = answer("도서관 운영 시간")
        self.assertEqual(found["steps"], ["search", "compose"])
        self.assertEqual(found["citations"][0], "library")
        self.assertEqual(answer("천문대 입장권")["citations"], [])

    def test_step_budget_stops_the_loop(self):
        self.assertEqual(summarize("도서관 운영 시간", 1)["status"], "step_limit")
        self.assertEqual(summarize("도서관 운영 시간", 3)["status"], "completed")

    def test_each_context_part_owns_one_difference(self):
        full = mock_model(build_context())
        self.assertIn("출처: scholarship", full)
        for part in ("examples", "retrieved", "memory"):
            self.assertNotEqual(full, mock_model(build_context(without=(part,))))
        self.assertEqual(full, mock_model(build_context(without=("instruction",))))
        self.assertIn("확인하지 못했습니다", mock_model(build_context(without=("retrieved",))))
        self.assertIn("보통 추천서", mock_model(build_context(without=("retrieved", "instruction"))))

    def test_contract_stops_at_the_right_stage(self):
        self.assertEqual(check(sample("pass"))[:2], (True, "done"))
        self.assertEqual(check("네, 답변은 다음과 같습니다.")[1], "json")
        self.assertEqual(len(check(sample("fail"))[2]), 4)
        self.assertEqual(check(sample("wrong_source"))[1], "rules")

    def test_answered_without_citation_is_rejected(self):
        text = sample("pass").replace('["scholarship"]', "[]")
        self.assertEqual(check(text)[1], "rules")
        self.assertTrue(check(text.replace("answered", "not_found"))[0])

    def test_contract_retries_once_then_hands_off(self):
        outputs = iter([sample("fail"), sample("pass")])
        self.assertEqual(accept(lambda errors: next(outputs))["attempts"], 2)
        self.assertEqual(accept(lambda errors: sample("fail"))["result"], "handoff")

    def test_same_total_can_hide_regressions(self):
        report = compare("v1", "v2")
        self.assertEqual(report["passed"], (4, 4))
        self.assertEqual((report["fixed"], report["broken"]), (["N2", "N3"], ["F1", "F2"]))
        self.assertEqual(compare("v1", "v3")["broken"], [])


if __name__ == "__main__":
    unittest.main()
