"""V01 장 1 초안: 장표 본문과 내레이션. narration의 한 항목이 자막 한 구간입니다."""

COURSE = '에이전틱AI실습프로젝트'
EPISODE = 'V01 · 장 1'
TITLE = 'Agentic AI 제품 라이프사이클과 문제 선정'

# 자막 표기 → 합성 음성용 읽기. 긴 표기부터 적용합니다.
SPOKEN = [
    ('장 1', '일 장'), ('장 2', '이 장'), ('장 3', '삼 장'), ('장 4', '사 장'),
    ('Agentic AI', '에이전틱 에이아이'), ('Production', '프로덕션'), ('Workflow', '워크플로'),
    ('Agent', '에이전트'), ('Roadmap', '로드맵'), ('2-Pager', '투 페이저'),
    ('PoC', '피오씨'), ('MVP', '엠브이피'), ('PRD', '피알디'), ('VOD', '브이오디'),
    ('AI', '에이아이'), ('CS', '씨에스'), ('PM', '피엠'), ('README', '리드미'),
    ('7분', '칠 분'), ('3분', '삼 분'), ('3주', '삼 주'), ('9편', '아홉 편'), ('3번', '세 번'),
    ('3개', '세 개'), ('4개', '네 개'), ('1주차', '일 주차'), ('2주차', '이 주차'), ('3주차', '삼 주차'),
    ('10건', '열 건'), ('30건', '서른 건'), ('20건', '스무 건'), ('95%', '구십오 퍼센트'), ('1개', '한 개'),
]


def flow(*steps):
    return '<ol class="flow">' + ''.join(
        f'<li><span class="k">{k}</span><strong>{t}</strong><p>{d}</p></li>' for k, t, d in steps) + '</ol>'


def table(head, *rows, cls=''):
    return (f'<table class="{cls}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')


def split(left, right):
    return f'<div class="split"><section>{left}</section><section>{right}</section></div>'


slides = [
    dict(
        kind='cover', dark=True,
        title='Agentic AI 제품 라이프사이클과<br>문제 선정',
        sub='V01 · 장 1 &nbsp;/&nbsp; 좋은 문제는 어떻게 적는가',
        body='<p class="byline">에이전틱AI실습프로젝트 · 2026 겨울 계절학기<br>차성재</p>',
        acts=[(3, 'point', '.sub')],
        rail='오늘의 질문|무엇을 만들지보다, 누구의 어떤 일을 바꿀지를 먼저 정합니다.',
        narration=[
            '안녕하세요, 에이전틱 AI 실습 프로젝트를 맡은 차성재입니다.',
            '첫 번째 영상의 주제는 제품 라이프사이클과 문제 선정입니다.',
            '이번 장에서는 무엇을 만들지 정하기 전에, 문제를 어떻게 적어야 하는지부터 살펴보겠습니다.',
        ]),
    dict(
        title='3주 동안 한 사람의 업무를 바꾸는 제품을 만듭니다',
        sub='VOD 9편과 토요일 실습 3번 / 주차마다 산출물이 하나씩 쌓입니다',
        body=flow(
            ('1주차', '문제 발견과 기초 구현', '문제 선정, 구조화 출력, 검색과 도구 사용'),
            ('2주차', '평가 가능한 기획과 설계', '2-Pager, PRD, 평가 기준, 설계 문서'),
            ('3주차', '구현·운영·출시 검증', '구현, 실패 분석, 비용 점검, 데모'),
        ) + '<p class="note">중간 평가는 기획 문서, 기말 평가는 동작하는 프로토타입과 데모 영상입니다. 필기시험은 없습니다.</p>',
        acts=[(3, 'point', '.flow li:nth-child(1)'), (4, 'point', '.flow li:nth-child(2)'), (5, 'point', '.flow li:nth-child(3)'), (6, 'point', '.note')],
        rail='과정 구조|평일에는 영상으로 개념을 보고, 토요일에 직접 만듭니다.',
        narration=[
            '먼저 3주 과정 전체를 보겠습니다.',
            '평일에는 VOD 9편으로 개념과 사례를 보고, 토요일 3번은 강의실에서 직접 만듭니다.',
            '1주차에는 문제를 고르고 기초 기능을 구현합니다.',
            '2주차에는 평가할 수 있는 기획과 설계 문서를 작성합니다.',
            '3주차에는 구현을 마무리하고, 실패를 분석해서 데모로 정리합니다.',
            '필기시험은 없고, 중간에는 기획 문서를, 기말에는 프로토타입과 데모 영상을 제출합니다.',
        ]),
    dict(
        title='오늘 영상은 4개의 장으로 진행합니다',
        sub='지금 보시는 부분은 장 1입니다',
        body='<ol class="agenda">'
             '<li class="on"><span>장 1</span><strong>사용자·업무·현재 대안·가치 지표</strong><em>PoC, MVP, Production의 차이</em></li>'
             '<li><span>장 2</span><strong>Workflow와 Agent</strong><em>규칙 기반으로 충분한 조건</em></li>'
             '<li><span>장 3</span><strong>기획에서 검증까지의 산출물</strong><em>Roadmap, 2-Pager, PRD, 설계 문서</em></li>'
             '<li><span>장 4</span><strong>후보 3개 비교와 핵심 시나리오</strong><em>범위, 데이터, 위험</em></li>'
             '</ol>',
        acts=[(2, 'point', '.agenda li:nth-child(1)'), (3, 'point', '.agenda li:nth-child(2)'), (3, 'point', '.agenda li:nth-child(3)', dict(dt=3.6)), (4, 'point', '.agenda li:nth-child(4)')],
        rail='장 1의 결과물|문제 문장 하나와 측정할 지표 하나.',
        narration=[
            '오늘 영상은 4개의 장으로 나뉩니다.',
            '장 1에서는 문제를 적는 네 가지 항목과 PoC, MVP, Production의 차이를 다룹니다.',
            '장 2에서는 Workflow와 Agent를 비교하고, 장 3에서는 기획 산출물의 역할을 정리합니다.',
            '마지막 장 4에서는 여러분이 가져올 후보 3개를 비교하는 방법을 안내합니다.',
        ]),
    dict(
        title='좋은 문제는 네 가지 항목으로 적습니다',
        sub='네 칸을 모두 채울 수 있어야 만들 준비가 된 문제입니다',
        body='<div class="grid4">'
             '<article><span>01</span><h3>사용자</h3><p>누가 겪는 일인가요?<br>직무와 상황까지 적습니다.</p></article>'
             '<article><span>02</span><h3>업무</h3><p>어떤 작업을 얼마나 자주,<br>어떤 순서로 하나요?</p></article>'
             '<article><span>03</span><h3>현재 대안</h3><p>지금은 무엇으로 해결하나요?<br>수작업도 대안입니다.</p></article>'
             '<article><span>04</span><h3>가치 지표</h3><p>나아졌다는 것을<br>어떤 숫자로 확인하나요?</p></article>'
             '</div>',
        acts=[(2, 'point', 'article:nth-child(1)'), (3, 'point', 'article:nth-child(2)'), (4, 'point', 'article:nth-child(3)'), (5, 'point', 'article:nth-child(4)'), (6, 'rest', None)],
        rail='점검 기준|한 칸이라도 비어 있으면 아직 아이디어 단계입니다.',
        narration=[
            '좋은 문제는 네 가지 항목으로 적을 수 있습니다.',
            '첫째는 사용자입니다. 누가 겪는 일인지, 직무와 상황까지 구체적으로 적습니다.',
            '둘째는 업무입니다. 그 사람이 어떤 작업을 얼마나 자주, 어떤 순서로 하는지 적습니다.',
            '셋째는 현재 대안입니다. 지금은 무엇으로 해결하고 있는지 확인합니다.',
            '넷째는 가치 지표입니다. 나아졌다는 사실을 어떤 숫자로 확인할지 정합니다.',
            '네 칸 중 하나라도 비어 있다면, 아직 아이디어 단계라고 보시면 됩니다.',
        ]),
    dict(
        title='“사내 업무 시간을 줄여 주세요”',
        sub='PM 사례 / 현업에서 자주 받는 요청을 그대로 옮긴 문장입니다',
        body=split(
            '<h3>이 문장에 없는 것</h3><ul class="plain">'
            '<li><strong>누구의</strong> 시간인지</li>'
            '<li><strong>어떤 작업</strong>의 시간인지</li>'
            '<li>지금 <strong>얼마나</strong> 걸리는지</li>'
            '<li>얼마나 줄면 <strong>성공</strong>인지</li></ul>',
            '<h3>그대로 받으면 생기는 일</h3><ul class="plain">'
            '<li>만드는 사람마다 다른 제품을 떠올립니다</li>'
            '<li>데모는 되지만 쓰는 사람이 없습니다</li>'
            '<li>끝났는지 판단할 기준이 없습니다</li></ul>')
            + '<p class="note">교육용으로 재구성한 가상의 사례입니다.</p>',
        acts=[(2, 'point', 'h1'), (3, 'point', '.split section:nth-child(1) li:nth-child(-n+2)'), (4, 'point', '.split section:nth-child(1) li:nth-child(n+3)'), (5, 'point', '.split section:nth-child(2) .plain'), (6, 'rest', None)],
        rail='PM의 첫 작업|요청을 받아 적지 않고, 관찰할 수 있는 문장으로 바꿉니다.',
        narration=[
            '사례를 하나 보겠습니다. 현업에서 자주 받는 요청입니다.',
            '사내 업무 시간을 줄여 주세요.',
            '이 문장에는 누구의 시간인지, 어떤 작업인지가 없습니다.',
            '지금 얼마나 걸리는지, 얼마나 줄면 성공인지도 알 수 없습니다.',
            '이 상태로 개발을 시작하면 만드는 사람마다 다른 제품을 떠올립니다.',
            '그래서 PM의 첫 작업은 요청을 관찰할 수 있는 문장으로 바꾸는 일입니다.',
        ]),
    dict(
        title='요청을 관찰할 수 있는 작업으로 바꿉니다',
        sub='AS-IS → TO-BE / 옆에서 지켜보면 확인할 수 있는 수준까지',
        body=split(
            '<h3>AS-IS / 요청 문장</h3><div class="quote">사내 업무 시간을<br>줄여 주세요.</div>',
            '<h3>TO-BE / 관찰 가능한 작업</h3>'
            + table(('항목', '내용'),
                    ('사용자', 'CS팀 상담원'),
                    ('업무', '환불 문의에 답변을 작성'),
                    ('과정', '정책 문서 3곳을 찾아 읽고 문장을 직접 씀'),
                    ('현재', '문의 한 건에 평균 7분'), cls='kv'))
            + '<p class="note">수치는 설명을 위한 가정입니다. 실제 프로젝트에서는 직접 재거나 담당자에게 확인합니다.</p>',
        acts=[(1, 'point', '.quote'), (2, 'point', '.kv tbody tr:nth-child(1)'), (3, 'point', '.kv tbody tr:nth-child(2)'), (4, 'point', '.kv tbody tr:nth-child(3)'), (5, 'point', '.kv tbody tr:nth-child(4)'), (6, 'rest', None)],
        rail='확인 방법|이 문장을 들고 현장에 가면 같은 장면을 볼 수 있어야 합니다.',
        narration=[
            '같은 요청을 이렇게 바꿔 보겠습니다.',
            '사용자는 CS팀 상담원입니다.',
            '업무는 환불 문의에 답변을 작성하는 일입니다.',
            '상담원은 정책 문서 3곳을 찾아 읽고, 답변 문장을 직접 씁니다.',
            '그래서 문의 한 건에 평균 7분이 걸린다고 가정하겠습니다.',
            '이 정도로 적으면 옆에서 지켜보면서 사실인지 확인할 수 있습니다.',
        ]),
    dict(
        title='지표는 기준선, 목표, 측정 방법을 함께 적습니다',
        sub='좋아진 지표 하나와 나빠지면 안 되는 지표 하나를 같이 둡니다',
        body=table(('지표', '기준선', '목표', '측정 방법'),
                   ('건당 답변 작성 시간', '7분', '3분', '상담 30건을 직접 측정'),
                   ('정책 인용 정확도', '사람 검토 기준', '95% 이상', '평가용 문의 20건으로 채점'),
                   ('재문의 비율', '현재 수준', '늘지 않음', '답변 뒤 같은 고객의 재문의 확인'))
             + '<p class="note">시간만 줄이고 정확도를 확인하지 않으면, 틀린 답을 빨리 보내는 제품이 됩니다.</p>',
        acts=[(2, 'point', 'tbody tr:nth-child(1)'), (3, 'point', 'tbody tr:nth-child(1) td:nth-child(4)'), (5, 'point', 'tbody tr:nth-child(n+2)'), (6, 'point', '.note')],
        rail='보호 지표|속도를 올릴 때 품질이 떨어지는지 같이 봅니다.',
        narration=[
            '다음은 지표입니다. 지표는 기준선과 목표, 측정 방법을 함께 적습니다.',
            '건당 답변 작성 시간을 7분에서 3분으로 줄이는 것이 첫 번째 목표입니다.',
            '상담 30건을 직접 재서 확인합니다.',
            '여기에 나빠지면 안 되는 지표를 같이 둡니다.',
            '정책 인용 정확도는 95% 이상을 유지하고, 재문의 비율은 늘지 않아야 합니다.',
            '시간만 보면 틀린 답을 빨리 보내는 제품이 될 수 있기 때문입니다.',
        ]),
    dict(
        title='사용자는 이미 어떤 방법으로든 해결하고 있습니다',
        sub='현재 대안 / 새 제품은 지금의 방법보다 나아야 선택됩니다',
        body='<div class="grid3">'
             '<article><h3>직접 찾기</h3><p>사내 위키와 정책 문서를 검색해서 읽습니다.</p><em>정확하지만 오래 걸립니다</em></article>'
             '<article><h3>답변 템플릿</h3><p>자주 쓰는 문장을 복사해서 고칩니다.</p><em>빠르지만 예외에 약합니다</em></article>'
             '<article><h3>동료에게 묻기</h3><p>경험 많은 선배에게 메신저로 묻습니다.</p><em>정확하지만 선배의 시간을 씁니다</em></article>'
             '</div><p class="note">대안의 장점은 새 제품이 지켜야 할 조건이고, 단점은 새 제품이 들어갈 자리입니다.</p>',
        acts=[(3, 'point', 'article:nth-child(1)'), (3, 'point', 'article:nth-child(2)', dict(dt=2.2)), (3, 'point', 'article:nth-child(3)', dict(dt=4.4)), (5, 'point', '.note')],
        rail='비교 대상|다른 AI 제품이 아니라 사용자의 지금 방식입니다.',
        narration=[
            '세 번째 항목은 현재 대안입니다.',
            '사용자는 이미 어떤 방법으로든 이 일을 해결하고 있습니다.',
            '문서를 직접 찾기도 하고, 답변 템플릿을 고쳐 쓰기도 하고, 선배에게 묻기도 합니다.',
            '새 제품의 비교 대상은 다른 AI 제품이 아니라 바로 이 방식들입니다.',
            '대안의 장점은 우리가 지켜야 할 조건이고, 단점은 우리 제품이 들어갈 자리입니다.',
        ]),
    dict(
        title='PoC, MVP, Production은 답하려는 질문이 다릅니다',
        sub='같은 기능이라도 단계에 따라 완료 기준이 달라집니다',
        body=table(('', 'PoC', 'MVP', 'Production'),
                   ('답할 질문', '기술로 가능한가', '사용자가 실제로 쓰는가', '안정적으로 운영되는가'),
                   ('사용자', '만든 사람', '소수의 실제 사용자', '전체 대상 사용자'),
                   ('데이터', '예시 몇 건', '평가 세트와 실제 사례', '운영 데이터와 모니터링'),
                   ('완료 기준', '한 번 동작', '핵심 흐름 1개가 기준 통과', '장애·비용·보안 대응'), cls='stage'),
        acts=[(2, 'point', '.stage tr > :nth-child(2)'), (3, 'point', '.stage tr > :nth-child(3)'), (5, 'point', '.stage tr > :nth-child(4)'), (6, 'point', '.stage tbody tr:nth-child(4) td:nth-child(2)')],
        rail='흔한 실수|PoC가 동작한 것을 제품이 완성된 것으로 보고합니다.',
        narration=[
            '이제 제품 단계를 구분해 보겠습니다.',
            'PoC는 기술로 가능한지를 확인하는 단계입니다. 예시 몇 건으로 한 번 동작하면 충분합니다.',
            'MVP는 사용자가 실제로 쓰는지를 확인합니다.',
            '핵심 흐름 1개가 미리 정한 기준을 통과해야 합니다.',
            'Production은 안정적으로 운영되는지를 묻습니다. 장애와 비용, 보안까지 대응해야 합니다.',
            'PoC가 한 번 동작한 것을 제품 완성으로 보고하는 실수가 가장 흔합니다.',
        ]),
    dict(
        kind='demo',
        title='PoC와 MVP의 차이를 직접 실행해서 확인합니다',
        sub='과정 저장소의 스타터 예제 / 비용 없이 실행되는 모의 응답 구성입니다',
        body='<div class="demo2"><div class="term"><div class="bar"><i></i><i></i><i></i><span>sookmyung-agentic-ai-winter-2026</span></div><pre>'
             '<span class="p">$</span> <span class="typed" id="cmd1" data-text=\'python -m starter.run --query "도서관 운영 시간"\'></span>\n'
             '<span data-from="1">{\n  <span id="o-status">"status": "completed",</span>\n'
             '  "answer": "가상 캠퍼스 도서관 운영 시간은 평일 오전 9시부터\n            오후 6시까지입니다. 교육용 합성 정보입니다.",\n'
             '  <span id="o-cite">"citations": ["library", "meal"],</span>\n  "trace": [ <em>5개 단계 생략</em> ],\n'
             '  <span id="o-prov">"provider": "MockProvider",</span>\n  "retry_count": 0\n}\n'
             '<span class="p">$</span> <span class="typed" id="cmd2" data-text="python -m starter.evaluate"></span>\n</span>'
             '<span data-from="2"><span id="o-eval">Mock contract/control tasks: 10/10</span>\n'
             '<a class="filelink" id="open-golden">evals/golden.jsonl 열기</a></span></pre></div>'
             '<div class="file" data-from="3"><div class="bar"><span>evals/golden.jsonl</span><em>10건 중 3건</em></div>'
             + table(('id', 'query', 'status', 'source'),
                     ('T01', '도서관 운영 시간', 'completed', 'library'),
                     ('T02', '장학금 신청', 'completed', 'scholarship'),
                     ('T03', '학생 식당', 'completed', 'meal'), cls='golden')
             + '<p>질문마다 기대하는 상태와 출처를 미리 적어 둔 파일입니다.</p></div></div>',
        rail='실행 결과|화면의 출력은 저장소에서 실제로 실행한 결과입니다.',
        acts=[(2, 'type', '#cmd1', dict(dur=2.6, step=1)), (3, 'point', '#o-status'), (3, 'point', '#o-cite', dict(dt=1.2)),
              (3, 'point', '#o-status', dict(dt=3.4)), (4, 'type', '#cmd2', dict(dur=1.4, step=2)), (5, 'point', '#o-eval'),
              (6, 'click', '#open-golden', dict(step=3)), (6, 'point', '.golden tbody', dict(dt=2.2)),
              (7, 'point', '.file'), (8, 'point', '#o-prov')],
        narration=[
            'PoC와 MVP의 차이를 과정 저장소의 예제로 확인해 보겠습니다.',
            '터미널에서 스타터 예제를 실행합니다. 질문은 도서관 운영 시간입니다.',
            '답변과 출처가 나오고, 상태는 완료입니다. 한 번 동작했으니 PoC 수준입니다.',
            '이번에는 평가 명령을 실행합니다.',
            '미리 정해 둔 과제 10건을 모두 통과했습니다.',
            '과제 파일을 열어 보면, 질문마다 기대하는 상태와 출처가 적혀 있습니다.',
            '이렇게 기준과 실행 기록이 함께 있어야 MVP의 증거가 됩니다.',
            '다만 이 예제는 모의 응답으로 동작하므로, 모델 품질의 증거는 아니라는 점을 기억해 주세요.',
        ]),
    dict(
        title='이 수업의 도착점은 검증 증거가 있는 MVP입니다',
        sub='한 번 동작하는 시연보다, 기준을 통과했다는 기록을 남깁니다',
        body=flow(
            ('PoC', '가능성 확인', '1주차 토요일 실습에서 기초 기능을 실행합니다'),
            ('MVP', '핵심 흐름 1개 검증', '평가 세트, 실행 기록, 실패 사례를 함께 제출합니다'),
            ('Production', '수업 범위 밖', '운영에 필요한 항목을 다음 계획으로 정리합니다'),
        ) + '<p class="note">최종 발표에서는 잘 된 장면과 함께 실패한 사례와 한계를 설명합니다.</p>',
        acts=[(2, 'point', '.flow li:nth-child(1)'), (3, 'point', '.flow li:nth-child(2)'), (4, 'point', '.flow li:nth-child(3)'), (5, 'point', '.note')],
        rail='평가 관점|기능 수가 아니라 재현할 수 있는 증거를 봅니다.',
        narration=[
            '이 수업의 도착점은 검증 증거가 있는 MVP입니다.',
            '1주차 토요일 실습에서 PoC 수준의 기초 기능을 실행해 봅니다.',
            '이후에는 핵심 흐름 1개를 정하고, 평가 세트와 실행 기록, 실패 사례를 함께 남깁니다.',
            'Production 단계는 수업 범위 밖이지만, 운영에 필요한 항목은 다음 계획으로 정리합니다.',
            '평가에서는 기능 수가 아니라 재현할 수 있는 증거를 봅니다.',
        ]),
    dict(
        title='사전 미션: 해결 후보 3개를 같은 표로 적어 오세요',
        sub='토요일 실습에서 이 표를 보고 주제를 1개로 확정합니다',
        body=table(('', '후보 A', '후보 B', '후보 C'),
                   ('사용자', '누구인가요', '', ''),
                   ('업무', '어떤 작업인가요', '', ''),
                   ('현재 대안', '지금의 방법', '', ''),
                   ('가치 지표', '기준선 → 목표', '', ''),
                   ('선택 근거', '왜 이 문제인가요', '', ''), cls='mission')
             + '<p class="linkrow"><a class="deeplink" id="open-repo"><i></i>과정 저장소에서 템플릿 열기<b>github.com/smilesjcha/sookmyung-agentic-ai-winter-2026</b></a></p>',
        acts=[(2, 'point', '.mission thead'), (3, 'point', '.mission tr > :nth-child(2)'), (5, 'rest', None), (6, 'click', '#open-repo', dict(dt=2.4))],
        rail='제출 형식|후보마다 다섯 줄. 길게 쓰지 않아도 됩니다.',
        narration=[
            '사전 미션을 안내하겠습니다.',
            '해결하고 싶은 문제 후보 3개를 같은 표에 적어 오세요.',
            '후보마다 사용자와 업무, 현재 대안, 가치 지표, 선택 근거를 한 줄씩 적습니다.',
            '길게 쓸 필요는 없습니다. 다만 빈칸이 없어야 합니다.',
            '토요일 실습에서 이 표를 함께 보고 주제를 1개로 확정하겠습니다.',
            '작성에 쓸 템플릿은 과정 저장소에 있습니다. 함께 열어 보겠습니다.',
        ]),
    dict(
        kind='demo',
        title='템플릿은 과정 저장소에서 바로 열 수 있습니다',
        sub='README → 기획·설계 문서 템플릿 → 2-Pager',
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
        rail='화면 안내|저장소 문서를 그대로 옮겨 구성한 화면입니다.',
        acts=[(1, 'point', '#w-h'), (2, 'point', '#w-list'), (2, 'click', '#lnk-tpl', dict(dt=2.6, step=1)),
              (3, 'point', '#w-order'), (3, 'click', '#lnk-2p', dict(dt=3.0, step=2)), (4, 'point', '#w-1'),
              (5, 'point', '#w-3'), (6, 'rest', None)],
        narration=[
            '과정 저장소의 첫 화면입니다.',
            '바로 보기 목록에서 기획·설계 문서 템플릿을 누릅니다.',
            '권장 순서가 나옵니다. 이 가운데 2-Pager를 열어 보겠습니다.',
            '첫 항목이 문제와 사용자, 근거입니다. 오늘 적은 네 가지 항목이 그대로 들어갑니다.',
            '세 번째 항목에는 성공 지표와 기준선을 적습니다.',
            '사전 미션의 표를 채워 두면, 2주차에 이 문서를 쓸 때 그대로 옮길 수 있습니다.',
        ]),
    dict(
        kind='close', dark=True,
        title='문제를 적었다면,<br>다음은 해결 방식을 고를 차례입니다',
        sub='장 1 정리',
        body='<ul class="recap"><li>문제는 사용자·업무·현재 대안·가치 지표로 적습니다</li>'
             '<li>요청은 관찰할 수 있는 작업과 측정할 수 있는 지표로 바꿉니다</li>'
             '<li>이 수업의 도착점은 검증 증거가 있는 MVP입니다</li></ul>'
             '<p class="next">다음 장 &nbsp;→&nbsp; Workflow와 Agent, 규칙 기반으로 충분한 조건</p>',
        acts=[(2, 'point', '.recap li:nth-child(1)'), (3, 'point', '.recap li:nth-child(2)'), (4, 'point', '.recap li:nth-child(3)'), (5, 'point', '.next')],
        rail='다음 장|Agent가 꼭 필요한 문제인지부터 확인합니다.',
        narration=[
            '장 1을 정리하겠습니다.',
            '문제는 사용자와 업무, 현재 대안, 가치 지표로 적습니다.',
            '모호한 요청은 관찰할 수 있는 작업과 측정할 수 있는 지표로 바꿉니다.',
            '그리고 이 수업의 도착점은 검증 증거가 있는 MVP입니다.',
            '다음 장에서는 Workflow와 Agent를 비교하고, Agent가 꼭 필요한 문제인지 확인해 보겠습니다.',
        ]),
]

for n, s in enumerate(slides, 1):
    s['page'] = n
