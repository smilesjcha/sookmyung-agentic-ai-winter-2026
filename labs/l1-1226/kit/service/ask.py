"""python -m service.ask "질문" [--provider mock|claude|codex]"""
import argparse

from .harness import Policy, run, save_trace
from .providers import make


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("--provider", default="mock", choices=["mock", "claude", "codex"])
    parser.add_argument("--max-steps", type=int, default=4)
    args = parser.parse_args()
    provider, policy = make(args.provider), Policy(max_steps=args.max_steps)
    result = run(args.question, provider, policy)
    if result["status"] == "approval_required":
        print(f"승인 요청: {result['pending']['name']} {result['pending']['arguments']}")
        if input("실행할까요? [y/N] ").strip().lower() == "y":
            save_trace(result)
            result = run(args.question, provider, policy, approved=result["pending"])
    print(f"[{result['status']}] {result['answer']}")
    for item in result["citations"]:
        print(f"  근거 {item['id']}: {item['quote']}")
    print("  과정 " + " → ".join(e["event"] + (f"({e['name']})" if "name" in e else "") for e in result["trace"]))
    print(f"  기록 {save_trace(result)}")


if __name__ == "__main__":
    main()
