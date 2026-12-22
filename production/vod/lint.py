"""원고 점검: 장표 수, 문장 수, 읽지 못하는 표기, 격식체 장표 문구, 강조 문법."""
import re, sys
from content import slides, SPOKEN, CH
sys.path.insert(0, '.')
DIG = '영일이삼사오육칠팔구'
def speak(t):
    for a, b in SPOKEN: t = t.replace(a, b)
    return t
N = [(s['page'], x) for s in slides for x in s['narration']]
print(f'장 {CH}: {len(slides)}장 {len(N)}문장 {sum(len(x) for _, x in N)}자')
for p, x in N:
    y = speak(x)
    if re.search('[A-Za-z]', y): print('영문', p, y)
    for m in re.finditer(r'\d+(?:\.\d+)?\s?\S{0,3}', y): print('  수', p, m.group(), '|', y[max(0, m.start()-8):m.end()+6])
    if len(y) > 95: print('긴 문장', p, len(y), y)
