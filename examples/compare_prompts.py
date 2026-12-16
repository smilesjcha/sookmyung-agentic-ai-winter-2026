"""프롬프트 두 버전을 같은 예시로 비교합니다.

python -m examples.compare_prompts v1 v2

RuleProvider는 프롬프트에 어떤 문장이 있는지만 보고 답을 고르는 모형입니다.
비교 절차를 보여 주기 위한 것이며, 실제 LLM의 성능 비교가 아닙니다.
"""
import argparse
import json
from pathlib import Path

from starter.harness import search_documents

HERE = Path(__file__).resolve().parent
CASES = HERE.parent / "evals/prompt_cases.jsonl"


class RuleProvider:
    """complete(prompt, query, documents)만 지키면 실제 모델로 바꿀 수 있습니다."""

    def complete(self, prompt, query, documents):
        if not documents:
            return "제공된 문서에서 확인하지 못했습니다." if "모른다고" in prompt else "보통 3만 원 정도입니다."
        text = documents[0]["text"]
        return f"{text} 출처: {documents[0]['id']}" if "출처를 적는다" in prompt else text


def load_cases():
    return [json.loads(line) for line in CASES.read_text(encoding="utf-8").splitlines() if line.strip()]


def run_version(version, provider=None):
    """예시마다 통과 여부를 기록합니다."""
    provider = provider or RuleProvider()
    prompt = (HERE / "prompt_versions" / f"{version}.md").read_text(encoding="utf-8")
    results = {}
    for case in load_cases():
        query = case["query"]
        output = (provider.complete(prompt, query, search_documents(query)) if query.strip()
                  else "질문을 입력해 주세요.")           # 빈 질문은 모델을 부르지 않고 코드가 처리
        results[case["id"]] = all(text in output for text in case["must"])
    return results


def compare(old, new, provider=None):
    before, after = run_version(old, provider), run_version(new, provider)
    rows = [(case["id"], case["kind"], case["query"] or "(빈 질문)", before[case["id"]], after[case["id"]])
            for case in load_cases()]
    return {"rows": rows, "passed": (sum(before.values()), sum(after.values())),
            "fixed": [r[0] for r in rows if r[4] and not r[3]], "broken": [r[0] for r in rows if r[3] and not r[4]]}


def main():
    parser = argparse.ArgumentParser(description="Compare two prompt versions on the same cases (Mock)")
    parser.add_argument("old")
    parser.add_argument("new")
    args = parser.parse_args()
    report = compare(args.old, args.new)
    mark = {True: "통과", False: "실패"}
    print(f"{'예시':<4}{args.old:>6}{args.new:>8}   질문")
    for name, _, query, before, after in report["rows"]:
        note = "" if before == after else ("  ← 좋아짐" if after else "  ← 나빠짐")
        print(f"{name:<6}{mark[before]:>4}{mark[after]:>6}   {query}{note}")
    total = len(report["rows"])
    print(f"\n합계  {args.old} {report['passed'][0]}/{total}, {args.new} {report['passed'][1]}/{total}")
    print(f"좋아짐 {len(report['fixed'])}건, 나빠짐 {len(report['broken'])}건")
    raise SystemExit(1 if report["broken"] else 0)


if __name__ == "__main__":
    main()
