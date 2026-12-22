"""검색 도구 하나를 내놓는 최소 MCP 서버(stdio). 표준 라이브러리만 쓴 학습용 구현입니다.

MCP 2026-07-28판의 server/discover, tools/list, tools/call만 다룹니다.
실제 프로젝트에서는 공식 SDK를 쓰세요: https://modelcontextprotocol.io/docs/sdk
"""
import json
import sys

from starter.harness import search_documents

VERSION = "2026-07-28"
PREFIX = "io.modelcontextprotocol/"
TOOL = {
    "name": "search",
    "description": "학과 문서에서 질문과 관련된 문서를 최대 2건 찾는다. 문서에 없는 내용은 빈 목록으로 돌려준다.",
    "inputSchema": {
        "type": "object",
        "properties": {"query": {"type": "string", "minLength": 1, "maxLength": 2000}},
        "required": ["query"],
        "additionalProperties": False,
    },
    "annotations": {"readOnlyHint": True},
}


def handle(message):
    """요청 하나를 받아 응답 하나를 돌려줍니다. 앞선 요청은 기억하지 않습니다."""
    method, params = message.get("method"), message.get("params") or {}

    def ok(**result):
        return {"jsonrpc": "2.0", "id": message["id"], "result": {
            "resultType": "complete", **result, "_meta": {PREFIX + "serverInfo": {"name": "notice-search", "version": "0.1.0"}}}}

    def fail(code, text, **data):
        return {"jsonrpc": "2.0", "id": message["id"], "error": {"code": code, "message": text, **({"data": data} if data else {})}}

    if "id" not in message:
        return None  # 알림에는 답하지 않습니다
    meta = params.get("_meta") or {}
    asked = meta.get(PREFIX + "protocolVersion")
    if asked is None or PREFIX + "clientCapabilities" not in meta:
        return fail(-32602, f"missing _meta fields; supported versions: {VERSION}")
    if asked != VERSION:
        return fail(-32022, "Unsupported protocol version", supported=[VERSION], requested=asked)
    if method == "server/discover":
        return ok(supportedVersions=[VERSION], capabilities={"tools": {}}, ttlMs=3600000, cacheScope="public")
    if method == "tools/list":
        return ok(tools=[TOOL], ttlMs=300000, cacheScope="public")
    if method == "tools/call":
        if params.get("name") != TOOL["name"]:
            return fail(-32602, f"Unknown tool: {params.get('name')}")
        query = (params.get("arguments") or {}).get("query")
        if set(params.get("arguments") or {}) != {"query"} or not isinstance(query, str) or not 0 < len(query) <= 2000:
            return ok(content=[{"type": "text", "text": "query는 1~2000자 문자열이어야 합니다."}], isError=True)
        return ok(content=[{"type": "text", "text": json.dumps(search_documents(query), ensure_ascii=False)}], isError=False)
    return fail(-32601, f"Method not found: {method}")


def main():
    for line in sys.stdin:
        try:
            reply = handle(json.loads(line))
        except json.JSONDecodeError:
            reply = {"jsonrpc": "2.0", "error": {"code": -32700, "message": "Parse error"}}
        if reply:
            print(json.dumps(reply, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
