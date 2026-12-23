"""생성된 화면, 진행안, 워크북에서 시간을 다시 읽어 시간표와 대조합니다. python3 verify.py"""
import re
import subprocess
from html import unescape
from plan import CLASS, KINDS, RESTS, ROLES, SIGNAL, START, STOP, T, TOTAL, clock, rows
from doc import OUT

bad = []


def same(name, got, want):
    print(f"{'일치' if got == want else '다름'}  {name}")
    if got != want:
        bad.append(name)
        print('   자료:', got, '\n   기준:', want)


R = list(rows())
text = {n: (OUT / f'{n}.html').read_text(encoding='utf-8').split('</style>')[1] for n in ('강사화면', '강사-진행안', '학생-워크북')}
plain = lambda h: unescape(re.sub(r'<[^>]+>', ' ', h))
mins = lambda s: int(s[:2]) * 60 + int(s[3:])

same('앞 구간의 끝 = 다음 구간의 시작', [r['end'] for r in R[:-1]], [r['start'] for r in R[1:]])
same('구간 길이 = 끝 − 시작', [mins(r['end']) - mins(r['start']) for r in R], [r['min'] for r in R])
same('09:00에 시작해 16:50에 끝남', [R[0]['start'], R[-1]['end']], ['09:00', '16:50'])
same('점심과 쉬는 시간을 넣은 합계 470분', [sum(r['min'] for r in R), mins(R[-1]['end']) - START], [470, 470])
same('수업 400분 = 50분 × 8교시, 쉬는 시간 한 번', [CLASS, sum(r['min'] for r in R if r['kind'] not in ('정비', '점심')), len(RESTS)], [400, 400, 1])
same('오전 09:00–11:30, 오후 12:30 시작', [T['s1']['end'], T['lunch']['start'], T['lunch']['end'], T['live']['start']], ['11:30', '11:30', '12:30', '12:30'])

# 강사 화면
flow = re.findall(r'<b>(\d\d:\d\d)</b><span>([^<]+)</span>', text['강사화면'])
same('화면 3의 시작 시각과 순서', flow, [(r['start'], r['name']) for r in R])
slides = text['강사화면'].split('<section ')[1:]
titles_early = [plain(re.search(r'<h1>(.*?)</h1>', s).group(1)) for s in slides]
same('화면은 34장', len(slides), 34)
heads = [re.search(r'1주차 실습 · (\d\d:\d\d)–(\d\d:\d\d) ([^<]+)</div>', s).groups() for s in slides]
same('화면 머리글의 순서', list(dict.fromkeys(heads)), [(r['start'], r['end'], r['name']) for r in R])
timers = [(i, h, *re.search(r'data-kind="(\w+)" data-min="(\d+)" data-id="([^"]+)"', s).groups()) for i, (h, s) in enumerate(zip(heads, slides), 1) if 'data-min' in s]
blocks = {key: int(m) for _, _, kind, m, key in timers if kind == 'block'}
same('모든 구간에 구간 전체 타이머가 하나씩, 길이도 같음', {k.rsplit('-', 1)[0]: m for k, m in blocks.items()}, {r['key']: r['min'] for r in R})
same('구간 전체 타이머를 한 번씩 더하면 470분', sum(blocks.values()), 470)
notes = {i: re.search(r'<i>(.*?)</i>', s).group(1) for i, s in enumerate(slides, 1) if 'data-min' in s}
twins = {k: [i for i, *_, key in timers if key == k] for k in {t[-1] for t in timers}}
same('이어지는 타이머는 붙어 있는 화면이고 안내 문구도 같음', all(v == list(range(v[0], v[-1] + 1)) and all((f'{v[0]}–{v[-1]}번 화면이 같은 타이머' in notes[i]) == (len(v) > 1) for i in v) for v in twins.values()), True)
same('타이머에 적힌 시각 = 시간표', all(f'{h[0]}–{h[1]}' in notes[i] for i, h, kind, *_ in timers if kind == 'block'), True)
same('부분 타이머는 구간보다 짧음', all(int(m) < T[k.rsplit('-', 1)[0]]['min'] for _, _, kind, m, k in timers if kind == 'part'), True)

# 진행안
table = re.findall(r'<tr><td>(\d\d:\d\d)–(\d\d:\d\d)</td><td>(\d+)</td><td>([^<]+)</td>', text['강사-진행안'])
same('진행안 전체 시간표', [x for x in table if x[3] != '합계'], [(r['start'], r['end'], str(r['min']), r['name']) for r in R])
parts = re.findall(r'<p class="when">(\d\d:\d\d)–(\d\d:\d\d) · (\d+)분</p><h2>([^<]+)</h2>(.*?)</section>', text['강사-진행안'], re.S)
same('진행안 합계 줄', '<td>09:00–16:50</td><td>470</td><td>합계</td>' in text['강사-진행안'], True)
same('진행안 구간별 쪽의 순서', [p[:4] for p in parts], [(r['start'], r['end'], str(r['min']), r['name']) for r in R if r['kind'] not in ('정비', '점심')])
for start, end, length, name, body in parts:
    steps = [(int(a), int(b)) for a, b in re.findall(r'<td>(\d+)–(\d+)</td>', body)]
    if steps:
        same(f'진행안 분 단위가 빈틈없이 {length}분: {name}', [steps[0][0], *[b for _, b in steps]][:-1] + [steps[-1][1]], [0, *[a for a, _ in steps[1:]], int(length)])

# 워크북
table = re.findall(r'<tr><td>(\d\d:\d\d)–(\d\d:\d\d)</td><td>([^<]+)</td>', text['학생-워크북'])
same('워크북 하루의 흐름', table, [(r['start'], r['end'], r['name']) for r in R if r['kind'] not in ('정비', '점심')])
whens = list(dict.fromkeys(re.findall(r'<p class="when">(\d\d:\d\d)–(\d\d:\d\d)</p>', text['학생-워크북'])))
same('워크북 쪽 머리글의 시각과 순서', whens, [(T[k]['start'], T[k]['end']) for k in ('env', 'problem', 's1', 's2', 'break', 's3', 'freeze')])
same('워크북 쉬는 시간과 점심 안내', f"쉬는 시간 {RESTS[0]['start']}부터 10분. 화장실과 물은 언제든 자유롭게 다녀옵니다. 점심 {T['lunch']['start']}–{T['lunch']['end']}. 수업은 400분" in text['학생-워크북'], True)
same('화면 13과 18이 사례와 개념 화면', [titles_early[12], titles_early[17]], ['요즘 국내 해커톤에서 상을 받은 것들', '영상에서 배운 것이 제품에서는'])
same('담당 네 가지와 맡는 파일이 화면, 진행안, 워크북에 모두 있음', [all(f'<td>{a}</td><td><code>{b}</code></td>' in x for a, b, _ in ROLES) for x in text.values()], [True] * 3)
gate = ['service.evaluate', 'unittest discover -s tests', '이 줄은 왜 있어요?']
same('합치기 관문 세 가지가 화면과 워크북에 있음', [all(g in plain(text[n]) for g in gate) for n in ('강사화면', '학생-워크북')], [True] * 2)
same('중간 신호 시각', [f'{SIGNAL} 신호' in x for x in text.values()], [True] * 3)
same('코드 멈춤 시각', [f'{STOP}부터 코드 고치지 않기' in text[n] for n in ('강사화면', '강사-진행안')], [True] * 2)

# 본문에 직접 적은 시각
known = {x for r in R for x in (r['start'], r['end'])}
extra = {SIGNAL, STOP}
for name, body in text.items():
    body = re.sub(r'<div class="time".*?</div>', '', body)  # 타이머 숫자는 시각이 아님
    found = set(re.findall(r'(?<![\d:])(?:09|1\d):\d\d', plain(body))) - known - extra - ({'17:40'} if name == '강사-진행안' else set())
    same(f'{name} 본문에 시간표 밖의 시각 없음', sorted(found), [])

# 구간 안쪽의 분
part = {}
for _, h, kind, m, _ in timers:
    if kind == 'part':
        part.setdefault(h[2], int(m))  # 구간의 첫 부분 타이머
same('문제 마켓의 사례 화면은 5분, 진행안의 13–18분과 같음', [sorted({int(m) for _, h, kind, m, _ in timers if kind == 'part' and h[2] == T['problem']['name']}), ('13–18', '화면 13–18') == re.search(r'<td>(13–18)</td><td>(화면 13–18)', text['강사-진행안']).groups()], [[5, 10], True])
guide = {name: [int(b) - int(a) for a, b in re.findall(r'<td>(\d+)–(\d+)</td>', body)] for _, _, _, name, body in parts}
same('부분 타이머 = 진행안의 해당 단계', [part[T['kickoff']['name']], part[T['s3']['name']]], [guide[T['kickoff']['name']][1], guide[T['s3']['name']][0]])
same('문제 마켓 인터뷰 10분(5분씩 두 번)', [part[T['problem']['name']], '5분씩 두 번' in text['강사화면'], '5분씩 두 번' in text['강사-진행안'], '5분씩 두 번' in text['학생-워크북']], [10, True, True, True])
same('부수기 10분과 전달 3분', ['10분 부수기, 3분 전달' in text['강사화면'], '10분 부수고 3분 전달' in text['강사-진행안'], '3분 동안 전달' in text['학생-워크북']], [True] * 3)
split = '시연 90초, 실패 60초, 질문 30초'
same('데모 3분 = 90 + 60 + 30초', [part[T['demo']['name']] * 60, split in text['강사화면'], split in text['강사-진행안'], [int(x) for x in re.findall(r'<td>(\d+)초</td>', text['학생-워크북'])]], [180, True, True, [90, 60, 30]])
same('데모 구간 안에 10팀이 들어감', 10 * part[T['demo']['name']] <= T['demo']['min'], True)

# 서로 가리키는 쪽 번호
titles = [plain(re.search(r'<h1>(.*?)</h1>', s).group(1)) for s in slides]
for n, title in {8: '시연: 빈 폴더에서 첫 실행까지', 21: '시연: 첫 번째 가설은 틀렸음', 24: '합치기 관문', 28: '시연: 승인과 기록', 30: '포트폴리오에 남길 네 가지', 32: '한 팀에 3분'}.items():
    same(f'진행안이 가리키는 화면 {n}', [titles[n - 1], bool(re.search(rf'화면 {n}(?!\d)', text['강사-진행안']))], [title, True])
stale = {n: re.findall(r'18:00|540분|저녁 6시|한 팀 4분|팀마다 4분|점심 제외|17:00|480분|오후 5시|정비|저장소는 각자|두세 명', plain(x)) for n, x in text.items()}
same('예전 편성의 문구가 남지 않음', stale, {n: [] for n in text})
pages = subprocess.run(['pdftotext', '-layout', str(OUT / '학생-워크북.pdf'), '-'], capture_output=True, text=True).stdout.split('\f')
same('워크북은 11쪽', len([p for p in pages if p.strip()]), 11)
same('가리키는 워크북 쪽(2, 3–4, 5, 10)', ['합치기 관문' in pages[1] and '팀 저장소 만들기' in pages[1], '모두 하는 세 가지' in pages[2], '팀에서 나눠 두 가지' in pages[3], '예비 주제' in pages[4], '마감과 데모' in pages[9]], [True] * 5)
same('2쪽을 가리키는 곳', [plain(text['학생-워크북']).count('2쪽의'), plain(text['학생-워크북']).count('2쪽에 있습니다')], [2, 1])

same('워크북 11쪽의 되돌리기 순서를 3쪽과 진행안이 가리킴', ['되돌리기 전에' in pages[10], '11쪽의 “되돌리기 전에”' in plain(text['학생-워크북']), text['강사-진행안'].count('워크북 11쪽 순서로'), '워크북 3–4쪽' in text['강사화면'], '워크북 10쪽' in text['강사화면']], [True, True, 2, True, True])

print('\n시작   종료   분   누적  구간')
total = 0
for r in R:
    total += r['min']
    print(f"{r['start']}  {r['end']}  {r['min']:>3}  {total:>4}  {r['name']}")
print('\n종류별:', KINDS, '합계', TOTAL)
print('\n화면  타이머  성격')
for i, h, kind, m, key in timers:
    twins = [j for j, *_, k in timers if k == key]
    print(f"{i:>3}   {m:>3}분   {'구간 전체' if kind == 'block' else '구간의 일부'} · {h[2]}{' · 같은 타이머 ' + str(twins) if len(twins) > 1 else ''}")
print(f'\n다른 곳 {len(bad)}건' if bad else '\n모두 일치')
raise SystemExit(bool(bad))
