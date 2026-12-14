"""Agent loop의 단계 한도를 바꿔 실행합니다. 한도는 모델이 아니라 하네스 설정입니다.

python -m examples.limits --max-steps 1
"""
import argparse
import json

from starter.harness import Policy, run


def summarize(query, max_steps):
    result = run(query, policy=Policy(max_steps=max_steps))
    return {"max_steps": max_steps, "status": result["status"],
            "events": [item["event"] for item in result["trace"]]}


def main():
    parser = argparse.ArgumentParser(description="Run the Mock agent loop under a step budget")
    parser.add_argument("--query", default="도서관 운영 시간")
    parser.add_argument("--max-steps", type=int, default=3)
    args = parser.parse_args()
    print(json.dumps(summarize(args.query, args.max_steps), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
