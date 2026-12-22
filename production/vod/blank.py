"""본문이 비어 있는 시간(첫 내용이 나타나기 전)을 장표마다 잽니다.  EP=.. CH=.. python3 blank.py"""
import json
from playwright.sync_api import sync_playwright
from content import BUILD, slides
JS = """s=>{const b=s.querySelector('.body'); const w=document.createTreeWalker(b,4); let n;
while(n=w.nextNode()){ if(!n.textContent.trim()) continue; let e=n.parentElement, ok=true;
 while(e&&e!==b){ if(+(e.dataset.on??e.dataset.from??0)>0){ok=false;break;} e=e.parentElement;} if(ok) return true;} return false;}"""


def shown():
    """장표마다 처음부터 본문에 보이는 글자가 있는지"""
    with sync_playwright() as p:
        b = p.chromium.launch(); t = b.new_page()
        out = t.evaluate("a=>a.map(h=>{const s=document.createElement('section'); s.innerHTML='<div class=\"body\">'+h+'</div>'; return (" + JS + ")(s);})", [s.get('body', '') for s in slides]); b.close()
    return out


def first_step(s):
    return next((n for n, a in enumerate(s.get('acts', [])) if len(a) > 3 and a[3].get('step') is not None), None)


def fill(slides):
    """본문이 비어 있는 장표는 첫 항목을 1초 안에 보여 주고, 강조는 원래 문장에서 합니다."""
    for s, ok in zip(slides, shown()):
        n = first_step(s)
        if ok or n is None or s['acts'][n][0] < 2 or s['acts'][n][1] != 'point':
            continue
        cue, do, sel, o = s['acts'][n]
        rest = {k: v for k, v in o.items() if k != 'step'}
        s['acts'] = [(1, 'step', None, dict(step=o['step'], dt=.5)), *s['acts'][:n], (cue, do, sel, rest), *s['acts'][n + 1:]]


if __name__ == '__main__':
    m = json.load(open(BUILD / 'audio/manifest.json'))
    total = dur = 0
    for k, (s, ok) in enumerate(zip(slides, shown())):
        if m: dur += m[k]['seconds']
        if ok: continue
        first = next((a for a in s['acts'] if len(a) > 3 and a[3].get('step')), None)
        if not first: continue
        sec = m[k]['cues'][first[0] - 1]['start'] if m else first[0]
        total += sec; print(s['page'], first[0], round(sec, 1), s['title'][:30])
    print('빈 시간', round(total), '/', round(dur))
