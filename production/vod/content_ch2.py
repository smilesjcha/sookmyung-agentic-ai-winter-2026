"""V01 장 2 (30분): Workflow와 Agent. 장표 본문과 내레이션.

장면 순서: 도입 → 용어 → 자율성의 단계 → 비용과 위험 → 판단 기준 → PM 사례 → 시연 → 적용 과제.
"""
from content_ch1 import COURSE, FAKE, P, R, chain, flow, split, table
from content_ch1 import SPOKEN as BASE

EPISODE = 'V01 · 장 2'
TITLE = 'Agentic AI 제품 라이프사이클과 문제 선정'
TOPIC = 'Workflow와 Agent'

SPOKEN = [('agent loop', '에이전트 루프'), ('설계 A', '설계 에이'), ('설계 B', '설계 비'), ('설계 C', '설계 씨'), ('B와 C', '비와 씨'), ('A와 B는', '에이와 비는'), ('C만', '씨만'), ('B가', '비가'), ('C는', '씨는'), ('C가', '씨가'), ('ReAct', '리액트'), ('ADR', '에이디알'), ('if', '이프'), ('max_steps', '맥스 스텝스'),
          ('step_limit', '스텝 리밋'), ('1단계', '일 단계'), ('2단계', '이 단계'), ('5단계', '다섯 단계'),
          ('10단계', '열 단계'), ('20단계', '스무 단계'), ('8번', '여덟 번'), ('4개', '네 개'), ('5번', '다섯 번'),
          ('1개', '한 개'), ('7개월', '칠 개월'), ('50분', '오십 분'), ('3번', '세 번'), ('0단계', '영 단계'),
          ('3종류', '세 종류'), ('2종류', '두 종류'), ('4종류', '네 종류')] + [
    p for p in BASE if p[0] not in ('3단계',)] + [('3단계', '삼 단계')]


def term(cmd_id, cmd, out, right='', cols='900px 1fr', minh=600, name='sookmyung-agentic-ai-winter-2026'):
    """터미널 화면. cmd는 타이핑되고, out은 1단계에서 나타납니다."""
    return (f'<div class="demo2" style="grid-template-columns:{cols}"><div class="term" style="min-height:{minh}px">'
            f'<div class="bar"><i></i><i></i><i></i><span>{name}</span></div><pre>'
            f'<span class="p">$</span> <span class="typed" id="{cmd_id}" data-text=\'{cmd}\'></span>\n'
            f'<span data-from="1">{out}</span></pre></div><div>{right}</div></div>')


LOOP = ('<div class="loopback rv" data-on="{k}"><span>{text}</span></div>')

slides = [
    # ───────────────────────── 도입 ─────────────────────────
    dict(
        kind='cover', dark=True,
        title='Workflow와 Agent',
        sub='V01 · 장 2 &nbsp;/&nbsp; 해결 방식은 어떻게 고르는가',
        body='<p class="byline">에이전틱AI실습프로젝트 · 2026 겨울 계절학기<br>차성재</p>',
        acts=[P(3, '.sub')],
        rail='오늘의 질문|이 문제에 Agent가 정말 필요한가?',
        narration=[
            '안녕하세요, 차성재입니다. 첫 번째 영상의 두 번째 장을 시작하겠습니다.',
            '장 1에서는 문제를 적는 방법을 다뤘습니다.',
            '이번 장에서는 그 문제를 어떤 방식으로 풀지, 곧 해결 방식을 고르는 기준을 살펴보겠습니다.',
        ]),
    dict(
        title='문제 다음 단계: 푸는 방식 고르기',
        sub='장 1의 결과물 = 장 2의 입력',
        body=chain(('', '장 1', '문제 문장', '누가, 어떤 일을, 지금 어떻게, 무엇으로 확인'),
                   ('hot', '장 2 · 오늘', '해결 방식 선택', '규칙, Workflow, Agent 가운데 무엇으로', 1),
                   ('', '장 3', '산출물', '선택의 근거를 문서로 남기기', 2),
                   ('', '장 4', '후보 비교', '후보 3개에 같은 기준 적용', 3))
             + '<div class="sent mt2 rv" data-on="4" style="font-size:31px;line-height:1.6;padding:34px 40px">'
               '학과 사무실 1년 차 조교는 학생 문의 메일에 답할 때 규정을 직접 찾느라 건당 8분이 걸린다. '
               '우리는 이 시간을 4분으로 줄이고, 규정 인용 정확도 95%를 지킨다.</div>',
        acts=[P(1, '.node')] + R(2, 3, 4, 5),
        rail='복습|장 1의 문제 문장에 없던 기술 이름. 오늘 채울 빈자리',
        narration=[
            '장 1에서 우리는 문제를 한 문장으로 적었습니다.',
            '오늘은 그 문제를 어떤 방식으로 풀지 고릅니다. 규칙으로 풀지, Workflow로 풀지, Agent로 풀지입니다.',
            '장 3에서는 그 선택의 근거를 문서로 남기는 방법을 다룹니다.',
            '장 4에서는 여러분의 후보 3개에 같은 기준을 적용해 봅니다.',
            '장 1에서 만든 문장을 다시 보겠습니다. 조교가 문의 메일에 답할 때 규정을 찾느라 8분이 걸린다는 문장이었습니다.',
            '이 문장에는 일부러 기술 이름을 넣지 않았습니다. 오늘 그 빈자리를 채웁니다.',
        ]),
    dict(
        title='“Agent로 만들어 주세요”라는 요청을 받았다면',
        sub='목표가 아니라 수단인 Agent',
        body='<div class="pair"><article class="bad rv" data-on="1"><h3>자주 듣는 요청</h3><p class="big">“요즘은 다 Agent로 하던데, 우리도 Agent로 만들어 주세요.”</p>'
             '<ul><li>문제보다 먼저 정해진 해결 방식</li><li>왜 Agent여야 하는지는 설명 없음</li></ul></article>'
             '<article class="good rv" data-on="2"><h3>바꿔서 묻기</h3><p class="big">“이 일에서 <span class="mk" data-on="3">다음에 할 일을 누가 정해야</span> 하는가?”</p>'
             '<ul><li>미리 정할 수 있으면 코드가 결정</li><li>미리 정할 수 없을 때만 모델에게</li></ul></article></div>',
        acts=R(2, 4, 5, rest=7),
        rail='이 장의 기준|자율성은 많을수록이 아니라 필요한 만큼만',
        narration=[
            '현업에서 요즘 자주 듣는 요청이 있습니다.',
            '요즘은 다 Agent로 하던데, 우리도 Agent로 만들어 주세요.',
            '이 요청은 해결 방식이 문제보다 먼저 정해졌다는 점에서 장 1의 요청과 닮았습니다.',
            '그래서 질문을 바꿔야 합니다.',
            '이 일에서 다음에 할 일을 누가 정해야 하는가. 이것이 오늘 내내 쓸 질문입니다.',
            '미리 정할 수 있으면 코드가 정하고, 미리 정할 수 없을 때만 모델에게 맡깁니다.',
            '자율성은 많을수록 좋은 것이 아니라, 필요한 만큼만 주는 것입니다.',
        ]),
    dict(
        title='이 장의 학습목표',
        sub='마친 뒤 할 수 있는 일 3가지 / 30분 뒤 자가 확인',
        body='<ol class="objs">'
             '<li class="rv" data-on="1"><span>목표 1</span>규칙, Workflow, Agent의 차이를 한 문장으로 설명하기<small>다음 단계를 누가 정하는가</small></li>'
             '<li class="rv" data-on="2"><span>목표 2</span>자율성을 높일 때 치르는 비용 설명하기<small>지연, 비용, 오류 누적, 평가의 어려움</small></li>'
             '<li class="rv" data-on="3"><span>목표 3</span>내 문제에 필요한 자율성 수준과 근거 쓰기<small>토요일 실습에 가져올 결과물</small></li></ol>'
             '<p class="note rv" data-on="4">진행 순서: 용어 → 자율성의 단계 → 비용과 위험 → 판단 기준 → PM 사례 → 저장소 시연 → 적용 과제</p>',
        acts=R(2, 3, 4, 5),
        rail='보는 방법|확인 문제와 사례에서 일시 정지, 내 답 먼저 적기',
        narration=[
            '이 장의 학습목표는 3가지입니다.',
            '첫째, 규칙과 Workflow, Agent의 차이를 한 문장으로 설명할 수 있습니다.',
            '둘째, 자율성을 높일 때 무엇을 대가로 치르는지 설명할 수 있습니다.',
            '셋째, 여러분의 문제에 필요한 자율성 수준과 그 근거를 적습니다.',
            '순서는 용어 정리에서 시작해서 단계, 비용, 판단 기준, 사례, 시연으로 이어집니다.',
            '장 1과 마찬가지로, 확인 문제와 사례가 나오면 잠깐 멈추고 먼저 답을 적어 보시기 바랍니다.',
        ]),
    # ───────────────────────── 용어 ─────────────────────────
    dict(
        title='Agent: 환경을 지각하고 행동하는 것',
        sub='교과서의 정의 / LLM 이전부터 쓰던 말',
        body=chain(('', '입력', '지각', '환경에서 정보 받기', 1),
                   ('hot', '내부', '판단', '무엇을 할지 고르기', 2),
                   ('', '출력', '행동', '환경 바꾸기', 3))
             + LOOP.format(k=4, text='행동의 결과가 다시 지각으로')
             + '<ul class="plain mt2"><li class="rv" data-on="5">이 정의로는 온도 조절기도 Agent: 온도 재기 → 비교 → 난방 켜기</li>'
               '<li class="rv" data-on="6">더 쓸모 있는 질문: “Agent인가 아닌가”보다 <b>“판단을 얼마나 맡기는가”</b></li></ul>',
        cite='Russell·Norvig, Artificial Intelligence: A Modern Approach, 4판, 2장 “Intelligent Agents”',
        acts=R(2, 3, 3, 4, 5, 7)[:2] + [(3, 'point', '.chain .node:nth-child(5)', dict(step=3, dt=2.6)),
              (4, 'point', '.loopback', dict(step=4)), (5, 'point', '[data-on="5"]', dict(step=5)), (7, 'point', '[data-on="6"]', dict(step=6))],
        rail='정의의 폭|넓은 정의. 그래서 유무보다 정도의 문제로',
        narration=[
            '먼저 용어부터 정리하겠습니다. Agent라는 말은 LLM이 나오기 훨씬 전부터 인공지능 교과서에 있었습니다.',
            '교과서의 정의는 이렇습니다. 환경을 지각하고.',
            '무엇을 할지 판단해서, 환경에 행동하는 것입니다.',
            '그리고 행동의 결과가 다시 지각으로 돌아옵니다. 이 고리가 핵심입니다.',
            '이 정의로 보면 온도 조절기도 Agent입니다. 온도를 재고, 기준과 비교하고, 난방을 켭니다.',
            '정의가 이만큼 넓기 때문에, 이것이 Agent인가 아닌가를 따지는 것은 별로 도움이 되지 않습니다.',
            '판단을 얼마나 맡기는가를 묻는 편이 훨씬 쓸모 있습니다.',
        ]),
    dict(
        title='LLM 제품의 세 가지 부품',
        sub='모델, 도구, 제어 흐름 / 오늘의 주제는 세 번째',
        body='<div class="grid3">'
             '<article class="rv" data-on="1"><span>부품 1</span><h3 class="mt">모델</h3><p>글을 읽고 글을 쓰는 부품. 스스로 실행하는 능력은 없음</p><em>무엇을 쓸 것인가</em></article>'
             '<article class="rv" data-on="2"><span>부품 2</span><h3 class="mt">도구</h3><p>검색, 조회, 계산, 저장처럼 바깥세상에 닿는 함수</p><em>무엇을 할 수 있는가</em></article>'
             '<article class="rv" data-on="3" style="border-color:var(--accent);border-width:3px"><span>부품 3</span><h3 class="mt">제어 흐름</h3><p>모델과 도구를 부르는 순서, 멈추는 시점</p><em>다음에 무엇을 할 것인가</em></article></div>'
             '<p class="note rv" data-on="4">같은 모델, 같은 도구라도 제어 흐름을 누가 쥐는가에 따라 Workflow 또는 Agent</p>',
        acts=R(2, 3, 4, 6),
        rail='관점|모델 교체보다 큰 변화를 만드는 제어 흐름',
        narration=[
            'LLM으로 만든 제품을 뜯어 보면 세 가지 부품이 나옵니다.',
            '첫째는 모델입니다. 글을 읽고 글을 씁니다. 스스로는 아무것도 실행하지 못합니다.',
            '둘째는 도구입니다. 검색이나 조회, 계산처럼 바깥세상에 닿는 함수입니다.',
            '셋째는 제어 흐름입니다. 어떤 순서로 모델과 도구를 부를지, 언제 멈출지를 정하는 부분입니다.',
            '오늘의 주제는 이 세 번째 부품입니다.',
            '같은 모델과 같은 도구를 써도, 제어 흐름을 누가 쥐는가에 따라 전혀 다른 제품이 됩니다.',
        ]),
    dict(
        title='구분 기준: 다음 단계를 누가 정하는가',
        sub='Workflow와 Agent의 차이 / 이 장에서 가장 중요한 한 장',
        body='<div class="pair"><article class="good rv" data-on="1"><h3>Workflow</h3><p class="big"><span class="mk" data-on="3">코드</span>가 정하는 다음 단계</p>'
             '<ul><li>미리 적힌 순서</li><li>모델은 각 단계 안에서만 동작</li><li>같은 입력, 같은 길</li></ul></article>'
             '<article class="good rv" data-on="2" style="border-top-color:#b4481a"><h3 style="color:#b4481a">Agent</h3><p class="big"><span class="mk" data-on="3">모델</span>이 정하는 다음 단계</p>'
             '<ul><li>주어지는 것은 목표와 도구뿐</li><li>도구 선택과 순서는 모델이 결정</li><li>같은 입력이어도 달라질 수 있는 길</li></ul></article></div>',
        cite='Anthropic, “Building effective agents”, 2024년 12월',
        acts=R(2, 4, 6, rest=7),
        rail='한 문장 정리|코드가 정하면 Workflow, 모델이 정하면 Agent',
        narration=[
            '이 장에서 가장 중요한 구분입니다.',
            'Workflow에서는 코드가 다음 단계를 정합니다. 순서가 미리 적혀 있습니다.',
            '모델은 각 단계 안에서만 일합니다. 그래서 같은 입력이면 같은 길을 갑니다.',
            'Agent에서는 모델이 다음 단계를 정합니다. 목표와 도구만 주어집니다.',
            '모델이 어떤 도구를 쓸지, 어떤 순서로 쓸지를 스스로 고릅니다. 그래서 같은 입력이어도 길이 달라질 수 있습니다.',
            '한 문장으로 줄이면, 코드가 정하면 Workflow이고 모델이 정하면 Agent입니다.',
            '이 구분은 앤트로픽이 실제 고객 사례를 정리해 발표한 글에서 가져온 것입니다.',
        ]),
    dict(
        kind='tight',
        title='Workflow: 미리 정한 길',
        sub='조교의 문의 답변을 고정된 순서로 만든다면',
        body=chain(('', '1', '문의 분류', '모델이 종류 선택', 1),
                   ('', '2', '규정 검색', '도구가 문서 검색', 2),
                   ('', '3', '답장 작성', '모델이 초안 작성', 3),
                   ('', '4', '인용 확인', '코드가 조항 대조', 4),
                   ('hot', '5', '조교 검토', '사람이 확인 후 발송', 5))
             + '<div class="tags mt2"><article class="rv" data-on="6"><h3>순서</h3><p>항상 1에서 5까지. 건너뛰기와 되돌아가기 없음</p></article>'
               '<article class="rv" data-on="6"><h3>모델의 몫</h3><p>1번과 3번 단계 안에서 글 읽고 쓰기</p></article>'
               '<article class="rv" data-on="6"><h3>문제가 생기면</h3><p>어느 단계에서 틀렸는지 바로 확인</p></article></div>',
        acts=R(2, 3, 4, 5, 5, 6)[:4] + [(5, 'point', '.chain .node.hot', dict(step=5, dt=2.4)), (6, 'point', '.tags', dict(step=6))],
        rail='장점|단계마다 따로 시험, 따로 수정',
        narration=[
            'Workflow를 그림으로 보겠습니다. 장 1의 조교 예시입니다.',
            '첫 단계에서 모델이 문의의 종류를 고릅니다.',
            '둘째 단계에서 도구가 관련 규정을 찾습니다.',
            '셋째 단계에서 모델이 답장 초안을 씁니다.',
            '넷째 단계에서 코드가 인용한 조항을 대조하고, 마지막으로 조교가 검토해서 보냅니다.',
            '순서는 항상 같습니다. 건너뛰거나 되돌아가지 않습니다.',
            '그래서 문제가 생기면 어느 단계에서 틀렸는지 바로 찾을 수 있습니다.',
        ]),
    dict(
        kind='tight',
        title='Agent: 생각, 행동, 관찰의 반복',
        sub='같은 일을 Agent로 만든다면 / 미리 정해지지 않은 반복 횟수',
        body=chain(('', '생각', '무엇이 필요한가', '“장학금 규정을 찾아야겠다”', 1),
                   ('', '행동', '도구 호출', '규정 검색(“장학금 자격”)', 2),
                   ('', '관찰', '결과 읽기', '“성적 기준은 나왔고, 기한이 없다”', 3))
             + LOOP.format(k=4, text='충분하다고 판단할 때까지 반복. 다음 검색은 공지 게시판일 수도')
             + '<div class="tags mt2"><article class="rv" data-on="5"><h3>순서</h3><p>모델이 그때그때 결정. 2번 돌 수도, 6번 돌 수도</p></article>'
               '<article class="rv" data-on="5"><h3>모델의 몫</h3><p>도구 선택, 검색어, 멈출 시점까지 모두</p></article>'
               '<article class="rv" data-on="5"><h3>문제가 생기면</h3><p>원인을 찾으려면 실행 기록을 처음부터 읽기</p></article></div>',
        cite='Yao 외, “ReAct: Synergizing Reasoning and Acting in Language Models”, ICLR 2023',
        acts=R(2, 3, 4, 5, 7),
        rail='ReAct|추론과 행동을 번갈아 하면 둘 다 나아짐을 보인 연구',
        narration=[
            '이번에는 같은 일을 Agent로 만든 그림입니다.',
            '모델이 먼저 생각합니다. 장학금 규정을 찾아야겠다.',
            '그리고 행동합니다. 규정 검색 도구를 장학금 자격이라는 검색어로 부릅니다.',
            '결과를 관찰합니다. 성적 기준은 나왔는데 신청 기한이 없습니다.',
            '그래서 다시 생각하고, 이번에는 공지 게시판을 검색합니다. 충분하다고 판단할 때까지 반복합니다.',
            '추론과 행동을 이렇게 번갈아 하는 방식은 2023년에 발표된 ReAct 논문에서 널리 알려졌습니다.',
            '순서도, 검색어도, 멈출 시점도 모델이 정합니다. 그래서 문제가 생기면 실행 기록을 처음부터 읽어야 합니다.',
        ]),
    dict(
        title='두 방식의 얻는 것과 잃는 것',
        sub='비교표 / 우열이 아닌 특성의 차이',
        body=table(('', 'Workflow', 'Agent'),
                   ('다음 단계', '코드가 정함', '모델이 정함'),
                   ('예측 가능성', '<span class="rv" data-on="1">높음. 같은 입력, 같은 길</span>', '<span class="rv" data-on="1">낮음. 실행마다 다를 수 있음</span>'),
                   ('유연성', '<span class="rv" data-on="2">낮음. 적어 둔 경우만 처리</span>', '<span class="rv" data-on="2">높음. 처음 보는 경우도 시도</span>'),
                   ('비용과 시간', '<span class="rv" data-on="3">호출 수가 정해져 있음</span>', '<span class="rv" data-on="3">호출 수를 미리 알 수 없음</span>'),
                   ('평가', '<span class="rv" data-on="4">단계마다 따로 잴 수 있음</span>', '<span class="rv" data-on="4">전체 결과와 실행 기록으로 판단</span>')),
        acts=[(2, 'point', 'tbody tr:nth-child(2)', dict(step=1)), (3, 'point', 'tbody tr:nth-child(3)', dict(step=2)),
              (4, 'point', 'tbody tr:nth-child(4)', dict(step=3)), (5, 'point', 'tbody tr:nth-child(5)', dict(step=4)), (6, 'rest', None)],
        rail='읽는 법|유연성을 얻는 만큼 내어 주는 예측 가능성',
        narration=[
            '두 방식을 표로 비교해 보겠습니다.',
            '예측 가능성은 Workflow가 높습니다. 같은 입력이면 같은 길을 갑니다.',
            '유연성은 Agent가 높습니다. 미리 적어 두지 않은 경우도 시도해 볼 수 있습니다.',
            '비용과 시간은 Workflow가 예측하기 쉽습니다. Agent는 몇 번을 호출할지 미리 알 수 없습니다.',
            '평가도 다릅니다. Workflow는 단계마다 따로 잴 수 있고, Agent는 전체 결과와 실행 기록을 함께 봐야 합니다.',
            '유연성을 얻는 만큼 예측 가능성을 내어 준다. 이것이 오늘의 기본 구도입니다.',
        ]),
    # ───────────────────── 자율성의 단계 ─────────────────────
    dict(
        kind='tight',
        title='둘 중 하나가 아닌 다섯 단계',
        sub='자율성의 사다리 / 오른쪽으로 갈수록 모델에게 맡기는 몫 증가',
        body=chain(('', '0단계', '규칙', '조건문과 템플릿. 모델 없음', 1),
                   ('', '1단계', '한 번 호출', '분류, 요약, 추출', 2),
                   ('', '2단계', 'Workflow', '여러 호출을 정해진 순서로', 3),
                   ('', '3단계', '제한된 Agent', '모델이 고르되 한도 안에서', 4),
                   ('', '4단계', '자율 Agent', '긴 과제를 스스로 계획', 5))
             + '<div class="stack mt2 rv" data-on="6"><div class="hot" style="--w:60">이 과정에서 주로 다루는 범위</div><div class="mid" style="--w:20">맛보기</div><div style="--w:20">범위 밖</div></div>'
             + '<p class="note rv" data-on="6">3주 안에 검증 가능한 범위는 대부분 0~2단계. 3단계는 한도를 두고 시도</p>',
        acts=R(2, 3, 4, 5, 6, 7),
        rail='이름 붙이기|단계 번호는 이 수업의 구분. 표준 용어는 아님',
        narration=[
            '실제로는 둘 중 하나가 아니라 여러 단계가 있습니다. 이 수업에서는 다섯 칸으로 나누겠습니다.',
            '0단계는 규칙입니다. 조건문과 템플릿만 쓰고, 모델은 쓰지 않습니다.',
            '1단계는 모델을 한 번 호출하는 것입니다. 분류나 요약, 추출이 여기에 해당합니다.',
            '2단계는 Workflow입니다. 여러 번의 호출을 정해진 순서로 잇습니다.',
            '그다음은 제한된 Agent입니다. 모델이 다음 행동을 고르지만 정해 둔 한도 안에서만 움직입니다.',
            '마지막은 자율 Agent입니다. 긴 과제를 스스로 계획하고 실행합니다.',
            '3주 안에 검증할 수 있는 것은 대부분 앞의 세 칸입니다. 제한된 Agent는 한도를 두고 시도해 봅니다.',
        ]),
    dict(
        title='0단계: 생각보다 많은, 규칙으로 충분한 일',
        sub='모델을 쓰지 않는 선택 / 가장 싸고, 빠르고, 설명하기 쉬운 방식',
        body='<div class="split" style="grid-template-columns:660px 1fr"><section><div class="code rv" data-on="1" style="font-size:26px;line-height:1.9;padding:34px 36px">'
             '<b>if</b> "운영 시간" <b>in</b> 문의:\n    답장 = <i>템플릿["운영시간"]</i>\n<b>elif</b> "제출 기한" <b>in</b> 문의:\n    답장 = <i>템플릿["제출기한"]</i>\n<b>else</b>:\n    <u>조교에게_넘기기</u>(문의)</div></section>'
             '<section><ul class="plain"><li class="rv" data-on="2">같은 입력에는 <b>항상 같은 답</b></li>'
             '<li class="rv" data-on="3">답이 나온 이유를 <b>코드 한 줄</b>로 설명</li>'
             '<li class="rv" data-on="4">약점: 조금만 다른 표현도 <b>놓침</b>. “몇 시까지 열어요?”</li>'
             '<li class="rv" data-on="5">보완: 놓친 문의를 <b>사람에게 넘기는 길</b></li></ul></section></div>',
        acts=R(2, 3, 4, 5, 6),
        rail='기준선|규칙 버전 = 다른 방식과 비교할 기준선',
        narration=[
            '0단계부터 보겠습니다. 모델을 쓰지 않는 선택입니다.',
            '문의에 운영 시간이라는 말이 있으면 운영 시간 템플릿을 보내고, 없으면 조교에게 넘깁니다.',
            '같은 입력에는 항상 같은 답이 나옵니다.',
            '왜 그 답이 나왔는지를 코드 한 줄로 설명할 수 있습니다.',
            '약점은 표현이 조금만 달라도 놓친다는 것입니다. 몇 시까지 열어요라고 물으면 걸리지 않습니다.',
            '하지만 놓친 문의를 사람에게 넘기는 길이 있으면 이 약점은 크게 줄어듭니다.',
            '그리고 규칙으로 만든 버전은, 다른 방식이 정말 더 나은지 비교할 기준선이 됩니다.',
        ]),
    dict(
        title='1단계: 모델을 한 번만 불러도 풀리는 일',
        sub='분류, 추출, 요약 / 규칙이 놓치던 다양한 표현을 모델이 보완',
        body='<div class="grid3">'
             '<article class="rv" data-on="1"><span>분류</span><h3 class="mt">어떤 종류의 문의인가</h3><p>“몇 시까지 열어요?” → 운영 시간</p><em>정해진 보기 가운데 하나를 고름</em></article>'
             '<article class="rv" data-on="2"><span>추출</span><h3 class="mt">필요한 값을 꺼내기</h3><p>메일 본문 → 학번, 과목명, 요청 내용</p><em>정해진 칸을 채움</em></article>'
             '<article class="rv" data-on="3"><span>요약</span><h3 class="mt">긴 글을 줄이기</h3><p>세 문단의 문의 → 한 줄 요지</p><em>사람이 읽을 시간을 줄임</em></article></div>'
             '<p class="note rv" data-on="4">규칙 + 한 번의 호출: 분류는 모델, 답장은 템플릿. 출력이 정해진 보기 안이라 채점도 쉬움</p>',
        acts=R(2, 3, 4, 5),
        rail='조합|읽기는 모델, 결정은 규칙. 가장 흔하고 안전한 조합',
        narration=[
            '1단계는 모델을 한 번만 부르는 것입니다.',
            '분류는 정해진 보기 가운데 하나를 고르게 하는 일입니다. 몇 시까지 열어요를 운영 시간으로 분류합니다.',
            '추출은 글에서 필요한 값을 꺼내는 일입니다. 메일 본문에서 학번과 과목명을 꺼냅니다.',
            '요약은 긴 글을 줄이는 일입니다.',
            '여기서 좋은 조합이 나옵니다. 모델이 분류만 하고, 답장은 템플릿이 정하는 것입니다.',
            '규칙이 놓치던 표현의 다양함은 모델이 메우고, 답의 내용은 여전히 사람이 통제합니다.',
            '출력이 정해진 보기 안에 있기 때문에 맞았는지 틀렸는지 채점하기도 쉽습니다.',
        ]),
    dict(
        title='2단계: 자주 쓰는 Workflow 틀 다섯 가지',
        sub='여러 번의 호출을 잇는 방법 / 설계를 말할 때 쓰는 이름',
        body=table(('틀', '하는 일', '조교 예시'),
                   ('<span class="rv" data-on="1">이어 붙이기</span>', '<span class="rv" data-on="1">앞 단계의 출력을 다음 단계의 입력으로</span>', '<span class="rv" data-on="1">분류 → 검색 → 작성</span>'),
                   ('<span class="rv" data-on="2">갈라 보내기</span>', '<span class="rv" data-on="2">종류에 따라 다른 길로</span>', '<span class="rv" data-on="2">장학금 문의는 장학 규정으로</span>'),
                   ('<span class="rv" data-on="3">나눠서 동시에</span>', '<span class="rv" data-on="3">독립된 일을 함께 돌리고 합침</span>', '<span class="rv" data-on="3">규정 3곳을 동시에 검색</span>'),
                   ('<span class="rv" data-on="4">지휘와 작업</span>', '<span class="rv" data-on="4">한 호출이 일을 쪼개 나눠 줌</span>', '<span class="rv" data-on="4">복합 문의를 항목별로 나눔</span>'),
                   ('<span class="rv" data-on="5">쓰고 검토하기</span>', '<span class="rv" data-on="5">한 호출이 쓰고 다른 호출이 평가</span>', '<span class="rv" data-on="5">초안의 규정 인용을 점검</span>')),
        cite='Anthropic, “Building effective agents”, 2024: prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer',
        acts=[(2, 'point', 'tbody tr:nth-child(1)', dict(step=1)), (3, 'point', 'tbody tr:nth-child(2)', dict(step=2)),
              (4, 'point', 'tbody tr:nth-child(3)', dict(step=3)), (5, 'point', 'tbody tr:nth-child(4)', dict(step=4)),
              (6, 'point', 'tbody tr:nth-child(5)', dict(step=5)), (7, 'rest', None)],
        rail='첫 프로젝트|이어 붙이기와 갈라 보내기, 두 가지면 시작에 충분',
        narration=[
            '2단계인 Workflow에는 자주 쓰는 틀이 5가지 있습니다.',
            '이어 붙이기는 앞 단계의 출력을 다음 단계의 입력으로 넘기는 것입니다. 분류하고, 검색하고, 작성합니다.',
            '갈라 보내기는 종류에 따라 다른 길로 보내는 것입니다. 장학금 문의는 장학 규정 쪽으로 보냅니다.',
            '나눠서 동시에는 서로 독립된 일을 함께 돌리고 결과를 합치는 것입니다.',
            '지휘와 작업은 한 호출이 일을 쪼개서 다른 호출들에게 나눠 주는 것입니다.',
            '쓰고 검토하기는 한 호출이 쓰고, 다른 호출이 평가해서 고치게 하는 것입니다.',
            '첫 프로젝트는 앞의 두 가지, 이어 붙이기와 갈라 보내기만으로 대부분 시작할 수 있습니다.',
        ]),
    dict(
        kind='tight',
        title='도구 사용: 요청은 모델, 실행은 프로그램',
        sub='tool use의 실제 흐름 / 모델이 직접 실행하는 것은 없음',
        body=chain(('', '① 모델', '호출을 요청', '“검색 도구를 이 검색어로 불러 주세요”', 1),
                   ('hot', '② 하네스', '검증하고 실행', '허용된 도구인가, 인자가 맞는가', 2),
                   ('', '③ 도구', '결과 반환', '문서 2건', 3),
                   ('', '④ 모델', '결과를 읽고 다음 판단', '답하거나, 다시 요청', 4))
             + '<div class="pair mt2" style="grid-template-columns:1fr 1fr"><article class="rv" data-on="5" style="min-height:0;padding:28px 34px"><h3>모델이 내놓는 것</h3>'
               '<div class="code" style="font-size:22px">{"type": "tool", "name": <i>"search"</i>,\n "arguments": {"query": <i>"도서관 운영 시간"</i>}}</div></article>'
               '<article class="good rv" data-on="6" style="min-height:0;padding:28px 34px"><h3>여기가 통제 지점</h3><ul style="margin-top:0;border-top:0"><li>실행 전 <b>거부</b> 가능</li><li>실행 전 <b>사람의 승인</b> 요청 가능</li></ul></article></div>',
        acts=R(2, 3, 4, 5, 6, 7),
        rail='하네스|모델 둘레에서 검증, 실행, 제한, 기록을 맡는 프로그램',
        narration=[
            'Agent를 이야기하려면 도구 사용의 실제 흐름을 알아야 합니다.',
            '모델은 도구를 직접 실행하지 않습니다. 이 도구를 이 인자로 불러 달라고 요청하는 글을 내놓을 뿐입니다.',
            '그 요청을 받아서 검증하고 실행하는 것은 모델 둘레의 프로그램입니다. 이것을 하네스라고 부릅니다.',
            '도구가 결과를 돌려주면.',
            '모델이 그 결과를 읽고 답을 하거나, 또 다른 호출을 요청합니다.',
            '모델이 실제로 내놓는 것은 이런 모양의 구조화된 글입니다.',
            '그래서 실행 직전이 통제 지점이 됩니다. 여기서 거부할 수도 있고, 사람의 승인을 받을 수도 있습니다.',
        ]),
    dict(
        title='사용자의 역할로 나눈 자율성의 단계',
        sub='다섯 단계 / 사용자가 하는 일로 붙인 이름',
        body=table(('단계', '사용자의 역할', '모습'),
                   ('<span class="rv" data-on="1">1</span>', '<span class="rv" data-on="1"><b>운영자</b></span>', '<span class="rv" data-on="1">지시와 결정은 사용자, 실행만 Agent</span>'),
                   ('<span class="rv" data-on="2">2</span>', '<span class="rv" data-on="2"><b>협력자</b></span>', '<span class="rv" data-on="2">함께 계획하고, 나눠 맡고, 함께 실행</span>'),
                   ('<span class="rv" data-on="3">3</span>', '<span class="rv" data-on="3"><b>자문역</b></span>', '<span class="rv" data-on="3">Agent가 주도, 필요할 때 사용자에게 질문</span>'),
                   ('<span class="rv" data-on="4">4</span>', '<span class="rv" data-on="4"><b>승인자</b></span>', '<span class="rv" data-on="4">위험하거나 미리 정한 상황에서만 사용자 호출</span>'),
                   ('<span class="rv" data-on="5">5</span>', '<span class="rv" data-on="5"><b>관찰자</b></span>', '<span class="rv" data-on="5">Agent가 스스로 수행, 사용자는 관찰</span>')),
        cite='Feng·McDonald·Zhang, “Levels of Autonomy for AI Agents”, arXiv:2506.12469, 2025',
        acts=[(2, 'point', 'tbody tr:nth-child(1)', dict(step=1)), (3, 'point', 'tbody tr:nth-child(2)', dict(step=2)),
              (4, 'point', 'tbody tr:nth-child(3)', dict(step=3)), (5, 'point', 'tbody tr:nth-child(4)', dict(step=4)),
              (6, 'point', 'tbody tr:nth-child(5)', dict(step=5)), (7, 'rest', None)],
        rail='설계 질문|내 제품의 사용자는 다섯 가운데 어떤 역할인가?',
        narration=[
            '자율성의 단계를 사용자의 역할로 나눈 연구도 있습니다. 2025년에 나온 논문입니다.',
            '첫 단계에서 사용자는 운영자입니다. 사용자가 지시하고 결정하며, Agent는 실행만 합니다.',
            '다음은 협력자입니다. 함께 계획하고 나눠 맡습니다.',
            '세 번째는 자문역입니다. Agent가 이끌고, 필요할 때 사용자에게 묻습니다.',
            '네 번째는 승인자입니다. 위험하거나 미리 정한 상황에서만 사용자를 부릅니다.',
            '마지막은 관찰자입니다. Agent가 스스로 하고 사용자는 지켜봅니다.',
            '이 논문의 요지는 자율성이 능력에 따라 저절로 정해지는 것이 아니라, 설계자가 고르는 것이라는 점입니다.',
        ]),
    dict(
        kind='tight',
        title='일의 단계마다 다른 자동화 수준',
        sub='자동화의 종류와 수준 / 조교의 문의 답변에 적용하면',
        body='<div class="chain">'
             '<div class="node rv" data-on="1"><small>정보 수집</small><b>규정 찾기</b><em>높게</em><div class="tbar"><i style="--w:95"></i></div><p>틀려도 다음 단계에서 걸러짐</p></div><i class="arr rv" data-on="1"></i>'
             '<div class="node rv" data-on="2"><small>정보 분석</small><b>초안 쓰기</b><em>높게</em><div class="tbar"><i style="--w:80"></i></div><p>사람이 고칠 수 있는 형태</p></div><i class="arr rv" data-on="2"></i>'
             '<div class="node rv warn" data-on="3"><small>결정</small><b>보낼지 정하기</b><em>낮게</em><div class="tbar"><i style="--w:15;background:#b4481a"></i></div><p>조교가 읽고 결정</p></div><i class="arr rv" data-on="3"></i>'
             '<div class="node rv warn" data-on="4"><small>실행</small><b>발송</b><em>낮게</em><div class="tbar"><i style="--w:15;background:#b4481a"></i></div><p>조교가 직접 발송</p></div></div>'
             '<p class="note rv" data-on="5">자동화 여부가 아니라 네 칸의 수준을 따로 결정. 되돌리기 어려운 칸일수록 낮게</p>',
        cite='Parasuraman·Sheridan·Wickens, “A model for types and levels of human interaction with automation”, IEEE Trans. SMC-A 30(3), 2000',
        acts=R(2, 3, 4, 5, 6),
        rail='오래된 지혜|항공기와 공장 자동화 연구에서 나온 틀. LLM에도 그대로 적용',
        narration=[
            '또 하나 유용한 틀이 있습니다. 2000년에 나온 자동화 연구입니다.',
            '일을 네 칸으로 나눕니다. 첫 칸은 정보 수집입니다. 규정을 찾는 일은 높은 수준으로 자동화해도 됩니다.',
            '둘째 칸은 정보 분석입니다. 초안을 쓰는 일도 높게 둘 수 있습니다.',
            '셋째 칸은 결정입니다. 이 답장을 보낼지 말지는 조교가 읽고 정합니다.',
            '넷째 칸은 실행입니다. 발송도 조교가 직접 합니다.',
            '자동화한다, 안 한다의 문제가 아니라 네 칸을 따로 정하는 것입니다. 되돌리기 어려운 칸일수록 낮게 둡니다.',
            '항공기와 공장 자동화를 연구하면서 나온 틀이지만, LLM 제품에도 그대로 맞습니다.',
        ]),
    # ───────────────────── 비용과 위험 ─────────────────────
    dict(
        title='자율성을 높일 때 치르는 대가',
        sub='Agent의 비용 / 성능을 얻는 대신 내어 주는 것',
        body='<div class="grid4">'
             '<article class="rv" data-on="1" style="min-height:440px"><span>01</span><h3 style="margin-top:70px">시간</h3><p>여러 번 이어지는 호출, 그만큼 길어지는 대기</p></article>'
             '<article class="rv" data-on="2" style="min-height:440px"><span>02</span><h3 style="margin-top:70px">비용</h3><p>호출마다 드는 요금, 미리 알 수 없는 횟수</p></article>'
             '<article class="rv" data-on="3" style="min-height:440px"><span>03</span><h3 style="margin-top:70px">오류 누적</h3><p>앞 단계의 실수가 뒤 단계로 전파</p></article>'
             '<article class="rv" data-on="4" style="min-height:440px"><span>04</span><h3 style="margin-top:70px">평가</h3><p>매번 다른 경로, 어려운 채점</p></article></div>',
        cite='Anthropic, “Building effective agents”, 2024: 에이전트형 시스템은 대개 지연과 비용을 내고 과제 성능을 얻는다',
        acts=R(2, 3, 4, 5, rest=6),
        rail='질문|이 대가를 치를 만큼 열린 문제인가?',
        narration=[
            '이제 대가를 보겠습니다. 자율성을 높이면 치러야 하는 것이 4가지 있습니다.',
            '첫째는 시간입니다. 호출이 여러 번 이어지고, 사용자는 그만큼 기다립니다.',
            '둘째는 비용입니다. 호출마다 요금이 드는데, 몇 번이 될지 미리 알 수 없습니다.',
            '셋째는 오류 누적입니다. 앞 단계의 작은 실수가 뒤 단계로 이어집니다.',
            '넷째는 평가의 어려움입니다. 실행할 때마다 길이 달라서, 맞았는지 재기가 어렵습니다.',
            '앞에서 본 글도, 에이전트형 시스템은 대개 지연과 비용을 내고 성능을 얻는다고 정리합니다.',
        ]),
    dict(
        kind='tight',
        title='단계가 길어질수록 빠르게 떨어지는 성공률',
        sub='단순한 계산 / 한 단계의 성공률이 95%이고 단계끼리 독립이라고 가정하면',
        body='<div class="split" style="grid-template-columns:940px 1fr;align-items:end;gap:40px">'
             '<section><div class="vb" style="--n:4"><div data-on="1"><strong>95%</strong><i style="--h:300"></i></div>'
             '<div data-on="2"><strong>77%</strong><i style="--h:243"></i></div>'
             '<div data-on="3"><strong>60%</strong><i style="--h:189"></i></div>'
             '<div class="low" data-on="4"><strong style="color:#b4481a">36%</strong><i style="--h:113;background:#b4481a"></i></div></div>'
             '<div class="vbl" style="--n:4"><span>1단계</span><span>5단계</span><span>10단계</span><span>20단계</span></div></section>'
             '<section><ul class="plain"><li class="rv" data-on="2">5단계: 0.95를 다섯 번 곱해 0.77</li>'
             '<li class="rv" data-on="4">20단계: 셋 중 하나만 끝까지 성공</li>'
             '<li class="rv" data-on="5"><b>대책: 단계 줄이기, 중간 확인 지점 두기</b></li></ul></section></div>',
        acts=R(2, 3, 4, 5, 7),
        rail='주의|방향을 보여 주는 계산. 실제 단계들은 독립이 아님',
        narration=[
            '오류 누적을 간단한 계산으로 보겠습니다.',
            '한 단계의 성공률이 95%라고 하겠습니다. 꽤 좋은 숫자입니다.',
            '다섯 단계를 이으면 전체 성공률은 77%로 내려갑니다.',
            '열 단계면 60%입니다.',
            '스무 단계면 36%입니다. 셋 중 하나만 끝까지 성공합니다.',
            '단계끼리 독립이라고 가정한 단순한 계산이지만, 방향은 분명합니다.',
            '그래서 단계를 줄이거나, 중간에 사람이나 코드가 확인하는 지점을 둡니다.',
        ]),
    dict(
        kind='tight',
        title='고객 응대 과제로 측정한 Agent',
        sub='도구를 쓰며 고객과 대화하는 과제의 벤치마크 결과',
        body='<div class="stats">'
             '<div class="stat neg rv" data-on="1"><strong>&lt;50<u>%</u></strong><div><b>과제 성공률</b><p>당시 가장 좋은 함수 호출 Agent도 절반 미만</p></div></div>'
             '<div class="stat neg rv" data-on="2"><strong>&lt;25<u>%</u></strong><div><b>8번 모두 성공한 비율</b><p>같은 과제를 8번 시켰을 때 매번 성공한 경우. 소매 영역 기준</p></div></div></div>'
             '<ul class="plain mt2"><li class="rv" data-on="3">과제: 정책 문서를 지키면서 주문 조회, 교환, 환불 처리</li>'
             '<li class="rv" data-on="4"><b>한 번 성공 ≠ 매번 성공</b></li>'
             '<li class="rv" data-on="5">2024년 발표 당시의 수치. 모델은 바뀌어도 재는 방법은 유효</li></ul>',
        cite='Yao·Shinn·Razavi·Narasimhan, “τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains”, arXiv:2406.12045, 2024',
        acts=R(2, 3, 4, 5, 6),
        rail='일관성|제품의 평가 기준은 한 번의 성공이 아니라 반복해도 같은 결과',
        narration=[
            '실제 측정 결과도 보겠습니다. 고객 응대 과제로 Agent를 평가한 2024년의 벤치마크입니다.',
            '발표 당시 가장 좋은 Agent도 과제의 절반을 넘기지 못했습니다.',
            '더 눈여겨볼 숫자가 있습니다. 같은 과제를 8번 시켰을 때 매번 성공한 비율은 25%에 못 미쳤습니다.',
            '과제는 정책 문서를 지키면서 주문을 조회하고, 교환과 환불을 처리하는 일이었습니다.',
            '한 번 성공하는 것과 매번 성공하는 것은 다른 문제입니다. 제품은 뒤쪽으로 평가받습니다.',
            '모델은 그 뒤로 계속 나아지고 있습니다. 하지만 여러 번 돌려서 일관성을 본다는 방법은 그대로 쓸 수 있습니다.',
        ]),
    dict(
        kind='tight',
        title='과제가 길수록 낮아지는 성공률',
        sub='사람이 하면 얼마나 걸리는 과제인가로 재 본 연구 / 아래 그림은 개념도',
        body='<svg class="jag" viewBox="0 0 1404 470">'
             '<line x1="80" y1="400" x2="1380" y2="400" stroke="#101c2e" stroke-width="2"/><line x1="80" y1="400" x2="80" y2="30" stroke="#101c2e" stroke-width="2"/>'
             '<text x="1380" y="444" text-anchor="end" font-size="24" fill="#536278">사람이 하면 걸리는 시간 →</text>'
             '<text x="70" y="36" text-anchor="end" font-size="24" fill="#536278" transform="rotate(-90 70 36)">모델의 성공률 →</text>'
             '<text x="130" y="444" font-size="22" fill="#536278">몇 분</text><text x="700" y="444" font-size="22" fill="#536278">한 시간 안팎</text>'
             '<g data-on="1"><path class="draw" pathLength="1" d="M90 70 C 360 80, 520 120, 700 230 S 1100 370, 1370 385" fill="none" stroke="#275fdb" stroke-width="6"/></g>'
             '<g class="rv" data-on="2"><line x1="700" y1="230" x2="700" y2="400" stroke="#275fdb" stroke-width="2" stroke-dasharray="8 8"/><line x1="80" y1="230" x2="700" y2="230" stroke="#275fdb" stroke-width="2" stroke-dasharray="8 8"/>'
             '<circle cx="700" cy="230" r="13" fill="#1747b9"/><rect x="730" y="150" width="590" height="62" rx="6" fill="#e6edfc"/>'
             '<text x="750" y="191" font-size="25" font-weight="700" fill="#1747b9">성공률이 50%가 되는 과제 길이 = 시간 지평</text></g>'
             '<g class="rv" data-on="3"><path d="M740 84 L980 84" stroke="#b4481a" stroke-width="5"/><path d="M965 72 L983 84 L965 96" fill="none" stroke="#b4481a" stroke-width="5"/>'
             '<text x="740" y="124" font-size="25" font-weight="700" fill="#b4481a">약 7개월마다 두 배로 길어지는 추세</text></g></svg>',
        cite='Kwa 외(METR), “Measuring AI Ability to Complete Long Software Tasks”, arXiv:2503.14499, 2025',
        acts=R(2, 4, 6, rest=7),
        rail='시사점|오늘 안 되는 길이가 내년에는 가능할 수도. 다시 볼 조건을 적어 두는 이유',
        narration=[
            '과제의 길이로 본 연구도 있습니다. 소프트웨어 과제를 대상으로 한 2025년 연구입니다.',
            '사람이 하면 몇 분 걸리는 과제는 모델이 거의 다 해냅니다. 과제가 길어질수록 성공률이 떨어집니다.',
            '화면의 곡선은 그 관계를 그린 개념도입니다.',
            '이 연구는 성공률이 50%가 되는 과제 길이를 시간 지평이라고 부릅니다.',
            '발표 당시 가장 좋은 모델의 시간 지평은 50분 정도였습니다.',
            '그리고 이 길이가 약 7개월마다 두 배로 늘어 왔다고 보고합니다.',
            '오늘 맡기기 어려운 길이의 과제가 내년에는 가능해질 수 있다는 뜻입니다. 그래서 결정을 다시 볼 조건을 적어 둡니다.',
        ]),
    dict(
        title='복잡한 Agent는 단순한 방법보다 나은가',
        sub='평가할 때 지켜야 할 두 가지',
        body='<div class="pair"><article class="good rv" data-on="1"><h3>하나: 비용도 함께 측정</h3><p class="big">정확도만 보면 호출을 많이 한 쪽이 유리</p>'
             '<ul><li>정확도와 건당 비용 나란히 기록</li><li>같은 정확도라면 싼 쪽</li></ul></article>'
             '<article class="good rv" data-on="2"><h3>둘: 단순한 기준선과 비교</h3><p class="big">규칙이나 한 번의 호출로 만든 버전이 <span class="mk" data-on="3">먼저</span></p>'
             '<ul><li>그 버전보다 나은 만큼이 복잡도의 값</li><li>차이가 없으면 단순한 쪽</li></ul></article></div>',
        cite='Kapoor 외, “AI Agents That Matter”, arXiv:2407.01502, 2024: 단순한 기준선이 코딩 벤치마크에서 복잡한 구조를 더 낮은 비용으로 앞섬',
        acts=R(2, 4, 5, rest=7),
        rail='이 과정의 규칙|평가 보고서에는 항상 기준선 한 줄',
        narration=[
            '그렇다면 복잡한 구조가 정말 더 나은지는 어떻게 알 수 있을까요.',
            '2024년에 프린스턴 연구진이 Agent 평가의 문제를 짚은 논문이 있습니다. 요지는 두 가지입니다.',
            '첫째, 비용을 함께 재야 합니다. 정확도만 보면 호출을 많이 한 쪽이 이기기 때문입니다.',
            '둘째, 단순한 기준선과 비교해야 합니다.',
            '이 논문은 단순한 방법이 코딩 벤치마크에서 복잡한 구조를 더 낮은 비용으로 앞선 사례를 보였습니다.',
            '그래서 규칙이나 한 번의 호출로 만든 버전을 먼저 만듭니다. 그보다 나은 만큼이 복잡도의 값입니다.',
            '이 과정의 평가 보고서에도 기준선 한 줄이 항상 들어갑니다.',
        ]),
    dict(
        kind='tight',
        title='가장 단순한 방법부터, 필요할 때만 한 칸 위로',
        sub='이 장의 원칙 / 올라가는 조건: 지금 단계로 기준 미달',
        body='<div class="ladder" style="grid-template-columns:repeat(4,1fr);height:470px">'
             '<div class="rv" data-on="1" style="height:230px"><small>0단계</small><b>규칙</b><ul><li>가장 먼저 만들 버전</li></ul></div>'
             '<div class="rv" data-on="2" style="height:310px"><small>1단계</small><b>한 번 호출</b><ul><li>표현이 다양해서 규칙이 놓칠 때</li></ul></div>'
             '<div class="rv" data-on="3" style="height:390px"><small>2단계</small><b>Workflow</b><ul><li>한 번으로는 품질이 모자랄 때</li><li>단계를 적을 수 있을 때</li></ul></div>'
             '<div class="rv" data-on="4" style="height:470px"><small>3단계</small><b>제한된 Agent</b><ul><li>단계를 미리 적을 수 없을 때</li><li>한도와 승인 지점을 둘 수 있을 때</li></ul></div></div>'
             '<p class="note rv" data-on="5">올라갈 때마다 한 줄 기록: “아래 칸으로는 왜 안 되었는가” = 설계 근거</p>',
        cite='Anthropic, “Building effective agents”, 2024: 가능한 가장 단순한 해법을 찾고, 필요할 때만 복잡도를 높일 것',
        acts=R(2, 3, 4, 5, 6),
        rail='순서|아래에서 위로. 위에서 내려오는 경우는 드묾',
        narration=[
            '지금까지의 내용을 원칙 하나로 정리하겠습니다. 가장 단순한 방법에서 시작해 필요할 때만 올라갑니다.',
            '먼저 규칙으로 만들어 봅니다.',
            '표현이 다양해서 규칙이 놓친다면, 모델을 한 번 호출하는 단계로 올라갑니다.',
            '한 번으로는 품질이 모자라고 단계를 적을 수 있다면, Workflow로 올라갑니다.',
            '단계를 미리 적을 수 없고 한도와 승인 지점을 둘 수 있다면, 그때 제한된 Agent를 씁니다.',
            '올라갈 때마다 아래 칸으로는 왜 안 되었는지를 한 줄로 적어 두세요. 그것이 설계 근거가 됩니다.',
        ]),
    # ───────────────────── 판단 기준 ─────────────────────
    dict(
        title='규칙으로 충분한 네 가지 조건',
        sub='판단 기준 1 / 넷 모두 “예”라면 모델 없이',
        body='<ul class="checks">'
             '<li class="rv" data-on="1"><b>셀 수 있는</b> 입력의 종류<small style="font-size:26px">열 가지 안팎의 문의 유형, 정해진 표현</small></li>'
             '<li class="rv" data-on="2"><b>문서에 적힌</b> 판단 기준<small style="font-size:26px">“14일 이내면 환불”처럼 조건으로 표현 가능</small></li>'
             '<li class="rv" data-on="3"><b>드문</b> 예외, 넘길 사람 있음<small style="font-size:26px">규칙이 놓친 것은 사람에게</small></li>'
             '<li class="rv" data-on="4"><b>설명해야 하는</b> 결과<small style="font-size:26px">왜 그렇게 처리했는지 근거를 남겨야 하는 업무</small></li></ul>',
        acts=R(2, 3, 4, 5, rest=6),
        rail='장 1의 질문|규칙만으로 풀 수 있는 부분은 어디까지인가?',
        narration=[
            '이제 판단 기준으로 넘어가겠습니다. 먼저 규칙으로 충분한 조건입니다.',
            '입력의 종류를 셀 수 있습니다. 문의 유형이 열 가지 안팎이고 표현이 정해져 있는 경우입니다.',
            '판단 기준이 문서에 적혀 있습니다. 14일 이내면 환불처럼 조건으로 쓸 수 있습니다.',
            '예외가 드물고, 넘길 사람이 있습니다.',
            '그리고 결과를 설명해야 합니다. 왜 그렇게 처리했는지 근거를 남겨야 하는 업무입니다.',
            '넷 모두 그렇다면 모델을 쓰지 않는 편이 낫습니다. 싸고 빠르고 설명할 수 있습니다.',
        ]),
    dict(
        title='Workflow가 맞는 조건, Agent가 필요한 조건',
        sub='판단 기준 2 / 갈림길: 단계를 미리 적을 수 있는가',
        body='<div class="pair"><article class="good rv" data-on="1"><h3>Workflow가 맞는 일</h3><ul style="margin-top:0">'
             '<li><b>미리 적을 수 있는 단계</b></li><li>다양한 입력 표현, 같은 처리 순서</li>'
             '<li>단계마다 따로 잴 수 있는 품질</li><li>약속해야 하는 응답 시간과 비용</li></ul></article>'
             '<article class="good rv" data-on="2" style="border-top-color:#b4481a"><h3 style="color:#b4481a">Agent가 필요한 일</h3><ul style="margin-top:0">'
             '<li><b>미리 알 수 없는 단계 수</b></li><li>중간 결과에 따라 달라지는 다음 할 일</li>'
             '<li>되돌릴 수 있거나 사람이 확인하는 결과</li><li>단계·시간·비용의 한도 설정 가능</li></ul></article></div>'
             '<p class="note rv" data-on="3">오른쪽 아래 두 줄은 “허용 조건”. 둘 중 하나라도 안 되면 Agent 제외</p>',
        acts=R(2, 4, 6),
        rail='갈림길|적을 수 있는 순서는 코드로, 적을 수 없을 때만 모델에게',
        narration=[
            '다음은 Workflow와 Agent의 갈림길입니다.',
            '단계를 미리 적을 수 있다면 Workflow가 맞습니다. 표현은 다양해도 처리 순서가 같은 일입니다.',
            '단계마다 품질을 따로 잴 수 있고, 응답 시간과 비용도 약속할 수 있습니다.',
            '몇 단계가 필요할지 미리 알 수 없다면 Agent가 필요합니다. 중간 결과에 따라 다음 할 일이 달라지는 일입니다.',
            '다만 조건이 붙습니다. 틀려도 되돌릴 수 있거나 사람이 확인해야 하고, 한도를 정할 수 있어야 합니다.',
            '이 두 가지가 안 된다면, 필요해 보여도 Agent를 쓰지 않습니다.',
        ]),
    dict(
        title='순서대로 묻는 세 가지 질문',
        sub='판단 흐름 / 위에서부터 묻고, “예”에서 멈추기',
        body='<ol class="quiz">'
             '<li class="rv" data-on="1">① 입력의 종류를 셀 수 있고, 기준이 문서에 적혀 있는가?<b>예 → 규칙</b></li>'
             '<li class="rv" data-on="2">② 처리 단계를 미리 적을 수 있는가?<b>예 → Workflow</b></li>'
             '<li class="rv" data-on="3">③ 한도를 정하고, 틀려도 되돌릴 수 있는가?<b>예 → 제한된 Agent</b></li>'
             '<li class="rv" data-on="4" style="border-style:dashed;background:transparent">셋 다 “아니오”라면<b style="background:#b4481a">사람이 계속</b></li></ol>',
        acts=R(2, 3, 4, 6),
        rail='쓰는 법|업무 전체가 아니라 장 1에서 나눈 단계 하나하나에',
        narration=[
            '판단 기준을 질문 세 개로 줄이면 이렇습니다. 위에서부터 묻고, 예가 나오면 거기서 멈춥니다.',
            '첫째, 입력의 종류를 셀 수 있고 기준이 문서에 적혀 있습니까. 그렇다면 규칙입니다.',
            '둘째, 처리 단계를 미리 적을 수 있습니까. 그렇다면 Workflow입니다.',
            '셋째, 한도를 정할 수 있고 틀려도 되돌릴 수 있습니까. 그렇다면 제한된 Agent입니다.',
            '여기서 중요한 것은 순서입니다. Agent는 맨 마지막에 묻습니다.',
            '셋 다 아니라면, 지금은 사람이 계속 하는 것이 맞습니다.',
            '이 질문은 업무 전체가 아니라, 장 1에서 나눈 단계 하나하나에 대해 묻습니다.',
        ]),
    dict(
        title='확인 문제: 어떤 방식이 맞는가?',
        sub='답이 나오기 전에 먼저 생각하기',
        body='<ol class="quiz">'
             '<li>배송 조회 문의에 운송장 상태 안내<b class="rv" data-on="1">규칙</b></li>'
             '<li>환불 문의 분류 → 정책 찾기 → 답변 초안 작성<b class="rv" data-on="2">Workflow</b></li>'
             '<li>장애 신고를 받고 여러 시스템의 기록을 오가며 원인 찾기<b class="rv" data-on="3">제한된 Agent</b></li></ol>',
        acts=[P(1, '.quiz li:nth-child(1)'), (3, 'point', '.quiz li:nth-child(1) b', dict(step=1)), P(4, '.quiz li:nth-child(2)'),
              (5, 'point', '.quiz li:nth-child(2) b', dict(step=2)), P(6, '.quiz li:nth-child(3)'), (7, 'point', '.quiz li:nth-child(3) b', dict(step=3))],
        rail='구분법|셀 수 있는 종류 / 적을 수 있는 단계 / 알 수 없는 길이',
        narration=[
            '확인 문제를 풀어 보겠습니다. 첫 번째는 배송 조회 문의에 운송장 상태를 안내하는 일입니다.',
            '입력의 종류가 하나이고, 답은 시스템에 있는 값을 그대로 보여 주면 됩니다.',
            '규칙으로 충분합니다.',
            '두 번째. 환불 문의를 분류하고, 정책을 찾아, 답변 초안을 씁니다.',
            '표현은 다양하지만 처리 순서는 늘 같습니다. Workflow입니다.',
            '세 번째. 장애 신고를 받고 여러 시스템의 기록을 오가며 원인을 찾습니다.',
            '어디를 몇 번 봐야 할지 미리 알 수 없습니다. 읽기만 하므로 되돌릴 것도 없습니다. 제한된 Agent가 어울립니다.',
        ]),
    # ───────────────────────── PM 사례 ─────────────────────────
    dict(
        dark=True, kind='close',
        title='“환불 답변,<br>Agent로 만들면 되죠?”',
        sub='PM 사례',
        body='<ul class="recap"><li>장 1의 CS팀 프로젝트 승인, 첫 설계 회의</li>'
             '<li>개발 리드의 Agent 구조 제안. 내가 PM이라면 무엇을 물을까?</li></ul>'
             '<p class="next">교육용으로 재구성한 가상의 사례, 수치는 모두 가정</p>',
        acts=[P(2, 'h1'), P(4, '.recap li:nth-child(2)'), P(6, '.next')],
        rail='잠깐 멈춤|세 가지 질문에 대한 내 답 먼저 적기',
        narration=[
            '이제 사례에 적용해 보겠습니다. 장 1의 CS팀 환불 문의 프로젝트가 이어집니다.',
            '프로젝트가 승인되었고, 첫 설계 회의에서 개발 리드가 말합니다. 환불 답변, Agent로 만들면 되죠.',
            '정책 검색, 주문 조회, 환불 처리 도구를 주고 알아서 하게 하자는 제안입니다.',
            '여러분이 PM이라면 무엇을 묻겠습니까.',
            '영상을 잠깐 멈추고, 앞에서 본 세 가지 질문에 대한 여러분의 답을 적어 보세요.',
            '이 사례도 교육용으로 재구성한 가상의 사례이고, 수치는 모두 가정입니다.',
        ]),
    dict(
        title='설계의 출발점: 장 1에서 관찰한 사실',
        sub='PM 사례 / 의견보다 관찰 먼저',
        body=table(('관찰한 사실', '설계에 주는 뜻'),
                   ('10건 중 7건은 문서에 답이 그대로 있음', '<span class="rv" data-on="1">대부분은 <b>순서가 같은 일</b></span>'),
                   ('3건은 예외라서 팀장에게 물어야 함', '<span class="rv" data-on="2">예외는 <b>사람에게 넘기는 길</b> 필요</span>'),
                   ('건당 7분 중 3.5분이 정책 문서 찾기', '<span class="rv" data-on="3">가장 큰 효과는 <b>검색 단계</b></span>'),
                   ('잘못된 환불 안내는 절대 안 됨', '<span class="rv" data-on="4"><b>실행은 사람</b>, 답에는 근거 표시</span>')),
        acts=[(2, 'point', 'tbody tr:nth-child(1)', dict(step=1)), (3, 'point', 'tbody tr:nth-child(2)', dict(step=2)),
              (4, 'point', 'tbody tr:nth-child(3)', dict(step=3)), (5, 'point', 'tbody tr:nth-child(4)', dict(step=4)), (6, 'rest', None)],
        rail='PM의 역할|회의에 사실을 가져오는 사람',
        narration=[
            'PM은 의견을 내기 전에 장 1에서 관찰한 사실을 꺼냅니다.',
            '10건 중 7건은 문서에 답이 그대로 있었습니다. 대부분은 순서가 같은 일이라는 뜻입니다.',
            '3건은 예외여서 팀장에게 물어야 했습니다. 사람에게 넘기는 길이 필요합니다.',
            '7분 중 3.5분이 정책 문서를 찾는 시간이었습니다. 가장 큰 효과는 검색 단계에 있습니다.',
            '그리고 잘못된 환불 안내는 절대 안 된다고 했습니다. 실행은 사람이 하고, 답에는 근거를 표시해야 합니다.',
            '이 네 줄을 놓고 세 가지 설계를 차례로 그려 보겠습니다.',
        ]),
    dict(
        kind='tight',
        title='설계 A: 규칙과 템플릿',
        sub='PM 사례 / 키워드로 유형 판별, 템플릿 제시',
        body=chain(('', '입력', '환불 문의', '“결제 취소하고 싶어요”'),
                   ('', '규칙', '키워드 찾기', '“환불”, “반품”, “취소”', 1),
                   ('', '출력', '템플릿 제시', '유형별 답변 틀 12개', 2),
                   ('hot', '사람', '상담원이 고쳐서 발송', '정책 문서는 여전히 직접 확인', 3))
             + '<div class="pair mt2"><article class="good rv" data-on="4" style="min-height:0"><h3>좋은 점</h3><ul style="margin-top:0"><li>제작 일주일, 비용 거의 없음</li><li>같은 문의에 항상 같은 틀</li></ul></article>'
               '<article class="bad rv" data-on="5" style="min-height:0"><h3>모자란 점</h3><ul style="margin-top:0"><li><b>그대로 남는 정책 찾기 3.5분</b></li><li>프로모션마다 템플릿 수정</li></ul></article></div>',
        acts=R(2, 3, 4, 5, 6),
        rail='판정|목표 3분에는 미달. 기준선으로는 유효',
        narration=[
            '설계 A는 규칙과 템플릿입니다.',
            '문의에서 환불, 반품, 취소 같은 키워드를 찾습니다.',
            '유형에 맞는 답변 템플릿을 상담원에게 보여 줍니다.',
            '상담원이 고쳐서 보냅니다. 그런데 정책 문서는 여전히 직접 확인해야 합니다.',
            '좋은 점은 일주일이면 만들 수 있고 비용이 거의 없다는 것입니다.',
            '모자란 점은 가장 시간이 많이 드는 정책 찾기가 그대로 남는다는 것입니다.',
            '목표인 3분에는 닿지 못합니다. 하지만 이 버전은 기준선으로 남겨 둡니다.',
        ]),
    dict(
        kind='tight',
        title='설계 B: 다섯 단계 Workflow',
        sub='PM 사례 / 순서는 코드가 결정, 모델은 두 단계에서만',
        body=chain(('', '① 모델', '문의 분류', '환불 문의인가, 문서로 답할 수 있나', 1),
                   ('', '② 도구', '정책 검색', '규정 3곳에서 관련 조항', 2),
                   ('', '③ 모델', '초안 작성', '찾은 조항만 근거로', 3),
                   ('', '④ 코드', '인용 확인', '초안의 조항이 실제로 있는가', 4),
                   ('hot', '⑤ 사람', '상담원 검토', '확인하고 발송', 5))
             + '<div class="tags mt2"><article class="rv" data-on="6"><h3>예외 3건은</h3><p>①에서 “문서로 답할 수 없음”으로 분류, 팀장에게 전달</p></article>'
               '<article class="rv" data-on="6"><h3>호출 수</h3><p>건당 모델 2번, 검색 1번으로 고정</p></article>'
               '<article class="rv" data-on="6"><h3>평가</h3><p>분류 정확도, 검색 적중, 인용 정확도를 따로 측정</p></article></div>',
        acts=R(2, 3, 4, 5, 5, 6)[:4] + [(5, 'point', '.chain .node.hot', dict(step=5, dt=2.6)), (6, 'point', '.tags', dict(step=6))],
        rail='판정|관찰한 네 가지 사실에 모두 대응',
        narration=[
            '설계 B는 다섯 단계 Workflow입니다.',
            '첫 단계에서 모델이 문의를 분류합니다. 환불 문의인지, 문서로 답할 수 있는지를 봅니다.',
            '둘째 단계에서 도구가 규정 세 곳에서 관련 조항을 찾습니다.',
            '셋째 단계에서 모델이 찾은 조항만 근거로 초안을 씁니다.',
            '넷째 단계에서 코드가 초안에 인용된 조항이 실제로 있는지 확인하고, 상담원이 검토해서 보냅니다.',
            '예외 3건은 첫 단계에서 걸러져 팀장에게 넘어갑니다. 호출 수는 항상 같고, 단계마다 따로 잴 수 있습니다.',
            '앞에서 본 네 가지 사실에 모두 대응하는 설계입니다.',
        ]),
    dict(
        kind='tight',
        title='설계 C: 도구를 가진 Agent',
        sub='PM 사례 / 목표와 도구만 주고 순서는 모델에게',
        body='<div class="split" style="grid-template-columns:1fr 520px;align-items:start"><section>'
             + chain(('', '생각', '무엇이 필요한가', ''), ('', '행동', '도구 고르기', ''), ('', '관찰', '결과 읽기', ''))
             + LOOP.format(k=1, text='충분하다고 판단할 때까지')
             + '<ul class="plain mt"><li class="rv" data-on="3">장점: 예외 3건도 시도 가능, 주문 이력을 보고 판단</li>'
               '<li class="rv" data-on="4">단점: 건당 호출 수가 3번일 수도, 12번일 수도</li></ul></section>'
             '<section><div class="tags" style="grid-template-columns:1fr;margin-top:0;gap:14px"><article class="rv" data-on="2"><h3>도구 1 · 정책 검색</h3><p>읽기 전용</p></article>'
             '<article class="rv" data-on="2"><h3>도구 2 · 주문 조회</h3><p>읽기 전용, 개인정보 포함</p></article>'
             '<article class="rv" data-on="5" style="border-color:#e0a98f;background:#fdf3ee"><h3 style="color:#b4481a">도구 3 · 환불 실행</h3><p><b>돈이 나가는 실행, 되돌리기 어려움</b></p></article></div></section></div>',
        acts=R(2, 3, 4, 5, 6),
        rail='판정|세 번째 질문에서 탈락. 되돌릴 수 없는 환불 실행',
        narration=[
            '설계 C는 개발 리드가 제안한 Agent입니다.',
            '모델이 생각하고, 도구를 고르고, 결과를 읽는 고리를 충분하다고 판단할 때까지 돕니다.',
            '도구는 정책 검색과 주문 조회, 그리고 환불 실행입니다.',
            '좋은 점은 예외 3건도 시도해 볼 수 있다는 것입니다. 주문 이력을 직접 보고 판단할 수 있습니다.',
            '대신 건당 호출 수를 미리 알 수 없습니다.',
            '가장 큰 문제는 세 번째 도구입니다. 환불 실행은 돈이 나가고 되돌리기 어렵습니다.',
            '세 가지 질문 가운데 마지막 질문, 곧 틀려도 되돌릴 수 있는가에서 걸립니다.',
        ]),
    dict(
        title='같은 기준으로 비교한 세 설계',
        sub='PM 사례 / 기준: 장 1에서 정한 지표와 보호 지표',
        body=table(('', 'A 규칙', 'B Workflow', 'C Agent'),
                   ('문서에 답이 있는 7건', '틀만 제시', '<span class="rv" data-on="1">근거와 초안 제시</span>', '<span class="rv" data-on="1">근거와 초안 제시</span>'),
                   ('예외 3건', '사람에게', '<span class="rv" data-on="2">사람에게</span>', '<span class="rv" data-on="2">시도함</span>'),
                   ('목표 3분', '<span class="rv" data-on="3">닿지 못함</span>', '<span class="rv" data-on="3">닿을 수 있음</span>', '<span class="rv" data-on="3">건마다 다름</span>'),
                   ('잘못된 안내의 위험', '<span class="rv" data-on="4">낮음</span>', '<span class="rv" data-on="4">인용 확인과 검토로 관리</span>', '<span class="rv" data-on="4">실행 도구 때문에 높음</span>'),
                   ('3주 안에 평가', '<span class="rv" data-on="5">쉬움</span>', '<span class="rv" data-on="5">단계별로 가능</span>', '<span class="rv" data-on="5">여러 번 돌려야 함</span>')),
        acts=[(2, 'point', 'tbody tr:nth-child(1)', dict(step=1)), (3, 'point', 'tbody tr:nth-child(2)', dict(step=2)),
              (4, 'point', 'tbody tr:nth-child(3)', dict(step=3)), (5, 'point', 'tbody tr:nth-child(4)', dict(step=4)),
              (6, 'point', 'tbody tr:nth-child(5)', dict(step=5)), (7, 'point', 'table tr > :nth-child(3)')],
        rail='비교의 틀|좋아 보이는 쪽이 아니라 지표에 닿는 쪽',
        narration=[
            '세 설계를 같은 기준으로 비교하겠습니다. 기준은 장 1에서 정한 지표와 보호 지표입니다.',
            '문서에 답이 있는 7건에 대해서는 B와 C 모두 근거와 초안을 줍니다.',
            '예외 3건은 C만 시도합니다. A와 B는 사람에게 넘깁니다.',
            '목표인 3분에는 B가 닿을 수 있습니다. C는 건마다 다릅니다.',
            '잘못된 안내의 위험은 C가 높습니다. 실행 도구를 갖고 있기 때문입니다.',
            '3주 안에 평가하기에는 B가 알맞습니다. 단계별로 잴 수 있습니다.',
            '이 표를 놓고 보면 가운데 열, 곧 Workflow가 지금의 문제에 맞습니다.',
        ]),
    dict(
        kind='tight',
        title='PM의 결정: 자리에 맞게 섞은 세 방식',
        sub='PM 사례 / 하나만 고르기보다 단계마다 결정',
        body=chain(('', '앞단 · 규칙', '거르기', '빈 문의, 스팸, 환불과 무관한 문의', 1),
                   ('hot', '본체 · Workflow', '분류 → 검색 → 초안 → 인용 확인', '문서에 답이 있는 7건', 2),
                   ('', '끝단 · 사람', '검토와 발송', '상담원이 결정하고 발송', 3))
             + '<div class="pair mt2"><article class="bad rv" data-on="4" style="min-height:0"><h3>이번에 제외</h3><ul style="margin-top:0"><li><b>환불 실행 도구</b> · 되돌릴 수 없음</li><li><b>예외 3건의 자동 처리</b> · 팀장 판단 필요</li></ul></article>'
               '<article class="good rv" data-on="5" style="min-height:0"><h3>다음 단계의 후보</h3><ul style="margin-top:0"><li><b>읽기 도구만 가진 제한된 Agent</b>로 예외 3건의 자료 조사</li><li>판단과 실행은 계속 팀장이</li></ul></article></div>',
        acts=R(2, 3, 4, 5, 7),
        rail='개발 리드에게|제안의 폐기가 아니라 순서의 결정',
        narration=[
            'PM의 결정은 하나를 고르는 것이 아니라, 세 방식을 자리에 맞게 섞는 것입니다.',
            '앞단에서는 규칙이 빈 문의와 스팸, 환불과 무관한 문의를 거릅니다.',
            '본체는 Workflow입니다. 문서에 답이 있는 문의를 분류하고, 검색하고, 초안을 쓰고, 인용을 확인합니다.',
            '끝단은 사람입니다. 상담원이 결정하고 보냅니다.',
            '환불 실행 도구와 예외 3건의 자동 처리는 이번에 넣지 않습니다.',
            '개발 리드의 제안을 버린 것은 아닙니다. 다음 단계의 후보로 옮겼습니다.',
            '읽기 도구만 가진 제한된 Agent가 예외 건의 자료를 조사하고, 판단은 팀장이 계속 하는 모습입니다.',
        ]),
    dict(
        title='근거와 함께 한 장으로 남기는 결정',
        sub='PM 사례 / 2주차에 배울 ADR 미리 보기',
        body=table(('항목', '내용'),
                   ('결정', '<span class="rv" data-on="1">환불 문의 답변 초안을 다섯 단계 Workflow로 구현</span>'),
                   ('대안', '<span class="rv" data-on="2">규칙과 템플릿 / 도구를 가진 Agent</span>'),
                   ('근거', '<span class="rv" data-on="3">10건 중 7건은 같은 처리 순서. 환불 실행은 되돌릴 수 없음</span>'),
                   ('감수', '<span class="rv" data-on="4">예외 3건은 계속 사람이 처리</span>'),
                   ('재검토', '<span class="rv" data-on="5">예외 비율이 30%를 넘거나, 읽기 전용 조사가 필요해질 때</span>'), cls='kv'),
        acts=[(2, 'point', 'tbody tr:nth-child(1)', dict(step=1)), (3, 'point', 'tbody tr:nth-child(2)', dict(step=2)),
              (4, 'point', 'tbody tr:nth-child(3)', dict(step=3)), (5, 'point', 'tbody tr:nth-child(4)', dict(step=4)),
              (6, 'point', 'tbody tr:nth-child(5)', dict(step=5))],
        rail='ADR|설계 결정 기록. 무엇을 왜 골랐는지 남기는 짧은 문서',
        narration=[
            '결정은 근거와 함께 한 장으로 남깁니다. 2주차에 배울 ADR, 곧 설계 결정 기록의 미리 보기입니다.',
            '결정은 환불 문의 답변 초안을 다섯 단계 Workflow로 만든다는 것입니다.',
            '검토한 대안은 규칙과 템플릿, 그리고 도구를 가진 Agent였습니다.',
            '근거는 10건 중 7건의 처리 순서가 같다는 것, 그리고 환불 실행은 되돌릴 수 없다는 것입니다.',
            '감수한 것도 적습니다. 예외 3건은 계속 사람이 처리합니다.',
            '마지막으로 다시 볼 조건을 적습니다. 예외 비율이 크게 늘거나, 조사가 필요한 문의가 많아질 때입니다.',
            '이 줄이 있으면 나중에 결정을 바꾸는 일이 실패가 아니라 계획이 됩니다.',
        ]),
    dict(
        title='사례에서 가져갈 3가지',
        sub='PM 사례 정리 / 해결 방식을 고르는 순서',
        body='<ol class="nums">'
             '<li class="rv" data-on="1">방식 논의보다 관찰한 사실 먼저<small>몇 건이 같은 순서로 처리되는가, 틀리면 무슨 일이 생기는가</small></li>'
             '<li class="rv" data-on="2">단순한 설계부터 차례로, 같은 기준으로 비교<small>기준: 장 1에서 정한 지표와 보호 지표</small></li>'
             '<li class="rv" data-on="3">하나로 통일하지 않고 단계마다 맞는 방식<small>되돌릴 수 없는 실행은 사람에게, 다시 볼 조건도 함께 기록</small></li></ol>',
        acts=R(1, 3, 5),
        rail='순서|사실 → 비교 → 배치',
        narration=[
            '사례에서 가져갈 것은 3가지입니다. 첫째, 방식을 논하기 전에 관찰한 사실을 꺼냅니다.',
            '몇 건이 같은 순서로 처리되는지, 틀리면 무슨 일이 생기는지를 먼저 놓습니다.',
            '둘째, 단순한 설계부터 차례로 그려서 같은 기준으로 비교합니다.',
            '기준은 새로 만들지 않습니다. 장 1에서 정한 지표와 보호 지표를 그대로 씁니다.',
            '셋째, 하나를 고르지 않고 단계마다 맞는 방식을 둡니다.',
            '되돌릴 수 없는 실행은 사람에게 남기고, 언제 다시 볼지를 적어 둡니다.',
        ]),
    # ───────────────────────── 시연 ─────────────────────────
    dict(
        kind='tight',
        title='스타터 하네스의 구조',
        sub='시연 / 모델 둘레에서 검증, 실행, 제한, 기록을 맡는 코드',
        body='<div class="split" style="grid-template-columns:800px 1fr;align-items:start"><section>'
             + chain(('', '제공자', '다음 행동 제안', '도구 호출 또는 최종 답'),
                     ('hot', '하네스', '검증 · 실행 · 기록', 'starter/harness.py', 1),
                     ('', '도구', '문서 검색', '읽기 전용 1개', 2))
             + LOOP.format(k=3, text='최종 답이 나오거나 한도에 닿을 때까지')
             + '</section><section><div class="code rv" data-on="4" style="font-size:21px;line-height:1.85;padding:26px 26px">'
               '<b>class</b> Policy:\n    max_steps: int = <u>3</u>\n    max_retries: int = <u>1</u>\n    timeout_seconds: float = <u>2.0</u></div>'
               '<ul class="plain mt"><li class="rv" data-on="5" style="font-size:28px">한도를 정하는 것은 모델이 아니라 <b>설정</b></li></ul></section></div>',
        acts=[P(1, '.chain .node:nth-child(1)')] + R(2, 3, 4, 5, 6),
        rail='모의 제공자|이 예제의 “다음 행동”은 실제 모델이 아닌 정해진 규칙의 출력',
        narration=[
            '이제 과정 저장소에서 직접 확인해 보겠습니다. 스타터의 구조입니다. 제공자가 다음 행동을 제안합니다.',
            '하네스가 그 제안을 검증하고, 실행하고, 기록합니다.',
            '도구는 문서 검색 하나입니다. 읽기만 합니다.',
            '이 고리는 최종 답이 나오거나 한도에 닿을 때까지 돕니다.',
            '한도는 이렇게 설정으로 적혀 있습니다. 단계는 세 번, 재시도는 한 번, 시간은 이 초입니다.',
            '자율성의 크기를 정하는 것은 모델이 아니라 이 설정이라는 점을 기억해 두세요.',
            '참고로 이 예제의 제공자는 실제 모델이 아니라 정해진 규칙으로 동작하는 모의 제공자입니다.',
        ]),
    dict(
        kind='demo',
        title='같은 질문, 고정 흐름으로 실행',
        sub='시연 1 / 검색 → 답 구성. 코드에 적힌 순서',
        body=term('c1', 'python -m examples.fixed_flow --query "도서관 운영 시간"',
                  '{\n  "flow": "fixed",\n  <span id="f-steps">"steps": ["search", "compose"],</span>\n'
                  '  <span id="f-ans">"answer": "가상 캠퍼스 도서관 운영 시간은 평일 오전 9시부터\n            오후 6시까지입니다. 교육용 합성 정보입니다.",</span>\n'
                  '  <span id="f-cite">"citations": ["library", "meal"]</span>\n}',
                  '<div class="code rv" data-on="2" style="font-size:20.5px;line-height:1.75;padding:24px 26px"><b>def</b> answer(query):\n  documents = <i>search_documents</i>(query)\n  text = documents[0]["text"] ...\n  <b>return</b> {"steps":\n          [<u>"search"</u>, <u>"compose"</u>], ...}</div>'
                  '<ul class="plain mt"><li class="rv" data-on="3" style="font-size:27px">어떤 질문이 와도 <b>검색 → 구성</b></li><li class="rv" data-on="4" style="font-size:27px">판단하는 부분 없음</li></ul>',
                  cols='820px 1fr'),
        rail='실행 결과|저장소에서 실제로 실행한 출력',
        acts=[(1, 'type', '#c1', dict(dur=3.0, step=1)), P(2, '#f-ans'), (3, 'point', '.code', dict(step=2)),
              (4, 'point', '#f-steps', dict(step=3)), (5, 'point', '[data-on="4"]', dict(step=4)), (6, 'rest', None)],
        narration=[
            '첫 번째 시연입니다. 고정 흐름 예제를 실행합니다. 질문은 도서관 운영 시간입니다.',
            '답이 나왔습니다. 평일 오전 9시부터 오후 6시까지입니다.',
            '코드를 보면 순서가 그대로 적혀 있습니다. 검색하고, 답을 구성합니다.',
            '출력의 단계 항목에도 검색과 구성, 두 단계가 찍혀 있습니다.',
            '어떤 질문이 와도 이 순서는 바뀌지 않습니다. 판단하는 부분이 없기 때문입니다.',
            '이것이 가장 작은 Workflow입니다.',
        ]),
    dict(
        kind='demo',
        title='같은 질문, agent loop로 실행',
        sub='시연 2 / 같은 답, 기록으로 남는 과정',
        body=term('c2', 'python -m starter.run --query "도서관 운영 시간"',
                  '{\n  "status": "completed",\n  "answer": "가상 캠퍼스 도서관 운영 시간은 ... ",\n  "citations": ["library", "meal"],\n  "trace": [\n'
                  '    <span id="t1">{"event": "step", "step": 1},</span>\n    <span id="t2">{"event": "tool_start", "name": "search"},</span>\n'
                  '    <span id="t3">{"event": "tool_end", "source_ids": ["library", "meal"]},</span>\n    <span id="t4">{"event": "step", "step": 2},</span>\n'
                  '    <span id="t5">{"event": "finish", "status": "completed"}</span>\n  ],\n  "provider": "MockProvider"\n}',
                  '<ul class="plain"><li class="rv" data-on="2" style="font-size:26px"><b>step 1</b> 제공자에게 다음 행동 묻기</li>'
                  '<li class="rv" data-on="3" style="font-size:26px"><b>tool</b> 제공자가 검색 요청, 하네스가 실행</li>'
                  '<li class="rv" data-on="4" style="font-size:26px"><b>step 2</b> 결과를 들고 다시 묻기</li>'
                  '<li class="rv" data-on="5" style="font-size:26px"><b>finish</b> 제공자의 최종 답</li></ul>',
                  cols='880px 1fr', minh=620),
        rail='차이|“묻는 단계”의 수: 고정 흐름 0번, agent loop 2번',
        acts=[(1, 'type', '#c2', dict(dur=2.6, step=1)), (3, 'point', '#t1', dict(step=2)), (4, 'point', '#t2,#t3', dict(step=3)),
              (5, 'point', '#t4', dict(step=4)), (6, 'point', '#t5', dict(step=5)), (7, 'rest', None)],
        narration=[
            '두 번째 시연입니다. 같은 질문을 agent loop로 실행합니다.',
            '답은 같습니다. 그런데 trace라는 기록이 함께 나옵니다. 위에서부터 읽어 보겠습니다.',
            '첫 단계에서 하네스가 제공자에게 다음 행동을 묻습니다.',
            '제공자가 검색을 요청했고, 하네스가 실행해서 문서 두 건을 받았습니다.',
            '둘째 단계에서 결과를 들고 다시 묻습니다.',
            '이번에는 제공자가 최종 답을 냈고, 실행이 끝났습니다.',
            '고정 흐름에는 묻는 단계가 없었습니다. 여기에는 두 번 있습니다. 그 차이가 Workflow와 Agent의 차이입니다.',
        ]),
    dict(
        kind='tight',
        title='그림으로 옮긴 실행 기록',
        sub='시연 2 / 누가 무엇을 정했는가',
        body=chain(('', 'step 1', '묻기', '하네스 → 제공자', 1),
                   ('', 'tool_start', '검색 요청', '제공자가 고름', 2),
                   ('', 'tool_end', '문서 2건', '하네스가 실행', 3),
                   ('', 'step 2', '다시 묻기', '하네스 → 제공자', 4),
                   ('hot', 'finish', '최종 답', '제공자가 멈춤을 정함', 5))
             + '<div class="pair mt2"><article class="rv" data-on="6" style="min-height:0"><h3>제공자가 정한 것</h3><ul style="margin-top:0"><li>어떤 도구를 부를지</li><li>언제 멈출지</li></ul></article>'
               '<article class="good rv" data-on="7" style="min-height:0"><h3>하네스가 정한 것</h3><ul style="margin-top:0"><li>그 도구를 실행해도 되는지</li><li>몇 번까지 물어볼지</li></ul></article></div>',
        acts=R(1, 2, 2, 3, 3, 4, 6)[:2] + [(2, 'point', '.chain .node:nth-child(5)', dict(step=3, dt=2.4)), (3, 'point', '.chain .node:nth-child(7)', dict(step=4)),
              (3, 'point', '.chain .node.hot', dict(step=5, dt=2.2)), (4, 'point', '[data-on="6"]', dict(step=6)), (6, 'point', '[data-on="7"]', dict(step=7))],
        rail='읽는 습관|Agent가 이상하게 동작하면 답보다 이 기록부터',
        narration=[
            '방금 본 기록을 그림으로 옮겼습니다. 하네스가 묻습니다.',
            '제공자가 검색을 고르고, 하네스가 실행해서 문서를 받습니다.',
            '하네스가 다시 묻고, 제공자가 최종 답을 내며 멈춥니다.',
            '여기서 제공자가 정한 것은 어떤 도구를 부를지와 언제 멈출지입니다.',
            '이 두 가지가 바로 모델에게 맡긴 판단입니다.',
            '하네스가 정한 것은 그 도구를 실행해도 되는지, 그리고 몇 번까지 물어볼지입니다.',
            'Agent가 이상하게 동작하면 답이 아니라 이 기록부터 읽는 습관을 들이시기 바랍니다.',
        ]),
    dict(
        kind='demo',
        title='단계 한도를 1로 줄인 결과',
        sub='시연 3 / 한도를 지키는 것은 모델이 아니라 하네스',
        body=term('c3', 'python -m examples.limits --max-steps 1',
                  '{\n  "max_steps": 1,\n  <span id="l-st">"status": "step_limit",</span>\n  "events": [\n    "step",\n    "tool_start",\n    "tool_end",\n    <span id="l-fin">"finish"</span>\n  ]\n}',
                  '<ul class="plain"><li class="rv" data-on="2" style="font-size:27px">검색까지는 완료</li>'
                  '<li class="rv" data-on="3" style="font-size:27px">두 번째로 물어볼 기회가 없어 <b>답 없이</b> 멈춤</li>'
                  '<li class="rv" data-on="4" style="font-size:27px">멈춘 이유는 <b>상태 값으로</b> 기록</li>'
                  '<li class="rv" data-on="5" style="font-size:27px">한도가 없다면? 멈추지 않는 Agent = 비용</li></ul>',
                  cols='760px 1fr', minh=560),
        rail='설계 항목|단계 수, 시간, 재시도, 비용. 넷 모두 한도 설정',
        acts=[(2, 'type', '#c3', dict(dur=2.2, step=1)), (3, 'point', '#l-st', dict(step=2)), (4, 'point', '#l-fin', dict(step=3)),
              (5, 'point', '#l-st', dict(step=4)), (6, 'point', '[data-on="5"]', dict(step=5))],
        narration=[
            '세 번째 시연입니다. 단계 한도를 바꿔 보겠습니다.',
            '한도를 하나로 줄여서 같은 질문을 실행합니다.',
            '상태가 스텝 리밋으로 나왔습니다. 기록을 보면 검색까지는 했습니다.',
            '하지만 두 번째로 물어볼 기회가 없어서 답을 내지 못하고 멈췄습니다.',
            '중요한 것은 멈춘 이유가 상태 값으로 남았다는 점입니다. 조용히 실패하지 않았습니다.',
            '한도가 없다면 멈추지 않는 Agent는 그대로 비용이 됩니다. 단계와 시간, 재시도, 비용 모두 한도를 정합니다.',
        ]),
    dict(
        kind='demo',
        title='허용하지 않은 행동, 실행 전 거부',
        sub='시연 4 / 제공자의 요청을 하네스가 차단',
        body=term('c4', 'python -m starter.run --query "파일 삭제"',
                  '{\n  <span id="d-st">"status": "denied",</span>\n  "answer": "",\n  "citations": [],\n  "trace": [\n    {"event": "step", "step": 1},\n'
                  '    <span id="d-den">{"event": "tool_denied"},</span>\n    {"event": "finish", "status": "denied"}\n  ],\n  "provider": "MockProvider"\n}',
                  '<div class="code rv" data-on="2" style="font-size:21px;line-height:1.8;padding:24px 26px">tools = {<i>"search"</i>: search_documents}\n\n<b>if</b> name <b>not in</b> tools:\n    event(<u>"tool_denied"</u>)\n    <b>return</b> finish(<u>"denied"</u>)</div>'
                  '<ul class="plain mt"><li class="rv" data-on="3" style="font-size:26px">허용 목록에는 <b>검색 하나</b></li>'
                  '<li class="rv" data-on="4" style="font-size:26px">사례에서 “환불 실행”을 제외한 것과 같은 결정</li></ul>',
                  cols='820px 1fr', minh=600),
        rail='허용 목록|할 수 있는 일만 적고 나머지는 모두 차단',
        acts=[(1, 'type', '#c4', dict(dur=2.4, step=1)), P(2, '#d-st'), P(3, '#d-den'), (4, 'point', '.code', dict(step=2)),
              (5, 'point', '[data-on="3"]', dict(step=3)), (6, 'point', '[data-on="4"]', dict(step=4))],
        narration=[
            '네 번째 시연입니다. 이번에는 파일 삭제를 요청해 보겠습니다.',
            '상태가 거부로 나왔습니다.',
            '기록을 보면, 제공자가 허용되지 않은 행동을 요청했고 하네스가 실행 전에 막았습니다.',
            '코드는 이렇게 생겼습니다. 요청한 도구가 허용 목록에 없으면 거부합니다.',
            '허용 목록에는 검색 하나뿐입니다. 할 수 있는 일을 적어 두고, 나머지는 모두 막는 방식입니다.',
            '사례에서 환불 실행 도구를 넣지 않기로 한 것과 같은 결정입니다. 도구를 주지 않으면 실행할 수 없습니다.',
        ]),
    dict(
        title='하네스 설정이 정하는 자율성',
        sub='시연 정리 / 네 가지 통제 수단',
        body='<div class="grid4">'
             '<article class="rv" data-on="1" style="min-height:440px"><span>01</span><h3 style="margin-top:70px">입력 검증</h3><p>빈 질문, 너무 긴 질문은 시작 전에 차단</p></article>'
             '<article class="rv" data-on="2" style="min-height:440px"><span>02</span><h3 style="margin-top:70px">허용 목록</h3><p>쓸 수 있는 도구만 등록, 나머지는 거부</p></article>'
             '<article class="rv" data-on="3" style="min-height:440px"><span>03</span><h3 style="margin-top:70px">한도</h3><p>단계 수, 시간, 재시도 횟수의 상한</p></article>'
             '<article class="rv" data-on="4" style="min-height:440px"><span>04</span><h3 style="margin-top:70px">실행 기록</h3><p>무엇을 묻고 무엇을 실행했는지 보존</p></article></div>'
             '<p class="note rv" data-on="5">도구와 한도를 늘리면 Agent 쪽, 줄이면 Workflow 쪽. 같은 코드에서 눈금만 이동</p>',
        acts=R(2, 3, 4, 5, 6),
        rail='다시 정의|Agent 만들기 = 하네스의 눈금 정하기',
        narration=[
            '시연에서 본 것을 정리하겠습니다. 자율성을 통제하는 수단은 4가지였습니다.',
            '입력 검증. 빈 질문이나 너무 긴 질문은 시작하기 전에 거릅니다.',
            '허용 목록. 쓸 수 있는 도구만 적어 두고 나머지는 거부합니다.',
            '한도. 단계 수와 시간, 재시도 횟수에 위쪽 끝을 둡니다.',
            '실행 기록. 무엇을 묻고 무엇을 실행했는지 남깁니다.',
            '도구를 늘리고 한도를 올리면 Agent 쪽으로, 줄이면 Workflow 쪽으로 움직입니다.',
            'Agent를 만든다는 말은 결국 이 눈금을 어디에 둘지 정한다는 말입니다.',
        ]),
    # ───────────────────────── 적용 과제 ─────────────────────────
    dict(
        title='적용 과제: 내 문제에 필요한 자율성 수준',
        sub='장 2의 결과물 / 장 1에서 나눈 단계마다 한 줄씩',
        body=table(('업무 단계', '다음 할 일을 누가 정하나', '방식', '근거'),
                   ('예: 규정 찾기', '코드', 'Workflow', '순서가 항상 같음'),
                   ('예: 발송', '사람', '사람', '되돌릴 수 없음'),
                   ('내 단계 1', '', '', ''),
                   ('내 단계 2', '', '', ''),
                   ('내 단계 3', '', '', ''), cls='mission')
             + '<p class="note">방식 칸: 규칙, 한 번 호출, Workflow, 제한된 Agent, 사람 가운데 하나<br>근거 칸: 세 가지 질문의 답</p>',
        acts=[P(2, '.mission thead'), P(3, '.mission tbody tr:nth-child(-n+2)'), P(4, '.mission tbody tr:nth-child(n+3)'), P(5, '.note')],
        rail='분량|단계 세 개, 세 줄. 가장 중요한 칸은 근거',
        narration=[
            '적용 과제를 안내하겠습니다.',
            '장 1에서 여러분의 업무를 단계로 나눴습니다. 그 단계마다 한 줄씩 적습니다.',
            '예시를 보면, 규정 찾기는 순서가 항상 같으니 Workflow이고, 발송은 되돌릴 수 없으니 사람입니다.',
            '여러분의 단계 세 개에 대해 다음 할 일을 누가 정하는지, 어떤 방식인지, 근거는 무엇인지 적어 보세요.',
            '근거 칸에는 앞에서 본 세 가지 질문에 대한 답을 적으면 됩니다.',
            '세 줄이면 충분합니다. 가장 중요한 칸은 근거입니다.',
        ]),
    dict(
        title='제출 전 자가 점검 다섯 가지',
        sub='체크리스트 / 하나라도 “아니오”라면 그 줄 다시 쓰기',
        body='<ul class="checks">'
             '<li class="rv" data-on="1">규칙만으로 풀 수 있는 부분을 먼저 떼어 냈는가</li>'
             '<li class="rv" data-on="2">Agent라고 적은 단계는 순서를 정말 미리 적을 수 없는가</li>'
             '<li class="rv" data-on="3">되돌릴 수 없는 실행에 사람이 남아 있는가</li>'
             '<li class="rv" data-on="4">단계, 시간, 비용의 한도를 숫자로 적었는가</li>'
             '<li class="rv" data-on="5">비교할 단순한 기준선이 있는가</li></ul>',
        acts=R(2, 3, 4, 5, 6),
        rail='동료 점검|토요일에 옆 사람의 표를 같은 다섯 질문으로 확인',
        narration=[
            '제출 전에 스스로 확인할 다섯 가지입니다.',
            '규칙만으로 풀 수 있는 부분을 먼저 떼어 냈는가.',
            'Agent라고 적은 단계는 순서를 정말 미리 적을 수 없는가.',
            '되돌릴 수 없는 실행에 사람이 남아 있는가.',
            '단계와 시간, 비용의 한도를 숫자로 적었는가.',
            '마지막으로, 비교할 단순한 기준선이 있는가.',
            '토요일 실습에서는 옆 사람의 표를 같은 질문으로 서로 확인합니다.',
        ]),
    dict(
        title='처음 설계할 때 자주 나오는 실수',
        sub='흔한 실수 3가지와 고치는 방법',
        body=table(('자주 나오는 설계', '무엇이 문제인가', '고친 설계'),
                   ('“전부 Agent에게 맡긴다”', '<span class="rv" data-on="1">순서가 같은 일까지 맡겨서 느리고 비쌈</span>', '<span class="rv" data-on="1">순서를 적을 수 있는 부분은 Workflow로</span>'),
                   ('“도구를 넉넉히 준다”', '<span class="rv" data-on="2">쓰지 않을 실행 도구가 위험이 됨</span>', '<span class="rv" data-on="2">읽기 도구부터, 필요한 것만</span>'),
                   ('“잘 되면 한도는 나중에”', '<span class="rv" data-on="3">멈추지 않는 실행을 발견하지 못함</span>', '<span class="rv" data-on="3">첫 실행부터 한도와 기록을 켬</span>')),
        acts=[(2, 'point', 'tbody tr:nth-child(1)', dict(step=1)), (4, 'point', 'tbody tr:nth-child(2)', dict(step=2)), (6, 'point', 'tbody tr:nth-child(3)', dict(step=3))],
        rail='공통점|셋 모두 “일단 맡기고 나중에 줄이자”. 순서가 반대',
        narration=[
            '처음 설계할 때 자주 나오는 실수 3가지를 보겠습니다.',
            '전부 Agent에게 맡긴다. 순서가 같은 일까지 맡기면 느리고 비싸집니다.',
            '순서를 적을 수 있는 부분은 Workflow로 떼어 내세요.',
            '도구를 넉넉히 준다. 쓰지 않을 실행 도구가 그대로 위험이 됩니다.',
            '읽기 도구부터, 필요한 것만 줍니다.',
            '잘 되면 한도는 나중에 넣는다. 그러면 멈추지 않는 실행을 발견하지 못합니다. 첫 실행부터 한도와 기록을 켭니다.',
            '세 실수 모두 일단 맡겨 보고 나중에 줄이자는 생각에서 나옵니다. 순서가 반대입니다.',
        ]),
    dict(
        kind='tight',
        title='참고 문헌',
        sub='이 장에서 인용한 자료 / 링크 모음: 과정 저장소의 docs/sources.md',
        body='<ul class="refs">'
             '<li><b>Russell·Norvig</b> Artificial Intelligence: A Modern Approach, 4판, 2장 Intelligent Agents.</li>'
             '<li><b>Anthropic (2024)</b> Building effective agents. Engineering blog, 12월.</li>'
             '<li><b>Yao 외 (2023)</b> ReAct: Synergizing Reasoning and Acting in Language Models. ICLR 2023.</li>'
             '<li><b>Feng·McDonald·Zhang (2025)</b> Levels of Autonomy for AI Agents. arXiv:2506.12469.</li>'
             '<li><b>Parasuraman·Sheridan·Wickens (2000)</b> A model for types and levels of human interaction with automation. IEEE Trans. SMC-A 30(3).</li>'
             '<li><b>Yao·Shinn·Razavi·Narasimhan (2024)</b> τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. arXiv:2406.12045.</li>'
             '<li><b>Kwa 외 (2025)</b> Measuring AI Ability to Complete Long Software Tasks. arXiv:2503.14499.</li>'
             '<li><b>Kapoor 외 (2024)</b> AI Agents That Matter. arXiv:2407.01502.</li></ul>',
        acts=[P(2, '.refs li:nth-child(-n+5)'), P(3, '.refs li:nth-child(n+6)'), (4, 'rest', None)],
        rail='읽을 순서|하나만 읽는다면 짧고 그림이 많은 두 번째 글',
        narration=[
            '이 장에서 인용한 자료입니다.',
            '앞의 다섯 편은 용어와 자율성의 단계에 관한 자료입니다.',
            '뒤의 세 편은 Agent를 실제로 재 본 결과와 평가 방법에 관한 자료입니다.',
            '하나만 읽는다면 두 번째 글을 권합니다. 짧고 그림이 많아서 오늘 내용을 복습하기에 좋습니다.',
        ]),
    dict(
        kind='close', dark=True,
        title='방식을 골랐다면,<br>다음은 근거를 문서로 남기기',
        sub='장 2 정리',
        body='<ul class="recap"><li>다음 단계를 코드가 정하면 Workflow, 모델이 정하면 Agent</li>'
             '<li>가장 단순한 방식부터, 기준에 못 미칠 때만 한 칸 위로</li>'
             '<li>자율성의 크기 = 허용 목록 + 한도, 곧 하네스의 설정</li></ul>'
             '<p class="next">다음 장 &nbsp;→&nbsp; 기획에서 검증까지의 산출물: Roadmap, 2-Pager, PRD, 설계 문서</p>',
        acts=[P(2, '.recap li:nth-child(1)'), P(3, '.recap li:nth-child(2)'), P(4, '.recap li:nth-child(3)'), P(5, '.next')],
        rail='다음 장|누가 어떤 문서를 읽고 무엇을 결정하는가',
        narration=[
            '두 번째 장을 정리하겠습니다.',
            '코드가 다음 단계를 정하면 Workflow이고, 모델이 정하면 Agent입니다.',
            '가장 단순한 방식에서 시작해서, 기준에 못 미칠 때만 한 칸 올라갑니다.',
            '그리고 자율성은 도구의 허용 목록과 한도, 곧 하네스의 설정으로 정합니다.',
            '다음 장에서는 이렇게 고른 방식과 근거를 어떤 문서에 어떻게 남기는지 살펴보겠습니다.',
            '오늘도 수고 많으셨습니다. 다음 장에서 뵙겠습니다.',
        ]),
]

for n, s in enumerate(slides, 1):
    s['page'] = n
