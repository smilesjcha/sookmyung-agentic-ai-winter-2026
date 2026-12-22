"""장표 HTML을 만들고 1920×1080 PNG로 저장합니다. 구름톤 강의의 블랙·딥블루 토큰을 따릅니다.

우측 372px 열은 발표자 영역입니다. 아래쪽 420px에는 내용을 두지 않습니다.
"""
from pathlib import Path
import json
import shutil

from playwright.sync_api import sync_playwright

from content import BUILD, COURSE, EPISODE, slides

HERE = Path(__file__).resolve().parent
OUT = BUILD / 'slides'
BASE_TOP = {'tight': 40, 'demo': 36}      # .body 위 여백(px). CSS의 값과 같습니다
FONT = Path('/Users/sungjae-cha/sungjae-cha/goorm/docs/assets/fonts/PretendardVariable.woff2')

CSS = """
@font-face{font-family:Lecture;src:url(PretendardVariable.woff2) format('woff2');font-weight:100 900}
:root{--blue:#1747b9;--accent:#275fdb;--night-accent:#8db2ff;--ink:#101c2e;--muted:#536278;--paper:#f5f7fb;
--surface:#e9eef6;--white:#fbfcff;--line:#ccd5e3;--night:#080d16;--night-surface:#121e30;--night-line:#33435b;
--night-muted:#b6c5dd;--on-blue:#f4f7ff}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Lecture,'Apple SD Gothic Neo',sans-serif;background:#000;word-break:keep-all}
.slide{position:relative;width:1920px;height:1080px;overflow:hidden;background:var(--paper);color:var(--ink);
letter-spacing:-.02em}
.main{position:absolute;left:96px;top:0;width:1404px;height:1080px;padding-top:124px}
.rail{position:absolute;left:1548px;top:0;width:372px;height:1080px;background:var(--surface);
border-left:1px solid var(--line);padding:124px 40px 0}
.rail span{display:block;font-size:22px;font-weight:700;color:var(--accent);margin-bottom:16px}
.rail p{font-size:28px;line-height:1.5;font-weight:500;color:var(--ink)}
.top{position:absolute;left:96px;top:52px;font-size:22px;color:var(--muted);font-weight:500}
.top b{color:var(--ink);font-weight:700;margin-right:14px}
.foot{position:absolute;left:96px;bottom:44px;width:1404px;display:flex;align-items:center;gap:20px;
font-size:21px;color:var(--muted)}
.foot i{flex:1;height:2px;background:var(--line);position:relative}
.foot i u{position:absolute;left:0;top:0;height:2px;background:var(--accent)}
h1{font-size:62px;line-height:1.2;font-weight:700;letter-spacing:-.035em}
.sub{font-size:29px;line-height:1.5;color:var(--muted);margin-top:18px}
.body{margin-top:60px}
h3{font-size:32px;font-weight:700;margin-bottom:24px}
.note{font-size:26px;line-height:1.55;color:var(--muted);margin-top:52px;padding-top:30px;border-top:1px solid var(--line)}
/* flow */
.flow{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.flow li{background:var(--white);border:1px solid var(--line);border-radius:4px;padding:40px 36px 56px;min-height:380px}
.flow .k{display:inline-block;font-size:24px;font-weight:700;color:var(--on-blue);background:var(--blue);
padding:6px 14px;border-radius:4px;margin-bottom:44px}
.flow strong{display:block;font-size:38px;line-height:1.35;font-weight:700}
.flow p{font-size:28px;line-height:1.55;color:var(--muted);margin-top:22px}
/* agenda */
.agenda{list-style:none;border-top:1px solid var(--line)}
.agenda li{display:grid;grid-template-columns:120px 1fr;align-items:baseline;padding:36px 28px;
border-bottom:1px solid var(--line);row-gap:10px}
.agenda span{font-size:26px;font-weight:700;color:var(--muted);grid-row:1/3}
.agenda strong{font-size:38px;font-weight:700}
.agenda em{font-style:normal;font-size:27px;color:var(--muted)}
.agenda .on{background:var(--blue);border-color:var(--blue);border-radius:4px}
.agenda .on span,.agenda .on strong{color:var(--on-blue)} .agenda .on em{color:#d0def9}
/* grids */
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
article{background:var(--white);border:1px solid var(--line);border-radius:4px;padding:40px 30px 48px}
.grid4 article{min-height:520px}
article span{font-size:26px;font-weight:700;color:var(--accent)}
.grid4 h3{font-size:42px;margin:120px 0 26px}
.grid3 h3{font-size:36px}
article p{font-size:27px;line-height:1.6;color:var(--muted)}
.grid3 article p{color:var(--ink)}
article em{display:block;font-style:normal;font-size:26px;line-height:1.45;color:var(--accent);font-weight:600;margin-top:44px;
padding-top:28px;border-top:1px solid var(--line)}
/* split */
.split{display:grid;grid-template-columns:1fr 1fr;gap:48px}
.plain{list-style:none}
.plain li{font-size:32px;line-height:1.45;padding:26px 0;border-bottom:1px solid var(--line)}
.plain li:first-child{border-top:1px solid var(--line)}
.quote{background:var(--white);border:1px solid var(--line);border-left:6px solid var(--muted);border-radius:4px;
padding:72px 40px;font-size:44px;line-height:1.45;font-weight:600;color:var(--muted)}
/* tables */
table{width:100%;border-collapse:collapse;background:var(--white);border:1px solid var(--line)}
th,td{text-align:left;padding:30px 26px;font-size:29px;line-height:1.4;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:24px;color:var(--muted);font-weight:600;background:var(--surface)}
td:first-child{font-weight:700}
.kv td{font-size:28px;padding:28px 22px} .kv td:first-child{width:120px;color:var(--accent)}
.stage th:nth-child(3),.stage td:nth-child(3){background:#e6edfc}
.stage th{font-size:30px;color:var(--ink);font-weight:700}
.stage td:first-child{color:var(--muted);font-weight:600;width:190px}
.stage td{padding:40px 26px}
.mission td{height:104px;color:#93a0b4;font-weight:400} .mission td:first-child{color:var(--ink);font-weight:700;width:210px}
.mission th{font-size:28px;color:var(--ink);font-weight:700}
/* dark */
.dark{background:var(--night);color:var(--on-blue)}
.dark .rail{background:var(--night-surface);border-color:var(--night-line)}
.dark .rail span{color:var(--night-accent)} .dark .rail p{color:var(--on-blue)}
.dark .top,.dark .foot,.dark .sub{color:var(--night-muted)} .dark .top b{color:var(--on-blue)}
.dark .foot i{background:var(--night-line)} .dark .foot i u{background:var(--night-accent)}
.cover .main,.close .main{padding-top:0;display:flex;flex-direction:column;justify-content:center}
.cover h1{font-size:88px;line-height:1.18} .cover .sub{font-size:34px;margin-top:32px;color:var(--night-accent)}
.byline{font-size:29px;line-height:1.6;color:var(--night-muted);margin-top:72px;padding-top:32px;
border-top:1px solid var(--night-line);width:640px}
.close h1{font-size:68px;margin-bottom:56px} .close .sub{order:-1;margin:0 0 24px;color:var(--night-accent);font-weight:700;font-size:24px}
.recap{list-style:none;border-top:1px solid var(--night-line)}
.recap li{font-size:33px;padding:28px 0;border-bottom:1px solid var(--night-line)}
.next{font-size:30px;color:var(--night-accent);margin-top:40px;font-weight:600}
/* 단계 애니메이션: --p가 0에서 1로 움직입니다. 값이 없으면 완성 상태입니다. */
.rv{opacity:var(--p,1);transform:translateY(calc((1 - var(--p,1))*16px))}
[data-from]{opacity:var(--p,1)}
.mk{background:linear-gradient(#ffe27a,#ffe27a) no-repeat 0 88%/calc(var(--p,1)*100%) 38%;padding:0 5px;margin:0 -5px}
.dark .mk{background-image:linear-gradient(#2a4da3,#2a4da3)}
.cite{position:absolute;left:96px;bottom:90px;width:1404px;font-size:20px;line-height:1.3;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.cite b{font-weight:700;color:var(--accent);margin-right:10px}
.tight .body{margin-top:40px}
.lead{font-size:31px;line-height:1.55;margin-bottom:30px}
.lead b{color:var(--blue)}
.mt{margin-top:26px} .mt2{margin-top:40px}
/* 흐름 도식 */
.chain{display:flex;align-items:stretch}
.node{flex:1;background:var(--white);border:1px solid var(--line);border-radius:6px;padding:28px 26px;position:relative}
.node small{display:block;font-size:21px;font-weight:700;color:var(--accent);margin-bottom:12px}
.node b{display:block;font-size:30px;font-weight:700;line-height:1.35}
.node p{font-size:24px;line-height:1.5;color:var(--muted);margin-top:10px}
.node.hot{background:var(--blue);border-color:var(--blue)} .node.hot b{color:var(--on-blue)}
.node.hot p,.node.hot small{color:#d0def9}
.node.ghost{background:transparent;border:2px dashed var(--accent)} .node.ghost b{color:var(--accent)}
.node.warn{border-color:#e0a98f;background:#fdf3ee} .node.warn small{color:#b4481a}
.arr{flex:0 0 54px;position:relative}
.arr::before{content:'';position:absolute;left:10px;right:14px;top:50%;height:3px;margin-top:-1.5px;background:#8291a8}
.arr::after{content:'';position:absolute;right:11px;top:50%;width:13px;height:13px;border-top:3px solid #8291a8;
border-right:3px solid #8291a8;transform:translateY(-50%) rotate(45deg)}
.tbar{height:14px;border-radius:7px;background:var(--surface);margin-top:18px;overflow:hidden}
.tbar i{display:block;height:100%;background:var(--accent);width:calc(var(--p,1)*var(--w)*1%)}
.node em{display:block;font-style:normal;font-size:23px;font-weight:700;color:var(--ink);margin-top:10px}
/* 숫자 카드 */
.stats{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.stat{background:var(--white);border:1px solid var(--line);border-radius:6px;padding:24px 28px;display:grid;
grid-template-columns:236px 1fr;column-gap:20px;align-items:center;min-height:196px}
.stat strong{font-size:74px;font-weight:800;letter-spacing:-.045em;color:var(--blue);line-height:1}
.stat strong u{font-size:32px;text-decoration:none;margin-left:3px;letter-spacing:-.02em}
.stat.neg strong{color:#b4481a}
.stat b{font-size:26px;display:block;line-height:1.35}
.stat p{font-size:21.5px;color:var(--muted);line-height:1.45;margin-top:8px}
/* 논문 그림 재구성 */
.sys{display:grid;grid-template-columns:repeat(12,1fr);grid-auto-rows:92px;gap:12px}
.sys div{background:var(--white);border:1px solid var(--line);border-radius:4px;display:flex;align-items:center;justify-content:center;
font-size:24px;font-weight:600;color:var(--muted);text-align:center;line-height:1.3}
.sys .ml{background:var(--ink);color:#fff;border-color:var(--ink);font-size:19px;box-shadow:0 0 0 calc(var(--p,1)*9px) rgba(39,95,219,.28)}
/* 세로 막대 */
.vb{display:grid;grid-template-columns:repeat(var(--n,2),1fr);gap:36px;align-items:end;height:400px;border-bottom:2px solid var(--ink);padding:0 40px}
.vb div{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}
.vb strong{font-size:50px;font-weight:800;color:var(--blue);letter-spacing:-.03em;margin-bottom:10px;opacity:var(--p,1)}
.vb i{display:block;width:150px;background:var(--accent);border-radius:4px 4px 0 0;height:calc(var(--p,1)*var(--h)*1px);min-height:3px}
.vb .low i{background:#9aa8bd} .vb .low strong{color:var(--muted)}
.vbl{display:grid;grid-template-columns:repeat(var(--n,2),1fr);gap:36px;padding:14px 40px 0}
.vbl span{text-align:center;font-size:25px;font-weight:700;line-height:1.35} .vbl small{display:block;font-size:21px;font-weight:400;color:var(--muted)}
/* 2×2 */
.q2{display:grid;grid-template-columns:64px 1fr 1fr;grid-template-rows:1fr 1fr 54px;gap:14px;height:590px}
.q2 .ax{font-size:23px;font-weight:700;color:var(--muted);display:flex;align-items:center;justify-content:center;text-align:center}
.q2 .ay{writing-mode:vertical-rl;transform:rotate(180deg)}
.q2 article{padding:26px 30px;display:flex;flex-direction:column;justify-content:center}
.q2 article h3{font-size:32px;margin:6px 0 10px} .q2 article p{font-size:24px;line-height:1.5}
.q2 .best{background:var(--blue);border-color:var(--blue)} .q2 .best h3,.q2 .best span{color:var(--on-blue)} .q2 .best p{color:#d0def9}
/* 문장 조립 */
.sent{background:var(--white);border:1px solid var(--line);border-radius:6px;padding:40px 44px;font-size:36px;line-height:2.05;font-weight:600}
.slot{display:inline-block;border-radius:6px;padding:0 16px;margin:0 2px;line-height:1.55;background:var(--surface);color:var(--muted);
border:2px dashed #a9b6ca;position:relative}
.slot b{position:absolute;inset:-2px;border-radius:6px;background:var(--blue);color:var(--on-blue);display:flex;align-items:center;
justify-content:center;font-weight:700;opacity:var(--p,1);white-space:nowrap;padding:0 14px}
.slot.wide b{position:static;display:inline;background:none;color:var(--blue);padding:0}
.slot.wide{background:#e6edfc;border:2px solid var(--accent);color:var(--blue)}
.legend{display:flex;gap:14px;margin-top:26px;flex-wrap:wrap}
.legend span{font-size:23px;font-weight:700;color:var(--accent);background:#e6edfc;border-radius:20px;padding:8px 20px}
/* 계단 */
.ladder{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;align-items:end;height:520px}
.ladder div{background:var(--white);border:1px solid var(--line);border-top:6px solid var(--accent);border-radius:4px;padding:26px 28px}
.ladder div:nth-child(1){height:300px} .ladder div:nth-child(2){height:410px} .ladder div:nth-child(3){height:520px}
.ladder small{font-size:22px;font-weight:700;color:var(--accent)} .ladder b{display:block;font-size:32px;margin:10px 0 14px}
.ladder li{font-size:24px;line-height:1.5;color:var(--ink);margin-left:24px;margin-top:6px}
/* 체크·목록 */
.checks{list-style:none}
.checks li{position:relative;font-size:31px;line-height:1.45;padding:22px 0 22px 60px;border-bottom:1px solid var(--line)}
.checks li:first-child{border-top:1px solid var(--line)}
.checks li::before{content:'';position:absolute;left:0;top:28px;width:30px;height:30px;border:3px solid var(--accent);border-radius:4px}
.checks small{display:block;font-size:23px;color:var(--muted);margin-top:6px}
.nums{list-style:none;counter-reset:n}
.nums li{counter-increment:n;position:relative;font-size:31px;font-weight:600;line-height:1.4;padding:18px 0 18px 76px;border-bottom:1px solid var(--line)}
.nums li:first-child{border-top:1px solid var(--line)}
.nums li::before{content:counter(n,decimal-leading-zero);position:absolute;left:0;top:23px;font-size:25px;font-weight:700;color:var(--accent)}
.nums small{display:block;font-size:23.5px;font-weight:400;color:var(--muted);margin-top:4px}
.dark .nums li,.dark .checks li{border-color:var(--night-line)} .dark .nums small{color:var(--night-muted)}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.pair article{padding:32px 34px 38px}
.pair .bad{border-top:6px solid #b6c0d0} .pair .good{border-top:6px solid var(--accent)}
.pair h3{font-size:25px;color:var(--muted);margin-bottom:18px} .pair .good h3{color:var(--accent)}
.pair .big{font-size:34px;line-height:1.5;font-weight:600;color:var(--ink)}
.pair ul{list-style:none;margin-top:22px;border-top:1px solid var(--line)} .pair li{font-size:24.5px;line-height:1.45;padding:13px 0;border-bottom:1px solid var(--line);color:var(--muted)}
.pair li b{color:var(--ink)}
/* 쌓은 막대 */
.loopback{margin:14px 0 0;border:2px dashed var(--accent);border-top:0;border-radius:0 0 10px 10px;height:66px;display:flex;align-items:flex-end;justify-content:center;position:relative}
.loopback span{background:var(--paper);padding:0 18px;font-size:25px;font-weight:700;color:var(--blue);transform:translateY(50%)}
.loopback::before{content:'';position:absolute;left:-9px;top:-4px;border:8px solid transparent;border-bottom:14px solid var(--accent);border-top:0}
.node.warn{border-top-color:#b4481a} .node.warn em{color:#b4481a}
.stack{display:flex;height:96px;border-radius:6px;overflow:hidden;border:1px solid var(--line)}
.stack div{width:calc(var(--w)*1%);display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:700;color:var(--ink);background:#dfe6f2;
border-right:2px solid var(--paper)}
.stack .hot{background:var(--blue);color:var(--on-blue)} .stack .mid{background:#a9c0f2}
.stackl{display:flex;margin-top:12px} .stackl span{width:calc(var(--w)*1%);font-size:22px;color:var(--muted);text-align:center;line-height:1.35}
.stackl b{display:block;color:var(--ink);font-size:23px}
/* 저장소 구조 */
.tree{background:#0c1322;border-radius:8px;padding:30px 36px;font-family:'SF Mono',Menlo,Lecture,monospace;font-size:25px;line-height:1.85;color:#dbe5f7;letter-spacing:0}
.tree em{font-style:normal;color:#7f8da6;font-family:Lecture,sans-serif;font-size:23px;margin-left:18px}
.tree b{color:#8db2ff}
.code{background:#0c1322;border-radius:8px;padding:26px 30px;font-family:'SF Mono',Menlo,Lecture,monospace;font-size:23px;line-height:1.75;color:#dbe5f7;letter-spacing:0;white-space:pre}
.code b{color:#8db2ff;font-weight:400} .code u{text-decoration:none;color:#f0b48a} .code i{font-style:normal;color:#8fd3a5}
.tags{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:22px}
.tags article{padding:24px 26px 28px} .tags h3{font-size:27px;margin-bottom:10px} .tags p{font-size:23px;line-height:1.5}
/* 퀴즈 */
.quiz{list-style:none}
.quiz li{display:grid;grid-template-columns:1fr 250px;align-items:center;gap:24px;background:var(--white);border:1px solid var(--line);border-radius:6px;
padding:30px 34px;margin-bottom:18px;font-size:30px;line-height:1.45;font-weight:600}
.quiz b{justify-self:end;font-size:27px;background:var(--blue);color:var(--on-blue);border-radius:4px;padding:10px 22px;white-space:nowrap}
/* 참고 문헌 */
.refs{list-style:none;columns:2;column-gap:44px}
.refs li{break-inside:avoid;font-size:21px;line-height:1.42;padding:12px 0;border-bottom:1px solid var(--line);color:var(--muted)}
.refs b{color:var(--ink);font-weight:700}
.jag{width:100%;height:auto;display:block}
.jag text{font-family:Lecture,sans-serif;letter-spacing:-.02em}
.draw{stroke-dasharray:1;stroke-dashoffset:calc(1 - var(--p,1))}
.objs{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.objs li{background:var(--white);border:1px solid var(--line);border-radius:6px;padding:34px 30px 40px;font-size:30px;line-height:1.45;font-weight:600}
.objs span{display:block;font-size:22px;color:var(--accent);font-weight:700;margin-bottom:60px}
.objs small{display:block;font-size:23.5px;color:var(--muted);font-weight:400;margin-top:16px;line-height:1.5}
.objs li{font-size:35px;min-height:400px} .objs small{font-size:26px} .objs span{font-size:24px;margin-bottom:76px}
/* 화면을 채우도록 키운 값 */
.node{padding:38px 30px 42px;min-height:250px} .node small{font-size:24px;margin-bottom:22px} .node b{font-size:36px} .node p{font-size:27px;margin-top:14px}
.node em{font-size:30px;margin-top:14px} .tbar{height:18px;border-radius:9px;margin-top:22px}
.chain.five .node{padding:32px 22px 36px} .chain.five .node b{font-size:31px} .chain.five .node p{font-size:24px} .chain.five .arr{flex-basis:40px}
.pair article{padding:40px 40px 44px;min-height:400px} .pair h3{font-size:28px;margin-bottom:24px} .pair .big{font-size:40px;line-height:1.45}
.pair ul{margin-top:30px} .pair li{font-size:28px;padding:17px 0}
.nums li{font-size:34px;padding:22px 0 22px 84px} .nums li::before{font-size:27px;top:29px} .nums small{font-size:26px;margin-top:6px}
.checks li{font-size:37px;padding:31px 0 31px 70px} .checks li::before{top:38px;width:34px;height:34px}
.quiz li{font-size:33px;padding:42px 38px;margin-bottom:22px;grid-template-columns:1fr 260px} .quiz b{font-size:30px}
.grid3 article{min-height:380px} .grid3 article p{font-size:28px}
.tags article{min-height:0} .tags h3{font-size:30px} .tags p{font-size:25px}
.tree{font-size:29px;line-height:2;padding:36px 40px} .tree em{font-size:25px}
.refs li{font-size:24.5px;padding:15px 0}
.vb{height:440px} .vb strong{font-size:60px} .vb i{width:180px} .vbl span{font-size:28px}
.mission td{height:74px;padding:20px 26px} .mission th{padding:20px 26px}
.s5 .nums li{padding:17px 0 17px 84px;font-size:32px} .s5 .nums li::before{top:23px} .s5 .nums small{font-size:24.5px}
.slot{display:inline-grid;border:0;padding:0;background:none;vertical-align:middle;margin:5px 3px}
.slot i,.slot b{grid-area:1/1;border-radius:6px;padding:4px 18px;line-height:1.5;white-space:nowrap;position:static;display:block;text-align:center;font-style:normal}
.slot i{background:var(--surface);color:var(--muted);border:2px dashed #a9b6ca;font-weight:500;opacity:calc(1 - var(--p,1))}
.slot b{background:var(--blue);color:var(--on-blue);border:2px solid var(--blue);opacity:var(--p,1)}
.sent{line-height:1.5;padding:44px 44px 40px;font-size:38px}
article .mk,.pair .mk{font-size:inherit;font-weight:inherit;color:inherit}
.q2 .ay{text-orientation:sideways}
.tags{gap:26px}
table.req td:first-child{white-space:nowrap}
table.dense td,table.dense th{padding:17px 20px;font-size:27px}
"""


FIT = BUILD / 'fit.json'          # 장표별 [확대 비율, 아래로 내릴 값]. main()이 재서 저장합니다
_fit = None


def page(s, total):
    global _fit
    if _fit is None:
        _fit = json.loads(FIT.read_text()) if FIT.exists() else {}
    z, dy = _fit.get(str(s['page']), (1, 0))
    size = f' style="zoom:{z};margin-top:{(BASE_TOP.get(s.get("kind"), 60) + dy) / z:.1f}px"' if (z, dy) != (1, 0) else ''
    label, text = s['rail'].split('|')
    cls = ' '.join(filter(None, ['slide', 'dark' if s.get('dark') else '', s.get('kind', '')]))
    return (f'<div class="{cls}" id="s{s["page"]}"><div class="top"><b>{COURSE}</b>{EPISODE}</div>'
            f'<div class="main"><h1>{s["title"]}</h1><p class="sub">{s["sub"]}</p><div class="body"{size}>{s["body"]}</div></div>'
            f'<aside class="rail"><span>{label}</span><p>{text}</p></aside>'
            + (f'<p class="cite"><b>출처</b>{s["cite"]}</p>' if s.get('cite') else '') +
            f'<div class="foot"><span>{s["page"]} / {total}</span><i><u style="width:{100 * s["page"] / total:.1f}%"></u></i></div></div>')


FITJS = """() => { const out = {};
  for (const s of document.querySelectorAll('.slide')) {
    if (s.classList.contains('cover') || s.classList.contains('close')) continue;
    const b = s.querySelector('.body'), c = s.querySelector('.cite'), T = s.getBoundingClientRect().top;
    b.removeAttribute('style');
    const base = parseFloat(getComputedStyle(b).marginTop);
    const lim = (c ? c.getBoundingClientRect().top - 26 : s.querySelector('.foot').getBoundingClientRect().top - 40) - T;
    const set = (z, dy) => { b.style.zoom = z; b.style.marginTop = (base + dy) / z + 'px'; };
    const clipped = () => b.scrollWidth > b.clientWidth + 1 || [...b.querySelectorAll('article,.node,.stat,.file,.term,.browser,.code,td,.quiz li,.stack div,.ladder div,pre')]
      .some(e => e.scrollWidth > e.clientWidth + 2 || (!e.matches('pre') && e.scrollHeight > e.clientHeight + 3));
    let z = 1; set(1, 0); const was = clipped();
    if (!s.classList.contains('demo'))
      for (let t = 1.24; t > 1.01; t -= .03) { set(t, 0); if (b.getBoundingClientRect().bottom - T <= lim && (was || !clipped())) { z = Math.round(t * 100) / 100; break; } }
    set(z, 0);
    const dy = Math.round(Math.min(64, Math.max(0, lim - (b.getBoundingClientRect().bottom - T)) * .3));
    set(z, dy); out[s.id.slice(1)] = [z, dy];
  } return out; }"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy(FONT, OUT / FONT.name)
    from build_stage import EXTRA                      # 시연 화면 스타일(정적 미리보기에도 사용)
    extra = EXTRA.replace('.slide{position:absolute;left:0;top:0;display:none}', '')
    html = ('<!doctype html><html lang="ko"><meta charset="utf-8"><title>' + EPISODE + '</title><style>' + CSS + extra + '</style><body>'
            + ''.join(page(s, len(slides)) for s in slides) + '</body></html>')
    (OUT / 'slides.html').write_text(html, encoding='utf-8')
    with sync_playwright() as p:
        browser = p.chromium.launch()
        tab = browser.new_page(viewport={'width': 1920, 'height': 1080})
        tab.goto((OUT / 'slides.html').as_uri())
        tab.evaluate('document.fonts.ready')
        fit = tab.evaluate(FITJS)
        FIT.write_text(json.dumps(fit))
        # 저장된 HTML에도 방금 구한 배율을 적용합니다(대본 문서가 이 파일을 씁니다)
        _style = {str(k): tuple(v) for k, v in fit.items()}
        globals()['_fit'] = _style
        head = html.split('<body>')[0] + '<body>'
        (OUT / 'slides.html').write_text(head + ''.join(page(s, len(slides)) for s in slides) + '</body></html>', encoding='utf-8')
        over = tab.evaluate("""() => [...document.querySelectorAll('.slide')].flatMap(s => {
            const c = s.querySelector('.cite'); const lim = (c ? c.getBoundingClientRect().top - 10 : s.querySelector('.foot').getBoundingClientRect().top - 24) - s.getBoundingClientRect().top;
            const b = s.querySelector('.body'), r = b.getBoundingClientRect(), t = s.getBoundingClientRect();
            const out = [];
            if (r.bottom - t.top > lim) out.push(s.id + ' body bottom ' + Math.round(r.bottom - t.top));
            if (b.scrollWidth > b.clientWidth + 1) out.push(s.id + ' wide');
            const rail = s.querySelector('.rail p').getBoundingClientRect();
            const name = e => (e.className || e.tagName) + ' ' + e.textContent.trim().slice(0, 18);
            s.querySelectorAll('article,.node,.stat,.file,.term,.browser,.code,td,.quiz li,.stack div,.ladder div').forEach(e => {
              if (e.scrollWidth > e.clientWidth + 2) out.push(s.id + ' 가로 잘림: ' + name(e));
              if (e.scrollHeight > e.clientHeight + 3) out.push(s.id + ' 세로 잘림: ' + name(e)); });
            s.querySelectorAll('svg g').forEach(g => { const q = g.querySelector('rect'), x = g.querySelector('rect ~ text');
              if (q && x && x.getBoundingClientRect().right > q.getBoundingClientRect().right - 8) out.push(s.id + ' 라벨 넘침: ' + x.textContent); });
            if (rail.bottom - t.top > 620) out.push(s.id + ' rail ' + Math.round(rail.bottom - t.top));
            return out;})""")
        for s in slides:
            tab.locator(f'#s{s["page"]}').screenshot(path=str(OUT / f'{s["page"]:02}.png'))
        browser.close()
    print('넘침:', over or '없음')


if __name__ == '__main__':
    main()
