import unittest

from examples.fixed_flow import answer
from examples.limits import summarize


class ExamplesTest(unittest.TestCase):
    def test_fixed_flow_always_runs_the_same_two_steps(self):
        found = answer("도서관 운영 시간")
        self.assertEqual(found["steps"], ["search", "compose"])
        self.assertEqual(found["citations"][0], "library")
        self.assertEqual(answer("천문대 입장권")["citations"], [])

    def test_step_budget_stops_the_loop(self):
        self.assertEqual(summarize("도서관 운영 시간", 1)["status"], "step_limit")
        self.assertEqual(summarize("도서관 운영 시간", 3)["status"], "completed")


if __name__ == "__main__":
    unittest.main()
