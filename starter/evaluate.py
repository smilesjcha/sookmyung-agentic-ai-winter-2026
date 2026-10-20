import json
from pathlib import Path

from .harness import run


def evaluate(tasks):
    results = []
    for task in tasks:
        result = run(task["query"])
        source = task["source"]
        source_ok = source in result["citations"] if source is not None else not result["citations"]
        results.append({"id": task["id"], "passed": result["status"] == task["status"] and source_ok,
                        "result": result})
    return {"label": "Mock contract/control evaluation; not real LLM quality",
            "total": len(results), "passed": sum(item["passed"] for item in results), "tasks": results}


def main():
    root = Path(__file__).resolve().parent.parent
    tasks = [json.loads(line) for line in (root / "evals/golden.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    report = evaluate(tasks)
    out = root / "artifacts"
    out.mkdir(exist_ok=True)
    (out / "evaluation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Mock contract/control tasks: {report['passed']}/{report['total']}")
    raise SystemExit(0 if report["passed"] == report["total"] else 1)


if __name__ == "__main__":
    main()
