"""같은 검색 도구를 함수로 바로 부를 때와 MCP로 부를 때를 비교합니다.

python -m examples.direct_vs_mcp "장학금 서류"
python -m examples.direct_vs_mcp --sizes 2 20
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

from starter.harness import search_documents

from .mcp_server import PREFIX, TOOL, VERSION

ROOT = Path(__file__).resolve().parent.parent
META = {PREFIX + "protocolVersion": VERSION, PREFIX + "clientInfo": {"name": "course-client", "version": "0.1.0"},
        PREFIX + "clientCapabilities": {}}


def direct(query):
    return search_documents(query)


def over_mcp(query, log=None):
    """서버를 다른 프로그램으로 띄우고, 도구 목록을 물은 뒤, 도구를 부릅니다."""
    server = subprocess.Popen([sys.executable, "-m", "examples.mcp_server"], cwd=ROOT, text=True, encoding="utf-8",
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def ask(number, method, **params):
        request = {"jsonrpc": "2.0", "id": number, "method": method, "params": {**params, "_meta": META}}
        server.stdin.write(json.dumps(request, ensure_ascii=False) + "\n")
        server.stdin.flush()
        reply = json.loads(server.stdout.readline())
        if "error" in reply:
            raise RuntimeError(reply["error"]["message"])
        if log is not None:
            log.append((method, params, reply["result"]))
        return reply["result"]

    try:
        names = [t["name"] for t in ask(1, "tools/list")["tools"]]
        result = ask(2, "tools/call", name=names[0], arguments={"query": query})
        if result.get("isError"):
            raise RuntimeError(result["content"][0]["text"])
        return json.loads(result["content"][0]["text"])
    finally:
        server.stdin.close()
        server.wait(timeout=5)
        server.stdout.close()


def definition_size(count):
    """이름만 다른 도구 정의 count개를 모델에게 보여 줄 때의 글자 수."""
    return len(json.dumps([{**TOOL, "name": f"search_{i:02}"} for i in range(count)], ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description="Call one tool directly and over a minimal MCP server")
    parser.add_argument("query", nargs="?", default="장학금 서류")
    parser.add_argument("--sizes", type=int, nargs="+")
    args = parser.parse_args()
    if args.sizes:
        for count in args.sizes:
            print(f"도구 {count:>2}개: 정의 {definition_size(count):,}자")
        return
    log = []
    a, b = direct(args.query), over_mcp(args.query, log)
    print("직접 호출 :", [d["id"] for d in a], "· 함수 호출 1번")
    print("MCP 호출  :", [d["id"] for d in b], f"· 메시지 왕복 {len(log)}번, 프로그램 2개")
    for method, params, _ in log:
        print("  →", method, params.get("arguments", ""))
    print("결과가 같은가:", a == b)


if __name__ == "__main__":
    main()
