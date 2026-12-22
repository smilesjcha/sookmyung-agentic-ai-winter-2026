# 이 저장소에서 일하는 방법

- 사용자와 문제는 `my_service.json`에 있습니다. 고치기 전에 먼저 읽습니다.
- 한 번에 수용 기준 하나만 다룹니다. 시작할 때 바꿀 파일과 확인 방법을 먼저 말합니다.
- 고친 뒤 `python3 -m unittest discover -s tests`와 `python3 -m service.evaluate`를 실행하고 결과를 그대로 알립니다.
- 통과시키려고 `evals/golden.jsonl`이나 테스트를 고치지 않습니다. 기준이 틀렸다고 보이면 사람에게 묻습니다.
- Python 표준 라이브러리만 씁니다. 새 패키지가 필요하면 설치하지 말고 이유를 먼저 설명합니다.
- 실제 이름, 학번, 연락처, API 키를 파일에 넣지 않습니다.
- `service/harness.py`의 단계, 시간, 승인 확인을 없애지 않습니다.

## 팀으로 일할 때

- 저장소는 팀에 하나입니다. 각자 자기 이름의 브랜치에서 일하고, `main`에는 직접 커밋하지 않습니다.
- 담당의 파일만 고칩니다. 근거는 `my_docs/`, 기준은 `evals/golden.jsonl`과 `service/contract.py`, 도구는 `service/my_tools.py`와 `service/harness.py`, 화면은 `web/`과 `README.md`입니다. 다른 담당의 파일을 바꿔야 하면 고치지 말고 사람에게 먼저 알립니다.
- `main`에 합치는 일은 사람이 합니다. 평가와 테스트가 통과하고 다른 팀원이 바뀐 줄을 읽은 뒤입니다.

## 우리 팀이 더한 규칙

(여기에 적습니다)
