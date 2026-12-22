"""같은 도구를 MCP로 내놓습니다. 읽기 전용 도구만 보입니다. (V03 장 4)

Claude Code나 Codex가 이 파일을 실행하고, 표준 입출력으로 JSON을 한 줄씩 주고받습니다.
배우기 위한 최소 구현입니다. 실제 서비스에는 공식 SDK를 씁니다.
"""
import json
import sys

from .my_tools import TOOLS

READ_ONLY = {name: tool for name, tool in TOOLS.items() if not tool["writes"]}


def describe(name, tool):
    return {"name": name, "description": tool["about"],
            "inputSchema": {"type": "object", "required": list(tool["args"]), "additionalProperties": False,
                            "properties": {key: {"type": "string", "description": note} for key, note in tool["args"].items()}}}


def answer(method, params):
    if method == "initialize":
        return {"protocolVersion": params.get("protocolVersion", "2025-06-18"), "capabilities": {"tools": {}},
                "serverInfo": {"name": "my-docs", "version": "0.1.0"}}
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": [describe(name, tool) for name, tool in READ_ONLY.items()]}
    if method == "tools/call":
        tool = READ_ONLY.get(params.get("name"))
        if tool is None:
            return {"content": [{"type": "text", "text": "없는 도구"}], "isError": True}
        try:
            result = tool["run"](**params.get("arguments", {}))
            return {"content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False)}]}
        except Exception as error:
            return {"content": [{"type": "text", "text": f"{type(error).__name__}: {error}"}], "isError": True}
    raise LookupError(method)


def main():
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    for line in sys.stdin:
        if not line.strip():
            continue
        request = json.loads(line)
        if "id" not in request:
            continue  # 알림에는 답하지 않습니다
        reply = {"jsonrpc": "2.0", "id": request["id"]}
        try:
            reply["result"] = answer(request["method"], request.get("params") or {})
        except LookupError:
            reply["error"] = {"code": -32601, "message": "지원하지 않는 요청"}
        print(json.dumps(reply, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
