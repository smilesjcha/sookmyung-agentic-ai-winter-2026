"""합성 음성을 자동 전사해 원고와 대조합니다(문장 단위 유사도)."""
import json, re, sys, wave
from difflib import SequenceMatcher
from pathlib import Path
import numpy as np
import mlx_whisper
from content import BUILD, SPOKEN

B = BUILD
MODEL = sys.argv[1]
norm = lambda t: re.sub(r'[^0-9a-z가-힣]', '', t.lower())
def said(t):
    for a, b in SPOKEN: t = t.replace(a, b)
    return t
low = []
for p in json.loads((B / 'audio/manifest.json').read_text()):
    with wave.open(str(B / f"audio/{p['page']:02}.wav")) as f:
        pcm = np.frombuffer(f.readframes(f.getnframes()), dtype='<i2').astype(np.float32) / 32768
    idx = (np.arange(int(len(pcm) * 16000 / 24000)) * 1.5).astype(int)
    for n, c in enumerate(p['cues'], 1):
        seg = pcm[int((c['start'] - .1) * 24000):int((c['end'] + .15) * 24000)]
        seg = np.interp(np.arange(0, len(seg), 1.5), np.arange(len(seg)), seg).astype(np.float32)
        got = mlx_whisper.transcribe(seg, path_or_hf_repo=MODEL, language='ko')['text'].strip()
        r = max(SequenceMatcher(None, norm(got), norm(x)).ratio() for x in (c['text'], said(c['text'])))
        if r < .85: low.append((p['page'], n, round(r, 2), c['text'], got))
for x in low: print(*x, sep=' | ')
print('낮은 유사도', len(low))
