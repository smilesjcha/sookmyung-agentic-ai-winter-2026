"""장표 위에 커서 이동·하이라이트·클릭·타이핑을 내레이션 시간에 맞춰 그립니다.

content.py의 acts=[(자막 번호, 동작, 대상, 옵션)]을 읽어 화면이 바뀌는 프레임만 캡처하고,
ffmpeg concat 목록(build/stage.txt)으로 남깁니다. 동작: point, click, type, rest.
옵션: dt(자막 시작 뒤 지연 초), dur(타이핑 시간), step(동작이 끝나면 화면에 나타날 단계).
"""
import json
import math
import os
import sys
from pathlib import Path
import shutil
import wave

from playwright.sync_api import sync_playwright

from build_slides import CSS, FONT, page
from blank import fill
from flowfx import FLOW_CSS, FLOW_JS
from content import BUILD, slides

HERE = Path(__file__).resolve().parent
B = BUILD
FPS = 50
FLOW = os.environ.get('FLOW') == '1'          # 흐르는 도식(flowfx.py). 켜면 도식이 보이는 동안 초당 25장을 캡처합니다
STAGE = os.environ.get('STAGE_DIR', 'stage')     # 캡처를 둘 폴더와 목록 이름
ONLY = [int(x) for x in os.environ.get('ONLY', '').split(',') if x]   # 일부 장표만 캡처(표본용)
OUT = B / STAGE
CHECK = '--check' in sys.argv    # 하이라이트마다 정지 화면 한 장과 겹침 점검만 합니다
MOVE = .62                      # 커서 이동 시간(초)
REST = (1392.0, 968.0)          # 커서가 쉬는 자리

EXTRA = """
#cursor{position:absolute;left:0;top:0;z-index:30;width:34px;height:34px;pointer-events:none;
filter:drop-shadow(0 2px 3px rgba(0,0,0,.35))}
#ripple{position:absolute;left:0;top:0;z-index:29;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;
border:3px solid #3b7bff;background:rgba(59,123,255,.18);opacity:0}
.hl{position:absolute;z-index:20;border:4px solid #275fdb;opacity:0;pointer-events:none;box-shadow:0 0 0 5px rgba(39,95,219,.15)}
.hl.on-dark{border-color:#8db2ff;box-shadow:0 0 0 5px rgba(141,178,255,.2)}
.slide{position:absolute;left:0;top:0;display:none}
.linkrow{margin-top:28px}
.deeplink{display:inline-flex;align-items:center;gap:16px;font-size:26px;font-weight:700;color:var(--on-blue);
background:var(--blue);padding:16px 26px;border-radius:4px}
.deeplink i{width:14px;height:14px;border-top:3px solid #fff;border-right:3px solid #fff;transform:rotate(45deg);order:3}
.deeplink b{font-weight:400;font-size:21px;color:#d0def9;padding-left:16px;border-left:1px solid #6583c4}
.demo2{display:grid;grid-template-columns:850px 1fr;gap:28px;align-items:start}
.term{background:#0c1322;border-radius:8px;overflow:hidden;min-height:640px}
.bar{display:flex;align-items:center;gap:9px;padding:14px 18px;background:#182338;color:#b6c5dd;font-size:18px}
.bar i{width:13px;height:13px;border-radius:50%;background:#46546c;display:block}
.bar span{margin-left:12px}
.term pre{font-family:'SF Mono',Menlo,Lecture,monospace;font-size:22.5px;line-height:1.6;color:#dbe5f7;padding:20px 22px;
white-space:pre-wrap;letter-spacing:0}
.term .p{color:#8db2ff;font-weight:700} .term em{color:#7f8da6;font-style:normal}
.typed.on::after{content:'';display:inline-block;width:11px;height:24px;background:#dbe5f7;vertical-align:-4px;margin-left:2px}
.filelink{display:inline-block;margin-top:10px;color:#8db2ff;text-decoration:underline;text-underline-offset:5px}
.file{background:var(--white);border:1px solid var(--line);border-radius:8px;overflow:hidden}
.file .bar{background:var(--surface);color:var(--ink);font-weight:700;justify-content:space-between}
.file .bar span{margin:0;font-family:'SF Mono',Menlo,monospace;font-size:19px} .file .bar em{font-style:normal;font-weight:400;color:var(--muted)}
.golden{border:0} .golden th,.golden td{font-size:19px;padding:17px 10px;white-space:nowrap} .golden td{font-family:'SF Mono',Menlo,Lecture,monospace;font-weight:400}
.file p{font-size:22px;line-height:1.5;color:var(--muted);padding:20px 18px}
.browser{background:var(--white);border:1px solid var(--line);border-radius:8px;overflow:hidden;height:660px}
.browser .bar{background:var(--surface)} .browser .bar i{background:#b7c2d4}
.url{flex:1;margin-left:14px;background:var(--white);border:1px solid var(--line);border-radius:20px;padding:9px 20px;
font-size:19px;color:var(--muted);font-family:'SF Mono',Menlo,monospace}
.doc{padding:30px 56px}
.doc h2{font-size:42px;font-weight:700;padding-bottom:18px;border-bottom:1px solid var(--line);display:inline-block}
.doc>p{font-size:26px;line-height:1.6;margin-top:22px;color:var(--ink)}
.doc h4{font-size:28px;margin-top:34px}
.doc ul{margin:16px 0 0 30px;display:inline-block} .doc li{font-size:26px;line-height:1.75;padding-left:12px}
.doc a{color:var(--accent);text-decoration:underline;text-underline-offset:5px}
.heads{list-style:none;margin-top:26px} .heads li{font-size:27px;font-weight:700;padding:7px 0;border-bottom:1px solid var(--line);display:block}
.demo .body{margin-top:36px}
"""

JS = """
const S=[...document.querySelectorAll('.slide')], cur=document.getElementById('cursor'),
  rip=document.getElementById('ripple'), HL=[];
function show(i, step, typed, sp=1){
  S.forEach((e,k)=>e.style.display=k===i?'block':'none');
  S[i].querySelectorAll('[data-from],[data-until]').forEach(e=>{
    const f=+(e.dataset.from??-1), u=+(e.dataset.until??1e9);
    e.style.display=(step>=f&&step<u)?'':'none'; e.style.setProperty('--p', step===f?sp:1);});
  S[i].querySelectorAll('[data-on]').forEach(e=>{
    const f=+e.dataset.on; e.style.setProperty('--p', step<f?0:(step===f?sp:1));});
  S[i].querySelectorAll('.typed').forEach(e=>{
    const n=typed[e.id]; const full=e.dataset.text;
    e.textContent=n===undefined?(e.dataset.done?full:''):full.slice(0,n);
    e.classList.toggle('on', n!==undefined);});
}
function done(i, ids){S[i].querySelectorAll('.typed').forEach(e=>{if(ids.includes(e.id))e.dataset.done=1;else delete e.dataset.done;});}
/* 하이라이트 대상 계산. 요소의 종류에 따라 테두리와 여백을 다르게 잡습니다.
   card: 테두리나 배경이 있는 상자 → 같은 모서리로 5px 바깥 / cell: 표의 행·열 → 칸 경계에 맞춤
   row: 구분선이 있는 목록 → 좌우 18px / text: 글자 → 글자 영역 둘레 여백 / quiet: 스스로 강조되는 요소 → 테두리 없음 */
const BORDER=4;
function textBox(e){
  const r=document.createRange(); r.selectNodeContents(e);
  const q=[...r.getClientRects()].filter(a=>a.width>1&&a.height>1);
  return q.length?union(q):e.getBoundingClientRect();
}
function union(q){const l=Math.min(...q.map(a=>a.left)),t=Math.min(...q.map(a=>a.top)),
  r=Math.max(...q.map(a=>a.right)),b=Math.max(...q.map(a=>a.bottom)); return {left:l,top:t,right:r,bottom:b,width:r-l,height:b-t};}
function resolve(e){
  if(e.matches('.arr')) return [];
  if(e.matches('.tags,.grid3,.grid4')) return [...e.children];
  if(e.matches('.slot,.mk,.ml')) return [e];
  if(e.closest('svg')) return [e.querySelector('rect')||e];
  const td=e.closest('td,th');
  if(td&&e!==td){                       // 칸마다 나타나는 순서가 다르면 그 칸만, 한꺼번에 나타나면 행 전체
    const k=new Set([...td.parentElement.querySelectorAll('[data-on]')].map(a=>a.dataset.on)); return [k.size>1?td:td.parentElement];}
  return [e];
}
function shape(e){
  const c=getComputedStyle(e), b=e.getBoundingClientRect();
  if(e.matches('.slot,.mk,.ml')||(e.closest('svg')&&e.tagName!=='rect')) return {k:'quiet',b};
  if(e.tagName==='rect') return {k:'card',b,off:5,r:8};
  if(e.matches('tr,td,th,thead,tbody')) return {k:'cell',b,off:0,r:3};
  if(e.parentElement.matches('.vb')) return {k:'block',b:union([...e.children].map(a=>a.getBoundingClientRect())),off:12,r:10};
  if(e.matches('.loopback')) return {k:'card',b:union([b,e.firstElementChild.getBoundingClientRect()]),off:5,r:14};
  if(e.matches('.agenda li')) return {k:'card',b,off:0,r:5};
  if(e.matches('.refs li')) return {k:'row',b,ox:10,oy:0,r:6};
  if(e.matches('.plain li,.nums li,.checks li,.recap li,.refs li,.heads li')) return {k:'row',b,ox:18,oy:0,r:6};
  const bd=['Top','Right','Bottom','Left'].every(s=>parseFloat(c['border'+s+'Width'])>0);
  const bg=c.backgroundColor!=='rgba(0, 0, 0, 0)'&&c.backgroundColor!=='transparent';
  if(bd||bg) return {k:'card',b,off:5,r:parseFloat(c.borderTopLeftRadius)||0};
  if(e.closest('pre')) return {k:'text',b:textBox(e),ox:9,oy:3,r:6};
  if(/^(P|H1|H2|H3|H4|SPAN|A|B|EM|SMALL)$/.test(e.tagName)) return {k:'text',b:textBox(e),ox:18,oy:e.tagName==='H1'?6:12,r:8};
  return {k:'block',b,off:12,r:10};
}
function targets(i, sel){
  let es=[...S[i].querySelectorAll(sel)].filter(e=>e.getBoundingClientRect().width>0).flatMap(resolve);
  es=[...new Set(es)]; es=es.filter(e=>!es.some(o=>o!==e&&o.contains(e)));
  if(!es.length) return null;
  if(es.some(e=>!e.matches('.note'))) es=es.filter(e=>!e.matches('.note'));       // 본문 요소와 함께 나온 각주는 테두리에서 제외
  let q=es.map(e=>({e,...shape(e)}));
  const loud=q.filter(a=>a.k!=='quiet');
  if(!loud.length){const b=q[0].b; return {boxes:[],at:[b.left,b.top,b.width,b.height]};}
  const near=(a,b)=>Math.abs(a-b)<1.5, out=[];
  for(const a of loud){                                                          // 맞닿은 행·열은 한 테두리로
    const m=out.find(o=>o.k===a.k&&(a.k==='text'&&o.e.parentElement===a.e.parentElement&&Math.abs(a.b.top-o.b.bottom)<40||
      (a.k==='cell'||a.k==='row')&&
      ((near(o.b.left,a.b.left)&&near(o.b.width,a.b.width)&&Math.abs(o.b.bottom-a.b.top)<2.5)||
       (near(o.b.top,a.b.top)&&near(o.b.height,a.b.height)&&Math.abs(o.b.right-a.b.left)<2.5))));
    if(m) m.b=union([m.b,a.b]); else out.push({...a});
  }
  const boxes=out.map(a=>{
    const ox=(a.ox??a.off)+BORDER, oy=(a.oy??a.off)+BORDER;
    let x0=a.b.left-ox,y0=a.b.top-oy,x1=a.b.right+ox,y1=a.b.bottom+oy;
    const win=a.e.parentElement.closest('.term,.browser,.file');
    if(win){const w=win.getBoundingClientRect();x0=Math.max(x0,w.left+3);x1=Math.min(x1,w.right-3);y0=Math.max(y0,w.top+3);y1=Math.min(y1,w.bottom-3);}
    const dark=S[i].classList.contains('dark')||!!a.e.parentElement.closest('.term,.code,.tree');
    return [Math.round(x0),Math.round(y0),Math.round(x1-x0),Math.round(y1-y0),a.r+(a.off??0)+(a.k==='cell'?0:BORDER),dark?1:0];});
  const f=boxes[0]; return {boxes,at:[f[0],f[1],f[2],f[3]]};
}
/* 검수: 테두리 선이 글자를 가로지르거나 화면 밖으로 나가는지 확인합니다. */
function crossing(i, boxes){
  const w=document.createTreeWalker(S[i],NodeFilter.SHOW_TEXT), bad=[]; let n;
  const tx=[]; while(n=w.nextNode()){ if(!n.data.trim()) continue; const p=n.parentElement; if(getComputedStyle(p).display==='none') continue;
    let o=p,hid=false; while(o&&o!==S[i]){const c=getComputedStyle(o);if(c.opacity==='0'||c.display==='none')hid=true;o=o.parentElement;} if(hid)continue;
    const r=document.createRange(); r.selectNodeContents(n); for(const q of r.getClientRects()) if(q.width>1) tx.push([q,n.data.trim().slice(0,24)]);}
  for(const [x,y,ww,h] of boxes){
    if(x<40||y<30||x+ww>1546||y+h>1060) bad.push('화면 밖 '+[x,y,ww,h]);
    for(const [q,s] of tx){ const cy=q.height*.18, a={l:q.left+1,r:q.right-1,t:q.top+cy,b:q.bottom-cy};
      const hit=(l,t,r,b)=>a.l<r&&a.r>l&&a.t<b&&a.b>t;
      if(hit(x,y,x+ww,y+4)||hit(x,y+h-4,x+ww,y+h)||hit(x,y,x+4,y+h)||hit(x+ww-4,y,x+ww,y+h)) bad.push('글자와 겹침: '+s);}}
  return bad;
}
function apply(s){
  done(s.slide, s.done); show(s.slide, s.step, s.typed, s.sp);
  cur.style.transform=`translate(${s.x}px,${s.y}px)`;
  rip.style.opacity=s.rip>0?1-s.rip:0; rip.style.transform=`translate(${s.x}px,${s.y}px) scale(${.3+s.rip})`;
  const q=s.hl||[];
  while(HL.length<q.length){const d=document.createElement('div');d.className='hl';document.body.insertBefore(d,rip);HL.push(d);}
  if(window.flowTick) flowTick(S[s.slide], s.ft||0);
  HL.forEach((d,k)=>{const b=q[k]; if(!b){d.style.opacity=0;return;}
    d.style.cssText=`left:${b[0]}px;top:${b[1]}px;width:${b[2]}px;height:${b[3]}px;border-radius:${b[4]}px;opacity:${s.a}`;
    d.classList.toggle('on-dark',!!b[5]);});
}
"""

CURSOR = ('<svg id="cursor" viewBox="0 0 24 24"><path d="M4 2l15 11.2-6.6.9 3.9 7.2-2.9 1.5-3.8-7.3L4 20.4z" '
          'fill="#101c2e" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>')


def ease(u):
    return u * u * (3 - 2 * u)


def page_times():
    """장표별 (프레임 수, 자막 시작 시각들). build_video.py와 같은 계산입니다."""
    out, frame_at = [], 0
    for p in json.loads((B / 'audio/manifest.json').read_text()):
        with wave.open(str(B / f"audio/{p['page']:02}.wav")) as f:
            sec = f.getnframes() / f.getframerate()
        end = math.ceil((frame_at / FPS + sec) * FPS)
        out.append((end - frame_at, [c['start'] for c in p['cues']]))
        frame_at = end
    return out


def main():
    global OUT
    fill(slides)
    if CHECK:
        OUT = B / 'stage-check'
    issues = []
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    shutil.copy(FONT, OUT / FONT.name)
    css, js = (CSS + EXTRA + FLOW_CSS, JS + FLOW_JS) if FLOW else (CSS + EXTRA, JS)
    html = ('<!doctype html><html lang="ko"><meta charset="utf-8"><style>' + css + '</style><body>'
            + ''.join(page(s, len(slides)) for s in slides) + '<div id="ripple"></div>' + CURSOR
            + '<script>' + js + '</script></body></html>')
    (OUT / 'stage.html').write_text(html, encoding='utf-8')
    times = page_times() if not CHECK else [(0, [0] * len(s['narration'])) for s in slides]
    assert len(times) == len(slides)
    assert [len(c) for _, c in times] == [len(s['narration']) for s in slides], '음성과 내레이션의 문장 수가 다릅니다'
    lines, shots, pos = [], 0, REST
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        tab = browser.new_page(viewport={'width': 1920, 'height': 1080})
        tab.goto((OUT / 'stage.html').as_uri())
        tab.evaluate('document.fonts.ready')
        for i, (s, (frames, cues)) in enumerate(zip(slides, times)):
            # 1) 동작을 시간순으로 풀고, 대상의 위치를 그 시점의 화면에서 잽니다.
            acts, step, typed_done = [], 0, []
            for n, (cue, do, sel, *opt) in enumerate(s.get('acts', [])):
                o = opt[0] if opt else {}
                a = dict(do=do, sel=sel, t=cues[cue - 1] + o.get('dt', .15), dur=o.get('dur', 0 if do == 'step' else MOVE),
                         step=o.get('step'))
                tab.evaluate('([i,st,d])=>{done(i,d);show(i,st,{})}', [i, step, typed_done])
                if do in ('point', 'click'):
                    # 이 동작으로 나타나는 대상은 나타난 뒤의 최종 위치에서 잽니다(움직이는 중의 위치를 재면 어긋납니다).
                    order = [step] if a['step'] is None else [step, a['step']] if do == 'click' else [a['step'], step]
                    for st in order:
                        tab.evaluate('([i,st,d])=>{done(i,d);show(i,st,{})}', [i, st, typed_done])
                        hit = tab.evaluate('([i,s])=>targets(i,s)', [i, sel])
                        if hit:
                            break
                    assert hit, f'{s["title"]}: {sel} 없음'
                    a['boxes'] = hit['boxes']
                    x, y, w, h = hit['at']
                    # 커서는 글자를 가리지 않도록 오른쪽 아래 모서리에 둡니다. 클릭은 가운데를 누릅니다.
                    a['to'] = (x + w - 12, y + h - 12) if do == 'point' else (x + w * .5, y + h * .55)
                    bad = tab.evaluate('([i,b])=>crossing(i,b)', [i, hit['boxes']])
                    if bad:
                        issues.append(f'{i + 1}장 {sel}: ' + ' / '.join(dict.fromkeys(bad)))
                    if CHECK:
                        tab.evaluate('s=>apply(s)', dict(slide=i, step=st, sp=1, typed={}, done=typed_done, x=a['to'][0], y=a['to'][1],
                                                         rip=0, hl=hit['boxes'], a=1))
                        tab.screenshot(path=str(OUT / f'{i + 1:02}-{n + 1:02}.jpg'), type='jpeg', quality=80)
                elif do == 'rest':
                    a['to'] = REST
                if do == 'type':
                    a['len'] = tab.evaluate('([i,s])=>document.querySelectorAll(".slide")[i].querySelector(s).dataset.text.length', [i, sel])
                    typed_done = typed_done + [sel[1:]]
                if a['step'] is not None:
                    step = a['step']
                acts.append(a)
            if CHECK:
                continue
            if ONLY and i + 1 not in ONLY:
                continue
            ff = tab.evaluate('i=>flowFrom(i)', i) if FLOW else -1
            first = len(lines)
            acts.sort(key=lambda a: a['t'])
            moves = [a for a in acts if 'to' in a]

            def state(t):
                x, y = pos
                for a in moves:
                    if t >= a['t'] + MOVE:
                        x, y = a['to']
                    elif t > a['t']:
                        u = ease((t - a['t']) / MOVE)
                        bend = math.sin(math.pi * u) * min(40, math.hypot(a['to'][0] - x, a['to'][1] - y) * .08)
                        x, y = x + (a['to'][0] - x) * u, y + (a['to'][1] - y) * u - bend
                        break
                st = dict(slide=i, step=0, sp=1, typed={}, done=[], x=round(x * 2) / 2, y=round(y * 2) / 2, rip=0, hl=None, a=0)
                since = None
                for a in acts:
                    end = a['t'] + a['dur']
                    if a['do'] == 'type':
                        if t >= end + .3:
                            st['done'].append(a['sel'][1:])
                        elif t >= a['t'] - .4:
                            st['typed'][a['sel'][1:]] = min(a['len'], max(0, int(a['len'] * (t - a['t']) / a['dur'])))
                    if a['do'] == 'click' and 0 <= t - end < .36:
                        st['rip'] = round((t - end) / .36, 2)
                    wait = {'type': .3, 'step': 0}.get(a['do'], .16)
                    if a['step'] is not None and t >= end + wait:
                        st['step'], since = a['step'], end + wait
                if since is not None:
                    st['sp'] = round(ease(min(1, (t - since) / .5)) * 12) / 12
                lit = [a for a in moves if a['do'] != 'rest' and t >= a['t'] + MOVE * .75]
                if lit and lit[-1]['boxes']:
                    a = lit[-1]
                    # 새로 나타나는 요소는 자리를 잡은 뒤에 테두리를 켭니다.
                    on = a['t'] + (a['dur'] + .16 + .24 if a['step'] is not None and a['do'] == 'point' else MOVE * .75)
                    alpha = max(0, min(1, (t - on) / .22))
                    later = [b for b in acts if b['t'] > a['t'] and b['t'] <= t]
                    if a['do'] == 'click':
                        later.append(dict(t=a['t'] + MOVE + .16))
                    if later:
                        alpha *= max(0, 1 - (t - min(b['t'] for b in later)) / .2)
                    if alpha > 0:
                        st['hl'], st['a'] = a['boxes'], round(alpha, 2)
                if 0 <= ff <= st['step']:
                    st['ft'] = round(t * 25) / 25
                return st

            # 2) 화면이 달라지는 프레임만 캡처합니다.
            prev, hold = None, 0
            for k in range(frames):
                st = state(k / FPS)
                if st == prev:
                    hold += 1
                    continue
                if prev is not None:
                    lines.append(f'duration {hold / FPS:.3f}\n')
                tab.evaluate('s=>apply(s)', st)
                name = f'{shots:05}.jpg'
                tab.screenshot(path=str(OUT / name), type='jpeg', quality=94)
                lines.append(f"file '{STAGE}/{name}'\n")
                shots += 1
                prev, hold = st, 1
            lines.append(f'duration {hold / FPS:.3f}\n')
            pos = (prev['x'], prev['y'])
            if ONLY:
                (B / f'{STAGE}-slide{i + 1:02}.txt').write_text(''.join(lines[first:]) + lines[-2])
            print(f'{i + 1}/{len(slides)} 장, 누적 캡처 {shots}', flush=True)
        browser.close()
    print('하이라이트 점검:', *(issues or ['문제 없음']), sep='\n  ')
    if CHECK:
        return
    lines.append(lines[-2])
    if not ONLY:
        (B / f'{STAGE}.txt').write_text(''.join(lines))
    print('캡처', shots, '장')


if __name__ == '__main__':
    main()
