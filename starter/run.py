import argparse
import json
from pathlib import Path

from .harness import run


def main():
    parser = argparse.ArgumentParser(description="Synthetic read-only Mock agent")
    parser.add_argument("--query", default="도서관 운영 시간")
    args = parser.parse_args()
    result = run(args.query)
    out = Path("artifacts")
    out.mkdir(exist_ok=True)
    (out / "last-run.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
