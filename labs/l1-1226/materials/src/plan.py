"""시간표와 질문의 원본. 화면, 워크북, 진행안이 모두 여기서 값을 가져갑니다."""
START, LUNCH = 9 * 60, 60

# key, 분, 이름, 종류(강사/실습/정비/발표/점심), 산출물, 기존 8차시 대응, 영상
BLOCKS = [
    ('kickoff', 25, '킥오프와 첫 실행 시연', '강사', '오늘의 완성 기준, 팀과 담당', '1차시', 'V01 장 1'),
    ('env', 40, '환경 레이스', '실습', '팀 저장소, 내 브랜치의 첫 커밋, 팀 선택 세팅 2개', '1–2차시', 'V02 장 4, V03 장 4'),
    ('problem', 35, '문제 마켓', '실습', '사용자 한 명, Product Thesis', '7차시', 'V01 장 1·4'),
    ('s1', 50, '스프린트 1: 내 문서로 답하기', '실습', '내 문서 5건, 근거가 붙은 첫 답', '3–4차시', 'V02 장 1·2, V03 장 1'),
    ('lunch', LUNCH, '점심', '점심', '', '', ''),
    ('live', 15, '시연: 틀린 가설에서 시작하는 수정', '강사', '수정 한 바퀴의 기준', '2차시', 'V02 장 3·4'),
    ('s2', 70, '스프린트 2: 끝까지 한 번에', '실습', '핵심 시나리오 한 바퀴, 관문을 지나 합친 main', '5차시', 'V02 장 4, V01 장 4'),
    ('break', 30, '서로 부수기', '실습', '새 기준 문제 3개, 실패 원인 1개', '8차시', 'V02 장 3, V03 장 1'),
    ('rest', 10, '쉬는 시간', '정비', '', '', ''),
    ('s3', 60, '스프린트 3: 맡길 수 있는 만큼', '실습', '도구 계약 1개, 정상·실패 기록', '5–6차시', 'V01 장 2, V03 장 2·3'),
    ('freeze', 25, '마감: 새 기능 없이 다듬기', '실습', 'README, 기준 문제, Roadmap v0.1', '7–8차시', 'V01 장 3'),
    ('demo', 40, '데모', '발표', '팀당 3분 시연과 질문', '8차시', 'V01 장 4'),
    ('retro', 10, '회고와 인수인계', '강사', '다음 세션의 첫 작업', '8차시', '다음 V04'),
]
QUESTIONS = {
    'env': '옆 사람 컴퓨터에서도 된다는 것을 무엇으로 보여 줄까?',
    'problem': '다음 주에 이것을 실제로 쓸 한 사람은 누구이고, 무엇을 덜 하게 될까?',
    's1': '그 사람은 이 답이 맞는지 어떻게 확인할까?',
    's2': '처음부터 끝까지 한 번에 되는 가장 짧은 길은 무엇일까?',
    'break': '무엇이 이 서비스를 조용히 틀리게 할까?',
    's3': '내가 자리를 비워도 맡길 수 있는 일은 어디까지일까?',
    'demo': '무엇을 보여 주면 설명 없이도 믿을까?',
}


def clock(minute):
    return f'{minute // 60:02d}:{minute % 60:02d}'


def rows():
    now = START
    for key, length, *rest in BLOCKS:
        yield dict(zip(('key', 'min', 'name', 'kind', 'out', 'old', 'video'), (key, length, *rest)), start=clock(now), end=clock(now + length))
        now += length


T = {row['key']: row for row in rows()}
TOTAL = sum(r['min'] for r in T.values())  # 점심과 쉬는 시간 포함
KINDS = {k: sum(r['min'] for r in T.values() if r['kind'] == k) for k in ('강사', '실습', '발표', '정비', '점심')}
RESTS = [r for r in T.values() if r['kind'] == '정비']


def at(key, minute):
    """구간을 시작하고 minute분 뒤의 시각. 음수면 끝나기 전"""
    base = T[key]['start'] if minute >= 0 else T[key]['end']
    return clock(int(base[:2]) * 60 + int(base[3:]) + minute)


SIGNAL = at('s2', 35)     # 스프린트 2 중간 신호
STOP = at('freeze', -5)   # 코드 고치기 멈춤
END = list(T.values())[-1]['end']
CLASS = TOTAL - KINDS['정비'] - KINDS['점심']  # 수업 시간. 학교 계획서의 50분 × 8교시
# 담당, 맡는 파일, 에이전트에게 맡기는 말의 예
ROLES = [
    ('근거', 'my_docs/', '이 공지를 ## 단위로 나눠 줘. 내용은 바꾸지 마'),
    ('기준', 'evals/golden.jsonl, service/contract.py', '이 문서에서 답이 하나로 정해지는 질문 다섯 개를 만들어 줘'),
    ('도구', 'service/my_tools.py, service/harness.py', '고치지 말고 원인 후보 두 개와 확인 방법부터 말해 줘'),
    ('화면', 'web/, README.md', '옆 팀이 README만 보고 켤 수 있게 실행 순서를 적어 줘'),
]
assert TOTAL == 470 and END == '16:50' and CLASS == 400 and len(RESTS) == 1, TOTAL
assert T['env']['end'] <= T['lunch']['start'] == '11:30' and T['lunch']['end'] == '12:30'
