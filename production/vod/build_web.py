"""장표를 웹에서 넘겨 보는 페이지와 PDF로 만듭니다. 공개 저장소의 docs/(GitHub Pages)에 씁니다.

python3 build_web.py            # 슬라이드 페이지, PDF, 강의 목록
python3 build_web.py --video output/V01-ch1-1080p.mp4   # 영상과 자막도 함께 복사

페이지 구성: 영상(바로 재생, 장표별 목차로 이동) / 슬라이드(단계별로 넘겨 보기, 설명 보기) / PDF 받기.
"""
import argparse
import html
import json
import math
import os
import re
from pathlib import Path
import shutil
import wave

from playwright.sync_api import sync_playwright

from build_slides import CSS, FONT, page
from build_stage import EXTRA
from content import BUILD, COURSE, EPISODE, NAME, SLUG, TOPIC, slides

HERE = Path(__file__).resolve().parent
B = BUILD
REPO = HERE.parent.parent / 'sookmyung-agentic-ai-winter-2026'
DOCS = Path(os.environ['WEB_OUT']).resolve() if os.environ.get('WEB_OUT') else REPO / 'docs'   # 검토용은 WEB_OUT=preview
HEAD = EPISODE
FPS = 50

SHARED = CSS.replace('url(PretendardVariable.woff2)', 'url(../assets/PretendardVariable.woff2)') \
    + EXTRA.replace('.slide{position:absolute;left:0;top:0;display:none}', '')

SITE = """
@property --p{syntax:'<number>';inherits:true;initial-value:1}
html,body{height:100%}
body.site{background:#080d16;color:#f4f7ff;display:flex;flex-direction:column;min-height:100%}
.bar0{display:flex;align-items:center;gap:20px;padding:12px 20px;border-bottom:1px solid #33435b;flex-wrap:wrap}
.bar0 a.home{color:#b6c5dd;font-size:15px;text-decoration:none}
.bar0 h1{font-size:18px;line-height:1.3;font-weight:700;letter-spacing:-.02em;flex:1;min-width:200px}
.bar0 h1 small{font-weight:400;color:#b6c5dd;margin-left:10px;font-size:15px}
.tabs{display:flex;gap:8px}
.tabs button,.tabs a,.ctl button{font:inherit;font-size:15px;font-weight:600;color:#f4f7ff;background:#121e30;border:1px solid #33435b;
border-radius:4px;padding:9px 16px;cursor:pointer;text-decoration:none}
.tabs button[aria-pressed=true]{background:#1747b9;border-color:#1747b9}
.tabs a{background:transparent}
main{flex:1;display:flex;flex-direction:column;min-height:0}
section.view{display:none;flex:1;min-height:0}
section.view.on{display:flex}
#video{gap:0}
#video .play{flex:1;display:flex;align-items:center;justify-content:center;background:#000;min-width:0}
#video video{width:100%;max-height:calc(100vh - 62px);aspect-ratio:16/9;background:#000}
#toc{width:330px;overflow:auto;border-left:1px solid #33435b;list-style:none;max-height:calc(100vh - 62px)}
#toc li{display:grid;grid-template-columns:54px 1fr;gap:6px;padding:11px 16px;font-size:14.5px;line-height:1.4;border-bottom:1px solid #1b2a40;
cursor:pointer;color:#b6c5dd}
#toc li span{color:#8db2ff;font-variant-numeric:tabular-nums}
#toc li.now{background:#121e30;color:#f4f7ff}
#toc li:hover{color:#f4f7ff}
#deck{flex-direction:column;align-items:center;overflow:auto}
#fit{position:relative;width:min(100%,calc((100vh - 122px)*16/9));aspect-ratio:16/9;overflow:hidden;background:#000;cursor:pointer;flex:none}
#stage{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0}
#stage .slide{position:absolute;left:0;top:0;display:none}
#stage [data-on],#stage [data-from]{transition:--p .5s ease}
.ctl{display:flex;align-items:center;gap:10px;padding:10px 16px;width:100%;justify-content:center;flex-wrap:wrap}
.ctl output{font-size:15px;color:#b6c5dd;min-width:76px;text-align:center;font-variant-numeric:tabular-nums}
.ctl .hint{font-size:13px;color:#7f8da6;margin-left:10px}
#notes{display:none;width:min(100%,980px);padding:4px 20px 28px}
#notes.on{display:block}
#notes h2{font-size:15px;color:#8db2ff;margin-bottom:8px}
#notes p{font-size:16.5px;line-height:1.7;color:#dbe5f7}
#deck:fullscreen{background:#000;justify-content:center}
#deck:fullscreen #fit{width:min(100vw,calc(100vh*16/9))}
#deck:fullscreen .ctl,#deck:fullscreen #notes{display:none}
@media(max-width:900px){#video{flex-direction:column}#toc{width:100%;border-left:0;max-height:none}#video video{max-height:none}.ctl .hint{display:none}}
"""

JS = """
const S=[...document.querySelectorAll('#stage .slide')], fit=document.getElementById('fit'), stage=document.getElementById('stage');
const maxStep=S.map(s=>Math.max(0,...[...s.querySelectorAll('[data-from],[data-on]')].map(e=>+(e.dataset.from??e.dataset.on))));
document.querySelectorAll('.typed').forEach(e=>e.textContent=e.dataset.text);
let i=0, st=0;
function setp(e, anim){
  if(anim){e.style.transition='none';e.style.setProperty('--p',0);e.getBoundingClientRect();e.style.transition='';}
  e.style.setProperty('--p',1);
}
function paint(anim){
  S.forEach((e,k)=>e.style.display=k===i?'block':'none');
  S[i].querySelectorAll('[data-from],[data-until]').forEach(e=>{
    const f=+(e.dataset.from??-1), u=+(e.dataset.until??1e9), vis=st>=f&&st<u;
    e.style.display=vis?'':'none'; if(vis) setp(e, anim&&f===st);});
  S[i].querySelectorAll('[data-on]').forEach(e=>{
    const f=+e.dataset.on; if(st<f) e.style.setProperty('--p',0); else setp(e, anim&&f===st);});
  document.getElementById('pos').textContent=(i+1)+' / '+S.length;
  document.getElementById('notes').innerHTML='<h2>'+(i+1)+'. 설명</h2><p>'+NOTES[i].join(' ')+'</p>';
  if(document.body.dataset.view==='deck') history.replaceState(null,'','#s'+(i+1));
}
function next(){ if(st<maxStep[i]){st++;paint(true);} else if(i<S.length-1){i++;st=0;paint(false);} }
function prev(){ if(st>0){st--;paint(false);} else if(i>0){i--;st=maxStep[i];paint(false);} }
function go(n){ i=Math.min(S.length-1,Math.max(0,n)); st=0; paint(false); }
function scale(){ stage.style.transform='scale('+fit.clientWidth/1920+')'; }
new ResizeObserver(scale).observe(fit);
fit.addEventListener('click',e=>{const r=fit.getBoundingClientRect();(e.clientX-r.left<r.width*.3?prev:next)();});
let tx=null;
fit.addEventListener('touchstart',e=>tx=e.touches[0].clientX,{passive:true});
fit.addEventListener('touchend',e=>{if(tx===null)return;const d=e.changedTouches[0].clientX-tx;tx=null;if(Math.abs(d)>40){(d<0?next:prev)();e.preventDefault();}});
document.getElementById('bprev').onclick=prev; document.getElementById('bnext').onclick=next;
document.getElementById('bnotes').onclick=()=>document.getElementById('notes').classList.toggle('on');
document.getElementById('bfull').onclick=()=>document.getElementById('deck').requestFullscreen();
const video=document.querySelector('video');
function view(v){
  document.body.dataset.view=v;
  document.querySelectorAll('section.view').forEach(s=>s.classList.toggle('on',s.id===v));
  document.querySelectorAll('.tabs button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===v));
  if(v==='deck'){ if(video) video.pause(); scale(); paint(false);} else history.replaceState(null,'','#video');
}
document.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>view(b.dataset.v));
addEventListener('keydown',e=>{
  if(document.body.dataset.view!=='deck') return;
  if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){next();e.preventDefault();}
  else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){prev();e.preventDefault();}
  else if(e.key==='Home') go(0); else if(e.key==='End') go(S.length-1);
  else if(e.key==='f') document.getElementById('deck').requestFullscreen();
  else if(e.key==='n') document.getElementById('notes').classList.toggle('on');
});
const toc=[...document.querySelectorAll('#toc li')];
toc.forEach(li=>li.onclick=()=>{ if(video){video.currentTime=+li.dataset.t+.05;video.play();} });
if(video) video.addEventListener('timeupdate',()=>{
  let k=0; toc.forEach((li,n)=>{if(video.currentTime>=+li.dataset.t)k=n;});
  toc.forEach((li,n)=>li.classList.toggle('now',n===k)); i=k;
  const el=toc[k]; if(el&&el.dataset.seen!=='1'){toc.forEach(l=>delete l.dataset.seen);el.dataset.seen='1';el.scrollIntoView({block:'nearest'});}
});
const m=location.hash.match(/^#s(\\d+)$/);
if(m){ i=Math.min(S.length-1,Math.max(0,+m[1]-1)); view('deck'); } else view(HASVIDEO?'video':'deck');
"""


def starts():
    """장표별 시작 시각(초). build_video.py와 같은 프레임 계산입니다."""
    out, frame_at = [], 0
    for p in json.loads((B / 'audio/manifest.json').read_text()):
        with wave.open(str(B / f"audio/{p['page']:02}.wav")) as f:
            sec = f.getnframes() / f.getframerate()
        out.append(frame_at / FPS)
        frame_at = math.ceil((frame_at / FPS + sec) * FPS)
    return out, frame_at / FPS


def plain(title):
    return html.escape(html.unescape(title.replace('<br>', ' ')))


def write_page(out, has_video, times, total):
    body = ''.join(page(s, len(slides)) for s in slides)
    toc = ''.join(f'<li data-t="{t:.2f}"><span>{int(t) // 60}:{int(t) % 60:02}</span>{plain(s["title"])}</li>'
                  for s, t in zip(slides, times))
    mins = f'{round(total / 60)}분' if total else ''
    video = (f'<section class="view" id="video"><div class="play"><video controls playsinline preload="metadata" poster="poster.jpg" src="{NAME}.mp4">'
             f'<track kind="subtitles" srclang="ko" label="한국어" src="{NAME}.vtt"></video></div><ol id="toc">{toc}</ol></section>'
             ) if has_video else ''
    docs = ''.join(f'<a href="{NAME}-script.{e}" {a}>{n}</a>' for e, n, a in (('pdf', '대본 PDF', 'target="_blank"'), ('docx', '대본 Word', 'download'))
                   if (out / f'{NAME}-script.{e}').exists())
    doc = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{HEAD} {TOPIC} · {COURSE}</title><style>{SHARED}{SITE}</style></head><body class="site">
<header class="bar0"><a class="home" href="../">← 강의 목록</a><h1>{HEAD} {TOPIC}<small>{COURSE}{' · ' + mins if mins else ''}</small></h1>
<nav class="tabs">{'<button data-v="video">영상</button>' if has_video else ''}<button data-v="deck">슬라이드</button><a href="{NAME}.pdf" download>장표 PDF</a>{docs}</nav></header>
<main>{video}<section class="view" id="deck"><div id="fit"><div id="stage">{body}</div></div>
<div class="ctl"><button id="bprev">◀ 이전</button><output id="pos"></output><button id="bnext">다음 ▶</button><button id="bnotes">설명 보기</button><button id="bfull">전체 화면</button>
<span class="hint">← → 키로 넘깁니다 · N 설명 · F 전체 화면</span></div><div id="notes"></div></section></main>
<script>const NOTES={json.dumps([s['narration'] for s in slides], ensure_ascii=False)};const HASVIDEO={'true' if has_video else 'false'};{JS}</script></body></html>"""
    (out / 'index.html').write_text(doc, encoding='utf-8')


def write_pdf(out):
    """장표마다 한 쪽, 모든 단계가 나타난 완성 상태로 저장합니다."""
    body = ''.join(page(s, len(slides)) for s in slides)
    css = SHARED.replace('url(../assets/', f'url({(DOCS / "slides/assets").as_uri()}/')
    doc = ('<!doctype html><html lang="ko"><meta charset="utf-8"><style>' + css
           + '@page{size:1920px 1080px;margin:0}body{background:#fff}.slide{break-after:page}</style><body>' + body
           + """<script>document.querySelectorAll('.slide').forEach(s=>{
  const m=Math.max(0,...[...s.querySelectorAll('[data-from],[data-on]')].map(e=>+(e.dataset.from??e.dataset.on)));
  s.querySelectorAll('[data-until]').forEach(e=>{if(+e.dataset.until<=m)e.style.display='none';});});
document.querySelectorAll('.typed').forEach(e=>e.textContent=e.dataset.text);</script></body></html>""")
    src = B / 'print.html'
    src.write_text(doc, encoding='utf-8')
    with sync_playwright() as p:
        browser = p.chromium.launch()
        tab = browser.new_page(viewport={'width': 1920, 'height': 1080})
        tab.goto(src.as_uri())
        tab.evaluate('document.fonts.ready')
        tab.pdf(path=str(out / f'{NAME}.pdf'), width='1920px', height='1080px', print_background=True, prefer_css_page_size=True)
        tab.locator('.slide').first.screenshot(path=str(out / 'poster.jpg'), type='jpeg', quality=88)
        browser.close()


INDEX = """<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>강의 영상과 슬라이드 · 에이전틱AI실습프로젝트</title><style>
@font-face{font-family:Lecture;src:url(%(font)s) format('woff2');font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Lecture,'Apple SD Gothic Neo',sans-serif;background:#f5f7fb;color:#101c2e;letter-spacing:-.02em;word-break:keep-all}
.wrap{max-width:1040px;margin:0 auto;padding:64px 28px 96px}
.eyebrow{font-size:16px;font-weight:700;color:#275fdb}
h1{font-size:44px;line-height:1.25;font-weight:700;letter-spacing:-.035em;margin-top:10px}
.lead{font-size:19px;line-height:1.6;color:#536278;margin-top:16px;max-width:720px}
h2{font-size:24px;margin:56px 0 16px;padding-top:28px;border-top:1px solid #ccd5e3}
h2 small{font-size:16px;font-weight:400;color:#536278;margin-left:12px}
ol{list-style:none}
li{display:grid;grid-template-columns:72px 1fr auto;align-items:center;gap:16px;background:#fbfcff;border:1px solid #ccd5e3;border-radius:4px;
padding:20px 24px;margin-bottom:10px}
li span{font-size:16px;font-weight:700;color:#536278}
li strong{font-size:20px;font-weight:700;display:block}
li em{font-style:normal;font-size:16px;color:#536278;display:block;margin-top:4px}
li nav{display:flex;gap:8px;flex-wrap:wrap}
a.b{font-size:15px;font-weight:700;text-decoration:none;border-radius:4px;padding:10px 16px;border:1px solid #1747b9;color:#1747b9}
a.b.p{background:#1747b9;color:#f4f7ff}
li.off{background:transparent;border-style:dashed} li.off strong{color:#536278} li.off i{font-style:normal;font-size:15px;color:#536278}
footer{margin-top:56px;font-size:15px;color:#536278;line-height:1.7} footer a{color:#275fdb}
@media(max-width:700px){li{grid-template-columns:1fr}h1{font-size:34px}}
</style></head><body><div class="wrap">
<p class="eyebrow">숙명여대 2026 겨울 계절학기</p><h1>에이전틱AI실습프로젝트<br>강의 영상과 슬라이드</h1>
<p class="lead">VOD 한 편은 30분짜리 장 4개로 구성됩니다. 장마다 영상을 바로 재생하거나, 슬라이드를 넘겨 보거나, 대본을 읽을 수 있습니다.</p>
%(rows)s%(script)s<footer>나머지 회차는 준비되는 대로 추가됩니다. 강의계획과 실습 자료는 <a href="https://github.com/smilesjcha/sookmyung-agentic-ai-winter-2026">과정 저장소</a>에 있습니다.<br>
사례는 가상의 업무와 합성 데이터로 구성했습니다. 시연의 기본 예제는 모의 응답 구성이며 모델 품질의 증거가 아닙니다.</footer>
</div></body></html>"""

EPISODES = [
    ('V01', 'Agentic AI 제품 라이프사이클과 문제 선정', '12/22(화)',
     [('문제를 적는 네 가지 항목', '사용자·업무·현재 대안·가치 지표, PoC·MVP·Production'), ('Workflow와 Agent', '규칙 기반으로 충분한 조건'),
      ('기획에서 검증까지의 산출물', 'Roadmap, 2-Pager, PRD, 설계 문서'), ('후보 3개 비교와 핵심 시나리오', '범위, 데이터, 위험')]),
    ('V02', 'Context Engineering과 구조화 출력', '12/23(수)',
     [('문맥의 구성 요소와 예산', '지시·예시·검색 문서·기억, 길이와 품질'), ('출력 계약', 'JSON Schema, 검증, 형식이 틀렸을 때의 처리'),
      ('버전과 데이터 관리', '프롬프트 버전, 정상·실패 예시, 모델 분리'), ('코딩 에이전트의 기본 루프', '계획, 작은 변경, 테스트, diff 검토')]),
    ('V03', 'RAG·Memory·Tool Use와 MCP', '12/24(목)',
     [('검색과 출처', '자르기, 찾는 방법, 출처의 두 가지 확인'), ('상태와 기억', '저장할 것과 저장하지 않을 것, 보존과 삭제'),
      ('도구 사용', '도구 계약, 권한, 시간·횟수·비용 한도'), ('MCP', '직접 함수와의 비교, 쓸지 말지의 근거')]),
]


def write_index():
    rows = script = ''
    for ep, name_, day, chapters in EPISODES:
        rows += f'<h2>{ep} · {name_}<small>{day}</small></h2><ol>\n'
        for n, (title, sub) in enumerate(chapters, 1):
            slug, name, no = f'{ep.lower()}-{n}', f'{ep}-ch{n}', f'장 {n}'
            if (DOCS / 'slides' / slug / 'index.html').exists():
                video = (DOCS / 'slides' / slug / f'{name}.mp4').exists()
                mins = re.findall(r' · (\d+분)</small>', (DOCS / 'slides' / slug / 'index.html').read_text())
                links = (f'<a class="b p" href="{slug}/#video">영상 재생</a>' if video else '') \
                    + f'<a class="b" href="{slug}/#s1">슬라이드</a><a class="b" href="{slug}/{name}.pdf" download>PDF</a>' \
                    + (f'<a class="b" href="{slug}/{name}-script.pdf">대본</a>' if (DOCS / 'slides' / slug / f'{name}-script.pdf').exists() else '')
                rows += f'<li><span>{no}</span><div><strong>{title}</strong><em>{sub}{" · " + mins[0] if video and mins else ""}</em></div><nav>{links}</nav></li>\n'
            else:
                rows += f'<li class="off"><span>{no}</span><div><strong>{title}</strong><em>{sub}</em></div><i>준비 중</i></li>\n'
        rows += '</ol>\n'
        if (DOCS / f'slides/{ep}-script.pdf').exists():
            script += (f'<li><span>{ep}</span><div><strong>장 1–4 전체 대본</strong><em>장표 한 장이 한 쪽. 목차에서 바로 이동</em></div>'
                       f'<nav><a class="b p" href="{ep}-script.pdf">PDF 보기</a><a class="b" href="{ep}-script.docx" download>Word 받기</a></nav></li>\n')
    if script:
        script = f'<h2>강의 대본<small>장표 이미지, 장표 내용, 스크립트, 출처를 쪽마다 정리한 문서</small></h2><ol>{script}</ol>\n'
    if (DOCS / 'labs/l1-1226/index.html').exists():  # 토요일 실습 장표가 게시돼 있으면 목록에 넣습니다.
        rows += '<h2>토요일 실습<small>대면 실습에서 함께 보는 장표</small></h2><ol><li><span>1주차</span><div><strong>12/26(토) 실습 장표</strong><em>78장. 방향키나 화면을 눌러 넘겨 보기</em></div><nav><a class="b p" href="../labs/l1-1226/">장표 보기</a><a class="b" href="../labs/l1-1226/l1-1226-slides.pdf">PDF</a></nav></li>\n</ol>\n'
    page_html = INDEX % dict(font='assets/PretendardVariable.woff2', rows=rows, script=script)
    (DOCS / 'slides/index.html').write_text(page_html, encoding='utf-8')
    (DOCS / 'index.html').write_text('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=slides/">'
                                     '<title>에이전틱AI실습프로젝트</title><a href="slides/">강의 영상과 슬라이드</a>\n', encoding='utf-8')
    (DOCS / '.nojekyll').write_text('')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--video', type=Path, help='함께 올릴 MP4. 같은 이름의 .vtt 자막도 복사합니다')
    args = ap.parse_args()
    out = DOCS / 'slides' / SLUG
    out.mkdir(parents=True, exist_ok=True)
    (DOCS / 'slides/assets').mkdir(exist_ok=True)
    shutil.copy(FONT, DOCS / 'slides/assets' / FONT.name)
    has_video = bool(args.video) or (out / f'{NAME}.mp4').exists()
    if args.video:
        shutil.copy(args.video, out / f'{NAME}.mp4')
        shutil.copy(args.video.with_suffix('.vtt'), out / f'{NAME}.vtt')
    for e in ('pdf', 'docx'):
        if (HERE / f'output/{NAME}-script.{e}').exists():
            shutil.copy(HERE / f'output/{NAME}-script.{e}', out)
        if (HERE / f'output/{NAME[:3]}-script.{e}').exists():
            shutil.copy(HERE / f'output/{NAME[:3]}-script.{e}', DOCS / 'slides')
    times, total = starts() if (B / 'audio/manifest.json').exists() else ([0] * len(slides), 0)
    if len(times) != len(slides):
        times, total = [0] * len(slides), 0
    write_page(out, has_video, times, total)
    write_pdf(out)
    write_index()
    print(out, f'PDF {(out / (NAME + ".pdf")).stat().st_size / 1e6:.1f} MB', '영상 포함' if has_video else '영상 없음')


if __name__ == '__main__':
    main()
