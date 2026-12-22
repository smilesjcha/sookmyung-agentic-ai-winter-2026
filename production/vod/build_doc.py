"""장표 본문·스크립트·출처를 문서로 만들 재료(JSON, 축소 이미지)를 뽑습니다.  CH=N python3 build_doc.py"""
import json
from pathlib import Path
import re

from PIL import Image
from playwright.sync_api import sync_playwright

from content import BUILD, CH, COURSE, EPISODE, MOD, NAME, TITLE, TOPIC, slides

JS = r"""() => {
const T = s => s.replace(/\s+/g,' ').trim(), L = e => e.innerText.split('\n').map(T).filter(Boolean), txt = e => L(e).join(' ');
document.querySelectorAll('.typed').forEach(e => e.textContent = e.dataset.text);
const card = e => { const k=[...e.children], sp=k[0]&&/^(SPAN|SMALL)$/.test(k[0].tagName)?k[0]:null, h=e.querySelector('h3,strong,.big,b');
  const tag=sp?txt(sp):'', title=h?txt(h):''; let rest=L(e);
  const drop=s=>{const i=rest.indexOf(s); if(s&&i>=0) rest.splice(i,1);}; drop(tag);
  if(h){ const hl=L(h); hl.forEach(drop); }
  return h?{tag,title,rest}:{tag,title:rest[0]||'',rest:rest.slice(1)}; };
const zip = (a,b) => [...a.children].map((x,i)=>({tag:'',title:txt(x),rest:b&&b.children[i]?[txt(b.children[i])]:[]}));
function walk(e,out){
  if(e.nodeType===3){ if(T(e.textContent)) out.push({t:'p',text:T(e.textContent)}); return; }
  if(e.nodeType!==1||e.matches('.arr,.ax,script,style')||getComputedStyle(e).display==='none') return;
  const c=e.classList, has=(...n)=>n.some(x=>c.contains(x));
  if(e.tagName==='TABLE'){ out.push({t:'table',rows:[...e.rows].map(r=>[...r.cells].map(x=>txt(x)))}); return; }
  if(e.tagName.toLowerCase()==='svg'){ out.push({t:'fig',texts:[...e.querySelectorAll('text')].map(x=>T([...x.childNodes].map(n=>n.textContent).join(' '))).filter(Boolean)}); return; }
  if(e.tagName==='PRE'||has('code','term')){ const p=e.tagName==='PRE'?e:(e.querySelector('pre')||e); out.push({t:'code',lines:p.innerText.replace(/\s+$/,'').split('\n')}); return; }
  if(has('bar')&&e.parentElement.matches('.browser')){ const u=e.querySelector('.url'); out.push({t:'p',text:'화면: '+L(u).slice(-1)[0]}); return; }
  if(has('sent')){ const sl=[...e.querySelectorAll('.slot')].map(x=>({tag:txt(x.querySelector('i')||x),title:txt(x.querySelector('b')||x),rest:[]})); e.querySelectorAll('.slot i').forEach(x=>x.remove()); out.push({t:'quote',text:txt(e)}); if(sl.length) out.push({t:'cards',items:sl}); return; }
  if(has('sys')){ out.push({t:'p',text:L(e).join(' · ')}); return; }
  if(has('stackl','vbl')) return;
  if(has('stack','vb')){ const n=e.nextElementSibling; out.push({t:'cards',items:zip(e,n&&n.matches('.stackl,.vbl')?n:null)}); return; }
  if(has('tree')){ out.push({t:'code',lines:e.innerText.replace(/\s+$/,'').split('\n')}); return; }
  if((e.tagName==='UL'||e.tagName==='OL')&&!has('quiz')&&[...e.children].every(x=>x.children.length>1&&x.children[0].tagName==='SPAN')){ out.push({t:'cards',items:[...e.children].map(card)}); return; }
  if(e.tagName==='UL'||e.tagName==='OL'){ out.push({t:'list',kind:has('checks')?'check':has('nums','objs')||e.tagName==='OL'?'num':'dot',items:[...e.children].map(x=>L(x))}); return; }
  if(has('chain')){ out.push({t:'cards',flow:1,items:[...e.querySelectorAll('.node')].map(card)}); return; }
  const kids=[...e.children].filter(x=>!x.matches('.arr,.ax'));
  if(kids.length>1&&kids.every(x=>x.matches('article,.stat,.file')||!L(x).length)){ out.push({t:'cards',items:kids.filter(x=>L(x).length).map(card)}); return; }
  if(e.matches('article,.stat,.file,.node')){ out.push({t:'cards',items:[card(e)]}); return; }
  if(/^(P|H2|H3|H4|A|SPAN|B|BLOCKQUOTE|EM|STRONG)$/.test(e.tagName)||has('note')||![...e.children].some(x=>getComputedStyle(x).display!=='inline')){ const s=txt(e); if(s) out.push({t:/^H/.test(e.tagName)?'h':'p',text:s}); return; }
  if(has('tbar','ladder','flow','legend')){ const rows=[...e.children].map(x=>L(x)).filter(x=>x.length); out.push({t:'list',kind:'dot',items:rows}); return; }
  e.childNodes.forEach(x=>walk(x,out));
}
return [...document.querySelectorAll('.slide')].map(s=>{ const out=[]; s.querySelector('.body').childNodes.forEach(x=>walk(x,out)); 
  return {title:txt(s.querySelector('h1')),sub:txt(s.querySelector('.sub')),rail:[txt(s.querySelector('.rail span')),txt(s.querySelector('.rail p'))],
    cite:s.querySelector('.cite')?txt(s.querySelector('.cite')).replace(/^출처\s*/,''):'',body:out}; }); }"""


def sections():
    """원고의 구간 주석(# ── 이름 ──)으로 장표마다 구간을 붙입니다."""
    out, now = [], ''
    for line in (Path(__file__).parent / f'{MOD}.py').read_text().split('slides = [')[1].splitlines():
        m = re.match(r'    # ─+ (.+?) ─+', line)
        if m:
            now = m[1]
        elif line.startswith('    dict('):
            out.append(now)
    assert len(out) == len(slides), (len(out), len(slides))
    return out


def main():
    out = BUILD / 'doc'
    out.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        tab = b.new_page(viewport={'width': 1920, 'height': 1080})
        tab.goto((BUILD / 'slides/slides.html').as_uri())
        tab.evaluate('document.fonts.ready')
        tab.evaluate('''() => { document.querySelectorAll('.typed').forEach(e => e.textContent = e.dataset.text);
          document.querySelectorAll('.slide').forEach(s => { const m = Math.max(0, ...[...s.querySelectorAll('[data-from],[data-on]')].map(e => +(e.dataset.from ?? e.dataset.on)));
            s.querySelectorAll('[data-until]').forEach(e => { if (+e.dataset.until <= m) e.style.display = 'none'; }); }); }''')
        for i, el in enumerate(tab.query_selector_all('.slide'), 1):      # 글자 입력까지 끝난 마지막 화면
            el.screenshot(path=str(out / f'{i:02}.png'))
        data = tab.evaluate(JS)
        b.close()
    times = [None] * len(slides)
    if (BUILD / 'audio/manifest.json').exists():
        from build_web import starts
        t, _ = starts()
        times = t if len(t) == len(slides) else times
    for s, d, sec, t in zip(slides, data, sections(), times):
        im = Image.open(out / f"{s['page']:02}.png").convert('RGB').resize((1200, 675), Image.LANCZOS)
        im.save(out / f"{s['page']:02}.jpg", quality=82)
        d.update(page=s['page'], section=sec, time=t, narration=s['narration'], image=str(out / f"{s['page']:02}.jpg"))
    (out / 'doc.json').write_text(json.dumps(dict(ch=CH, course=COURSE, episode=EPISODE, video=TITLE, topic=TOPIC, name=NAME, slides=data), ensure_ascii=False, indent=1))
    print(CH, len(data), '장')


if __name__ == '__main__':
    main()
