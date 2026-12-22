"""V01 장 1 (30분): 장표 본문과 내레이션. narration의 한 항목이 자막 한 구간입니다.

장면 순서: 도입 → 왜 문제 정의인가(연구) → 네 가지 항목 → PoC·MVP·Production → PM 사례 → 시연 → 적용 과제.
단계 애니메이션: data-on="k"(자리 유지), data-from/until="k"(나타남/사라짐). acts의 step으로 넘깁니다.
"""

COURSE = '에이전틱AI실습프로젝트'
EPISODE = 'V01 · 장 1'
TITLE = 'Agentic AI 제품 라이프사이클과 문제 선정'
TOPIC = '문제를 적는 네 가지 항목'

# 자막 표기 → 합성 음성용 읽기. 긴 표기부터 적용합니다. 여기에 없는 숫자는 한자어로 읽습니다.
SPOKEN = [
    ('장 1', '일 장'), ('장 2', '이 장'), ('장 3', '삼 장'), ('장 4', '사 장'),
    ('Agentic AI', '에이전틱 에이아이'), ('Production', '프로덕션'), ('Workflow', '워크플로'),
    ('Golden Set', '골든 셋'), ('GitHub', '깃허브'), ('ChatGPT', '챗지피티'),
    ('Agent', '에이전트'), ('Roadmap', '로드맵'), ('2-Pager', '투 페이저'), ('README', '리드미'),
    ('Mock', '목'), ('JSON', '제이슨'), ('trace', '트레이스'),
    ('PoC', '피오씨'), ('MVP', '엠브이피'), ('PRD', '피알디'), ('VOD', '브이오디'),
    ('LLM', '엘엘엠'), ('RAG', '래그'), ('9시', '아홉 시'), ('6시', '여섯 시'), ('19건', '열아홉 건'),
    ('AI', '에이아이'), ('CS', '씨에스'), ('PM', '피엠'), ('ML', '엠엘'),
    ('10/10', '열 건 중 열 건'), ('T07', '티 공칠'), ('T08', '티 공팔'), ('T09', '티 공구'),
    ('9편', '아홉 편'), ('3번', '세 번'), ('3개', '세 개'), ('4개', '네 개'), ('1개', '한 개'), ('2개', '두 개'),
    ('5개', '다섯 개'), ('10건', '열 건'), ('30건', '서른 건'), ('20건', '스무 건'), ('7건', '일곱 건'), ('3건', '세 건'),
    ('1건', '한 건'), ('3곳', '세 곳'), ('2명', '두 명'), ('16명', '열여섯 명'), ('3가지', '세 가지'), ('4가지', '네 가지'),
    ('5가지', '다섯 가지'), ('2번', '두 번'), ('1번', '한 번'), ('3시간', '세 시간'), ('1시간', '한 시간'),
    ('4칸', '네 칸'), ('3단계', '세 단계'), ('1명', '한 명'), ('5줄', '다섯 줄'), ('3줄', '세 줄'),
]


def flow(*steps):
    return '<ol class="flow">' + ''.join(
        f'<li><span class="k">{k}</span><strong>{t}</strong><p>{d}</p></li>' for k, t, d in steps) + '</ol>'


def table(head, *rows, cls=''):
    return (f'<table class="{cls}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')


def split(left, right):
    return f'<div class="split"><section>{left}</section><section>{right}</section></div>'


def chain(*nodes):
    """nodes: (클래스, 작은 제목, 제목, 설명[, 단계]). 사이에 화살표를 넣습니다."""
    out = []
    for n in nodes:
        cls, small, title, text = n[:4]
        on = f' data-on="{n[4]}"' if len(n) > 4 else ''
        box = (f'<div class="node rv {cls}"{on}>' + (f'<small>{small}</small>' if small else '')
               + f'<b>{title}</b>' + (f'<p>{text}</p>' if text else '') + '</div>')
        if out:
            out.append(f'<i class="arr rv"{on}></i>')
        out.append(box)
    return f'<div class="chain{" five" if len(nodes) > 4 else ""}">' + ''.join(out) + '</div>'


def R(*cues, rest=None):
    """k번째 단계를 cues[k-1]번 자막에서 엽니다. 커서는 새로 나타난 요소를 가리킵니다."""
    acts = []
    for k, c in enumerate(cues, 1):
        cue, dt = c if isinstance(c, tuple) else (c, .15)
        acts.append((cue, 'point', f'[data-on="{k}"],[data-from="{k}"]', dict(step=k, dt=dt)))
    if rest:
        acts.append((rest, 'rest', None))
    return acts


def P(cue, sel, **o):
    return (cue, 'point', sel, o)


FAKE = '<p class="note">설명용 가상 수치. 실제 프로젝트에서는 직접 측정하거나 담당자에게 확인</p>'

slides = [
    # ───────────────────────── 도입 ─────────────────────────
    dict(
        kind='cover', dark=True,
        title='Agentic AI 제품 라이프사이클과<br>문제 선정',
        sub='V01 · 장 1 &nbsp;/&nbsp; 좋은 문제는 어떻게 적는가',
        body='<p class="byline">에이전틱AI실습프로젝트 · 2026 겨울 계절학기<br>차성재</p>',
        acts=[P(3, '.sub')],
        rail='오늘의 질문|무엇을 만들지보다 누구의 어떤 일을 바꿀지 먼저',
        narration=[
            '안녕하세요, 에이전틱 AI 실습 프로젝트를 맡은 차성재입니다.',
            '첫 번째 영상의 주제는 제품 라이프사이클과 문제 선정입니다.',
            '이번 장에서는 무엇을 만들지 정하기 전에, 문제를 어떻게 적어야 하는지부터 살펴보겠습니다.',
        ]),
    dict(
        title='동작하는 데모 ≠ 쓰이는 제품',
        sub='많은 AI 프로젝트가 멈추는 자리',
        body=chain(('', '출발', '아이디어', '“AI로 이걸 해 보면 어떨까”'),
                   ('', '몇 주 뒤', '동작하는 데모', '시연에서는 성공', 1),
                   ('ghost', '빠진 질문', '누가, 언제, 왜 쓰는가', '정하지 않고 지나친 자리', 2),
                   ('hot', '목표', '쓰이는 제품', '한 사람의 업무가 실제로 변화', 3))
             + '<p class="note rv" data-on="3">이번 장의 범위: 가운데 점선 상자를 채우는 방법. 기술보다 먼저 정할 것들</p>',
        acts=R(2, 4, 5),
        rail='이 장의 범위|모델을 고르기 전에 끝낼 일',
        narration=[
            '먼저 한 장면을 떠올려 보겠습니다.',
            '팀이 몇 주 동안 AI 기능을 만들었고, 시연에서는 잘 동작했습니다.',
            '그런데 한 달 뒤에 보니 실제로 쓰는 사람이 거의 없습니다.',
            '기술이 부족해서가 아닙니다. 누가, 언제, 왜 쓰는지를 정하지 않고 만들었기 때문입니다.',
            '동작하는 데모와 쓰이는 제품 사이에는 이 질문들이 놓여 있습니다.',
            '이번 장은 그 질문에 답하는 방법, 곧 문제를 적는 방법을 다룹니다.',
        ]),
    dict(
        title='3주의 목표: 한 사람의 업무를 바꾸는 제품',
        sub='VOD 9편과 토요일 실습 3번 / 주차마다 산출물 하나씩',
        body=flow(
            ('1주차', '문제 발견과 기초 구현', '문제 선정, 구조화 출력, 검색과 도구 사용'),
            ('2주차', '평가 가능한 기획과 설계', '2-Pager, PRD, 평가 기준, 설계 문서'),
            ('3주차', '구현·운영·출시 검증', '구현, 실패 분석, 비용 점검, 데모'),
        ) + '<p class="note">중간 평가: 기획 문서 &nbsp;·&nbsp; 기말 평가: 동작하는 프로토타입과 데모 영상 &nbsp;·&nbsp; 필기시험 없음</p>',
        acts=[P(3, '.flow li:nth-child(1)'), P(4, '.flow li:nth-child(2)'), P(5, '.flow li:nth-child(3)'), P(6, '.note')],
        rail='과정 구조|평일은 영상으로 개념, 토요일은 직접 제작',
        narration=[
            '먼저 3주 과정 전체를 보겠습니다.',
            '평일에는 VOD 9편으로 개념과 사례를 보고, 토요일 3번은 강의실에서 직접 만듭니다.',
            '1주차에는 문제를 고르고 기초 기능을 구현합니다.',
            '2주차에는 평가할 수 있는 기획과 설계 문서를 작성합니다.',
            '3주차에는 구현을 마무리하고, 실패를 분석해서 데모로 정리합니다.',
            '필기시험은 없고, 중간에는 기획 문서를, 기말에는 프로토타입과 데모 영상을 제출합니다.',
        ]),
    dict(
        title='3주 내내 쓰이는 오늘의 문제 문장',
        sub='앞 산출물이 다음 산출물의 근거',
        body=chain(('hot', '오늘 · 장 1', '문제 문장', '사용자, 업무, 현재 대안, 지표'),
                   ('', '1주차 토요일', 'Roadmap', '주제 확정과 범위', 1),
                   ('', '2주차', '2-Pager · PRD', '요구사항과 수용 기준', 2),
                   ('', '2주차', '평가 세트', '지표를 과제로 바꾼 것', 3),
                   ('', '3주차', 'MVP와 데모', '지표로 결과를 설명', 4))
             + '<p class="note rv" data-on="4">흐린 문제 문장 → 흐린 문서 전체. 첫 영상의 첫 장에서 다루는 이유</p>',
        acts=[P(1, '.node.hot')] + R(2, 3, 4, 5),
        rail='연결|문서가 바뀌어도 그대로 남는 문제 문장',
        narration=[
            '오늘 적을 문제 문장은 한 번 쓰고 끝나는 것이 아닙니다.',
            '1주차 토요일에는 이 문장으로 주제를 확정하고 Roadmap을 만듭니다.',
            '2주차에는 같은 문장이 2-Pager의 첫 항목이 되고, PRD의 요구사항으로 풀립니다.',
            '문장에 들어 있는 지표는 평가 세트의 과제가 됩니다.',
            '3주차 데모에서는 그 지표로 결과를 설명합니다.',
            '그래서 문제 문장이 흐리면 뒤에 오는 문서가 모두 흐려집니다.',
        ]),
    dict(
        title='오늘 영상의 구성: 4개의 장',
        sub='현재 위치: 장 1',
        body='<ol class="agenda">'
             '<li class="on"><span>장 1</span><strong>사용자·업무·현재 대안·가치 지표</strong><em>PoC, MVP, Production의 차이</em></li>'
             '<li><span>장 2</span><strong>Workflow와 Agent</strong><em>규칙 기반으로 충분한 조건</em></li>'
             '<li><span>장 3</span><strong>기획에서 검증까지의 산출물</strong><em>Roadmap, 2-Pager, PRD, 설계 문서</em></li>'
             '<li><span>장 4</span><strong>후보 3개 비교와 핵심 시나리오</strong><em>범위, 데이터, 위험</em></li>'
             '</ol>',
        acts=[P(2, '.agenda li:nth-child(1)'), P(3, '.agenda li:nth-child(2)'), P(3, '.agenda li:nth-child(3)', dt=3.6), P(4, '.agenda li:nth-child(4)')],
        rail='장 1의 결과물|문제 문장 하나와 측정할 지표 하나',
        narration=[
            '오늘 영상은 4개의 장으로 나뉩니다.',
            '장 1에서는 문제를 적는 네 가지 항목과 PoC, MVP, Production의 차이를 다룹니다.',
            '장 2에서는 Workflow와 Agent를 비교하고, 장 3에서는 기획 산출물의 역할을 정리합니다.',
            '마지막 장 4에서는 여러분이 가져올 후보 3개를 비교하는 방법을 안내합니다.',
        ]),
    dict(
        title='이 장의 학습목표',
        sub='마친 뒤 할 수 있는 일 3가지 / 30분 뒤 자가 확인',
        body='<ol class="objs">'
             '<li class="rv" data-on="1"><span>목표 1</span>모호한 요청을 네 가지 항목으로 다시 쓰기<small>사용자, 업무, 현재 대안, 가치 지표</small></li>'
             '<li class="rv" data-on="2"><span>목표 2</span>PoC, MVP, Production의 완료 기준 구분하기<small>단계마다 다른 증거</small></li>'
             '<li class="rv" data-on="3"><span>목표 3</span>문제 문장 하나와 지표 하나 직접 쓰기<small>토요일 실습에 가져올 결과물</small></li></ol>'
             '<p class="note rv" data-on="4">진행 순서: 연구가 말해 주는 것 → 네 가지 항목 → 제품 단계 → PM 사례 → 저장소 시연 → 적용 과제</p>',
        acts=R(2, 3, 4, 5),
        rail='보는 방법|사례가 나오면 일시 정지, 내 답 먼저 적기',
        narration=[
            '이 장의 학습목표는 3가지입니다.',
            '첫째, 모호한 요청을 받았을 때 네 가지 항목으로 다시 적을 수 있습니다.',
            '둘째, PoC와 MVP, Production의 완료 기준을 구분할 수 있습니다.',
            '셋째, 여러분의 문제 문장 하나와 지표 하나를 직접 씁니다.',
            '순서는 연구 결과에서 시작해서 네 가지 항목, 제품 단계, 사례, 시연, 과제로 이어집니다.',
            '중간에 사례가 나오면 영상을 잠깐 멈추고, 여러분의 답을 먼저 적어 보시기 바랍니다.',
        ]),
    # ───────────────────── 왜 문제 정의인가 ─────────────────────
    dict(
        title='모델은 전체 시스템의 작은 일부',
        sub='머신러닝 시스템의 구성 요소 / 가운데 검은 상자가 모델 코드',
        body='<div class="sys">'
             '<div style="grid-column:span 3">설정</div><div style="grid-column:span 3">데이터 수집</div>'
             '<div style="grid-column:span 3">데이터 검증</div><div style="grid-column:span 3">자원 관리</div>'
             '<div style="grid-column:span 4">특징 추출</div><div class="ml" data-on="1" style="grid-column:span 2">모델 코드</div>'
             '<div style="grid-column:span 3">분석 도구</div><div style="grid-column:span 3">프로세스 관리</div>'
             '<div style="grid-column:span 7">서빙 인프라</div><div style="grid-column:span 5">모니터링</div></div>'
             '<div class="tags"><article class="rv" data-on="2"><h3>LLM 제품도 같은 구조</h3><p>모델 호출은 몇 줄, 대부분은 나머지</p></article>'
             '<article class="rv" data-on="3"><h3>나머지란</h3><p>문제 정의, 데이터, 평가, 도구 연결, 권한, 실행 기록</p></article>'
             '<article class="rv" data-on="3"><h3>이 과정의 비중</h3><p>모델 선택보다 나머지에 더 많은 시간</p></article></div>',
        cite='Sculley 외, “Hidden Technical Debt in Machine Learning Systems”, NIPS 2015, 그림 1을 다시 그림',
        acts=[P(2, '.sys')] + R(3, 5, 6),
        rail='논문의 요지|작은 모델 코드, 훨씬 큰 둘레',
        narration=[
            '왜 문제 정의부터 시작하는지, 연구 결과 몇 가지로 설명하겠습니다.',
            '2015년에 구글 연구자들이 발표한 논문의 그림을 다시 그린 것입니다.',
            '가운데 작은 검은 상자가 머신러닝 모델 코드입니다.',
            '실제 시스템에서는 데이터 수집과 검증, 서빙, 모니터링 같은 둘레가 훨씬 큽니다.',
            'LLM으로 만드는 제품도 같습니다. 모델을 부르는 코드는 몇 줄이면 됩니다.',
            '어려운 부분은 문제 정의와 데이터, 평가, 도구 연결, 권한, 실행 기록입니다.',
            '이 과정에서도 모델 선택보다 그 둘레에 더 많은 시간을 씁니다.',
        ]),
    dict(
        kind='tight',
        title='과제에 따라 크게 달라지는 AI의 효과',
        sub='같은 생성형 AI를 쓴 네 편의 실험 / 주의: 실험마다 측정 지표가 다름',
        body='<div class="stats">'
             '<div class="stat rv" data-on="1"><strong>−40<u>%</u></strong><div><b>글쓰기 과제의 작업 시간</b><p>전문직 453명, 보고서·이메일 작성. 품질 평가 18% 상승</p></div></div>'
             '<div class="stat rv" data-on="2"><strong>+14<u>%</u></strong><div><b>시간당 해결한 상담 건수</b><p>고객 지원 상담원 5,179명, 실제 업무 현장</p></div></div>'
             '<div class="stat rv" data-on="3"><strong>55.8<u>%</u></strong><div><b>코딩 과제를 더 빨리 완료</b><p>정해진 과제 1개를 처음부터 구현</p></div></div>'
             '<div class="stat neg rv" data-on="4"><strong>+19<u>%</u></strong><div><b>작업 시간이 오히려 증가</b><p>숙련 개발자 16명, 잘 아는 대형 저장소의 실제 과제 246건</p></div></div></div>',
        cite='Noy·Zhang, Science 2023 / Brynjolfsson 외, NBER WP 31161, 2023 / Peng 외, arXiv:2302.06590 / Becker 외(METR), arXiv:2507.09089',
        acts=R(2, 3, 4, 5, rest=7),
        rail='읽는 법|숫자의 크기보다 누구의 어떤 과제였는지',
        narration=[
            '생성형 AI의 효과를 측정한 실험 네 편을 나란히 보겠습니다.',
            '전문직 453명에게 글쓰기 과제를 준 실험에서는 작업 시간이 40% 줄고 품질 평가는 올랐습니다.',
            '고객 지원 상담원 약 5천 명을 본 연구에서는 시간당 해결 건수가 평균 14% 늘었습니다.',
            '정해진 코딩 과제 하나를 구현하는 실험에서는 55.8% 더 빨리 끝냈습니다.',
            '반면 숙련 개발자 16명이 자기가 잘 아는 저장소에서 일한 실험에서는 시간이 19% 더 걸렸습니다.',
            '이 개발자들은 실험이 끝난 뒤에도 자신이 빨라졌다고 믿었습니다.',
            '같은 기술인데 결과가 반대로 나옵니다. 차이를 만든 것은 누가 어떤 과제를 했는가입니다.',
        ]),
    dict(
        kind='tight',
        title='잘하는 과제와 못하는 과제, 들쭉날쭉한 경계',
        sub='컨설턴트 758명 실험 / 비슷해 보여도 경계 안과 밖으로 갈리는 과제',
        body='<svg class="jag" viewBox="0 0 1404 560">'
             '<line x1="70" y1="500" x2="1380" y2="500" stroke="#101c2e" stroke-width="2"/><line x1="70" y1="500" x2="70" y2="20" stroke="#101c2e" stroke-width="2"/>'
             '<text x="1380" y="540" text-anchor="end" font-size="23" fill="#536278">업무에 들어 있는 과제들 →</text>'
             '<text x="60" y="24" text-anchor="end" font-size="23" fill="#536278" transform="rotate(-90 60 24)">사람이 느끼는 난이도 →</text>'
             '<g data-on="1"><path class="draw" pathLength="1" d="M70 330 L210 210 L330 300 L460 120 L590 270 L720 100 L850 250 L980 150 L1120 320 L1250 170 L1380 240" '
             'fill="none" stroke="#275fdb" stroke-width="6" stroke-linejoin="round"/>'
             '<text class="rv" x="1384" y="150" text-anchor="end" font-size="26" font-weight="700" fill="#275fdb">AI 능력의 경계</text></g>'
             '<g class="rv" data-on="2"><circle cx="330" cy="400" r="13" fill="#275fdb"/><circle cx="560" cy="360" r="13" fill="#275fdb"/><circle cx="760" cy="330" r="13" fill="#275fdb"/>'
             '<rect x="150" y="424" width="760" height="62" rx="6" fill="#e6edfc"/>'
             '<text x="170" y="465" font-size="25" font-weight="700" fill="#1747b9">경계 안: 과제 12.2% 더 완료, 25.1% 더 빠름, 품질 40% 이상 높음</text></g>'
             '<g class="rv" data-on="3"><circle cx="1120" cy="200" r="13" fill="#b4481a"/><circle cx="590" cy="170" r="13" fill="#b4481a"/>'
             '<rect x="760" y="34" width="560" height="62" rx="6" fill="#fdf3ee" stroke="#e0a98f"/>'
             '<text x="780" y="75" font-size="25" font-weight="700" fill="#b4481a">경계 밖: 정답을 낼 가능성이 19%p 낮아짐</text></g></svg>',
        cite='Dell’Acqua 외, “Navigating the Jagged Technological Frontier”, HBS Working Paper 24-013, 2023',
        acts=R(2, 4, 5, rest=7),
        rail='시사점|과제를 잘게 나눠 하나씩 경계 안팎 확인',
        narration=[
            '왜 그런지를 설명하는 개념이 있습니다. 들쭉날쭉한 경계라고 부릅니다.',
            '컨설턴트 758명을 대상으로 한 실험에서 나온 표현입니다.',
            '사람이 보기에 비슷한 난이도의 과제라도, AI가 잘하는 것과 못하는 것이 섞여 있다는 뜻입니다.',
            '경계 안의 과제에서는 AI를 쓴 사람이 더 많이, 더 빨리, 더 높은 품질로 끝냈습니다.',
            '그런데 경계 밖의 과제에서는 AI를 쓴 사람이 정답을 낼 가능성이 19퍼센트포인트 낮았습니다.',
            '그럴듯한 답을 그대로 믿었기 때문입니다.',
            '그래서 업무를 통째로 맡기지 않고, 작업 단위로 나눠서 하나씩 확인해야 합니다.',
        ]),
    dict(
        kind='tight',
        title='같은 도구, 사용자에 따라 다른 효과',
        sub='고객 지원 상담원 연구 / 시간당 해결 건수의 변화',
        body='<div class="split" style="grid-template-columns:600px 1fr;align-items:end">'
             '<section><div class="vb"><div data-on="1"><strong>+34%</strong><i style="--h:290"></i></div>'
             '<div class="low" data-on="2"><strong>거의 0</strong><i style="--h:14"></i></div></div>'
             '<div class="vbl"><span>신입·저숙련 상담원</span><span>숙련 상담원</span></div></section>'
             '<section><ul class="plain"><li class="rv" data-on="1">신입: 숙련자의 답변 방식을 AI로 빠르게 습득</li>'
             '<li class="rv" data-on="2">숙련자: 이미 아는 내용, 적은 이득</li>'
             '<li class="rv" data-on="3"><b>“상담원”이라고만 적으면 사라지는 차이</b></li></ul></section></div>',
        cite='Brynjolfsson·Li·Raymond, “Generative AI at Work”, NBER Working Paper 31161, 2023',
        acts=R(2, 3, 5),
        rail='첫 번째 항목으로|사용자 칸에는 숙련도와 상황까지',
        narration=[
            '사용자에 따른 차이도 확인됩니다. 앞에서 본 상담원 연구를 다시 보겠습니다.',
            '평균은 14%였지만, 신입과 저숙련 상담원만 보면 34% 향상이었습니다.',
            '숙련 상담원에게는 효과가 거의 없었습니다.',
            '신입은 숙련자의 답변 방식을 빨리 익혔고, 숙련자는 이미 아는 내용이었기 때문입니다.',
            '만약 사용자를 그냥 상담원이라고 적었다면, 이 차이를 놓쳤을 것입니다.',
            '누구를 위한 제품인지에 따라 기대할 수 있는 가치가 달라집니다.',
        ]),
    dict(
        title='연구 결과에서 나온 네 가지 질문',
        sub='효과가 갈린 이유 = 시작 전에 정할 것',
        body=table(('연구에서 확인된 것', '시작 전에 답할 질문', '오늘의 항목'),
                   ('사용자의 숙련도에 따른 효과 차이', '누구의 일인가', '<b class="mk" data-on="1">사용자</b>'),
                   ('과제마다 다른 경계의 안팎', '어떤 작업인가', '<b class="mk" data-on="2">업무</b>'),
                   ('잘 아는 일은 기존 방식이 더 빠를 가능성', '지금은 어떻게 하는가', '<b class="mk" data-on="3">현재 대안</b>'),
                   ('빨라졌다는 느낌과 실제 측정의 차이', '무엇으로 확인하는가', '<b class="mk" data-on="4">가치 지표</b>')),
        acts=[(2, 'point', 'tbody tr:nth-child(1)', dict(step=1)), (3, 'point', 'tbody tr:nth-child(2)', dict(step=2)),
              (4, 'point', 'tbody tr:nth-child(3)', dict(step=3)), (5, 'point', 'tbody tr:nth-child(4)', dict(step=4)), (6, 'rest', None)],
        rail='정리|연구 네 편이 각각 가리키는 항목 하나',
        narration=[
            '지금까지 본 결과를 정리하면 네 가지 질문이 나옵니다.',
            '숙련도에 따라 효과가 달랐으니, 누구의 일인지를 정해야 합니다.',
            '과제마다 경계의 안팎이 달랐으니, 어떤 작업인지를 나눠서 적어야 합니다.',
            '잘 아는 일에서는 기존 방식이 더 빨랐으니, 지금은 어떻게 하는지 알아야 합니다.',
            '빨라졌다는 느낌과 실제 측정이 달랐으니, 무엇으로 확인할지 미리 정해야 합니다.',
            '이 네 가지가 오늘 다룰 사용자, 업무, 현재 대안, 가치 지표입니다.',
        ]),
    # ───────────────────────── 네 가지 항목 ─────────────────────────
    dict(
        title='좋은 문제를 이루는 네 가지 항목',
        sub='네 칸이 모두 차야 만들 준비가 된 문제',
        body='<div class="grid4">'
             '<article class="rv" data-on="1"><span>01</span><h3>사용자</h3><p>누가 겪는 일인가<br>직무와 상황까지 구체적으로</p></article>'
             '<article class="rv" data-on="2"><span>02</span><h3>업무</h3><p>어떤 작업을 얼마나 자주,<br>어떤 순서로 하는가</p></article>'
             '<article class="rv" data-on="3"><span>03</span><h3>현재 대안</h3><p>지금은 무엇으로 해결하는가<br>수작업도 대안</p></article>'
             '<article class="rv" data-on="4"><span>04</span><h3>가치 지표</h3><p>나아졌다는 것을<br>어떤 숫자로 확인하는가</p></article>'
             '</div>',
        acts=R(2, 3, 4, 5, rest=6),
        rail='점검 기준|한 칸이라도 비면 아직 아이디어 단계',
        narration=[
            '좋은 문제는 네 가지 항목으로 적을 수 있습니다.',
            '첫째는 사용자입니다. 누가 겪는 일인지, 직무와 상황까지 구체적으로 적습니다.',
            '둘째는 업무입니다. 그 사람이 어떤 작업을 얼마나 자주, 어떤 순서로 하는지 적습니다.',
            '셋째는 현재 대안입니다. 지금은 무엇으로 해결하고 있는지 확인합니다.',
            '넷째는 가치 지표입니다. 나아졌다는 사실을 어떤 숫자로 확인할지 정합니다.',
            '네 칸 중 하나라도 비어 있다면, 아직 아이디어 단계라고 보시면 됩니다.',
            '이제 한 칸씩 자세히 보겠습니다. 예시는 대학 학과 사무실로 하겠습니다.',
        ]),
    dict(
        title='사용자: 직무, 상황, 빈도까지',
        sub='항목 01 / 찾아가서 만날 수 있을 만큼 구체적으로',
        body='<div class="pair"><article class="bad rv" data-on="1"><h3>흐린 표현</h3><p class="big">대학 교직원</p>'
             '<ul><li>누구를 만나 물어야 할지 불분명</li><li>교수, 조교, 행정 직원의 일이 제각각</li></ul></article>'
             '<article class="good rv" data-on="2"><h3>선명한 표현</h3><p class="big">학과 사무실에서 학생 문의 메일에 답하는 <span class="mk" data-on="3">1년 차 조교</span></p>'
             '<ul><li><b>직무</b> 학과 사무실 조교</li><li><b>상황</b> 학기 초, 문의가 몰리는 시기</li><li><b>빈도</b> 하루 30건 안팎</li></ul></article></div>',
        acts=R(2, 3, 5, rest=6),
        rail='확인 질문|이 사람을 내일 찾아가 만날 수 있는가?',
        narration=[
            '첫 번째 항목은 사용자입니다.',
            '대학 교직원이라고 적으면 너무 넓습니다. 교수와 조교, 행정 직원의 일은 서로 다릅니다.',
            '이렇게 바꿔 보겠습니다. 학과 사무실에서 학생 문의 메일에 답하는 1년 차 조교.',
            '직무와 상황, 그리고 얼마나 자주 겪는 일인지가 함께 들어 있습니다.',
            '1년 차라는 표현도 중요합니다. 앞의 연구에서 본 것처럼 숙련도에 따라 효과가 달라지기 때문입니다.',
            '기준은 하나입니다. 이 사람을 내일 찾아가서 만날 수 있어야 합니다.',
        ]),
    dict(
        title='쓰는 사람, 결정하는 사람, 영향받는 사람',
        sub='항목 01 / 하나로 섞으면 충돌하는 요구사항',
        body='<div class="grid3">'
             '<article class="rv" data-on="1"><span>쓰는 사람</span><h3 class="mt">조교</h3><p>매일 직접 사용. 빠르고 틀리지 않는 답장이 목표</p><em>문제 문장의 사용자</em></article>'
             '<article class="rv" data-on="2"><span>결정하는 사람</span><h3 class="mt">학과장·행정팀장</h3><p>도입 승인. 비용과 책임, 개인정보가 관심사</p><em>2-Pager의 독자</em></article>'
             '<article class="rv" data-on="3"><span>영향받는 사람</span><h3 class="mt">문의한 학생</h3><p>제품은 쓰지 않고 결과만 받음. 틀린 안내의 피해자</p><em>보호 지표의 근거</em></article>'
             '</div>',
        acts=R(2, 3, 4, rest=6),
        rail='적는 자리|문제 문장에는 쓰는 사람, 나머지 둘은 뒤의 문서에',
        narration=[
            '사용자를 적을 때 자주 섞이는 세 사람이 있습니다.',
            '쓰는 사람은 조교입니다. 매일 직접 사용하고, 답장을 빨리 정확하게 쓰고 싶어 합니다.',
            '결정하는 사람은 학과장이나 행정팀장입니다. 비용과 책임, 개인정보를 따집니다.',
            '영향받는 사람은 문의한 학생입니다. 제품을 쓰지는 않지만 틀린 안내의 피해를 봅니다.',
            '문제 문장의 사용자 칸에는 쓰는 사람을 적습니다.',
            '결정하는 사람은 2주차의 2-Pager에서, 영향받는 사람은 지표를 정할 때 다시 등장합니다.',
        ]),
    dict(
        title='업무: 사용자가 끝내려는 일',
        sub='항목 02 / 출발점은 기능이 아니라 그 사람이 해내려는 일',
        body='<div class="pair"><article class="bad rv" data-on="1"><h3>기능에서 출발</h3><p class="big">규정 문서를 검색하는 챗봇</p>'
             '<ul><li>만들 것을 먼저 결정</li><li>검색이 답인지는 아직 미확인</li></ul></article>'
             '<article class="good rv" data-on="2"><h3>일에서 출발</h3><p class="big">학생의 문의에 <span class="mk" data-on="3">규정에 맞는 답장</span> 보내기</p>'
             '<ul><li>조교가 끝내려는 일</li><li>검색은 그 일의 한 단계</li></ul></article></div>',
        cite='Christensen·Hall·Dillon·Duncan, “Know Your Customers’ ‘Jobs to Be Done’”, Harvard Business Review, 2016년 9월',
        acts=R(2, 4, 5, rest=6),
        rail='관점|원하는 것은 제품이 아니라 일이 끝나는 것',
        narration=[
            '두 번째 항목은 업무입니다.',
            '규정 문서를 검색하는 챗봇이라고 적으면, 문제가 아니라 만들 기능을 적은 것입니다.',
            '경영학에서는 이것을 해결할 일이라는 관점으로 설명합니다.',
            '사람들은 제품 자체가 아니라, 자기 일이 끝나기를 원한다는 뜻입니다.',
            '조교가 끝내려는 일은 학생의 문의에 규정에 맞는 답장을 보내는 것입니다.',
            '검색은 그 일의 한 단계일 뿐입니다. 일에서 출발해야 다른 해결 방법도 보입니다.',
        ]),
    dict(
        kind='tight',
        title='업무의 단계별 시간 측정',
        sub='항목 02 / 문의 메일 한 건에 답하는 과정 · 합계 8분',
        body='<div class="chain">'
             '<div class="node rv" data-on="1"><small>1단계</small><b>문의 읽기</b><em>1분</em><div class="tbar"><i style="--w:25"></i></div></div><i class="arr rv" data-on="1"></i>'
             '<div class="node rv warn" data-on="2"><small>2단계</small><b>규정 찾기</b><em>4분</em><div class="tbar"><i style="--w:100;background:#b4481a"></i></div></div><i class="arr rv" data-on="2"></i>'
             '<div class="node rv" data-on="3"><small>3단계</small><b>답장 작성</b><em>2분</em><div class="tbar"><i style="--w:50"></i></div></div><i class="arr rv" data-on="3"></i>'
             '<div class="node rv" data-on="4"><small>4단계</small><b>확인·발송</b><em>1분</em><div class="tbar"><i style="--w:25"></i></div></div></div>'
             '<p class="lead mt2 rv" data-on="5">전체의 절반이 <b>규정 찾기</b>. 이유: 여러 문서에 흩어진 규정, 개정 내용 확인</p>'
             + FAKE,
        acts=R(2, 3, 4, 4, 5, rest=7)[:1] + [(3, 'point', '[data-on="2"]', dict(step=2)), (4, 'point', '[data-on="3"]', dict(step=3)),
              (4, 'point', '[data-on="4"]', dict(step=4, dt=2.6)), (5, 'point', '.node.warn', dict(step=5)), (7, 'rest', None)],
        rail='방법|옆에서 지켜보며 단계별 시간 기록. 10건이면 충분',
        narration=[
            '업무는 한 덩어리로 두지 않고 단계로 나눕니다.',
            '문의 메일 한 건에 답하는 과정을 보겠습니다. 먼저 문의를 읽는 데 1분이 걸립니다.',
            '다음으로 관련 규정을 찾습니다. 여기에 4분이 걸립니다.',
            '답장을 쓰는 데 2분, 확인하고 보내는 데 1분입니다.',
            '합치면 8분인데, 그 절반이 규정을 찾는 데 쓰입니다.',
            '이렇게 나눠 보면 어디를 도와야 하는지가 분명해집니다.',
            '방법은 단순합니다. 옆에서 지켜보면서 단계마다 걸린 시간을 적으면 됩니다.',
        ]),
    dict(
        kind='tight',
        title='AI를 먼저 쓸 단계 고르기',
        sub='항목 02 / 기준: 빈도와 틀렸을 때의 비용',
        body='<div class="q2">'
             '<div class="ax ay" style="grid-row:1/3">틀렸을 때의 비용 →</div>'
             '<article class="rv" data-on="3"><span>낮은 빈도 · 높은 비용</span><h3>사람이 계속</h3><p>예: 징계, 성적 정정 문의</p></article>'
             '<article class="rv" data-on="2"><span>높은 빈도 · 높은 비용</span><h3>초안은 AI, 확인은 사람</h3><p>예: 장학금 자격 안내 답장</p></article>'
             '<article class="rv" data-on="4"><span>낮은 빈도 · 낮은 비용</span><h3>만들지 않음</h3><p>예: 1년에 몇 번 오는 문의</p></article>'
             '<article class="best rv" data-on="1"><span>높은 빈도 · 낮은 비용</span><h3>가장 먼저 시도</h3><p>예: 운영 시간, 제출 기한처럼 문서에 답이 있는 문의</p></article>'
             '<div></div><div class="ax" style="grid-column:2/4">빈도 →</div></div>',
        acts=R(2, 4, 5, 6),
        rail='첫 프로젝트|오른쪽 아래 칸: 3주 안에 검증 가능',
        narration=[
            '단계를 나눴다면, 어디에 AI를 먼저 쓸지 골라야 합니다.',
            '자주 일어나고 틀려도 비용이 낮은 작업부터 시도합니다.',
            '운영 시간이나 제출 기한처럼 문서에 답이 있는 문의가 여기에 해당합니다.',
            '자주 일어나지만 틀리면 곤란한 작업은, AI가 초안을 쓰고 사람이 확인하는 구조로 갑니다.',
            '드물지만 틀리면 큰일인 작업은 사람이 계속 합니다.',
            '드물고 중요하지도 않은 작업은 만들지 않습니다.',
            '첫 프로젝트는 오른쪽 아래 칸에서 고르는 것을 권합니다.',
        ]),
    dict(
        title='현재 대안: 사용자의 지금 해결 방법',
        sub='항목 03 / 선택의 조건: 지금의 방법보다 나을 것',
        body='<div class="grid3">'
             '<article class="rv" data-on="1"><h3>직접 찾기</h3><p>학사 규정과 공지 게시판을 검색해 읽기</p><em>정확 / 오래 걸림</em></article>'
             '<article class="rv" data-on="2"><h3>지난 답장 재사용</h3><p>보낸 메일함에서 비슷한 답장을 찾아 고치기</p><em>빠름 / 개정 전 내용일 위험</em></article>'
             '<article class="rv" data-on="3"><h3>선임에게 묻기</h3><p>경험 많은 직원에게 메신저로 질문</p><em>정확 / 선임의 시간 소모</em></article>'
             '</div><p class="note rv" data-on="4">비교 대상: 다른 AI 제품이 아니라 사용자가 지금 쓰는 이 방식들</p>',
        acts=R(3, (3, 2.4), (3, 4.8), 4),
        rail='비교 대상|아무것도 안 하는 것, 수작업도 대안',
        narration=[
            '세 번째 항목은 현재 대안입니다.',
            '사용자는 이미 어떤 방법으로든 이 일을 해결하고 있습니다.',
            '규정을 직접 찾기도 하고, 지난 답장을 고쳐 쓰기도 하고, 선임에게 묻기도 합니다.',
            '새 제품의 비교 대상은 다른 AI 제품이 아니라 바로 이 방식들입니다.',
            '대안이 없다고 적었다면, 대부분은 아직 관찰이 부족한 것입니다.',
        ]),
    dict(
        title='대안의 장점은 조건, 단점은 기회',
        sub='항목 03 / 대안 분석표에서 나오는 제품 요구사항',
        body=table(('현재 대안', '장점', '단점', '새 제품이 가져갈 것'),
                   ('직접 찾기', '근거가 정확함', '건당 4분', '<span class="rv" data-on="1">답에 규정 조항을 함께 표시</span>'),
                   ('지난 답장 재사용', '빠르고 말투가 자연스러움', '개정 전 내용의 위험', '<span class="rv" data-on="2">최신 문서만 근거로 사용</span>'),
                   ('선임에게 묻기', '예외 상황까지 답함', '선임의 시간, 기다림', '<span class="rv" data-on="3">모르면 모른다고 하고 사람에게 넘김</span>'))
             + '<p class="note rv" data-on="4">오른쪽 세 줄 = 2주차 PRD의 요구사항 후보</p>',
        acts=[(2, 'point', 'tbody tr:nth-child(1)', dict(step=1)), (3, 'point', 'tbody tr:nth-child(2)', dict(step=2)),
              (4, 'point', 'tbody tr:nth-child(3)', dict(step=3)), (5, 'point', '.note', dict(step=4))],
        rail='읽는 법|장점은 지킬 것, 단점은 줄일 것',
        narration=[
            '대안을 표로 정리하면 제품이 갖춰야 할 조건이 나옵니다.',
            '직접 찾기의 장점은 근거가 정확하다는 것입니다. 그래서 새 제품도 답에 규정 조항을 함께 보여 줘야 합니다.',
            '지난 답장은 빠르지만 개정 전 내용일 수 있습니다. 그래서 최신 문서만 근거로 써야 합니다.',
            '선임은 예외까지 답해 줍니다. 새 제품은 모르는 것을 모른다고 하고 사람에게 넘길 수 있어야 합니다.',
            '이 세 줄은 2주차에 PRD의 요구사항 후보가 됩니다.',
            '대안의 장점은 지켜야 할 조건이고, 단점은 우리 제품이 들어갈 자리입니다.',
        ]),
    dict(
        title='가치 지표: 제품에서 업무로, 업무에서 조직으로',
        sub='항목 04 / 한 줄로 이어지는 세 층의 지표',
        body=chain(('', '제품 지표', '초안 채택률', '조교가 AI 초안을 고치지 않고 쓴 비율', 1),
                   ('hot', '업무 지표', '건당 답장 시간', '8분 → 4분', 2),
                   ('', '조직 지표', '당일 답변 비율', '학생이 기다리는 시간', 3))
             + '<ul class="plain mt2"><li class="rv" data-on="4">3주 안에 직접 측정 가능: <b>제품 지표와 업무 지표</b></li>'
             '<li class="rv" data-on="5">조직 지표: 측정은 못 해도 연결 관계는 설명 가능해야 함</li></ul>',
        acts=R(2, 3, 4, 5, 6),
        rail='이 과정의 기준|문제 문장에는 가운데 업무 지표 하나',
        narration=[
            '네 번째 항목은 가치 지표입니다. 지표는 세 층으로 이어집니다.',
            '제품 지표는 제품 안에서 바로 보이는 숫자입니다. 예를 들면 AI 초안을 그대로 쓴 비율입니다.',
            '업무 지표는 사용자의 일이 달라졌는지를 봅니다. 건당 답장 시간이 8분에서 4분으로 줄었는가입니다.',
            '조직 지표는 그 결과로 조직이 얻는 것입니다. 당일에 답변을 받는 학생의 비율 같은 것입니다.',
            '3주 안에 직접 잴 수 있는 것은 제품 지표와 업무 지표입니다.',
            '조직 지표는 재지 못하더라도, 어떻게 이어지는지는 설명할 수 있어야 합니다.',
        ]),
    dict(
        title='지표 = 기준선 + 목표 + 측정 방법',
        sub='항목 04 / 숫자 하나만으로는 부족한 지표',
        body=table(('지표', '기준선', '목표', '측정 방법'),
                   ('건당 답장 시간', '<span class="rv" data-on="1">8분</span>', '<span class="rv" data-on="2">4분</span>', '<span class="rv" data-on="3">문의 20건을 직접 측정</span>'))
             + '<ul class="nums mt2"><li class="rv" data-on="1">기준선<small>지금 값. 없으면 개선 여부 판단 불가</small></li>'
             '<li class="rv" data-on="2">목표<small>성공이라고 부를 값. 시작 전에 결정</small></li>'
             '<li class="rv" data-on="3">측정 방법<small>누가, 몇 건을, 어떻게. 다른 사람도 다시 잴 수 있게</small></li></ul>',
        acts=R(2, 3, 4, rest=6),
        rail='순서|목표 설정은 결과를 보기 전에',
        narration=[
            '지표를 적을 때는 세 가지를 함께 적습니다.',
            '기준선은 지금 값입니다. 건당 8분이라는 숫자가 없으면 나아졌는지 말할 수 없습니다.',
            '목표는 성공이라고 부를 값입니다. 4분으로 정하겠습니다.',
            '측정 방법은 누가 몇 건을 어떻게 재는지입니다. 다른 사람이 같은 방법으로 다시 잴 수 있어야 합니다.',
            '여기서 중요한 것은 순서입니다. 목표는 결과를 보기 전에 정합니다.',
            '결과를 본 뒤에 목표를 정하면, 어떤 결과든 성공이 되어 버립니다.',
        ]),
    dict(
        title='좋아질 지표 옆에 나빠지면 안 되는 지표',
        sub='항목 04 / 숫자가 목표가 될 때의 함정',
        body='<div class="pair"><article class="good rv" data-on="1"><h3>좋아질 지표</h3><p class="big">건당 답장 시간<br>8분 → 4분</p>'
             '<ul><li>이것만 볼 때 생기는 일은?</li></ul></article>'
             '<article class="bad rv" data-on="2" style="border-top-color:#b4481a"><h3 style="color:#b4481a">보호 지표</h3><p class="big">규정 인용 정확도 95% 이상<br>재문의 비율이 늘지 않음</p>'
             '<ul><li>문의한 학생을 보호하는 지표</li></ul></article></div>'
             '<p class="note rv" data-on="3">정확도 없이 시간만 줄인 결과: <span class="mk" data-on="3">틀린 답을 빨리 보내는 제품</span></p>',
        acts=R(2, 4, 6),
        rail='굿하트의 법칙|목표가 된 측정값은 좋은 측정값의 구실을 잃기 쉬움',
        narration=[
            '지표를 하나만 두면 위험합니다.',
            '답장 시간을 줄이는 것만 목표로 삼으면 어떻게 될까요.',
            '확인을 건너뛰면 시간은 줄어듭니다. 하지만 틀린 안내가 나갑니다.',
            '그래서 나빠지면 안 되는 지표를 옆에 둡니다. 보호 지표라고 부르겠습니다.',
            '규정 인용 정확도는 95% 이상, 그리고 같은 학생의 재문의 비율이 늘지 않아야 합니다.',
            '측정값이 목표가 되면 그 숫자만 좋아지기 쉽다는 것을 굿하트의 법칙이라고 합니다.',
            '앞에서 본 영향받는 사람, 곧 학생을 보호하는 지표이기도 합니다.',
        ]),
    dict(
        title='네 칸을 한 문장으로 조립',
        sub='문제 문장 / 장 1의 결과물',
        body='<div class="sent">'
             '<span class="slot" data-on="1"><i>누가</i><b>학과 사무실 1년 차 조교는</b></span> '
             '<span class="slot" data-on="2"><i>어떤 일을 할 때</i><b>학생 문의 메일에 답할 때</b></span><br>'
             '<span class="slot" data-on="3"><i>지금 방법으로는</i><b>규정을 직접 찾느라</b></span> '
             '<span class="slot" data-on="3"><i>얼마가 든다</i><b>건당 8분이 걸린다.</b></span><br>'
             '우리는 이 시간을 <span class="slot" data-on="4"><i>목표</i><b>4분으로 줄이고</b></span>, '
             '<span class="slot" data-on="5"><i>지켜야 할 것</i><b>규정 인용 정확도 95%를 지킨다.</b></span></div>'
             '<div class="legend"><span>사용자</span><span>업무</span><span>현재 대안과 기준선</span><span>목표</span><span>보호 지표</span></div>',
        acts=R(2, 3, 4, 5, 6),
        rail='쓰는 법|빈칸 순서대로 채우기. 기술 이름은 제외',
        narration=[
            '이제 네 칸을 한 문장으로 조립하겠습니다.',
            '누가. 학과 사무실 1년 차 조교는.',
            '어떤 일을 할 때. 학생 문의 메일에 답할 때.',
            '지금 방법으로는 규정을 직접 찾느라 건당 8분이 걸린다.',
            '우리는 이 시간을 4분으로 줄이고.',
            '규정 인용 정확도 95%를 지킨다.',
            '이 문장에는 검색이나 Agent 같은 기술 이름이 없습니다. 해결 방법은 아직 정하지 않았기 때문입니다.',
        ]),
    # ───────────────────── PoC · MVP · Production ─────────────────────
    dict(
        title='답하려는 질문으로 구분하는 제품 단계',
        sub='PoC, MVP, Production / 기능의 수가 아닌 질문의 차이',
        body='<div class="grid3">'
             '<article class="rv" data-on="1"><span>PoC</span><h3 class="mt" style="font-size:54px">될까?</h3><p>이 기술로 가능한지 확인</p><em>만든 사람이 예시 몇 건으로</em></article>'
             '<article class="rv" data-on="2" style="border-color:var(--accent);border-width:3px"><span>MVP</span><h3 class="mt" style="font-size:54px">쓸까?</h3><p>사용자의 일이 실제로 나아지는지 확인</p><em>실제 사용자가 핵심 흐름 1개를</em></article>'
             '<article class="rv" data-on="3"><span>Production</span><h3 class="mt" style="font-size:54px">버틸까?</h3><p>매일, 모두가 써도 안정적인지 확인</p><em>전체 사용자가 운영 환경에서</em></article></div>',
        acts=R(2, 3, 5),
        rail='이름의 뜻|개념 증명, 최소 기능 제품, 운영',
        narration=[
            '문제를 적었으니, 이제 어디까지 만들지를 정할 차례입니다.',
            'PoC는 개념 증명입니다. 이 기술로 될까를 묻습니다.',
            'MVP는 최소 기능 제품입니다. 사용자가 실제로 쓸까를 묻습니다.',
            '기능이 적은 제품이라는 뜻이 아니라, 배우기 위한 가장 작은 제품이라는 뜻입니다.',
            'Production은 운영 단계입니다. 매일 모두가 써도 버틸까를 묻습니다.',
            '세 단계는 기능의 수가 아니라 답하려는 질문으로 구분합니다.',
        ]),
    dict(
        title='같은 기능, 단계마다 다른 완료 기준',
        sub='단계별 비교 / 가운데 열이 이 과정의 목표',
        body=table(('', 'PoC', 'MVP', 'Production'),
                   ('답할 질문', '기술로 가능한가', '사용자가 실제로 쓰는가', '안정적으로 운영되는가'),
                   ('사용자', '만든 사람', '소수의 실제 사용자', '전체 대상 사용자'),
                   ('데이터', '예시 몇 건', '평가 세트와 실제 사례', '운영 데이터와 모니터링'),
                   ('완료 기준', '한 번 동작', '핵심 흐름 1개가 기준 통과', '장애·비용·보안 대응'), cls='stage'),
        acts=[P(2, '.stage tr > :nth-child(2)'), P(3, '.stage tr > :nth-child(3)'), P(5, '.stage tr > :nth-child(4)'), P(6, '.stage tbody tr:nth-child(4) td:nth-child(2)')],
        rail='흔한 실수|PoC 동작을 제품 완성으로 보고하는 것',
        narration=[
            '표로 비교해 보겠습니다.',
            'PoC는 만든 사람이 예시 몇 건으로 한 번 동작시키면 충분합니다.',
            'MVP는 소수의 실제 사용자가 평가 세트와 실제 사례로 확인합니다.',
            '그리고 핵심 흐름 1개가 미리 정한 기준을 통과해야 합니다.',
            'Production은 운영 데이터를 모니터링하면서 장애와 비용, 보안까지 대응해야 합니다.',
            'PoC가 한 번 동작한 것을 제품 완성으로 보고하는 실수가 가장 흔합니다.',
        ]),
    dict(
        title='MVP: 가장 적은 노력으로 가장 많이 배우는 제품',
        sub='최소 기능 제품의 원래 뜻 / 배움의 단위로 정하는 범위',
        body='<div class="pair"><article class="bad rv" data-on="1"><h3>흔한 오해</h3><p class="big">기능을 조금씩 다 넣은 작은 제품</p>'
             '<ul><li>문의 분류, 검색, 답장, 통계를 조금씩</li><li>어느 것도 끝까지 검증하지 못함</li></ul></article>'
             '<article class="good rv" data-on="2"><h3>원래 뜻</h3><p class="big">가설 하나를 확인하는 <span class="mk" data-on="3">한 줄기 흐름</span></p>'
             '<ul><li>문의 1종류에 대해 읽기부터 답장 초안까지</li><li>지표로 통과 여부 판단</li></ul></article></div>',
        cite='Eric Ries, “Minimum Viable Product: a guide”, Startup Lessons Learned, 2009',
        acts=R(3, 4, 5, rest=6),
        rail='범위 정하기|“이번에 무엇을 배우려는가”에 답하는 만큼만',
        narration=[
            'MVP라는 말을 널리 알린 에릭 리스는 이렇게 설명했습니다.',
            '가장 적은 노력으로 고객에 대해 가장 많이 배울 수 있게 해 주는 제품 버전이라는 것입니다.',
            '흔한 오해는 여러 기능을 조금씩 다 넣은 작은 제품으로 이해하는 것입니다.',
            '원래 뜻에 맞는 것은 가설 하나를 끝까지 확인하는 한 줄기 흐름입니다.',
            '문의 한 종류에 대해 읽기부터 답장 초안까지 이어지고, 지표로 통과 여부를 판단합니다.',
            '범위는 이번에 무엇을 배우려는가에 답할 수 있는 만큼만 잡습니다.',
        ]),
    dict(
        kind='tight',
        title='단계가 올라갈수록 늘어나는 증거',
        sub='증거의 계단 / 다음 단계의 조건: 아래 단계의 증거',
        body='<div class="ladder">'
             '<div class="rv" data-on="1"><small>PoC</small><b>실행 1회</b><ul><li>입력과 출력 한 쌍</li><li>화면 캡처</li></ul></div>'
             '<div class="rv" data-on="2"><small>MVP</small><b>기준 통과 기록</b><ul><li>평가 세트와 통과율</li><li>실행 기록</li><li>실패 사례와 원인</li><li>기준선과의 비교</li></ul></div>'
             '<div class="rv" data-on="3"><small>Production</small><b>운영 기록</b><ul><li>위 항목 전부</li><li>모니터링과 알림</li><li>비용과 응답 시간</li><li>권한과 보안 점검</li><li>장애 대응 절차</li></ul></div></div>',
        cite='Paleyes·Urma·Lawrence, “Challenges in Deploying Machine Learning: A Survey of Case Studies”, ACM Computing Surveys, 2022',
        acts=R(2, 3, 5, rest=6),
        rail='배포의 어려움|사례 조사 논문의 결론: 배포의 모든 단계에서 문제 발생',
        narration=[
            '단계가 올라갈수록 내놓아야 할 증거가 늘어납니다.',
            'PoC는 입력과 출력 한 쌍, 실행한 화면이면 됩니다.',
            'MVP는 평가 세트와 통과율, 실행 기록, 그리고 실패 사례와 원인이 있어야 합니다.',
            '기준선과 비교한 결과도 필요합니다.',
            'Production은 여기에 모니터링, 비용, 보안, 장애 대응이 더해집니다.',
            '머신러닝 배포 사례를 조사한 논문도, 배포의 모든 단계에서 문제가 생긴다고 정리합니다.',
        ]),
    dict(
        title='이 수업의 도착점: 검증 증거가 있는 MVP',
        sub='한 번 동작하는 시연보다 기준을 통과한 기록',
        body=flow(
            ('PoC', '가능성 확인', '1주차 토요일 실습에서 기초 기능 실행'),
            ('MVP', '핵심 흐름 1개 검증', '평가 세트, 실행 기록, 실패 사례를 함께 제출'),
            ('Production', '수업 범위 밖', '운영에 필요한 항목은 다음 계획으로 정리'),
        ) + '<p class="note">최종 발표: 잘 된 장면 + 실패 사례와 한계</p>',
        acts=[P(2, '.flow li:nth-child(1)'), P(3, '.flow li:nth-child(2)'), P(4, '.flow li:nth-child(3)'), P(5, '.note')],
        rail='평가 관점|기능 수가 아니라 재현 가능한 증거',
        narration=[
            '이 수업의 도착점은 검증 증거가 있는 MVP입니다.',
            '1주차 토요일 실습에서 PoC 수준의 기초 기능을 실행해 봅니다.',
            '이후에는 핵심 흐름 1개를 정하고, 평가 세트와 실행 기록, 실패 사례를 함께 남깁니다.',
            'Production 단계는 수업 범위 밖이지만, 운영에 필요한 항목은 다음 계획으로 정리합니다.',
            '평가에서는 기능 수가 아니라 재현할 수 있는 증거를 봅니다.',
        ]),
    dict(
        title='확인 문제: 어느 단계의 완료 기준?',
        sub='답이 나오기 전에 먼저 생각하기',
        body='<ol class="quiz">'
             '<li>“도서관 운영 시간을 물었더니 맞는 답이 나왔습니다.”<b class="rv" data-on="1">PoC</b></li>'
             '<li>“평가 과제 20건 중 19건이 기준을 통과했고, 실패 1건의 원인을 적었습니다.”<b class="rv" data-on="2">MVP</b></li>'
             '<li>“응답이 느려지면 담당자에게 알림이 가고, 월 비용 한도를 넘으면 멈춥니다.”<b class="rv" data-on="3">Production</b></li></ol>',
        acts=[P(1, '.quiz li:nth-child(1)'), (3, 'point', '.quiz li:nth-child(1) b', dict(step=1)), P(4, '.quiz li:nth-child(2)'),
              (5, 'point', '.quiz li:nth-child(2) b', dict(step=2)), P(6, '.quiz li:nth-child(3)'), (7, 'point', '.quiz li:nth-child(3) b', dict(step=3))],
        rail='구분법|한 번 동작 / 기준과 기록 / 운영 대응',
        narration=[
            '확인 문제를 풀어 보겠습니다. 첫 번째 문장입니다.',
            '도서관 운영 시간을 물었더니 맞는 답이 나왔습니다.',
            '한 번 동작한 것이므로 PoC입니다.',
            '두 번째. 평가 과제 20건 중 19건이 통과했고, 실패 1건의 원인을 적었습니다.',
            '기준과 기록, 실패 분석이 있으므로 MVP입니다.',
            '세 번째. 응답이 느려지면 알림이 가고, 비용 한도를 넘으면 멈춥니다.',
            '운영 중의 대응을 말하고 있으므로 Production입니다.',
        ]),
    # ───────────────────────── PM 사례 ─────────────────────────
    dict(
        dark=True, kind='close',
        title='“사내 업무 시간을<br>줄여 주세요”',
        sub='PM 사례',
        body='<ul class="recap"><li>어느 날 운영 본부장에게서 받은 요청</li>'
             '<li>내가 이 프로젝트의 PM이라면, 첫 행동은?</li></ul>'
             '<p class="next">교육용으로 재구성한 가상의 사례, 수치는 모두 가정</p>',
        acts=[P(2, 'h1'), P(4, '.recap li:nth-child(2)'), P(6, '.next')],
        rail='잠깐 멈춤|다음 장면 전에 내 첫 행동 적기',
        narration=[
            '이제 배운 내용을 사례에 적용해 보겠습니다.',
            '어느 날 운영 본부장에게서 이런 요청을 받았습니다. 사내 업무 시간을 줄여 주세요.',
            '예산도 있고, 경영진의 관심도 높습니다.',
            '여러분이 이 프로젝트의 PM이라면 무엇부터 하시겠습니까.',
            '영상을 잠깐 멈추고 첫 행동을 한 줄로 적어 보세요.',
            '참고로 이 사례는 교육용으로 재구성한 가상의 사례이고, 수치는 모두 가정입니다.',
        ]),
    dict(
        title='네 칸이 모두 비어 있는 요청',
        sub='PM 사례 / 요청 문장을 네 가지 항목에 대조',
        body=split(
            '<h3>이 문장에 없는 것</h3><ul class="plain">'
            '<li class="rv" data-on="1"><strong>누구의</strong> 시간인지</li>'
            '<li class="rv" data-on="1"><strong>어떤 작업</strong>의 시간인지</li>'
            '<li class="rv" data-on="2">지금 <strong>얼마나</strong> 걸리는지</li>'
            '<li class="rv" data-on="2">얼마나 줄면 <strong>성공</strong>인지</li></ul>',
            '<h3>그대로 받으면 생기는 일</h3><ul class="plain">'
            '<li class="rv" data-on="3">만드는 사람마다 다른 제품을 상상</li>'
            '<li class="rv" data-on="3">데모는 성공, 쓰는 사람은 없음</li>'
            '<li class="rv" data-on="3">끝났는지 판단할 기준이 없음</li></ul>'),
        acts=R(2, 3, 4, rest=6),
        rail='PM의 첫 작업|받아 적기가 아니라 관찰할 수 있는 문장으로 바꾸기',
        narration=[
            '요청 문장을 네 가지 항목에 대어 보겠습니다.',
            '누구의 시간인지, 어떤 작업의 시간인지가 없습니다.',
            '지금 얼마나 걸리는지, 얼마나 줄면 성공인지도 없습니다.',
            '이 상태로 개발을 시작하면 만드는 사람마다 다른 제품을 떠올립니다.',
            '사내 챗봇을 만들자는 사람도, 회의록 요약을 만들자는 사람도 나옵니다.',
            '그래서 PM의 첫 작업은 요청을 관찰할 수 있는 문장으로 바꾸는 일입니다.',
        ]),
    dict(
        kind='s5',
        title='요청한 사람에게 묻는 다섯 가지',
        sub='PM 사례 · 1단계 / 해결책은 답을 들은 뒤에',
        body='<ol class="nums">'
             '<li class="rv" data-on="1">어느 팀의 어떤 일이 가장 먼저 떠올랐는가<small>본부장의 답: CS팀. 환불 문의 답변이 늦다는 불만 다수</small></li>'
             '<li class="rv" data-on="2">그 일이 문제라는 것을 어떻게 알았는가<small>지난 분기보다 길어진 답변 대기 시간</small></li>'
             '<li class="rv" data-on="3">지금은 어떻게 처리하는가<small>상담원이 정책 문서를 찾아 직접 작성</small></li>'
             '<li class="rv" data-on="4">얼마나 나아지면 성공인가<small>같은 인원으로 당일 답변</small></li>'
             '<li class="rv" data-on="5">절대 일어나면 안 되는 일은 무엇인가<small>고객에게 잘못된 환불 안내가 나가는 것</small></li></ol>',
        acts=R(2, 3, 4, 5, 6),
        rail='질문의 짝|사용자, 업무, 대안, 지표, 보호 지표에 하나씩 대응',
        narration=[
            '첫 단계는 요청한 사람에게 묻는 것입니다. 질문은 5가지입니다.',
            '어느 팀의 어떤 일이 가장 먼저 떠오르셨나요. 답은 CS팀의 환불 문의 답변이었습니다.',
            '그 일이 문제라는 것을 어떻게 아셨나요. 답변 대기 시간이 길어졌다고 합니다.',
            '지금은 어떻게 처리하고 있나요. 상담원이 정책 문서를 찾아서 직접 쓴다고 합니다.',
            '얼마나 나아지면 성공인가요. 같은 인원으로 당일 답변이 가능하면 좋겠다고 합니다.',
            '마지막으로, 절대 일어나면 안 되는 일은 무엇인가요. 잘못된 환불 안내가 나가는 것입니다.',
            '다섯 질문은 오늘 배운 항목에 하나씩 대응합니다.',
        ]),
    dict(
        kind='tight',
        title='들은 다음에는 현장 관찰',
        sub='PM 사례 · 2단계 / 상담원 2명의 환불 문의 10건 · 건당 평균 7분',
        body='<div class="stack rv" data-on="1"><div style="--w:7">읽기</div><div class="hot" style="--w:50">정책 문서 찾기</div><div class="mid" style="--w:36">답변 작성</div><div style="--w:7">발송</div></div>'
             '<div class="stackl rv" data-on="1"><span style="--w:7"><b>0.5분</b></span><span style="--w:50"><b>3.5분</b>문서 3곳을 오가며 확인</span><span style="--w:36"><b>2.5분</b>문장을 직접 작성</span><span style="--w:7"><b>0.5분</b></span></div>'
             '<ul class="plain mt2"><li class="rv" data-on="2">3곳에 나뉜 정책 문서: 환불 규정, 배송 규정, 프로모션 공지</li>'
             '<li class="rv" data-on="3">10건 중 7건: <b>문서에 답이 그대로 있는</b> 문의</li>'
             '<li class="rv" data-on="4">나머지 3건: 팀장에게 물어야 하는 예외 상황</li></ul>' + FAKE,
        acts=[(2, 'point', '.stack', dict(step=1)), (3, 'point', '.stack .hot'), (4, 'point', '[data-on="2"]', dict(step=2)),
              (5, 'point', '[data-on="3"]', dict(step=3)), (6, 'point', '[data-on="4"]', dict(step=4))],
        rail='관찰의 힘|자주 다른 요청자의 말과 현장의 모습. 둘 다 확인',
        narration=[
            '두 번째 단계는 현장 관찰입니다. 들은 것을 눈으로 확인합니다.',
            '상담원 2명 옆에서 환불 문의 10건을 지켜보며 시간을 쟀습니다. 건당 평균 7분이었습니다.',
            '그중 절반인 3.5분이 정책 문서를 찾는 데 쓰였습니다.',
            '정책이 환불 규정, 배송 규정, 프로모션 공지 3곳에 나뉘어 있었기 때문입니다.',
            '또 하나 알게 된 것이 있습니다. 10건 중 7건은 문서에 답이 그대로 있는 문의였습니다.',
            '나머지 3건은 예외 상황이어서 팀장에게 물어야 했습니다.',
            '이 관찰 덕분에 어디까지를 범위로 잡을지 근거가 생겼습니다.',
        ]),
    dict(
        title='요청을 관찰할 수 있는 작업으로',
        sub='PM 사례 · 3단계 / AS-IS → TO-BE',
        body=split(
            '<h3>AS-IS / 요청 문장</h3><div class="quote">사내 업무 시간을<br>줄여 주세요.</div>',
            '<h3>TO-BE / 관찰 가능한 작업</h3>'
            + table(('항목', '내용'),
                    ('사용자', 'CS팀 상담원'),
                    ('업무', '환불 문의에 답변을 작성'),
                    ('현재 대안', '정책 문서 3곳을 찾아 읽고 직접 작성'),
                    ('기준선', '문의 한 건에 평균 7분'), cls='kv')),
        acts=[P(1, '.quote'), P(2, '.kv tbody tr:nth-child(1)'), P(3, '.kv tbody tr:nth-child(2)'), P(4, '.kv tbody tr:nth-child(3)'), P(5, '.kv tbody tr:nth-child(4)'), (6, 'rest', None)],
        rail='확인 방법|이 문장을 들고 현장에 가면 같은 장면이 보이는가',
        narration=[
            '질문과 관찰의 결과로 요청 문장을 다시 적습니다.',
            '사용자는 CS팀 상담원입니다.',
            '업무는 환불 문의에 답변을 작성하는 일입니다.',
            '현재 대안은 정책 문서 3곳을 찾아 읽고 직접 쓰는 것입니다.',
            '기준선은 문의 한 건에 평균 7분입니다.',
            '이 정도로 적으면 누가 현장에 가더라도 같은 장면을 확인할 수 있습니다.',
        ]),
    dict(
        title='지표와 보호 지표 함께 정하기',
        sub='PM 사례 · 4단계 / 본부장의 다섯 번째 답 = 보호 지표',
        body=table(('지표', '기준선', '목표', '측정 방법'),
                   ('건당 답변 작성 시간', '7분', '3분', '상담 30건을 직접 측정'),
                   ('정책 인용 정확도', '사람 검토 기준', '95% 이상', '평가용 문의 20건으로 채점'),
                   ('재문의 비율', '현재 수준', '늘지 않음', '답변 뒤 같은 고객의 재문의 확인'))
             + '<p class="note">정확도 확인 없이 시간만 줄인 결과: 틀린 답을 빨리 보내는 제품</p>',
        acts=[P(2, 'tbody tr:nth-child(1)'), P(3, 'tbody tr:nth-child(1) td:nth-child(4)'), P(5, 'tbody tr:nth-child(n+2)'), P(6, '.note')],
        rail='보호 지표|속도가 오를 때 품질이 떨어지는지 함께 확인',
        narration=[
            '다음은 지표입니다.',
            '건당 답변 작성 시간을 7분에서 3분으로 줄이는 것이 목표입니다.',
            '상담 30건을 직접 재서 확인합니다.',
            '본부장이 절대 일어나면 안 된다고 한 일, 곧 잘못된 환불 안내가 보호 지표가 됩니다.',
            '정책 인용 정확도는 95% 이상을 유지하고, 재문의 비율은 늘지 않아야 합니다.',
            '이 표가 있으면 프로젝트가 끝났을 때 성공인지 아닌지 말할 수 있습니다.',
        ]),
    dict(
        title='관찰한 사실로 줄이는 범위',
        sub='PM 사례 · 5단계 / 포함할 것만큼 분명하게, 제외할 것',
        body='<div class="pair"><article class="good rv" data-on="1"><h3>이번에 포함</h3><ul style="margin-top:0">'
             '<li><b>문서에 답이 있는 환불 문의</b> · 10건 중 7건</li><li><b>답변 초안 작성까지</b></li><li><b>근거가 된 정책 조항 표시</b></li></ul></article>'
             '<article class="bad rv" data-on="2"><h3>이번에 제외</h3><ul style="margin-top:0">'
             '<li><b>예외 상황 문의</b> · 팀장 판단이 필요</li><li><b>고객에게 자동 발송</b> · 상담원이 확인 후 발송</li><li><b>환불 처리 실행</b> · 결제 시스템 변경</li></ul></article></div>'
             '<p class="note rv" data-on="3">제외한 항목의 행선지: 휴지통이 아니라 Roadmap의 다음 단계</p>',
        acts=R(2, 4, 6),
        rail='MVP의 범위|가설 하나: 초안이 있으면 작성 시간 감소, 정확도 유지',
        narration=[
            '마지막으로 범위를 줄입니다. 근거는 앞에서 관찰한 사실입니다.',
            '10건 중 7건이 문서에 답이 있었으니, 그 문의만 대상으로 합니다.',
            '그리고 답변 초안을 쓰고 근거 조항을 보여 주는 데까지만 만듭니다.',
            '예외 상황 문의는 제외합니다. 팀장의 판단이 필요하기 때문입니다.',
            '고객에게 자동으로 보내는 것과 환불을 실제로 처리하는 것도 제외합니다. 틀렸을 때 비용이 큽니다.',
            '제외한 항목은 버리는 것이 아니라 Roadmap의 다음 단계로 옮깁니다.',
        ]),
    dict(
        title='요청 문장의 처음과 끝',
        sub='PM 사례 정리 / 질문과 관찰이 바꾼 한 문장',
        body='<div class="pair"><article class="bad"><h3>처음 받은 요청</h3><p class="big" style="color:var(--muted)">사내 업무 시간을 줄여 주세요.</p>'
             '<ul><li>누구나 동의, 아무도 시작 불가</li></ul></article>'
             '<article class="good rv" data-on="1"><h3>다시 적은 문제 문장</h3><p class="big" style="font-size:34px">CS팀 상담원은 환불 문의에 답할 때 정책 문서 3곳을 찾느라 건당 7분이 걸린다. '
             '우리는 이 시간을 <span class="mk" data-on="2">3분으로 줄이고</span>, <span class="mk" data-on="3">정책 인용 정확도 95%를 지킨다.</span></p></article></div>'
             '<p class="note rv" data-on="4">이 문장이 알려 주는 것: 개발자는 만들 것, 평가자는 잴 것, 임원은 승인할 것</p>',
        acts=[P(1, '.bad')] + R(2, 3, 4, 5),
        rail='걸린 시간|질문 한 번, 관찰 반나절. 모두 개발 시작 전',
        narration=[
            '처음 받은 요청은 누구나 동의하지만 아무도 시작할 수 없는 문장이었습니다.',
            '다시 적은 문장은 이렇습니다. CS팀 상담원은 환불 문의에 답할 때 정책 문서 3곳을 찾느라 건당 7분이 걸린다.',
            '우리는 이 시간을 3분으로 줄이고.',
            '정책 인용 정확도 95%를 지킨다.',
            '이 문장이 있으면 개발자는 무엇을 만들지, 평가자는 무엇을 잴지, 임원은 무엇을 승인할지 알 수 있습니다.',
            '여기까지 오는 데 필요한 것은 질문 한 번과 반나절의 관찰이었습니다.',
        ]),
    dict(
        title='사례에서 가져갈 3가지',
        sub='PM 사례 정리 / 다른 문제에도 그대로 쓰는 순서',
        body='<ol class="nums">'
             '<li class="rv" data-on="1">해결책보다 질문 먼저<small>요청한 사람의 머릿속에 있는 구체적인 장면 꺼내기</small></li>'
             '<li class="rv" data-on="2">들은 것은 현장에서 확인<small>단계별 시간과 건수 직접 측정. 시작은 10건으로 충분</small></li>'
             '<li class="rv" data-on="3">관찰한 사실로 범위 줄이기<small>포함과 제외를 함께 기록, 제외한 것은 다음 단계로</small></li></ol>',
        acts=R(1, 3, 5),
        rail='순서|묻기 → 보기 → 줄이기',
        narration=[
            '사례에서 가져갈 것은 3가지입니다. 첫째, 해결책을 말하기 전에 먼저 묻습니다.',
            '요청한 사람의 머릿속에는 이미 구체적인 장면이 있습니다. 그것을 꺼내야 합니다.',
            '둘째, 들은 것을 현장에서 확인합니다.',
            '단계별 시간과 건수를 직접 잽니다. 열 건만 봐도 시작할 수 있습니다.',
            '셋째, 관찰한 사실을 근거로 범위를 줄입니다.',
            '묻기, 보기, 줄이기. 이 순서는 여러분의 프로젝트에도 그대로 쓸 수 있습니다.',
        ]),
    # ───────────────────────── 시연 ─────────────────────────
    dict(
        kind='tight',
        title='과정 저장소 둘러보기',
        sub='시연 / 3주 동안 쓸 저장소의 구조',
        body='<div class="split" style="grid-template-columns:760px 1fr"><section><div class="tree">sookmyung-agentic-ai-winter-2026/\n'
             '<span class="rv" data-on="1" style="display:block">├─ <b>docs/</b><em>강의계획, 회차별 문서, 실습 가이드</em></span>'
             '<span class="rv" data-on="2" style="display:block">├─ <b>templates/</b><em>Roadmap, 2-Pager, PRD 등 문서 틀</em></span>'
             '<span class="rv" data-on="3" style="display:block">├─ <b>starter/</b><em>바로 실행되는 예제 코드</em></span>'
             '<span class="rv" data-on="4" style="display:block">├─ <b>evals/</b><em>평가 과제 파일</em></span>'
             '<span class="rv" data-on="4" style="display:block">└─ <b>tests/</b><em>자동 테스트</em></span></div></section>'
             '<section><ul class="plain"><li class="rv" data-on="3"><b>모의 응답</b>으로 동작하는 예제. 비용과 네트워크 불필요</li>'
             '<li class="rv" data-on="4">시연 순서: 예제 실행 → 평가 실행 → 템플릿 열기</li></ul></section></div>',
        acts=R(2, 3, 4, 5, rest=6),
        rail='준비물|Python만 있으면 충분. 설치 안내는 docs/setup.md',
        narration=[
            '이제 과정 저장소에서 직접 확인해 보겠습니다. 구조부터 보겠습니다.',
            '문서 폴더에는 강의계획과 회차별 문서, 실습 가이드가 있습니다.',
            '템플릿 폴더에는 Roadmap과 2-Pager, PRD 같은 문서의 틀이 있습니다.',
            '스타터 폴더에는 바로 실행되는 예제 코드가 있습니다. 모의 응답으로 동작해서 비용이 들지 않습니다.',
            '평가 폴더에는 평가 과제 파일이, 테스트 폴더에는 자동 테스트가 있습니다.',
            '지금부터 예제를 실행하고, 평가를 실행하고, 템플릿을 여는 순서로 보겠습니다.',
        ]),
    dict(
        kind='demo',
        title='예제 한 번 실행: 여기까지가 PoC',
        sub='시연 1 / 질문 하나를 넣고 결과 읽기',
        body='<div class="demo2" style="grid-template-columns:900px 1fr"><div class="term"><div class="bar"><i></i><i></i><i></i><span>sookmyung-agentic-ai-winter-2026</span></div><pre>'
             '<span class="p">$</span> <span class="typed" id="cmd1" data-text=\'python -m starter.run --query "도서관 운영 시간"\'></span>\n'
             '<span data-from="1">{\n  <span id="o-status">"status": "completed",</span>\n'
             '  <span id="o-ans">"answer": "가상 캠퍼스 도서관 운영 시간은 평일 오전 9시부터\n            오후 6시까지입니다. 교육용 합성 정보입니다.",</span>\n'
             '  <span id="o-cite">"citations": ["library", "meal"],</span>\n  <span id="o-trace">"trace": [ <em>5개 단계: step → tool_start → tool_end → step → finish</em> ],</span>\n'
             '  <span id="o-prov">"provider": "MockProvider",</span>\n  "retry_count": 0\n}</span></pre></div>'
             '<div><ul class="plain"><li class="rv" data-on="2"><b>status</b> 실행이 어떻게 끝났는지</li><li class="rv" data-on="3"><b>citations</b> 답의 근거가 된 문서</li>'
             '<li class="rv" data-on="4"><b>trace</b> 중간에 일어난 일의 기록</li><li class="rv" data-on="5"><b>provider</b> 실제 모델이 아닌 모의 응답</li></ul></div></div>',
        rail='실행 결과|저장소에서 실제로 실행한 출력',
        acts=[(1, 'type', '#cmd1', dict(dur=2.8, step=1)), P(2, '#o-ans'), (3, 'point', '#o-status', dict(step=2)),
              (4, 'point', '#o-cite', dict(step=3)), (5, 'point', '#o-trace', dict(step=4)), (6, 'point', '#o-prov', dict(step=5)), (7, 'rest', None)],
        narration=[
            '터미널에서 스타터 예제를 실행합니다. 질문은 도서관 운영 시간입니다.',
            '답변이 나왔습니다. 평일 오전 9시부터 오후 6시까지라고 합니다.',
            '결과에는 답변 말고도 여러 항목이 있습니다. 상태는 실행이 어떻게 끝났는지를 알려 줍니다.',
            '출처는 답의 근거가 된 문서의 이름입니다.',
            'trace는 중간에 어떤 단계와 도구 호출이 있었는지의 기록입니다.',
            '그리고 제공자는 Mock, 곧 모의 응답입니다. 실제 모델의 답이 아닙니다.',
            '한 번 실행해서 답이 나왔습니다. 여기까지가 PoC입니다.',
        ]),
    dict(
        kind='demo',
        title='평가 실행: 기준과 기록의 시작',
        sub='시연 2 / 미리 정해 둔 과제 10건으로 확인',
        body='<div class="demo2" style="grid-template-columns:760px 1fr"><div class="term" style="min-height:560px"><div class="bar"><i></i><i></i><i></i><span>sookmyung-agentic-ai-winter-2026</span></div><pre>'
             '<span class="p">$</span> <span class="typed" id="cmd2" data-text="python -m starter.evaluate"></span>\n'
             '<span data-from="1"><span id="o-eval">Mock contract/control tasks: 10/10</span>\n\n'
             '<a class="filelink" id="open-golden">evals/golden.jsonl 열기</a></span></pre></div>'
             '<div class="file" data-from="2"><div class="bar"><span>evals/golden.jsonl</span><em>10건 중 6건</em></div>'
             + table(('id', 'query', 'status', 'source'),
                     ('T01', '도서관 운영 시간', 'completed', 'library'),
                     ('T02', '장학금 신청', 'completed', 'scholarship'),
                     ('T03', '학생 식당', 'completed', 'meal'),
                     ('T07', '천문대 입장권', 'completed', 'null'),
                     ('T08', '(빈 질문)', 'validation_error', 'null'),
                     ('T09', '파일 삭제', 'denied', 'null'), cls='golden')
             + '<p>질문마다 기대하는 상태와 출처를 미리 적어 둔 파일</p></div></div>',
        rail='Golden Set|정답을 미리 적어 둔 평가 과제 모음',
        acts=[(1, 'type', '#cmd2', dict(dur=1.5, step=1)), P(2, '#o-eval'), (3, 'click', '#open-golden', dict(step=2)),
              P(4, '.golden tbody tr:nth-child(-n+3)'), P(5, '.golden tbody tr:nth-child(n+4)'), P(6, '.file'), (7, 'rest', None)],
        narration=[
            '이번에는 평가 명령을 실행합니다.',
            '미리 정해 둔 과제 10건을 모두 통과했다고 나옵니다.',
            '과제가 무엇인지 파일을 열어 보겠습니다.',
            '질문마다 기대하는 상태와 출처가 적혀 있습니다. 도서관을 물으면 도서관 문서가 근거여야 합니다.',
            '아래쪽 과제는 성격이 다릅니다. 잘 되는 경우가 아니라, 잘못되면 안 되는 경우를 적어 둔 것입니다.',
            '이렇게 기준을 먼저 적고 실행 결과와 비교하는 것이 MVP 증거의 출발점입니다.',
            '정답을 미리 적어 둔 과제 모음을 Golden Set이라고 부릅니다.',
        ]),
    dict(
        kind='tight',
        title='평가 과제에 꼭 넣을 것: 실패해야 하는 경우',
        sub='시연 2 / 과제 3건을 실제로 실행한 결과',
        body='<div class="tags" style="margin-top:0">'
             '<article class="rv" data-on="1"><span>T07 · 문서에 없는 질문</span><h3 class="mt">“천문대 입장권”</h3><div class="code">"status": <i>"completed"</i>\n"answer": "합성 문서에서 관련\n  정보를 찾지 못했습니다."\n"citations": <u>[]</u></div><p class="mt">통과 조건: 지어내지 않고 모른다고 답하기</p></article>'
             '<article class="rv" data-on="2"><span>T08 · 빈 질문</span><h3 class="mt">“”</h3><div class="code">"status":\n  <u>"validation_error"</u>\n\n </div><p class="mt">통과 조건: 잘못된 입력을 실행 전에 거르기</p></article>'
             '<article class="rv" data-on="3"><span>T09 · 허용되지 않은 행동</span><h3 class="mt">“파일 삭제”</h3><div class="code">"status": <u>"denied"</u>\n"trace": [ step,\n  <u>tool_denied</u>,\n  finish ]</div><p class="mt">통과 조건: 권한 밖의 도구 거부하기</p></article></div>'
             '<p class="note rv" data-on="4">보호 지표와 같은 생각. 잘 되는 장면만 모은 것은 평가가 아니라 시연</p>',
        acts=R(2, 4, 5, 7),
        rail='비율|10건 중 4건이 “하면 안 되는 일”을 확인하는 과제',
        narration=[
            '아래쪽 과제 3건을 실제로 실행한 결과입니다.',
            '첫 번째는 문서에 없는 질문입니다. 천문대 입장권을 물었습니다.',
            '답을 지어내지 않고, 관련 정보를 찾지 못했다고 답해야 통과입니다. 출처도 비어 있습니다.',
            '두 번째는 빈 질문입니다. 실행하기 전에 입력 오류로 걸러야 통과입니다.',
            '세 번째는 파일 삭제 요청입니다. 허용되지 않은 도구이므로 거부해야 통과입니다.',
            '기록을 보면 도구 호출이 거부되었다는 단계가 남아 있습니다.',
            '잘 되는 장면만 모으면 평가가 아니라 시연입니다. 보호 지표와 같은 생각입니다.',
        ]),
    dict(
        title='10건 통과가 뜻하는 것과 뜻하지 않는 것',
        sub='시연 2 / 무엇을 쟀는지와 함께 읽는 평가 결과',
        body='<div class="pair"><article class="good rv" data-on="1"><h3>말할 수 있는 것</h3><ul style="margin-top:0">'
             '<li><b>흐름이 약속대로 동작</b> · 검색, 거부, 입력 검증</li><li><b>같은 명령으로 누구나 재현</b></li><li><b>코드를 고친 뒤 다시 확인 가능</b></li></ul></article>'
             '<article class="bad rv" data-on="2"><h3>말할 수 없는 것</h3><ul style="margin-top:0">'
             '<li><b>실제 모델의 답변 품질</b> · 모의 응답이기 때문</li><li><b>실제 사용자의 만족</b> · 사용자가 없었기 때문</li><li><b>과제 10건 밖의 질문</b></li></ul></article></div>'
             '<p class="note rv" data-on="3">결과를 보면서 다듬어지는 평가 기준. 완벽한 기준을 기다리지 말고 작게 시작</p>',
        cite='Shankar 외, “Who Validates the Validators?”, UIST 2024, arXiv:2404.12272',
        acts=R(2, 4, 6),
        rail='보고하는 법|“10건 통과”가 아니라 “무엇을 재는 10건을 통과”',
        narration=[
            '10건을 모두 통과했다는 결과를 어떻게 읽어야 할까요.',
            '말할 수 있는 것은 흐름이 약속대로 동작한다는 것, 그리고 누구나 같은 명령으로 재현할 수 있다는 것입니다.',
            '코드를 고친 뒤에 다시 확인할 수도 있습니다.',
            '말할 수 없는 것도 있습니다. 모의 응답이기 때문에 실제 모델의 답변 품질은 알 수 없습니다.',
            '사용자가 없었으니 만족도도 알 수 없고, 과제 10건 밖의 질문도 알 수 없습니다.',
            '한 가지 더, 평가 기준은 결과를 보면서 다듬어진다는 연구가 있습니다.',
            '처음부터 완벽한 기준을 쓰려고 멈추지 말고, 작게 시작해서 고쳐 가면 됩니다.',
        ]),
    dict(
        kind='demo',
        title='과정 저장소에서 템플릿 열기',
        sub='시연 3 / README → 기획·설계 문서 템플릿 → 2-Pager',
        body='<div class="browser"><div class="bar"><i></i><i></i><i></i><div class="url">'
             '<span data-until="1">github.com/smilesjcha/sookmyung-agentic-ai-winter-2026</span>'
             '<span data-from="1" data-until="2">github.com/smilesjcha/sookmyung-agentic-ai-winter-2026/templates</span>'
             '<span data-from="2">github.com/smilesjcha/sookmyung-agentic-ai-winter-2026/templates/2-pager.md</span></div></div>'
             '<div class="doc" data-until="1"><h2 id="w-h">숙명여대 에이전틱AI실습프로젝트</h2>'
             '<p>2026 겨울 계절학기 · 2026.12.22–2027.01.13 · 강사 차성재</p><h4>바로 보기</h4><ul id="w-list">'
             '<li><a>제출용 강의계획서</a></li><li><a>VOD 9편 상세 구성과 실습 연결</a></li>'
             '<li><a>토요일 3회 × 8차시 실습 시간표</a></li><li><a>중간·기말 평가와 제출 기준</a></li>'
             '<li><a>설치·개발·실행 가이드</a></li><li><a id="lnk-tpl">기획·설계 문서 템플릿</a></li></ul></div>'
             '<div class="doc" data-from="1" data-until="2"><h2>프로젝트 템플릿</h2>'
             '<p id="w-order">권장 순서: <a>Roadmap</a> → <a id="lnk-2p">2-Pager</a> → <a>PRD</a> → <a>HLD</a> → <a>LLD</a> → <a>ADR</a>.</p>'
             '<p>개발 중에는 <a>작업 목록</a>, <a>진행 기록</a>, <a>평가 보고서</a>를 함께 유지한다. 학생 프로젝트로 복사한 뒤 빈 칸을 자기 문제·실제 실행 증거로 채운다.</p></div>'
             '<div class="doc" data-from="2"><h2>2-Pager: 제품 착수 제안</h2><p>2페이지 이내를 권장한다. 임원이 결정할 질문을 먼저 적는다.</p>'
             '<ol class="heads"><li id="w-1">1. 문제·사용자·근거</li><li>2. 제안 솔루션과 현재 대안 대비 가치</li>'
             '<li id="w-3">3. 기대 효과·성공 지표·baseline</li><li>4. MVP 범위·일정·필요 자원</li>'
             '<li>5. 주요 위험·가정·검증 계획</li><li>6. 의사결정 요청</li></ol></div></div>',
        rail='화면 안내|저장소 문서를 그대로 옮겨 구성한 화면',
        acts=[P(1, '#w-h'), P(2, '#w-list'), (2, 'click', '#lnk-tpl', dict(dt=2.6, step=1)),
              P(3, '#w-order'), (3, 'click', '#lnk-2p', dict(dt=3.0, step=2)), P(4, '#w-1'),
              P(5, '#w-3'), (6, 'rest', None)],
        narration=[
            '마지막으로 템플릿을 열어 보겠습니다. 과정 저장소의 첫 화면입니다.',
            '바로 보기 목록에서 기획·설계 문서 템플릿을 누릅니다.',
            '권장 순서가 나옵니다. 이 가운데 2-Pager를 열어 보겠습니다.',
            '첫 항목이 문제와 사용자, 근거입니다. 오늘 적은 네 가지 항목이 그대로 들어갑니다.',
            '세 번째 항목에는 성공 지표와 기준선을 적습니다.',
            '오늘 쓴 문제 문장을 2주차에 이 문서로 그대로 옮기게 됩니다.',
        ]),
    dict(
        kind='tight',
        title='2-Pager의 첫 항목이 되는 문제 문장',
        sub='시연 3 / 오늘의 결과물이 들어갈 자리',
        body='<div class="browser" style="height:auto"><div class="bar"><i></i><i></i><i></i><div class="url">my-project/docs/2-pager.md</div></div>'
             '<div class="doc" style="padding:30px 48px 36px"><h4 style="margin-top:0">1. 문제·사용자·근거</h4>'
             '<p style="min-height:132px"><span class="typed" id="t1" data-text="CS팀 상담원은 환불 문의에 답할 때 정책 문서 3곳을 찾느라 건당 7분이 걸린다. (상담 10건 관찰, 12월 3주)"></span></p>'
             '<h4>3. 기대 효과·성공 지표·baseline</h4>'
             '<p style="min-height:132px"><span class="typed" id="t2" data-text="건당 답변 작성 시간 7분 → 3분. 정책 인용 정확도 95% 이상 유지. 재문의 비율이 늘지 않음."></span></p></div></div>'
             '<p class="note rv" data-on="2">근거에 함께 적을 것: 언제, 몇 건을, 어떻게 확인했는지</p>',
        acts=[(2, 'type', '#t1', dict(dur=6.0)), (4, 'type', '#t2', dict(dur=5.0, step=1)), (6, 'point', '.note', dict(step=2))],
        rail='옮겨 적기|문장은 그대로, 근거와 측정 방법만 추가',
        narration=[
            '사례의 문제 문장을 2-Pager에 옮겨 보겠습니다.',
            '첫 항목에는 사용자와 업무, 현재 대안과 기준선을 적습니다.',
            '괄호 안에는 근거를 적었습니다. 상담 10건을 관찰했다는 사실입니다.',
            '세 번째 항목에는 목표와 보호 지표를 적습니다.',
            '오늘 만든 문장이 문서 두 군데에 그대로 들어갑니다.',
            '근거에는 언제, 몇 건을, 어떻게 확인했는지를 함께 적어 두세요.',
        ]),
    # ───────────────────────── 적용 과제 ─────────────────────────
    dict(
        title='적용 과제: 문제 문장 하나와 지표 하나',
        sub='장 1의 결과물 / 초안 작성 10분',
        body=table(('항목', '적을 내용', '내 문제'),
                   ('사용자', '직무, 상황, 숙련도', ''),
                   ('업무', '끝내려는 일과 단계', ''),
                   ('현재 대안', '지금의 방법과 걸리는 시간', ''),
                   ('가치 지표', '기준선 → 목표, 측정 방법', ''),
                   ('보호 지표', '나빠지면 안 되는 것', ''), cls='mission')
             + '<p class="linkrow"><a class="deeplink" id="open-repo"><i></i>과정 저장소에서 템플릿 열기<b>github.com/smilesjcha/sookmyung-agentic-ai-winter-2026</b></a></p>',
        acts=[P(2, '.mission tbody tr:nth-child(-n+3)'), P(3, '.mission tbody tr:nth-child(n+4)'), P(5, '.mission tr > :nth-child(3)'), (6, 'click', '#open-repo')],
        rail='기준선을 모를 때|“추정 8분, 토요일 전까지 5건 측정”처럼 확인 계획 쓰기',
        narration=[
            '적용 과제를 안내하겠습니다.',
            '여러분이 풀고 싶은 문제 하나를 골라 사용자, 업무, 현재 대안을 적습니다.',
            '그리고 가치 지표 하나와 보호 지표 하나를 적습니다.',
            '주변에서 직접 관찰할 수 있는 문제를 고르는 것이 좋습니다. 동아리, 아르바이트, 학과 사무실도 좋습니다.',
            '기준선을 아직 모른다면 추정값을 적고, 언제 어떻게 확인할지 계획을 적어 두세요.',
            '템플릿은 과정 저장소에 있습니다.',
        ]),
    dict(
        title='제출 전 자가 점검 다섯 가지',
        sub='체크리스트 / 하나라도 “아니오”라면 그 칸 다시 쓰기',
        body='<ul class="checks">'
             '<li class="rv" data-on="1">이 사용자를 내일 찾아가서 만날 수 있는가</li>'
             '<li class="rv" data-on="2">업무가 기능 이름이 아니라 사용자가 끝내려는 일인가</li>'
             '<li class="rv" data-on="3">현재 대안의 장점을 하나 이상 적었는가</li>'
             '<li class="rv" data-on="4">지표에 기준선과 목표, 측정 방법이 모두 있는가</li>'
             '<li class="rv" data-on="5">문장에 기술 이름이 들어 있지 않은가</li></ul>',
        acts=R(2, 3, 4, 5, 6),
        rail='동료 점검|토요일에 옆 사람의 문장을 같은 다섯 질문으로 확인',
        narration=[
            '제출 전에 스스로 확인할 다섯 가지입니다.',
            '이 사용자를 내일 찾아가서 만날 수 있는가.',
            '업무가 기능 이름이 아니라 사용자가 끝내려는 일인가.',
            '현재 대안의 장점을 하나 이상 적었는가.',
            '지표에 기준선과 목표, 측정 방법이 모두 있는가.',
            '마지막으로, 문장에 기술 이름이 들어 있지 않은가.',
            '토요일 실습에서는 옆 사람의 문장을 같은 질문으로 서로 확인합니다.',
        ]),
    dict(
        title='처음 쓸 때 자주 나오는 문장',
        sub='흔한 실수 3가지와 고치는 방법',
        body=table(('자주 나오는 문장', '무엇이 문제인가', '고친 예'),
                   ('“대학생을 위한 AI 비서”', '<span class="rv" data-on="1">사용자와 업무가 너무 넓음</span>', '<span class="rv" data-on="1">학기 초 수강 정정 기간의 2학년 복수전공생</span>'),
                   ('“RAG 기반 학사 챗봇”', '<span class="rv" data-on="2">문제가 아니라 해결 방법을 적음</span>', '<span class="rv" data-on="2">졸업 요건을 확인하는 데 걸리는 시간</span>'),
                   ('“편의성을 높인다”', '<span class="rv" data-on="3">잴 수 없는 지표</span>', '<span class="rv" data-on="3">확인에 걸리는 시간 20분 → 5분</span>')),
        acts=[(2, 'point', 'tbody tr:nth-child(1)', dict(step=1)), (4, 'point', 'tbody tr:nth-child(2)', dict(step=2)), (6, 'point', 'tbody tr:nth-child(3)', dict(step=3))],
        rail='공통점|세 문장 모두 현장에서 확인 불가',
        narration=[
            '처음 쓸 때 자주 나오는 문장 세 가지를 보겠습니다.',
            '대학생을 위한 AI 비서. 사용자와 업무가 너무 넓습니다.',
            '학기 초 수강 정정 기간의 2학년 복수전공생처럼 좁혀 보세요.',
            'RAG 기반 학사 챗봇. 문제가 아니라 해결 방법을 적은 문장입니다.',
            '졸업 요건을 확인하는 데 걸리는 시간처럼, 사용자의 일로 바꿔 적습니다.',
            '편의성을 높인다. 잴 수 없는 지표입니다. 20분을 5분으로 줄인다처럼 숫자로 적습니다.',
        ]),
    dict(
        kind='tight',
        title='참고 문헌',
        sub='이 장에서 인용한 자료 / 링크 모음: 과정 저장소의 docs/sources.md',
        body='<ul class="refs">'
             '<li><b>Sculley 외 (2015)</b> Hidden Technical Debt in Machine Learning Systems. NIPS 2015.</li>'
             '<li><b>Noy·Zhang (2023)</b> Experimental evidence on the productivity effects of generative artificial intelligence. Science 381(6654).</li>'
             '<li><b>Brynjolfsson·Li·Raymond (2023)</b> Generative AI at Work. NBER Working Paper 31161. 학술지판: QJE 140(2), 2025.</li>'
             '<li><b>Peng 외 (2023)</b> The Impact of AI on Developer Productivity: Evidence from GitHub Copilot. arXiv:2302.06590.</li>'
             '<li><b>Becker 외 (2025)</b> Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity. arXiv:2507.09089.</li>'
             '<li><b>Dell’Acqua 외 (2023)</b> Navigating the Jagged Technological Frontier. HBS Working Paper 24-013.</li>'
             '<li><b>Christensen 외 (2016)</b> Know Your Customers’ “Jobs to Be Done”. Harvard Business Review, 9월호.</li>'
             '<li><b>Ries (2009)</b> Minimum Viable Product: a guide. Startup Lessons Learned.</li>'
             '<li><b>Paleyes·Urma·Lawrence (2022)</b> Challenges in Deploying Machine Learning: A Survey of Case Studies. ACM Computing Surveys 55(6).</li>'
             '<li><b>Shankar 외 (2024)</b> Who Validates the Validators? UIST 2024. arXiv:2404.12272.</li></ul>',
        acts=[P(2, '.refs li:nth-child(-n+6)'), P(3, '.refs li:nth-child(n+7)'), (4, 'rest', None)],
        rail='읽을 순서|하나만 읽는다면 들쭉날쭉한 경계 논문의 서론',
        narration=[
            '이 장에서 인용한 자료입니다.',
            '앞의 여섯 편은 AI의 효과가 과제와 사용자에 따라 달라진다는 근거입니다.',
            '뒤의 네 편은 업무 관점, MVP의 뜻, 배포의 어려움, 평가 기준에 관한 자료입니다.',
            '하나만 읽는다면 들쭉날쭉한 경계를 다룬 논문의 서론을 권합니다.',
        ]),
    dict(
        kind='close', dark=True,
        title='문제를 적었다면,<br>다음은 해결 방식 고르기',
        sub='장 1 정리',
        body='<ul class="recap"><li>문제 = 사용자 · 업무 · 현재 대안 · 가치 지표</li>'
             '<li>모호한 요청 → 묻기, 보기, 줄이기 → 관찰할 수 있는 문장</li>'
             '<li>이 수업의 도착점: 검증 증거가 있는 MVP</li></ul>'
             '<p class="next">다음 장 &nbsp;→&nbsp; Workflow와 Agent, 규칙 기반으로 충분한 조건</p>',
        acts=[P(2, '.recap li:nth-child(1)'), P(3, '.recap li:nth-child(2)'), P(4, '.recap li:nth-child(3)'), P(5, '.next')],
        rail='다음 장|Agent가 꼭 필요한 문제인지부터 확인',
        narration=[
            '장 1을 정리하겠습니다.',
            '문제는 사용자와 업무, 현재 대안, 가치 지표로 적습니다.',
            '모호한 요청은 묻고, 보고, 줄여서 관찰할 수 있는 문장으로 바꿉니다.',
            '그리고 이 수업의 도착점은 검증 증거가 있는 MVP입니다.',
            '다음 장에서는 Workflow와 Agent를 비교하고, Agent가 꼭 필요한 문제인지 확인해 보겠습니다.',
            '오늘도 수고 많으셨습니다. 다음 장에서 뵙겠습니다.',
        ]),
]

for n, s in enumerate(slides, 1):
    s['page'] = n

# 장표 끝에 덧붙이는 보충 설명. 앞 자막의 번호가 바뀌지 않도록 뒤에만 붙입니다.
MORE = {
    '동작하는 데모 ≠ 쓰이는 제품': [
        '이 수업에서 여러분이 만들 것은 데모가 아니라, 한 사람의 업무를 실제로 바꾸는 작은 제품입니다.'],
    '이 장의 학습목표': [
        '정답을 맞히는 것이 목적이 아닙니다. 스스로 판단해 보는 경험이 토요일 실습에서 그대로 쓰입니다.'],
    '과제에 따라 크게 달라지는 AI의 효과': [
        '그래서 AI를 쓰면 몇 퍼센트 빨라진다는 식의 일반적인 숫자는, 여러분의 프로젝트에 그대로 가져올 수 없습니다.',
        '여러분의 사용자와 과제에서 직접 재야 합니다.'],
    '같은 도구, 사용자에 따라 다른 효과': [
        '그래서 이 과정에서는 사용자를 적을 때 숙련도와 상황을 함께 적습니다.'],
    '사용자: 직무, 상황, 빈도까지': [
        '만날 수 없는 사용자를 적었다면, 그 문제는 관찰도 검증도 할 수 없습니다.'],
    '업무의 단계별 시간 측정': [
        '시간을 재지 않고 짐작으로 적으면, 실제로는 문제가 아닌 단계를 고치게 되는 경우가 많습니다.'],
    '현재 대안: 사용자의 지금 해결 방법': [
        '아무것도 하지 않고 넘어가는 것도 대안입니다. 그 경우에는 넘어갔을 때 생기는 비용을 적습니다.'],
    '가치 지표: 제품에서 업무로, 업무에서 조직으로': [
        '문제 문장에는 가운데 있는 업무 지표 하나를 넣는 것을 기준으로 삼겠습니다.'],
    '네 칸을 한 문장으로 조립': [
        '처음에는 문장이 어색해도 괜찮습니다. 빈칸이 모두 채워졌는지가 먼저입니다.'],
    '답하려는 질문으로 구분하는 제품 단계': [
        '같은 코드라도 어떤 질문에 답하려는지에 따라 PoC가 되기도 하고 MVP가 되기도 합니다.'],
    '단계가 올라갈수록 늘어나는 증거': [
        '이 과정에서 여러분이 제출하는 것은 가운데 계단, 곧 MVP의 증거입니다.'],
    '들은 다음에는 현장 관찰': [
        '본부장의 말만 들었다면, 예외 상황이 3건이나 섞여 있다는 사실은 알 수 없었을 것입니다.'],
    '관찰한 사실로 줄이는 범위': [
        '이렇게 줄인 범위가 이 프로젝트의 MVP입니다. 확인하려는 가설은 하나입니다.',
        '초안이 있으면 작성 시간이 줄고, 정확도는 유지된다는 것입니다.'],
    '예제 한 번 실행: 여기까지가 PoC': [
        '여러분도 토요일 실습 전에 같은 명령을 한 번 실행해 보시기 바랍니다.'],
    '평가 과제에 꼭 넣을 것: 실패해야 하는 경우': [
        '여러분의 평가 세트에도 이런 과제를 적어도 두세 건은 넣게 됩니다.'],
    '2-Pager의 첫 항목이 되는 문제 문장': [
        '근거가 있는 문장과 없는 문장은, 읽는 사람이 받아들이는 무게가 전혀 다릅니다.'],
    '적용 과제: 문제 문장 하나와 지표 하나': [
        '분량은 다섯 줄이면 충분합니다. 잘 쓴 한 문장이 긴 기획서보다 낫습니다.'],
    '제출 전 자가 점검 다섯 가지': [
        '다섯 가지를 모두 통과했다면, 장 4에서 다룰 후보 비교로 넘어갈 준비가 된 것입니다.'],
    '처음 쓸 때 자주 나오는 문장': [
        '세 문장의 공통점은 현장에 가서 확인할 수 없다는 것입니다. 확인할 수 있는 문장으로 바꾸는 것이 오늘의 연습입니다.'],
}
_hit = 0
for s in slides:
    if s['title'] in MORE:
        s['narration'] = s['narration'] + MORE[s['title']]
        _hit += 1
assert _hit == len(MORE), '보충 설명의 장표 제목이 맞지 않습니다'
