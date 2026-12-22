// node docgen/doc.js <출력.docx> <doc.json ...>   환경변수 FONT, PAGES(목차 쪽수 JSON)
const fs=require('fs'); const D=require('docx');
const {Paragraph,TextRun,Table,TableRow,TableCell,WidthType,ShadingType,BorderStyle,AlignmentType,HeadingLevel,ImageRun,TabStopType,Footer,Header,PageNumber,LevelFormat,InternalHyperlink,Bookmark,VerticalAlign}=D;
const [,,OUT,...SRC]=process.argv, FONT=process.env.FONT||'Malgun Gothic', PG=process.env.PAGES?JSON.parse(fs.readFileSync(process.env.PAGES)):{};
const CUT=process.env.CUT&&fs.existsSync(process.env.CUT)?JSON.parse(fs.readFileSync(process.env.CUT)):{};
const chs=SRC.map(f=>JSON.parse(fs.readFileSync(f))), W=9866; // A4, 좌우 여백 18mm
const BLUE='1747B9',INK='101C2E',MUTED='536278',LINE='CCD5E3',SOFT='EEF2F9';
const font={ascii:FONT,hAnsi:FONT,eastAsia:FONT,cs:FONT}, mono={ascii:'Menlo',hAnsi:'Menlo',eastAsia:FONT,cs:'Menlo'};
const R=(text,o={})=>new TextRun({text,font,...o});
const P=(c,o={})=>new Paragraph({children:Array.isArray(c)?c:[typeof c==='string'?R(c):c],...o});
const clock=t=>t==null?'':`${Math.floor(t/60)}:${String(Math.floor(t%60)).padStart(2,'0')}`;
const id=(c,s)=>`${c.ch}-${String(s.page).padStart(2,'0')}`;
const none={style:BorderStyle.NONE,size:0,color:'FFFFFF'}, line={style:BorderStyle.SINGLE,size:4,color:LINE};
const label=t=>P([R(t,{bold:true,size:19,color:BLUE})],{spacing:{before:200,after:70},keepNext:true,border:{bottom:{style:BorderStyle.SINGLE,size:4,color:LINE,space:3}}});
const L1={spacing:{before:30,after:30},numbering:{reference:'body',level:0}}, L2={spacing:{before:0,after:20},numbering:{reference:'body',level:1}};
let inst=0;
function table(rows){
  const n=Math.max(...rows.map(r=>r.length)), len=Array.from({length:n},(_,i)=>Math.min(34,Math.max(7,...rows.map(r=>[...(r[i]||'')].reduce((a,c)=>a+(c.charCodeAt(0)>255?1.7:1),0)))));
  const sum=len.reduce((a,b)=>a+b), w=len.map(l=>Math.floor(W*l/sum)); w[0]+=W-w.reduce((a,b)=>a+b);
  return new Table({width:{size:W,type:WidthType.DXA},columnWidths:w,borders:{top:line,bottom:line,left:none,right:none,insideHorizontal:line,insideVertical:none},
    rows:rows.map((r,k)=>new TableRow({cantSplit:true,tableHeader:k===0,children:w.map((x,i)=>new TableCell({width:{size:x,type:WidthType.DXA},verticalAlign:VerticalAlign.CENTER,
      shading:k?undefined:{type:ShadingType.CLEAR,fill:SOFT,color:'auto'},margins:{top:45,bottom:45,left:90,right:70},children:[P([R(r[i]||'',{size:19,bold:k===0||i===0,color:k===0?MUTED:INK})])]}))}))});
}
function block(b){
  if(b.t==='table') return [table(b.rows),P('',{spacing:{before:0,after:40},children:[]})];
  if(b.t==='h') return [P([R(b.text,{bold:true})],{spacing:{before:90,after:20},keepNext:true})];
  if(b.t==='p') return [P(b.text,L1)];
  if(b.t==='quote') return [P([R(b.text,{bold:true})],{spacing:{before:60,after:80},indent:{left:200},border:{left:{style:BorderStyle.SINGLE,size:18,color:BLUE,space:8}}})];
  if(b.t==='fig') return [P([R('그림 속 글: ',{bold:true,color:MUTED}),R(b.texts.join(' · '))],L1)];
  if(b.t==='code') return b.lines.map((l,i)=>P([new TextRun({text:l||' ',font:mono,size:16})],{spacing:{before:i?0:60,after:i===b.lines.length-1?80:0,line:250},indent:{left:120,right:120},shading:{type:ShadingType.CLEAR,fill:SOFT,color:'auto'}}));
  if(b.t==='list') return b.items.flatMap((it,i)=>[P([R((b.kind==='check'?'☐ ':b.kind==='num'&&!/^\d+\./.test(it[0])?`${i+1}. `:'')+it[0],{bold:it.length>1})],b.kind==='dot'?L1:{spacing:L1.spacing,indent:{left:300,hanging:220}}),...it.slice(1).map(x=>P(x,L2))]);
  if(b.t==='cards') return b.items.flatMap((c,i)=>{ const head=[...(c.tag?[R(c.tag+'  ',{bold:true,color:BLUE})]:[]),R(c.title,{bold:true})];
    if(c.rest.length===1&&[...(c.title+c.rest[0])].length<46) return [P([...head,R('  '+c.rest[0],{color:MUTED})],L1)];
    if(c.rest.length===2&&[...(c.title+c.rest[0])].length<40) return [P([...head,R('  '+c.rest[0],{color:MUTED})],L1),P(c.rest[1],L2)];
    return [P(head,L1),...c.rest.map(x=>P(x,L2))]; });
  return [];
}
const size=s=>s.body.reduce((a,b)=>a+(b.t==='table'?b.rows.length*(Math.max(...b.rows.map(r=>Math.max(...r.map(x=>x.length))))>20?1.9:1.35):b.t==='code'?b.lines.length*.8+.5:b.t==='cards'?b.items.reduce((q,c)=>q+(c.rest.length===1&&(c.title+c.rest[0]).length<46?1:1+c.rest.length),0):b.t==='list'?b.items.reduce((q,c)=>q+c.length,0):1.2),0)
  +s.narration.reduce((a,x)=>a+Math.ceil(x.length/45)*1.02+.12,0)+(s.cite?1.5:0);
const body=[];
const first=chs[0], many=chs.length>1, ep=first.episode.split(' ')[0];
body.push(P([R('숙명여대 2026 겨울 계절학기',{bold:true,color:BLUE,size:22})],{spacing:{before:1800,after:160}}),
  P([R(first.course,{bold:true,size:52})],{spacing:{after:120}}),
  P([R(many?`${ep} 강의 대본 · 장 ${chs[0].ch}–${chs.at(-1).ch}`:`${first.episode} 강의 대본`,{bold:true,size:32})],{spacing:{after:120}}),
  P([R(many?first.video:first.topic,{size:26,color:MUTED})],{spacing:{after:700}}),
  P([R('강사 차성재',{size:22})],{spacing:{after:500}}),
  label('이 문서를 읽는 방법'));
for(const x of ['장표 한 장을 한 묶음으로 정리. 번호 2-07은 장 2의 7번째 장표','순서: 장표 이미지 → 장표 내용 → 스크립트 → 출처','스크립트의 번호는 영상 자막의 문장 순서','장표 제목 오른쪽 시각은 영상에서 그 장표가 시작하는 시각','사례의 인물과 수치는 교육용 가정. 시연 출력은 모의 제공자의 결과이며 모델 품질의 증거가 아님']) body.push(P(x,L1));
// 목차
body.push(P([R('목차',{bold:true,size:34})],{pageBreakBefore:true,spacing:{after:160}}));
for(const c of chs){
  body.push(P([R(`장 ${c.ch}  ${c.topic}`,{bold:true,size:24,color:BLUE})],{spacing:{before:260,after:80},keepNext:true}));
  let sec='';
  for(const s of c.slides){
    if(s.section!==sec){ sec=s.section; body.push(P([R(sec,{bold:true,size:20})],{spacing:{before:100,after:20},keepNext:true})); }
    body.push(new Paragraph({spacing:{before:0,after:6},indent:{left:240},tabStops:[{type:TabStopType.RIGHT,position:W-900},{type:TabStopType.RIGHT,position:W}],
      children:[new InternalHyperlink({anchor:`s${id(c,s).replace('-','_')}`,children:[R(`${id(c,s)}  `,{size:18,color:MUTED}),R(s.title,{size:19}),R(`\t${clock(s.time)}\t${PG[id(c,s)]||''}`,{size:18,color:MUTED})]})]}));
  }
}
for(const c of chs){
  let sec='';
  c.slides.forEach((s,i)=>{
    const newSec=s.section!==sec; sec=s.section; let brk=true;
    if(i===0&&many){ body.push(P([R(`장 ${c.ch}  ${c.topic}`,{bold:true,size:34,color:INK})],{heading:HeadingLevel.HEADING_1,pageBreakBefore:true,spacing:{after:120}})); brk=false; }
    if(newSec){ body.push(P([R(`${c.ch}장 · ${s.section}`,{bold:true,size:22,color:BLUE})],{heading:HeadingLevel.HEADING_2,pageBreakBefore:brk,spacing:{before:0,after:80}})); brk=false; }
    body.push(new Paragraph({heading:HeadingLevel.HEADING_3,pageBreakBefore:brk,spacing:{before:0,after:30},tabStops:[{type:TabStopType.RIGHT,position:W}],
      children:[new Bookmark({id:`s${id(c,s).replace('-','_')}`,children:[R(`${id(c,s)}  `,{bold:true,size:26,color:MUTED}),R(s.title,{bold:true,size:26})]}),...(s.time==null?[]:[R(`\t${clock(s.time)}`,{size:19,color:MUTED,bold:false})])]}));
    body.push(P([R(s.sub,{color:MUTED,size:20})],{spacing:{after:100},keepNext:true}));
    const lines=size(s), avail=(i===0||newSec)?39:41, w=Math.max(330,Math.min(655,Math.round((avail-lines)*20.5*16/9)))*(CUT[id(c,s)]||1);
    body.push(P([new ImageRun({type:'jpg',data:fs.readFileSync(s.image),transformation:{width:Math.round(w),height:Math.round(w*9/16)},altText:{name:id(c,s),title:s.title,description:`장표 ${id(c,s)}: ${s.title}`}})],{spacing:{after:60,line:240}}));
    body.push(label('장표 내용'));
    s.body.forEach(b=>body.push(...block(b)));
    if(s.rail[1]) body.push(P([R(s.rail[0]+'  ',{bold:true,color:BLUE}),R(s.rail[1])],{spacing:{before:50,after:30}}));
    body.push(label('스크립트'));
    inst++; s.narration.forEach(x=>body.push(P(x,{spacing:{before:0,after:44},numbering:{reference:'script',level:0,instance:inst}})));
    if(s.cite) body.push(P([R('출처  ',{bold:true,size:17,color:BLUE}),R(s.cite,{size:17,color:MUTED})],{spacing:{before:110}}));
  });
}
const h=(size)=>({run:{font,size,bold:true,color:INK},paragraph:{spacing:{before:0,after:80},keepNext:true}});
const doc=new D.Document({creator:'차성재',title:many?ep+' 강의 대본':`${first.episode} 강의 대본`,styles:{default:{document:{run:{font,size:20,color:INK},paragraph:{spacing:{line:+(process.env.LINE||252)}}},heading1:h(34),heading2:h(22),heading3:h(26)}},
  numbering:{config:[{reference:'body',levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:300,hanging:220}}}},{level:1,format:LevelFormat.BULLET,text:'–',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:640,hanging:220}},run:{color:MUTED}}}]},
    {reference:'script',levels:[{level:0,format:LevelFormat.DECIMAL,text:'%1',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:420,hanging:420}},run:{color:'8A97AB',size:17}}}]}]},
  sections:[{properties:{titlePage:true,page:{size:{width:11906,height:16838},margin:{top:1000,bottom:960,left:1020,right:1020,header:480,footer:440}}},
    headers:{first:new Header({children:[P('',{children:[]})]}),default:new Header({children:[P([R(`${first.course} · ${many?ep+' 강의 대본':first.episode+' 강의 대본'}`,{size:16,color:MUTED})])]})},
    footers:{first:new Footer({children:[P('',{children:[]})]}),default:new Footer({children:[new Paragraph({alignment:AlignmentType.RIGHT,children:[new TextRun({font,size:17,color:MUTED,children:[PageNumber.CURRENT,' / ',PageNumber.TOTAL_PAGES]})]})]})},children:body}]});
D.Packer.toBuffer(doc).then(b=>fs.writeFileSync(OUT,b));
