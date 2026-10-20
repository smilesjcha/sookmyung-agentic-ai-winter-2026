# 하네스 엔지니어링: 기획에서 검증 가능한 실행까지

이 수업에서 하네스는 **모델이 문맥을 읽고, 제한된 도구로 작업하고, 결과를 검증하고, 다음 실행으로 이어가게 하는 실행 체계**를 뜻한다. 긴 프롬프트 한 개로 취급하지 않고, 실행 환경·상태·평가와 함께 설계한다. 아래 구성은 교육용 설계 제안이며 특정 도구의 자동 보장을 뜻하지 않는다.

## 두 종류의 하네스

| 구분 | 코딩 하네스 | 제품 실행 하네스 |
|---|---|---|
| 사용자 | 개발자·학생 | 최종 서비스 사용자 |
| 목표 | 명세에서 코드·테스트·문서 생성 | 입력에서 도구 실행·서비스 결과 생성 |
| 주요 문맥 | PRD·HLD·LLD·작업 목록 | 사용자 요청·검색 문맥·현재 상태 |
| 도구 | 파일·터미널·테스트·Git | 검색·계산·허가된 서비스 API |
| 검증 | 단위·통합 테스트·diff·요구사항 매핑 | 출력 계약·과업 완료·권한·제한 준수 |
| 인수인계 | 진행 기록·commit·다음 작업 | checkpoint·trace·복구 가능한 상태 |

Claude Code와 Codex CLI는 코딩 작업에 활용한다. 학생이 만드는 서비스의 runtime은 별도로 설계한다. 코딩 도구를 사용했다고 제품의 runtime harness가 자동으로 구현되지는 않는다.

## 최소 구성요소

| 구성 | 저장 위치 예시 | 수업에서 확인할 증거 |
|---|---|---|
| Context | AGENTS.md, CLAUDE.md, PRD·HLD·LLD | 명확한 작업 범위와 현재 요구사항 |
| Environment | setup 가이드·버전·실행 명령 | 새 환경에서의 실행 |
| Tools | Tool Contract·registry·인자 검증 | 허용/거부 테스트 |
| State | 입력·tool 결과·step·현재 상태 | 정상·실패 상태 전이 |
| Control | step·timeout·retry·승인 정책 | 한계 초과 시 중단 |
| Evaluation | Golden Set·grader·회귀 테스트 | baseline 비교와 실제 결과 |
| Observability | 구조화 trace·실패 분류 | 오류 원인과 소요 시간 |
| Checkpoint | progress log·기능 목록·commit | 다음 세션에서의 재개 |

## 코딩 세션 프로토콜

1. 현재 branch·작업 트리, AGENTS.md·CLAUDE.md, PRD의 해당 요구사항, 진행 기록을 읽는다.
2. 필요한 문맥만 선택한다. 비밀 값·무관한 문서·전체 원시 대화를 문맥에 넣지 않는다.
3. acceptance criterion 한 개를 작업 단위로 고르고 수정 범위와 검증 명령을 적는다.
4. 작은 변경을 구현하고 실제 검증 명령을 실행한다.
5. diff와 실패 경로를 사람이 확인한다. 테스트를 실행하지 않았다면 미실행으로 기록한다.
6. 상태·실행한 명령·관찰 결과·남은 작업·관련 commit을 progress에 남긴다.
7. 다음 세션은 기록을 읽고 동일 실패를 재현한 뒤 이어간다.

시작 프롬프트는 [prompts/plan.md](../prompts/plan.md), 구현은 [implement.md](../prompts/implement.md), 검토는 [review.md](../prompts/review.md), 재개는 [resume.md](../prompts/resume.md)를 사용한다.

## 제품 실행 루프

```mermaid
flowchart TD
  A["입력과 상태 검증"] --> B["Step·시간·retry·권한 검사"]
  B --> C["다음 행동 선택"]
  C --> D{"허용된 Tool인가?"}
  D -- "거부" --> G["중단·오류 기록"]
  D -- "허용" --> E["인자 검증 후 실행"]
  E --> F["결과·상태·trace 갱신"]
  F --> H{"과업 완료인가?"}
  H -- "아니오" --> B
  H -- "예" --> I["출력 계약·결과 검증"]
```

검증 대상은 “예약했다고 답했는가”보다 “테스트 환경의 예약 상태가 실제로 바뀌었는가”처럼 과업 결과여야 한다. 읽기 전용 예제는 출처 ID·거부 상태·step 제한으로 제어 흐름을 검증한다.

## 이 저장소의 구현 범위

`starter/harness.py`는 네트워크 없는 Mock 모델과 읽기 전용 문서 검색을 사용한다. tool allowlist·인자 형식·최대 step·재시도 횟수·실행 전후 경과시간·구조화 trace를 구현한다. `starter/evaluate.py`는 고정된 task를 실행하여 출처·상태·거부 결과를 평가한다.

경과시간 검사는 동기 함수가 끝난 후 초과를 탐지하는 **협력적 검사**다. 멈추지 않는 모델/도구를 강제로 종료하는 기능은 없다. 실제 API adapter에는 HTTP timeout과 취소를, 비신뢰 코드에는 별도 process timeout과 sandbox를 구현해야 한다. 문자열 기반 injection 예시는 한정된 회귀 테스트이며 일반적인 공격 차단 보장을 뜻하지 않는다.

실제 모델을 추가할 때는 `MockProvider.next_action` 계약을 유지하고, 구조화 출력의 형식을 검증하고, token·금액·도구별 timeout을 별도로 계측한다. 검색과 고정 응답은 실제 LLM 생성이 아니므로 RAG 전체 품질 평가와 구분한다.

## 실패를 먼저 정의하기

| 상황 | 기대 동작 | 증거 |
|---|---|---|
| 허용되지 않은 도구 요청 | 실행하지 않고 종료 | denied 상태와 trace |
| 인자 형식 오류 | 도구 실행 전 종료 | validation_error |
| 반복 호출 | max step에서 종료 | step_limit |
| 도구 일시 실패 | retry budget 안에서만 재시도 | tool_error·retry_count |
| 시간 초과 | 초과 탐지 후 다음 단계 중단 | timeout |
| 모델/API 장애 | 정책에 맞는 오류 또는 fallback | error·사용량·fallback 표시 |
| 세션 중단 | checkpoint에서 재개 | progress·commit·미완료 기능 |

## PM 산출물과 연결

PRD에 성공 기준과 사람이 승인해야 할 행동을 정의한다. HLD에 모델·도구·저장소·trace·신뢰 경계를 표시한다. LLD에 상태·오류·timeout·retry·멱등성을 정의한다. ADR에 단일/다중 Agent, MCP, 모델/검색, 승인 방식의 대안을 기록한다. Evaluation Report에는 실측한 결과와 Mock 결과를 구분한다.

## 실습 과제

- L1: 정상·권한 거부 실행과 trace를 읽고, 도구 경계를 한 개 추가한다.
- L2: PRD의 요구사항을 Golden Task에 연결하고, 완료 기능을 증거와 함께 기록한다.
- L3: 실패 한 건을 재현·수정·회귀 평가하고, 다른 사람이 checkpoint에서 재개하게 한다.

참고: [Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md), [Claude Code 프로젝트 메모리](https://code.claude.com/docs/en/memory), [Anthropic의 장기 실행 하네스 사례](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents). 이 가이드의 수업 프로토콜은 해당 자료를 참고하여 강의 규모에 맞게 구성했다.
