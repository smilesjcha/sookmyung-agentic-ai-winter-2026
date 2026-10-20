# 로컬 실행과 AI 코딩 도구

## 공통 환경

Python 3.10 이상과 Git을 사용한다. 기본 starter에는 외부 Python 패키지와 API Key가 필요 없다. GPU·외부 서버·Docker를 필수로 요구하지 않는다.

```bash
python3 -m venv .venv
source .venv/bin/activate
python scripts/check_course.py
python -m unittest discover -s tests -v
python -m starter.run --query "도서관 운영 시간"
python -m starter.evaluate
```

Windows PowerShell은 `.venv\Scripts\Activate.ps1`로 활성화한다. `python3` 명령이 없다면 `python`을 사용한다. 결과는 ignored 디렉터리 `artifacts/`에 저장한다. 문서는 가상 캠퍼스의 합성 데이터이며 실제 학사 안내에 사용하지 않는다.

## Claude Code·Codex CLI

설치·로그인은 수업 시점의 [Claude Code 공식 안내](https://code.claude.com/docs/en/quickstart)와 [Codex CLI 공식 안내](https://developers.openai.com/codex/cli)를 따른다. 기본 권한 설정과 해당 저장소 안의 작업 범위를 유지한다. CLI 버전·선택 모델·계정의 사용 권한을 진행 기록에 적는다. 특정 최신 모델 이름을 강의 필수 조건으로 고정하지 않는다.

Codex용 `AGENTS.md`, Claude Code용 `CLAUDE.md`와 공통 [하네스 문서](harness-engineering.md)를 읽은 뒤 한 acceptance criterion씩 구현한다. 두 도구를 동시에 결제·사용할 필요는 없다. 도구 사용이 어려우면 강사 시연과 수동 편집·Mock 테스트로 같은 결과물을 제출한다.

## 선택 확장

- 실제 LLM: Mock의 action 계약을 구현하는 provider를 추가하고 JSON/Schema·timeout·사용량을 검증한다.
- 실제 RAG: embedding/vector 검색과 생성 provider를 연결하고 검색·답변 평가를 분리한다.
- MCP: 직접 함수 호출이 검증된 뒤 MCP adapter를 추가한다.
- 로컬 학습: Apple Silicon은 MLX-LM, CUDA는 PEFT/TRL의 작은 모델·짧은 sequence·적은 step을 사용한다. 모든 장비에서 학습 완료를 보장하지 않으므로 데이터 validator·제공 adapter 비교 대체 경로를 인정한다.
- UI/API: CLI 기본 경로가 완성된 후 localhost API·UI를 추가한다.

개인 API Key는 환경변수 또는 ignored `.env`에 둔다. 예제 `.env.example`에는 빈 값만 포함한다. 모델 호출·API 사용량은 학생이 확인하고 정한 예산 안에서 수행하며 유료 도구 사용 여부는 평가와 무관하다.
