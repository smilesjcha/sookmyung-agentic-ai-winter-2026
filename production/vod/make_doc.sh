#!/bin/zsh
# ./make_doc.sh <이름> <장 번호...> : output/<이름>.docx 와 .pdf. 쪽수는 한 번 만든 뒤 재서 목차에 다시 넣습니다
set -e
N=$1; shift; S=(); for c in $@; do [ ${EP:-1} != 1 ] && { S+=(build_v0${EP}_ch$c/doc/doc.json); continue; }; [ $c = 1 ] && S+=(build/doc/doc.json) || S+=(build_ch$c/doc/doc.json); done
T=$(mktemp -d); rm -f $T/p.json
export CUT=$T/cut.json
for i in {1..12}; do
  [ -f $T/p.json ] && export PAGES=$T/p.json
  FONT="Noto Sans CJK KR" LINE=232 node docgen/doc.js $T/$N.docx $S
  soffice -env:UserInstallation=file://$T/lo --headless --convert-to pdf --outdir $T $T/$N.docx >/dev/null 2>&1
  python3 - $T/$N.pdf $T/p.json $S <<'P'
import json,re,subprocess,sys
pages=subprocess.run(['pdftotext','-layout',sys.argv[1],'-'],capture_output=True,text=True).stdout.split('\f')
ids=[f"{d['ch']}-{s['page']:02}" for f in sys.argv[3:] for d in [json.load(open(f))] for s in d['slides']]
where={}
for k,p in enumerate(pages,1):
    if '스크립트' not in p and '장표 내용' not in p: continue
    for m in re.finditer(r'^\s*(\d-\d\d)  ?\S',p,re.M):
        where.setdefault(m[1],k)
import os
old=json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else None
json.dump(where,open(sys.argv[2],'w'))
v=[where.get(i) for i in ids]
over=[ids[n] for n in range(len(v)-1) if v[n] and v[n+1] and v[n+1]-v[n]>1]+([ids[-1]] if v[-1]!=len(pages)-1 else [])
cut=json.load(open(os.environ['CUT'])) if os.path.exists(os.environ['CUT']) else {}
for i in over: cut[i]=round(cut.get(i,1)*.88,3)
json.dump(cut,open(os.environ['CUT'],'w'))
if not over and old==where: open(os.environ['CUT']+'.ok','w').close()
print(len(pages)-1,'쪽, 못 찾은 장표',[i for i in ids if i not in where],'두 쪽 이상',over)
P
  [ -f $T/cut.json.ok ] && break
done
node docgen/doc.js output/$N.docx $S; zip -qd output/$N.docx '*/' >/dev/null 2>&1 || true
cp $T/$N.pdf output/$N.pdf; ls -la output/$N.*; rm -rf $T
