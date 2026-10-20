# VOD 9편 상세 커리큘럼

각 편은 실제 영상 120분, 4개 장으로 구성한다. 장별로 `개념 설명 → 산업 상황을 재구성한 판단 사례 → 짧은 시연 → 토요일 적용 과제`를 반복한다. 화면 설치 대기·학습 대기는 편집하고, 사례는 가상의 업무·합성 데이터로 구성한다. 다음 항목의 장 1–4가 한 편의 전체 촬영 범위다.

## 1주차: 문제 발견과 기초 구현

### V01 · 12/22 · Agentic AI 제품 라이프사이클과 문제 선정

- 장 1: 사용자·업무·현재 대안·가치 지표. PoC, MVP, Production의 차이.
- 장 2: Workflow와 Agent, tool use와 자율성. 어떤 조건에서 규칙 기반 시스템이 충분한지 비교.
- 장 3: Roadmap·2-Pager·PRD·HLD·LLD·ADR의 독자와 역할. 기획에서 검증까지의 산출물 관계.
- 장 4: 해결 후보 3개의 범위·데이터·위험 비교. Product Thesis와 한 개의 핵심 시나리오 작성.
- PM 사례: “사내 업무 시간을 줄여달라”는 요청을 사용자의 관찰 가능한 작업과 측정 가능한 지표로 바꾸기.
- 사전 미션: 후보 3개, 선택 근거, 현재 대안, 기대 지표 작성.
- 실습 연결: L1 7–8차시에 주제를 확정하고 구현 가능한 Roadmap v0.1으로 전환.

### V02 · 12/23 · Context Engineering과 구조화 출력

- 장 1: instruction, examples, retrieved context, memory의 구분과 문맥 예산.
- 장 2: JSON Schema, 입력 검증, 출력 계약, 잘못된 형식의 처리.
- 장 3: Prompt Versioning, 정상·실패 데이터, 모델과 provider 분리.
- 장 4: Claude Code·Codex CLI로 계획·작은 변경·테스트·diff 검토하기. AGENTS.md·CLAUDE.md의 역할.
- PM 사례: 사용자에게 “좋은 답변”을 약속하는 요구사항을 출력 필드와 수용 기준으로 바꾸기.
- 사전 미션: 입력·출력 예시와 실패 예시를 각각 작성. 설치 가이드를 읽고 환경 점검.
- 실습 연결: L1 1–3차시에 저장소·코딩 도구·구조화 출력을 적용.

### V03 · 12/24 · RAG·Memory·Tool Use와 MCP

- 장 1: 문서 분할·검색·생성·출처 표기의 연결. lexical/vector/hybrid 검색과 rerank의 용도.
- 장 2: session state와 장기 memory, 문서 지식의 구분. 최신성·삭제·개인정보 요구사항.
- 장 3: tool schema, registry, agent loop, step·timeout·retry 제한, 승인과 fallback.
- 장 4: MCP client/server와 tools/resources/prompts. 직접 함수와 MCP의 복잡도 비교.
- PM 사례: 답변만 하는 도우미와 실제 변경을 하는 도우미의 권한·수용 기준 차이.
- 사전 미션: 합성 또는 허가된 문서 5건, 읽기 전용 도구 1개의 계약 준비.
- 실습 연결: L1 4–6차시에 검색과 agent loop를 실행. MCP는 직접 도구 동작 이후의 선택 확장.

## 2주차: 평가 가능한 기획과 설계

### V04 · 12/28 · Roadmap·2-Pager·PRD와 제품 의사결정

- 장 1: 임원 의사결정에 필요한 문제 근거·예상 가치·위험·요청 사항.
- 장 2: Now/Next/Later Roadmap과 MVP 범위. 목표와 기능 목록의 구분.
- 장 3: PRD의 사용자 여정·요구사항·제외 범위·NFR·수용 기준.
- 장 4: Requirement ID → Acceptance Criterion → Eval Task → 구현 기능의 추적성.
- PM 사례: 한 학기 안에 여러 기능을 요구받았을 때 한 사용자 흐름으로 범위를 줄이기.
- 사전 미션: 2-Pager 초안, 요구사항 3개와 제외 범위 3개 작성.
- 실습 연결: L2 1–3차시에 제품 정의와 평가 계약을 확정.

### V05 · 12/29 · 평가 우선 개발과 모델 전략·로컬 파인튜닝

- 장 1: task, trial, grader, trace, outcome. Golden Set, baseline, 회귀 평가와 사람 검토.
- 장 2: Prompt·RAG·Fine-tuning·Agent의 효과·데이터·유지보수 비교.
- 장 3: SFT, LoRA/QLoRA, DPO, 합성 데이터. 학습·검증·테스트 분리와 중복 제거.
- 장 4: MLX-LM 또는 PEFT/TRL의 저스텝 학습 시연, adapter 저장·로딩과 baseline 비교. DPO는 개념·데이터 형식 중심.
- PM 사례: 새로운 지식이 필요한 문제를 파인튜닝으로 풀지, 검색으로 풀지 결정하기.
- 사전 미션: Golden Set 10개, 지표와 성공 기준, 모델 전략 작성.
- 실습 연결: L2 3–4차시에 평가와 타당성 실험. 장비가 부족하면 데이터 validator·설정 검토·제공 adapter 결과 분석으로 대체.

### V06 · 12/30 · HLD·LLD·ADR와 하네스 엔지니어링

- 장 1: 시스템 context·컴포넌트·데이터 흐름·신뢰 경계의 HLD.
- 장 2: 핵심 API·상태 전이·오류·retry·멱등성·테스트 지점의 LLD.
- 장 3: ADR의 대안·선택·결과와 변경 이력. 문서와 구현의 불일치 다루기.
- 장 4: coding harness와 product runtime harness. context·환경·도구·상태·검증·checkpoint의 연결.
- PM 사례: “Agent가 알아서 처리한다”는 설계를 실행·중단·복구 조건이 있는 설계로 바꾸기.
- 사전 미션: HLD 1장, 핵심 LLD, ADR 1건, 다음 작업 목록 작성.
- 실습 연결: L2 5–8차시에 설계·중간 심사·첫 기능 구현·인수인계.

## 3주차: 구현·운영·출시 검증

### V07 · 1/4 · Spec 기반 구현과 AI 코딩 에이전트의 검증 루프

- 장 1: PRD→HLD·LLD→feature→test의 순서. vertical slice로 작업 분해.
- 장 2: AGENTS.md·CLAUDE.md·작업 목록·진행 기록으로 세션 재개.
- 장 3: 단위·통합·회귀 테스트와 diff 검토. 구현에 유리하게 평가 기준을 바꾸는 오류 방지.
- 장 4: CLI/localhost API/UI의 핵심 경로 연결, 환경 고정과 checkpoint.
- PM 사례: 기능 완료 보고를 실제 재현 가능한 증거와 acceptance criterion으로 확인하기.
- 사전 미션: 2주차 첫 기능 실행, 실패·다음 작업·테스트 결과 기록.
- 실습 연결: L3 1–3차시에 구현과 통합을 완성. L3 당일에 개발을 처음 시작하지 않는다.

### V08 · 1/5 · AgentOps·Multi-Agent·보안과 신뢰성

- 장 1: trace·버전·tool 결과·오류 유형과 실패 분석. JSONL 기본, MLflow/OpenTelemetry 선택 확장.
- 장 2: 단일 agent·router·handoff·multi-agent·A2A 비교와 필요성 판단.
- 장 3: 간접 prompt injection, 과도한 권한, 입력·출력 검증, 사람 승인.
- 장 4: step·시간·retry·token/비용 예산과 회귀 평가. 취소·강제 종료와 협력적 시간 검사 구분.
- PM 사례: 자동 처리율을 높이는 목표와 잘못된 실행의 위험을 동시에 다루기.
- 사전 미션: 실패 task 3개와 실행 trace 확보, 권한 경계 작성.
- 실습 연결: L3 4–5차시에 실패 분석·보안·평가. Multi-Agent/A2A 구현은 선택 사항.

### V09 · 1/6 · 품질·성능·비용 최적화와 포트폴리오 발표

- 장 1: baseline 비교, task success, latency, token, API 사용량과 로컬 자원 측정.
- 장 2: context budget·cache·모델 선택·fallback. 품질을 고정하고 병목 하나 개선.
- 장 3: 재현 가능한 README, HLD·LLD·ADR 정합성, release checklist.
- 장 4: 3분 데모의 문제→사용 흐름→검증 증거→한계·다음 계획 구조.
- PM 사례: 화려한 시연과 실제 사용 가능성 사이의 차이를 평가 데이터와 실패 사례로 설명하기.
- 사전 미션: 핵심 흐름 사전 실행과 데모 스토리보드.
- 실습 연결: L3 5–8차시에 비교 평가·영상·데모데이·최종 인수인계.

## 필수와 선택 범위

공통 필수는 구조화 입력·출력, 읽기 전용 도구, 제한된 agent loop, 평가, trace, 제품·설계 문서다. MCP 직접 연동, Multi-Agent, A2A, 고급 reranking, 실제 파인튜닝은 선택 확장 또는 강사 시연으로 제공한다. 이 구분을 통해 프로젝트 구현 시간을 확보한다.
