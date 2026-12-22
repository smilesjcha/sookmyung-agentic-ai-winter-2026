"""흐르는 도식. 구성도의 화살표를 따라 점이 움직이고, 도착한 상자가 잠깐 빛납니다.

원고는 그대로 둡니다. svg.jag 안의 화살표·선과 .chain의 화살표를 찾아 움직이는 요소를 얹습니다.
화면 캡처(build_stage.py)는 flowTick(장표, 초)를 프레임마다 부르고, 웹에서는 requestAnimationFrame으로 부릅니다.
"""

FLOW_CSS = """
svg.jag{overflow:visible}
.fl-dash{stroke:#3b7bff;stroke-width:3;stroke-dasharray:10 14;stroke-linecap:round;fill:none;opacity:.85}
.fl-pk{fill:#3b7bff;stroke:#fff;stroke-width:2.5}
.fl-halo{fill:#3b7bff}
.fl-glow{fill:none;stroke:#3b7bff;stroke-width:5;pointer-events:none}
.arr .fl-dot{position:absolute;top:50%;left:0;width:38px;height:11px;margin-top:-5.5px;border-radius:5px;opacity:0;
background:linear-gradient(90deg,rgba(59,123,255,0),#3b7bff 70%,#8db2ff)}
.chain .node{box-shadow:0 0 0 calc(var(--g,0)*7px) rgba(59,123,255,calc(var(--g,0)*.38))}
"""

FLOW_JS = """
const FLV=300, NS='http://www.w3.org/2000/svg';
function flowInit(){
  document.querySelectorAll('.slide').forEach(sl=>{
    const F={seg:[],glow:new Map(),chains:[]}; sl._flow=F;
    sl.querySelectorAll('svg.jag').forEach(svg=>{
      const rects=[...svg.querySelectorAll('rect')].map(r=>({r,x:+r.getAttribute('x'),y:+r.getAttribute('y'),w:+r.getAttribute('width'),h:+r.getAttribute('height')}));
      [...svg.querySelectorAll('path,line')].forEach(e=>{
        let a;
        if(e.tagName==='line') a=['x1','y1','x2','y2'].map(k=>+e.getAttribute(k));
        else{const m=/^M\\s*([-\\d.]+)[ ,]+([-\\d.]+)\\s*L\\s*([-\\d.]+)[ ,]+([-\\d.]+)\\s*M/.exec(e.getAttribute('d')||''); if(!m) return; a=m.slice(1).map(Number);}
        const [x1,y1,x2,y2]=a, g=e.parentNode;
        const mk=(p,t,at)=>{const o=document.createElementNS(NS,t);for(const k in at)o.setAttribute(k,at[k]);p.appendChild(o);return o;};
        const dash=mk(g,'line',{x1,y1,x2,y2,class:'fl-dash'});
        const halo=mk(g,'circle',{cx:x1,cy:y1,r:21,class:'fl-halo',opacity:0}), pk=mk(g,'circle',{cx:x1,cy:y1,r:9.5,class:'fl-pk',opacity:0});
        const hit=rects.filter(q=>x2>=q.x-8&&x2<=q.x+q.w+8&&y2>=q.y-8&&y2<=q.y+q.h+8&&!(x1>q.x+8&&x1<q.x+q.w-8&&y1>q.y+8&&y1<q.y+q.h-8)).sort((p,q)=>p.w*p.h-q.w*q.h)[0];
        let gl=null;
        if(hit){ gl=F.glow.get(hit.r);
          if(!gl){gl={e:mk(hit.r.parentNode,'rect',{x:hit.x-5,y:hit.y-5,width:hit.w+10,height:hit.h+10,rx:11,class:'fl-glow',opacity:0}),v:0};F.glow.set(hit.r,gl);}}
        const L=Math.hypot(x2-x1,y2-y1), tt=Math.max(.55,L/FLV);
        F.seg.push({g,dash,halo,pk,a,tt,C:tt+1.0,ph:F.seg.length*.43,gl});
      });
    });
    sl.querySelectorAll('.chain').forEach(c=>{
      const arrs=[...c.querySelectorAll(':scope>.arr')].map(a=>{const d=document.createElement('b');d.className='fl-dot';a.appendChild(d);
        let n=a.nextElementSibling; return {a,d,n};});
      if(arrs.length) F.chains.push(arrs);
    });
  });
}
function flowFrom(i){
  const sl=document.querySelectorAll('.slide')[i], F=sl._flow; if(!F||(!F.seg.length&&!F.chains.length)) return -1;
  const st=e=>{const o=e.closest('[data-on],[data-from]'); return o?+(o.dataset.on??o.dataset.from):0;};
  return Math.min(...F.seg.map(s=>st(s.g)),...F.chains.flat().map(c=>st(c.a)));
}
function flowTick(sl,t){
  const F=sl._flow; if(!F) return;
  F.glow.forEach(g=>g.v=0);
  for(const s of F.seg){
    const vis=+getComputedStyle(s.g).opacity, [x1,y1,x2,y2]=s.a;
    s.dash.style.strokeDashoffset=(-(t*72)%24).toFixed(2);
    const tc=(((t-s.ph)%s.C)+s.C)%s.C; let o=0,u=0;
    if(t>=s.ph&&tc<s.tt){u=tc/s.tt; o=Math.min(1,u/.12,(1-u)/.06);}
    else if(t>=s.ph&&s.gl) s.gl.v=Math.max(s.gl.v,vis*Math.max(0,1-(tc-s.tt)/.7));
    const e=u*u*(3-2*u)*.5+u*.5, x=(x1+(x2-x1)*e).toFixed(1), y=(y1+(y2-y1)*e).toFixed(1);
    s.pk.setAttribute('cx',x);s.pk.setAttribute('cy',y);s.pk.setAttribute('opacity',o.toFixed(2));
    s.halo.setAttribute('cx',x);s.halo.setAttribute('cy',y);s.halo.setAttribute('opacity',(o*.26).toFixed(2));
  }
  F.glow.forEach(g=>g.e.setAttribute('opacity',g.v.toFixed(2)));
  for(const arrs of F.chains){
    const on=arrs.filter(c=>+getComputedStyle(c.a).opacity>.5), C=on.length*.95+1.1, tc=t%C;
    arrs.forEach(c=>{c.d.style.opacity=0; if(c.n) c.n.style.setProperty('--g',0);});
    on.forEach((c,k)=>{
      const lt=tc-k*.95;
      if(lt>=0&&lt<.6){const u=lt/.6, w=c.a.clientWidth; c.d.style.opacity=Math.min(1,u/.15,(1-u)/.1).toFixed(2);
        c.d.style.transform=`translateX(${(-6+u*(w-22)).toFixed(1)}px)`;}
      else if(lt>=.6&&c.n) c.n.style.setProperty('--g',Math.max(0,1-(lt-.6)/.8).toFixed(2));
    });
  }
}
flowInit();
"""
