"""장표에 남은 문장형 어미(~다, ~요, ~까)를 찾습니다. 내레이션은 제외하고, 터미널 출력과 문서 인용은 눈으로 거릅니다."""
import re
from content import slides
END = re.compile(r'(다|요|까)[.?!”’]*(?=\s|$|[,·])')
n = 0
for s in slides:
    hit = []
    for k in ('title', 'sub', 'rail', 'body'):
        for t in re.split(r'</(?:p|li|td|th|h1|h3|article|em|small|div|b class|text)>|<br>|<small[^>]*>|\|', s[k]):
            t = re.sub(r'<(?!/?b>)[^>]+>', '', t).strip()
            if END.search(re.sub(r'<[^>]+>', '', t)):
                hit.append(f'  {k}: {t}')
    n += len(hit)
    if hit:
        print(s['page'], *hit, sep='\n')
print('문장형', n)
