# 1주차 토요일 대면 실습 (12월 26일)

09:00–16:50. 수업 400분(50분 × 8교시)에 점심 60분과 쉬는 시간 10분을 더해 470분입니다. 서너 명이 팀 저장소 하나를 같이 씁니다.

## 무엇을 열까

| 파일 | 쓰는 사람 | 내용 |
|---|---|---|
| `materials/강사-진행안.pdf` | 강사 | 준비물, 분 단위 진행, 막혔을 때 대안, 시간을 늘리거나 줄이는 법 |
| `materials/강사화면.html` | 강사 | 강의실 화면 26장. ←→ 이동, T 타이머, R 처음으로, F 전체 화면 |
| `materials/학생-워크북.pdf` | 학생 | 단계별 활동과 기록란 11쪽. 2쪽이 팀으로 일하는 법 |
| `materials/카드.pdf` | 팀 | 제약 카드 12장, 부수기 카드 8장 |
| `주제-도움.md` | 강사 | 문제 마켓에서 막힌 팀에게 꺼내 줄 추천 주제 12개와 국내 해커톤 사례 |
| `kit.zip` | 학생 | 시작 코드. Python 3.10 이상만 필요 |
| `instructor/demo-fix.patch` | 강사 | 12:30 시연이 막힐 때만, 새로 푼 별도 키트에 적용 (진행안의 12:30 시연 쪽) |
| `services/` | 강사 | 미리 만들어 둔 서비스 세 개. `./services/preview.sh`로 열기 |
| `deploy/배포-검토.md` | 강사 | 공개 주소, 영향, 되돌리기. 아직 배포하지 않음 |

`kit`의 평가는 처음에 4/5가 나옵니다. 12:30 시연에서 고칠 문제라 일부러 남겨 두었습니다.

## 시간을 바꿀 때

`materials/src/plan.py`만 고친 뒤 다시 만들고 대조합니다.

```bash
cd materials/src && for f in screen workbook guide cards; do python3 build_$f.py; done && ./pdf.sh 강사화면 학생-워크북 강사-진행안 카드 && python3 verify.py
```

분 단위 진행은 `build_guide.py`에 있습니다. 길이가 맞지 않으면 `verify.py`가 어디가 다른지 알려 줍니다.

## 검사

```bash
cd kit && python3 -m unittest
```

```bash
node --test services/tests/core.test.mjs
```

## 12월 23일에 바꾼 것

종료를 16:50으로 당기고 쉬는 시간을 14:25의 한 번으로 모았습니다. 팀은 서너 명, 저장소는 팀에 하나로 바꾸고 담당 나누기와 합치기 관문을 넣었습니다. 바꾸기 전 자료는 `_backup-1223/`에 있습니다.
