# 내 서비스

> 누가, 무엇을, 덜 하게 되는지 한 문장으로 바꿔 적습니다.

## 실행

```bash
python3 check.py
python3 -m service.server
```

브라우저에서 http://localhost:8123 을 엽니다. Windows에서는 `python3` 대신 `py`를 씁니다.

```bash
python3 -m service.ask "장학금 신청 서류가 뭐예요?"
python3 -m service.evaluate
python3 -m unittest discover -s tests
```

실제 AI 모델로 바꾸려면 끝에 `--provider claude` 또는 `--provider codex`를 붙입니다. 설치와 로그인이 되어 있어야 하고, 내 계정의 사용량을 씁니다. 질문과 찾은 문서 조각이 해당 회사로 전송됩니다.

## 어디를 고치나

| 파일 | 하는 일 | 관련 영상 |
|---|---|---|
| `my_service.json` | 사용자, 약속, 지시, 예시 질문 | V01 장 1, V02 장 1 |
| `my_docs/` | 답의 근거가 되는 문서 | V03 장 1 |
| `evals/golden.jsonl` | 맞아야 하는 기준 문제 | V02 장 3 |
| `service/contract.py` | 답이 지켜야 할 모양 | V02 장 2 |
| `service/my_tools.py` | 에이전트가 쓸 수 있는 도구 | V03 장 3 |
| `service/harness.py` | 단계, 재시도, 시간, 승인 | V01 장 2, V03 장 3 |
| `service/mcp_server.py` | 같은 도구를 MCP로 제공 | V03 장 4 |
| `web/` | 화면 | |
| `AGENTS.md`, `CLAUDE.md` | 코딩 에이전트가 읽는 규칙 | V02 장 4 |

처음 받은 상태에서는 기준 문제 5개 중 1개가 실패합니다. 일부러 남겨 둔 문제입니다.

## 팀으로 일할 때

저장소는 팀에 하나입니다. 각자 자기 브랜치에서 맡은 파일을 고치고, 아래 세 가지를 지난 것만 `main`에 합칩니다.

1. `python3 -m service.evaluate`가 모두 통과
2. `python3 -m unittest discover -s tests`가 통과
3. 다른 팀원 한 명이 바뀐 줄을 읽음

| 담당 | 맡는 파일 |
|---|---|
| 근거 | `my_docs/` |
| 기준 | `evals/golden.jsonl`, `service/contract.py` |
| 도구 | `service/my_tools.py`, `service/harness.py` |
| 화면 | `web/`, `README.md` |

## 알려진 한계

- 두 글자씩 겹치는 정도로 찾기 때문에, 뜻이 같아도 낱말이 다르면 놓칩니다.
- `mock`은 정해진 규칙입니다. 통과해도 AI 모델의 품질을 뜻하지 않습니다.
- 내 컴퓨터에서만 열립니다. 예시 문서는 모두 지어낸 내용입니다.
