"""워크북, 진행안, 카드가 함께 쓰는 인쇄용 모양"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
CSS = '''
@font-face{font-family:Lecture;src:url(PretendardVariable.woff2) format('woff2');font-weight:100 900}
:root{--accent:#1747b9;--ink:#101c2e;--muted:#536278;--line:#b9c4d4;--soft:#eef2f8}
*{box-sizing:border-box}body{font:400 10pt/1.55 Lecture,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;color:var(--ink);margin:0 auto;max-width:190mm;padding:12mm 6mm;word-break:keep-all;overflow-wrap:anywhere}
h1{font-size:25pt;line-height:1.25;letter-spacing:-.03em;margin:0 0 3mm}h2{font-size:17pt;line-height:1.3;letter-spacing:-.025em;margin:0 0 2mm;padding-top:2mm}h3{font-size:12pt;margin:5mm 0 1.5mm;break-after:avoid}
p{margin:0 0 2.2mm}ul,ol{margin:0 0 3mm;padding-left:5.2mm}li{margin:.6mm 0}.q{font-size:13pt;font-weight:700;color:var(--accent);margin:0 0 3mm;line-height:1.45}.when{color:var(--muted);font-weight:600;margin:0 0 1mm}
table{width:100%;border-collapse:collapse;margin:1.5mm 0 4mm;font-size:9.6pt}th{text-align:left;background:var(--soft);font-weight:700}th,td{border:1px solid var(--line);padding:1.7mm 2.2mm;vertical-align:top}tr{break-inside:avoid}
code{font:500 .92em ui-monospace,Menlo,Consolas,monospace;background:var(--soft);padding:.2mm 1mm;border-radius:2px}pre{font:500 9pt/1.6 ui-monospace,Menlo,Consolas,monospace;background:var(--soft);padding:3mm 4mm;white-space:pre-wrap;margin:1.5mm 0 3.5mm;break-inside:avoid}pre code{padding:0}
.write{border:1px solid var(--line);margin:1.5mm 0 3.5mm;padding:1.5mm 2.5mm;color:var(--muted);font-size:9pt;break-inside:avoid}.check{list-style:none;padding:0}.check li{padding-left:6.5mm;position:relative;margin:1.2mm 0}.check li::before{content:'';position:absolute;left:0;top:1.1mm;width:3.6mm;height:3.6mm;border:1.2px solid var(--ink)}
section{break-before:page}section.same{break-before:auto;margin-top:8mm}.small{font-size:9pt;color:var(--muted)}
@page{size:A4;margin:11mm 12mm}@media print{body{max-width:none;padding:0 1px;-webkit-print-color-adjust:exact;print-color-adjust:exact}}@media screen{section{margin-top:16mm}body{font-size:12pt}}
'''


def ul(*items, cls=''): return f'<ul class="{cls}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def ol(*items): return '<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'
def check(*items): return ul(*items, cls='check')
def pre(text): return f'<pre>{text.strip()}</pre>'
def write(label, mm): return f'<div class="write" style="height:{mm}mm">{label}</div>'
def table(head, *body, widths=None, height=None):
    cols = '<colgroup>' + ''.join(f'<col style="width:{w}%">' for w in widths) + '</colgroup>' if widths else ''
    style = f' style="height:{height}mm"' if height else ''
    return f'<table>{cols}<tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>' + ''.join(f'<tr{style}>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in body) + '</table>'
def section(title, *body, when='', q='', same=False):
    return f'<section class="{"same" if same else ""}">' + (f'<p class="when">{when}</p>' if when else '') + f'<h2>{title}</h2>' + (f'<p class="q">{q}</p>' if q else '') + ''.join(body) + '</section>'
def save(name, title, body, extra=''):
    (OUT / f'{name}.html').write_text(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}{extra}</style></head><body>{body}</body></html>', encoding='utf-8')
