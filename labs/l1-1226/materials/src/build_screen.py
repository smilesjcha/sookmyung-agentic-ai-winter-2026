# -*- coding: utf-8 -*-
"""강사 화면. python3 build_screen.py → ../강사화면.html"""
from pathlib import Path
from plan import CLASS, END, KINDS, QUESTIONS as Q, RESTS, ROLES, SIGNAL, STOP, T, rows

OUT = Path(__file__).resolve().parent.parent
slides = []


def add(title, body, sub='', rail='', key=None, minutes=0, dark=False):
    slides.append(dict(title=title, body=body, sub=sub, rail=rail, key=key, minutes=minutes, dark=dark))


def ul(*items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def code(text): return f'<pre>{text.strip()}</pre>'
def table(head, *body): return '<table><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in body) + '</table>'


def rest(key, after, note):
    t = T[key]
    add('쉬는 시간', '', sub=f'{t["end"]}에 {T[after]["name"]}', rail=f'그 사이에|{note}', key=key, minutes=t['min'], dark=True)


def ask(key, *conditions, rail='', label='이런 답이면 좋음'):
    t = T[key]
    add(Q[key], f'<h3>{label}</h3>' + ul(*conditions), sub=f"{t['name']} / {t['start']}–{t['end']}", rail=rail, key=key, minutes=t['min'], dark=True)


add('한 사람이 다음 주에<br>실제로 쓸 서비스', '', sub=f'1주차 토요일 실습 / 12월 26일 09:00–{END} / 차성재', rail='오늘의 기준|기능의 수보다, 쓸 사람 한 명', key='kickoff', minutes=25, dark=True)
add('오후 4시 50분에 남아 있을 것', ul('팀 저장소의 main에서 켜지는 서비스 하나, 켜는 방법이 적힌 README', '맞아야 하는 기준 문제 5개와 실행 결과', '잘 된 기록 1건, 실패하고 멈춘 기록 1건', '쓸 사람 한 명과 Product Thesis 한 문장', '1월 9일까지의 Roadmap v0.1'),
    sub='다음 주 중간 프로젝트의 출발점', rail='그대로 이어짐|다음 영상 V04에서 이 결과를 기획 문서로 바꿈', key='kickoff', minutes=25)
add('하루의 흐름', '<div class="flow">' + ''.join(f'<p class="{"q" if r["kind"] in ("정비", "점심") else ""}"><b>{r["start"]}</b><span>{r["name"]}</span></p>' for r in rows()) + '</div>',
    sub=f'09:00–{END}, 수업 {CLASS}분. 점심 {KINDS["점심"]}분', rail=f'쉬는 시간|{RESTS[0]["start"]}에 10분 한 번. 화장실과 물은 언제든 자유롭게', key='kickoff', minutes=25)
add('영상에서 가져온 것이 오늘의 재료', table(('영상', '가져온 것', '오늘 쓰는 때'), ('V01', '후보 3개 비교표, 핵심 시나리오', '문제 마켓, 스프린트 2'), ('V02', '응답 Schema 초안, 정상·실패 예시 3건씩', '스프린트 1, 서로 부수기'), ('V03', '문서 5건과 질문 3개, 도구 계약 1개', '스프린트 1, 스프린트 3')),
    sub='V01, V02, V03의 사전 미션', rail='못 해 왔다면|괜찮음. 예비 주제와 예시 문서로 시작', key='kickoff', minutes=25)
add('오늘의 약속', ul('자료는 직접 쓴 것, 공개된 것, 허락받은 것만. 실제 이름과 학번은 넣지 않기', 'AI가 바꾼 줄은 내가 설명할 수 있을 때만 커밋', '막히면 혼자 10분, 옆 팀과 5분, 그다음 강사', '유료 도구를 쓰지 않아도 모든 단계 완료 가능', '빡빡한 하루. 대신 일찍 끝남. 3주만 같이 버텨 보기'),
    sub='서너 명이 한 팀, 저장소는 팀에 하나', rail='평가와의 관계|데모의 상은 재미. 성적은 실행 기록과 과정으로', key='kickoff', minutes=25)
add('해커톤에서 가져온 것, 바꾼 것', '<div class="two"><div><h3>가져온 것</h3>' + ul('시간 제한과 마감', '팀과 역할', '마지막의 데모') + '</div><div><h3>바꾼 것</h3>' + ul('순위와 심사 → 기준 문제 통과', '빈 화면 → 같은 시작 코드', '경쟁하는 옆 팀 → 서로 부숴 주는 검사자', '끝나면 버림 → 다음 주에 이어서') + '</div></div>',
    sub='속도와 마감은 그대로, 순위와 발표 경쟁은 뺌', rail='오늘의 승부|옆 팀보다 잘하기가 아니라, 아침의 우리보다 덜 틀리기', key='kickoff', minutes=25)
add('팀으로 일하는 법', table(('담당', '맡는 파일', '에이전트에게 맡기는 말'), *[(a, f'<code>{b}</code>', f'“{c}”') for a, b, c in ROLES]),
    sub='에이전트끼리는 대화를 나누지 않음. 팀이 함께 보는 것은 저장소 하나', rail='돌아가며|스프린트마다 담당을 한 칸씩. 세 명이면 도구와 화면을 한 사람이', key='kickoff', minutes=25)
add('시연: 빈 폴더에서 첫 실행까지', code('''python3 check.py
python3 -m service.server
# 브라우저 http://localhost:8123

python3 -m service.evaluate'''), sub='Windows는 python3 대신 py', rail='눈여겨볼 것|마지막 줄의 4/5. 왜 하나가 틀렸을까?', key='kickoff', minutes=12)
ask('env', '처음 보는 사람이 README만 읽고 켤 수 있음', '무엇이 빠졌는지 점검 명령이 알려 줌', '어제 상태로 되돌아갈 수 있음', rail='필수 3개, 팀 선택 2개|워크북 3–4쪽')
add('필수 세 가지, 고르는 두 가지', '<div class="two"><div><h3>모두</h3>' + ul('켜기: 점검 통과, 화면 열기', '되돌리기: 팀 저장소에 내 브랜치와 첫 커밋', '규칙 주기: AGENTS.md에 우리 규칙 두 줄') + '</div><div><h3>팀에서 나눠 두 개</h3>' + ul('실제 AI 모델 연결하기', '내 문서를 MCP로 연결하기', '나만의 명령 만들기', '커밋 전 자동 검사 걸기', '화면을 내 서비스로 바꾸기') + '</div></div>',
    sub='선택은 한 사람이 하나씩, 끝나면 서로 보여 주기', rail='통과 기준|옆 사람이 내 화면을 내 도움 없이 켬', key='env', minutes=40)
ask('problem', '이름을 댈 수 있는 한 사람, 그 사람이 마지막으로 겪은 때', '지금 쓰는 방법과 거기에 드는 시간', '오늘 열어 본 문서 5건으로 답할 수 있음', rail='짝 인터뷰|5분씩 두 번. 서비스 이야기는 하지 않기')
add('인터뷰에서 묻는 것', ul('마지막으로 이 일을 한 게 언제예요?', '그때 처음부터 끝까지 어떻게 했어요?', '어디서 멈췄거나 다시 했어요?', '안 되면 지금은 어떻게 해요?'), sub='“이런 서비스가 있으면 쓸래요?”는 묻지 않기', rail='후보 고르기|자료가 손에 있는 후보부터', key='problem', minutes=10)
def cards(*items): return '<div class="cards">' + ''.join(f'<div class="card"><small>{a}</small><b>{b}</b><span>{c}</span></div>' for a, b, c in items) + '</div>'
add('요즘 국내 해커톤에서 상을 받은 것들', cards(('LG헬로비전 사내 해커톤 · 대상', '인사이트 레이더', '상품별 수요 변화와 마케팅 정보를 요약'), ('NAIS AI 해커톤 · 대상', 'Project Neumann', '연구 평가 이력으로 과제를 미리 점검'), ('SK AI 해커톤 · 대상', 'SynthOS', '반복 실험의 계획부터 최적화까지'), ('EBS 해커톤 · 최우수', 'TOPIK 3D AI 튜터', '외국인 학습자를 위한 한국어 튜터'), ('청도 바이브코딩 해커톤 · 최우수', '하루설계', '할 일을 붙여 넣으면 하루 시간표로'), ('5개 대학 연합 해커톤 · 대상', 'Trail', '교육과정을 근거로 학업 설계')),
    sub='2026년 보도 기준. 이름은 달라도 하는 일은 비슷함', rail='공통점|쓸 사람이 분명하고, 덜어 주는 일이 하나', key='problem', minutes=5)
add('AI를 어디까지 쓸지, 세 단계', '<div class="stair"><div><small>0단계</small><b>AI 없이</b><span>낱말 검색, 정해진 양식, 규칙, 체크리스트</span><em>답이 문서에 그대로 있을 때</em></div><div><small>1단계</small><b>AI가 돕고 사람이 정함</b><span>요약, 분류, 초안을 AI가 만들고 사람이 확인</span><em>글이 길고 표현이 제각각일 때</em></div><div><small>2단계</small><b>에이전트</b><span>여러 단계를 스스로 고르고 도구를 씀. 바꾸는 일은 승인을 받음</span><em>상황에 따라 순서가 달라질 때</em></div></div>',
    sub='0단계에서 시작해 필요한 곳만 올리기. V01 장 2의 규칙, Workflow, Agent', rail='좋은 포트폴리오|AI 없이 여기까지, 넣으니 이만큼. 숫자로 비교', key='problem', minutes=5)
add('스쿼드로 만들기 좋은 프로젝트 1–6', cards(('1 · 가장 무난', '고객 문의 응대 데스크', '정책 문서로 답하고, 모르면 상담원에게'), ('2 · 어느 회사나 필요', '사내 문서 검색과 온보딩', '흩어진 규정에서 출처와 함께 답 찾기'), ('3 · 기획·디자인 중심', '고객 의견 분류와 요약', '리뷰를 주제별로 나누고 이번 주 불만 보기'), ('4 · AI 없이도 끝까지', '회의록에서 결정과 할 일', '결정, 담당, 기한을 뽑아 목록으로'), ('5 · 내가 바로 씀', '채용 공고 분석과 지원 준비', '요구 역량을 뽑아 내 경험과 맞춰 보기'), ('6 · 개발 중심', '예약과 일정 조율', '가능한 시간을 찾고, 승인받고 예약')),
    sub='기획, 디자인, 개발 모두에게 실제로 할 일이 있는 순서', rail='고르는 법|쓸 사람의 이름을 댈 수 있는 것부터', key='problem', minutes=5)
add('스쿼드로 만들기 좋은 프로젝트 7–12', cards(('7 · 커머스', '상품 상세 만들기와 검수', '초안을 쓰고 금지 표현과 빠진 항목 검사'), ('8 · 개발 중심', '장애 대응 안내', '오류 문장에서 대응 절차와 근거 찾기'), ('9 · 오늘의 관문을 제품으로', '코드 변경 요약과 검토 준비', '바뀐 내용을 요약하고 물을 것 뽑기'), ('10 · 디자인 주도', '화면 문구 검수', '문구가 가이드에 맞는지 보고 고쳐 제안'), ('11 · 기업 대상 사업', '제안서 초안', '요구서의 항목마다 근거 있는 답 쓰기'), ('12 · 규정으로 판정', '지출 규정 확인', '해당 조항을 찾아 가능, 불가, 확인 필요')),
    sub='자세한 내용은 저장소의 주제-도움.md', rail='하지 않는 것|사람을 평가하거나 합격, 대출, 진단을 정하는 기능', key='problem', minutes=5)
add('우리 팀이라면', table(('팀의 상황', '권하는 프로젝트'), ('처음이고 무난하게', '1. 고객 문의 응대 데스크'), ('기획자, 디자이너가 많음', '3. 고객 의견 분류, 10. 화면 문구 검수'), ('개발자가 많음', '6. 예약과 일정 조율, 9. 코드 변경 요약'), ('유료 도구가 없음', '4. 회의록에서 결정과 할 일 (양식 방식부터)'), ('내가 바로 쓰고 싶음', '5. 채용 공고 분석과 지원 준비')),
    sub='목록에 없는 주제도 좋음. 인터뷰에서 나온 것이 먼저', rail='하나만 고른다면|1번. 3주 동안 답하기, 넘기기, 승인으로 키우기 좋음', key='problem', minutes=5)
add('영상에서 배운 것이 제품에서는', table(('영상', '개념', '제품에서 하는 일'), ('V01 장 2', '규칙, Workflow, Agent', 'AI를 어디까지 쓸지 정하기'), ('V02 장 2', '출력 계약', '화면이 믿고 쓰는 결과 만들기'), ('V02 장 3', '기준 문제', '고친 뒤 나빠지지 않았는지 확인'), ('V03 장 1', '검색과 출처', '답이 맞는지 쓰는 사람이 확인'), ('V03 장 2', '상태와 기억', '무엇을 저장하고 지울지 정하기'), ('V03 장 3', '도구 계약과 제한', '바꾸는 일의 승인과 멈춤')),
    sub='어느 프로젝트를 골라도 여섯 가지가 모두 쓰임', rail='이제 정하기|후보 정하기 표로. 문서가 없는 후보는 내려놓기', key='problem', minutes=5)
ask('s1', '답 옆에 문서의 문장이 그대로 보임', '모르는 것은 모른다고 함', '답의 모양이 정해져 있어 어긋나면 걸러짐', rail='첫 10분|my_docs와 my_service.json만 바꾸고 바로 실행')
add('점심', '', sub=f'{T["lunch"]["end"]}에 시연으로 시작', rail='켜 두기|서버는 꺼도 됨. 커밋은 하고 가기', key='lunch', minutes=60, dark=True)
add('시연: 첫 번째 가설은 틀렸음', ul('증상: “카메라 며칠까지?”에 2025년 공지로 답함', '가설 1: 새 문서를 먼저 보게 하자 → 여전히 실패', '확인: 검색 점수를 열어 봄. 새 공지는 0.26점으로 목록에 없음', '가설 2: “빌리다”와 “대여”가 다른 낱말 → 바꿔 찾기'), sub='고치기 전에 실패하는 기준 문제부터', rail='배울 점|에이전트의 첫 답도 가설. 숫자로 확인', key='live', minutes=15)
add('맡기는 말 네 단계', table(('단계', '이렇게 말하기'), ('계획', '“고치지 말고, 원인 후보 두 개와 확인 방법을 먼저 말해 줘”'), ('작은 변경', '“첫 번째만. service/docs.py 안에서만 바꿔 줘”'), ('확인', '“테스트와 evaluate를 실행하고 결과를 그대로 보여 줘”'), ('검토', '“바뀐 줄이 왜 필요한지 세 문장으로 설명해 줘”')), sub='V02 장 4의 기본 루프', rail='돌려보내는 때|세 문장을 읽고도 내가 설명할 수 없을 때', key='live', minutes=15)
ask('s2', '질문을 넣고 답을 쓰는 데까지 한 화면에서 끝남', '핵심 시나리오에 없는 기능은 적어 두기만 함', '35분에 한 번, 끝까지 되는 상태로 커밋', rail=f'{SIGNAL} 신호|끝까지 안 되면 걸음 하나를 빼기')
add('합치기 관문', ul('<code>python3 -m service.evaluate</code>가 모두 통과', '<code>python3 -m unittest discover -s tests</code>가 통과', '다른 팀원 한 명이 바뀐 줄을 읽고 “이 줄은 왜 있어요?”에 답을 들음'), sub='내 브랜치에서 일하고, 세 가지를 지난 것만 main으로', rail='main의 약속|언제 켜도 되는 상태. 깨지면 새 작업보다 먼저 고치기', key='s2', minutes=70)
ask('break', '그럴듯하게 틀리는 질문을 찾음', '고치는 법 대신 재현하는 법을 적어 줌', '찾은 실패를 기준 문제로 남김', rail='자리 바꾸기|10분 부수기, 3분 전달. 한 번 더')
rest('rest', 's3', '되는 상태로 합쳐 두고, 담당을 한 칸씩 바꾸기')
ask('s3', '보기만 하는 일과 바꾸는 일이 나뉨', '바꾸는 일은 사람이 내용을 보고 승인함', '한도에 닿으면 멈추고, 멈춘 이유가 남음', rail='제약 카드|한 장 뽑기. 바꾸기 한 번 가능')
add('시연: 승인과 기록', code('''python3 -m service.ask "메모: 12월 30일 예약"
승인 요청: save_memo {'text': '12월 30일 예약'}
실행할까요? [y/N]

python3 -m service.ask "장학금 서류" --max-steps 1
[step_limit] 정해진 단계 안에 끝내지 못해 멈췄습니다.'''), sub='멈춘 것도 제대로 된 결과', rail='남기기|잘 된 기록 1건, 멈춘 기록 1건', key='s3', minutes=8)
add('새 기능 없이 다듬기', ul('옆 팀이 README만 보고 켜 보기', '기준 문제 5개 이상, 마지막 실행 결과 확인', '부수기에서 나온 실패와 고친 것 적기', 'Roadmap v0.1과 만들지 않을 것', '커밋. 시연 한 번 연습'), sub=f"{T['freeze']['start']}–{T['freeze']['end']} / 워크북 10쪽", rail='멈추는 시각|' + STOP + '부터 코드 고치지 않기', key='freeze', minutes=25)
add('포트폴리오에 남길 네 가지', ul('누가 무엇을 덜 하게 되는지 한 문장과, 그것을 잰 숫자', 'AI 없이 만든 결과와 AI를 넣은 결과의 비교', '조용히 틀렸던 사례 하나와, 원인을 찾아 고친 과정', 'AI에게 맡긴 것과 사람이 확인한 것의 구분'), sub='역할과 관계없이, 면접에서 설명할 거리가 됨', rail='어디에 적나|RECORD.md. 오늘 적어 두면 3주 뒤에 그대로 씀', key='freeze', minutes=25)
ask('demo', '쓸 사람이 겪은 장면에서 시작', '화면에서 한 번에 끝까지', '틀렸던 질문 하나와 고친 과정, 아직 안 되는 것', rail='한 팀 3분|시연 90초, 실패 60초, 질문 30초', label='3분에 담을 것')
add('한 팀에 3분', ul('시연 90초: 쓸 사람의 장면 → 한 바퀴', '실패 60초: 어떤 질문에 틀렸고 무엇을 바꿨나', '질문 30초: “이 답이 틀리면 쓰는 사람이 어떻게 알아요?”'), sub='보는 팀은 카드에 한 줄: 내일 내가 쓸 이유, 또는 못 쓸 이유', rail='타이머|T로 시작, 팀이 바뀌면 R', key='demo', minutes=3)
add('오늘 하나만 남긴다면', ul('처음 생각과 가장 달라진 것 하나', 'AI에게 맡기지 말걸 그랬던 것 하나', '1월 2일까지 가장 먼저 할 일 하나'), sub='RECORD.md에 적고 마지막 커밋', rail='제출|LMS 공지대로. 개인정보와 키가 없는지 한 번 더', key='retro', minutes=10)
add('다음 이야기', ul('12월 28일 V04: 오늘의 Thesis를 2-Pager와 PRD로', '가져올 것: RECORD.md, 기준 문제, 멈춘 기록', '1월 2일: 중간 심사와 첫 기능'), sub='서비스를 쓸 한 사람에게 먼저 보여 주고 오기', rail=f'수고하셨습니다|정리하고 {END}에 마침', key='retro', minutes=10)

css = '''
code{font:500 .9em ui-monospace,Menlo,Consolas,monospace;letter-spacing:0}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}.card{background:var(--surface);border:1px solid var(--line);border-top:6px solid var(--accent);border-radius:8px;padding:34px 32px 38px;min-height:268px}.card small,.stair small{display:block;font-style:normal;font-size:23px;font-weight:700;color:var(--accent);margin-bottom:14px}.card b,.stair b{display:block;font-size:37px;line-height:1.3}.card span,.stair span{display:block;font-size:27px;line-height:1.45;color:var(--muted);margin-top:14px}
.stair{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;align-items:end}.stair div{background:var(--surface);border:1px solid var(--line);border-top:6px solid var(--accent);border-radius:8px;padding:28px}.stair div:nth-child(1){min-height:300px}.stair div:nth-child(2){min-height:400px}.stair div:nth-child(3){min-height:500px}.stair em{display:block;font-style:normal;font-size:26px;line-height:1.45;margin-top:18px;padding-top:16px;border-top:1px solid var(--line)}
@font-face{font-family:Lecture;src:url(PretendardVariable.woff2) format('woff2');font-weight:100 900}
:root{--accent:#275fdb;--ink:#101c2e;--muted:#536278;--paper:#f5f7fb;--surface:#e9eef6;--line:#ccd5e3}
*{box-sizing:border-box;margin:0;padding:0}html,body{height:100%;overflow:hidden;background:#000}
body{font-family:Lecture,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;word-break:keep-all}
#stage{position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:0 0}
.slide{display:none;position:absolute;inset:0;background:var(--paper);color:var(--ink);letter-spacing:-.02em}.slide.on{display:block}
.slide.dark{--accent:#8db2ff;--ink:#f4f7ff;--muted:#b6c5dd;--paper:#080d16;--surface:#121e30;--line:#33435b}
.main{position:absolute;left:96px;top:0;width:1380px;height:980px;padding-top:124px}
.top{position:absolute;left:96px;top:52px;font-size:22px;color:var(--muted)}.top b{color:var(--ink);margin-right:14px}
h1{font-size:62px;line-height:1.22;font-weight:700;letter-spacing:-.035em}.dark h1{font-size:76px}
.sub{font-size:30px;line-height:1.5;color:var(--muted);margin-top:18px}.body{margin-top:52px;font-size:34px;line-height:1.5}
h3{font-size:28px;color:var(--accent);margin-bottom:12px}ul{list-style:none}li{padding:17px 0;border-top:1px solid var(--line)}li:last-child{border-bottom:1px solid var(--line)}
pre{font:500 31px/1.65 ui-monospace,Menlo,Consolas,monospace;background:#101c2e;color:#f4f7ff;padding:36px 40px;border-radius:6px;white-space:pre-wrap;letter-spacing:0}
table{width:100%;border-collapse:collapse;font-size:31px}th{text-align:left;font-size:25px;color:var(--accent);padding:0 20px 14px 0}td{padding:20px 20px 20px 0;border-top:1px solid var(--line);vertical-align:top}td:first-child{font-weight:700;white-space:nowrap}
.two{display:grid;grid-template-columns:1fr 1fr;gap:56px}.flow{columns:2;column-gap:56px;font-size:29px}.flow p{display:flex;gap:24px;padding:13px 0;border-top:1px solid var(--line);break-inside:avoid}.flow b{font-variant-numeric:tabular-nums;width:84px;flex:none}.flow .q{color:var(--muted)}.flow .q b{font-weight:500}
.rail{position:absolute;right:0;top:0;width:372px;height:1080px;background:var(--surface);border-left:1px solid var(--line);padding:124px 40px 0}
.rail span{display:block;font-size:23px;font-weight:700;color:var(--accent);margin-bottom:14px}.rail p{font-size:29px;line-height:1.5}
.time{position:absolute;left:40px;right:40px;bottom:96px}.time b{display:block;font-size:78px;font-weight:600;letter-spacing:-.04em;font-variant-numeric:tabular-nums;line-height:1.1}.time i{display:block;font-style:normal;font-size:24px;line-height:1.45;margin-bottom:10px}.time em{font-style:normal;font-size:23px;color:var(--muted)}.time.low b{color:#c2410c}.dark .time.low b{color:#ffb37a}
.foot{position:absolute;left:96px;bottom:44px;font-size:21px;color:var(--muted);font-variant-numeric:tabular-nums}
@media print{@page{size:1920px 1080px;margin:0}html,body{height:auto;overflow:visible;background:none}#stage{position:static;transform:none!important;height:auto}.slide{display:block;position:relative;inset:auto;width:1920px;height:1080px;break-after:page;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}.time em{display:none}}
'''
parts = []
for i, s in enumerate(slides, 1):
    t = T[s['key']]
    rail = ''
    if s['rail']:
        head, text = s['rail'].split('|')
        rail = f'<span>{head}</span><p>{text}</p>'
    whole, same = s['minutes'] == t['min'], [n for n, o in enumerate(slides, 1) if (o['key'], o['minutes']) == (s['key'], s['minutes'])]
    note = f'구간 전체 {t["start"]}–{t["end"]}' if whole else ('팀마다 3분' if s['key'] == 'demo' else f'{t["min"]}분 구간 안의 {s["minutes"]}분')
    if len(same) > 1:
        note += f'<br>{same[0]}–{same[-1]}번 화면이 같은 타이머'
    timer = f'<div class="time" data-kind="{"block" if whole else "part"}" data-min="{s["minutes"]}" data-id="{s["key"]}-{s["minutes"]}"><i>{note}</i><b>{s["minutes"]}:00</b><em>T 시작·멈춤 / R 처음부터</em></div>' if s['minutes'] else ''
    parts.append(f'<section class="slide{" dark" if s["dark"] else ""}"><div class="top"><b>에이전틱AI실습프로젝트</b>1주차 실습 · {t["start"]}–{t["end"]} {t["name"]}</div><div class="main"><h1>{s["title"]}</h1><p class="sub">{s["sub"]}</p><div class="body">{s["body"]}</div></div><div class="rail">{rail}{timer}</div><div class="foot">{i} / {len(slides)}</div></section>')
js = '''
const S=[...document.querySelectorAll('.slide')],stage=document.getElementById('stage');let at=Math.min(S.length,Math.max(1,+location.hash.slice(1)||1))-1;
const left=new Map(),run=new Set();
const fit=()=>{const k=Math.min(innerWidth/1920,innerHeight/1080);stage.style.transform=`scale(${k}) translate(-50%,-50%)`};
const go=(n)=>{at=Math.min(S.length-1,Math.max(0,n));S.forEach((s,i)=>s.classList.toggle('on',i===at));history.replaceState(null,'','#'+(at+1))};
const timer=()=>S[at].querySelector('.time');
const get=(t)=>{const id=t.dataset.id;if(!left.has(id))left.set(id,{rest:t.dataset.min*60});return left.get(id)};
const draw=(id)=>{const v=left.get(id).rest,n=Math.abs(v);document.querySelectorAll(`[data-id="${id}"]`).forEach((t)=>{t.querySelector('b').textContent=(v<0?'+':'')+Math.floor(n/60)+':'+String(n%60).padStart(2,'0');t.classList.toggle('low',v<=60)})};
setInterval(()=>run.forEach((id)=>{const o=left.get(id);o.rest=Math.ceil((o.until-Date.now())/1000);draw(id)}),250);
const toggle=()=>{const t=timer();if(!t)return;const id=t.dataset.id;if(run.delete(id))return;const o=get(t);o.until=Date.now()+o.rest*1000;run.add(id)};
const reset=()=>{const t=timer();if(!t)return;const id=t.dataset.id;run.delete(id);left.set(id,{rest:t.dataset.min*60});draw(id)};
addEventListener('keydown',(e)=>{if(e.metaKey||e.ctrlKey||e.altKey)return;const k=e.key.toLowerCase();if(['arrowright','pagedown',' '].includes(k)){e.preventDefault();go(at+1)}else if(['arrowleft','pageup'].includes(k)){e.preventDefault();go(at-1)}else if(e.code==='KeyT')toggle();else if(e.code==='KeyR')reset();else if(e.code==='KeyF')document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();else if(k==='home')go(0);else if(k==='end')go(S.length-1)});
addEventListener('click',(e)=>{const t=e.target.closest('.time');if(t)toggle();else go(at+(e.clientX<innerWidth/4?-1:1))});
addEventListener('resize',fit);addEventListener('hashchange',()=>go((+location.hash.slice(1)||1)-1));fit();go(at);
'''
PAGE = (f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>1주차 토요일 실습 · 강사 화면</title><style>{css}</style></head><body><div id="stage">{"".join(parts)}</div><script>{js}</script></body></html>')
(OUT / '강사화면.html').write_text(PAGE, encoding='utf-8')
# 수업용: 수업용-사진/ 폴더가 있으면 사례 카드에 기사 사진을 넣은 화면을 따로 만듭니다. 이 폴더와 수업용 화면은 저장소에 올리지 않습니다.
PHOTOS = {'LG헬로비전': ('lg', '네이트 뉴스'), 'NAIS': ('nais', '전자신문'), 'SK AI': ('sk', 'KPI뉴스'), 'EBS': ('ebs', '아시아엔'), '청도': ('cheongdo', '중부뉴스통신'), '5개 대학': ('univ', '뉴스타운')}
if all((OUT / '수업용-사진' / f'{f}.jpg').exists() for f, _ in PHOTOS.values()):
    local = PAGE.replace('</style>', '.cards:has(.photo){gap:18px 26px}.card.photo{padding:0 0 16px;min-height:0;overflow:hidden}.card.photo figure{margin:0 0 12px;position:relative;height:160px}.card.photo img{width:100%;height:100%;object-fit:cover;object-position:50% 30%;display:block}.card.photo figcaption{position:absolute;right:0;bottom:0;background:rgba(0,0,0,.6);color:#fff;font-size:16px;padding:3px 10px}.card.photo small,.card.photo b,.card.photo span{padding:0 28px}.card.photo small{margin-bottom:4px}.card.photo b{font-size:32px}.card.photo span{font-size:24px;margin-top:4px}</style>', 1)
    for k, (f, who) in PHOTOS.items():
        old = f'<div class="card"><small>{k}'
        assert local.count(old) == 1, k
        local = local.replace(old, f'<div class="card photo"><figure><img src="수업용-사진/{f}.jpg" alt=""><figcaption>사진: {who}</figcaption></figure><small>{k}')
    (OUT / '강사화면-수업용.html').write_text(local.replace('2026년 보도 기준. 이름은 달라도 하는 일은 비슷함', '2026년 보도 기준. 사진은 시상식 장면일 뿐, 볼 것은 어떤 주제가 상을 받았는지').replace('<span>공통점</span><p>쓸 사람이 분명하고, 덜어 주는 일이 하나</p>', '<span>사진을 보여 주는 이유</span><p>누가 받았는지가 아니라, 어떤 프로젝트 주제가 중심이었는지 보기 위함</p><span style="display:block;margin-top:36px">공통점</span><p>쓸 사람이 분명하고, 덜어 주는 일이 하나</p>', 1), encoding='utf-8')
    print('수업용 화면도 만듦')
print(len(slides), '장')
