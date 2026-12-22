"""단계 번호가 뒤로 가는 장표(이미 보인 항목이 사라짐)를 찾습니다. EP= CH= python3 steporder.py"""
from content import slides
for s in slides:
    seen = 0
    for a in s['acts']:
        k = a[3].get('step') if len(a) > 3 and a[3] else None
        if k is not None:
            if k < seen: print(s['page'], s['title'], k, '<', seen)
            seen = k
    cues = [a[0] for a in s['acts']]
    if cues != sorted(cues) or max(cues) > len(s['narration']): print('자막 순서', s['page'], cues, len(s['narration']))
