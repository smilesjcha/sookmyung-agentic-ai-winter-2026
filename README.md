# 숙명여대 에이전틱AI실습프로젝트

2026 겨울 계절학기 · 2026.12.22–2027.01.13 · 강사 차성재

AI 코딩 에이전트와 함께 문제를 정의하고, 기획·설계를 작성하고, 로컬에서 동작하는 AI 서비스를 완성하는 프로젝트 수업이다. **주별 VOD 3편 × 120분과 토요일 실습 8차시**를 하나의 산출물 흐름으로 연결한다.

| 단계 | VOD 수강일 | 토요일 실습 | 주간 결과 |
|---|---|---|---|
| 1주: 문제·기술 baseline | 12/22·23·24 | 12/26 | Product Thesis, Roadmap, 첫 검색·Agent 흐름 |
| 2주: 기획·평가·설계 | 12/28·29·30 | 1/2 | 2-Pager·PRD·HLD·LLD·ADR, 중간 심사, 첫 기능 |
| 3주: 구현·운영·시연 | 1/4·5·6 | 1/9 | 로컬 MVP, 평가·trace, 3분 데모 |
| 마무리 | 1/11–13 | — | 피드백 반영·재현성 확인·최종 제출 |

이 일정은 운영 제안본이다. 학교 승인 후 LMS 공지에 따라 확정한다. 모든 날짜·마감은 한국시간이다.

## 바로 보기

- [제출용 강의계획서](docs/syllabus.md)
- [VOD 9편 상세 구성과 실습 연결](docs/curriculum.md)
- [30분 단위 상세 커리큘럼](docs/curriculum-30min.md)
- [회차별 문서: VOD 9편과 토요일 3회](docs/sessions/README.md)
- [강의 영상과 슬라이드(웹에서 바로 보기)](https://smilesjcha.github.io/sookmyung-agentic-ai-winter-2026/slides/)
- [인용 문헌과 참고 자료](docs/sources.md)
- [토요일 3회 × 8차시 실습 시간표](docs/saturday-labs.md)
- [1주차 토요일 실습 자료 (12월 26일)](labs/l1-1226/README.md): 강사 진행안, 강사 화면, 학생 워크북, 시작 코드
- [강의 영상 제작 소스](production/README.md)
- [학교의 15일 운영일과 콘텐츠 매핑](docs/calendar.md)
- [중간·기말 평가와 제출 기준](docs/assessment.md)
- [하네스 엔지니어링 가이드](docs/harness-engineering.md)
- [설치·개발·실행 가이드](docs/setup.md)
- [기획·설계 문서 템플릿](templates/README.md)
- [Word 강의계획서](exports/winter-2026-curriculum.docx)
- [PDF 강의계획서](exports/winter-2026-curriculum.pdf)
- [Excel 강의계획서](exports/winter-2026-curriculum.xlsx)

## 시간 기준

VOD는 실제 영상 **120분 × 9편 = 1,080분(18시간)**이다. 교수자 운영안의 환산 기준으로 각 편을 4차시로 구성해 총 36차시로 계획한다. 토요일은 **8차시 × 3회 = 24차시**, 차시당 수업 50분의 시간표를 제안한다. 따라서 전체 산정은 60차시이며 실제 대면 수업은 회당 400분(6시간 40분)이다. 휴식·점심은 수업 분량에 포함하지 않는다. 최종 인정 기준은 학교 확정 사항을 따른다.

## 학생이 완성할 것

1. Roadmap·2-Pager·PRD와 검증 가능한 성공 기준
2. HLD·핵심 LLD·ADR 2건 이상
3. 로컬에서 핵심 시나리오가 끝까지 동작하는 MVP
4. baseline 비교, 평가 데이터, 실행 trace, 실패 분석
5. README, 소스 저장소, 3분 데모 영상

ML·DL·CV·LLM·Agent 중 자유롭게 주제를 선택할 수 있다. 공통 Agent 실습은 모두 수행하고, 개인 프로젝트에서는 필요에 맞춰 Agent 적용 여부를 설명한다. 중간 프로젝트는 30%, 기말 40%, 실습 과제 20%, 출석·참여 10%이며 필기시험은 없다.

## 비용 없이 첫 실행

```bash
python3 -m venv .venv
source .venv/bin/activate
python scripts/check_course.py
python -m unittest discover -s tests -v
python -m starter.run --query "도서관 운영 시간"
python -m starter.evaluate
python -m examples.fixed_flow --query "도서관 운영 시간"   # V01 장 2: 고정 흐름
python -m examples.limits --max-steps 1                    # V01 장 2: 단계 한도
python -m examples.context_parts --compare                  # V02 장 1: 문맥 요소 비교
python -m examples.contract examples/outputs/pass.json      # V02 장 2: 출력 계약 검사
python -m examples.compare_prompts v1 v2                    # V02 장 3: 프롬프트 두 버전 비교
python -m examples.retrieval "장학금 서류" "빈방 있나요"      # V03 장 1: 검색 방식 비교
python -m examples.citations examples/outputs/cited_wrong.json  # V03 장 1: 문장별 출처 확인
python -m examples.memory show                              # V03 장 2: 세션 상태와 저장된 기억
python -m examples.tool_limits list ok down loop            # V03 장 3: 도구 계약과 제한
python -m examples.direct_vs_mcp                            # V03 장 4: 직접 호출과 MCP 비교
python scripts/check_setup.py                               # V02 장 4: 설치 점검
```

Windows에서는 가상환경 활성화에 `.venv\Scripts\Activate.ps1`을 사용한다. 기본 예제는 Python 표준 라이브러리와 합성 문서·Mock Provider만 사용한다. 실제 LLM 추론·MCP 연결·API Provider 구현은 실습에서 확장한다. Mock 결과는 생성 모델의 품질 증거로 사용하지 않는다.

Claude Code·Codex CLI와 상용 모델 API는 개인 계정의 사용 권한 또는 API Key를 사용한다. 사용량에 따른 개인 부담이 발생할 수 있으며 강사 시연·Mock·로컬 모델 경로로 대체할 수 있다. 특정 유료 도구 사용 여부는 평가에 영향을 주지 않는다.

## 저장소 상태

강의계획·실습 가이드·문서 템플릿과 네트워크 없는 Mock 하네스 starter를 제공한다. 강의 영상과 슬라이드는 `docs/slides/`에 장 단위로 추가하며 GitHub Pages로 제공한다. 완성된 학생 프로젝트는 포함하지 않는다. 재현 명령과 정상·실패 테스트를 로컬에서 확인할 수 있으며, [GitHub Actions 설정 예시](ci/github-actions-check.yml)를 제공한다. CI를 사용할 때는 해당 파일을 `.github/workflows/check.yml`에 복사한다. 현재 자동 실행은 활성화하지 않았다.
