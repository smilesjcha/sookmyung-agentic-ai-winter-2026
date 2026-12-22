"""장표별 내레이션을 로컬 Qwen3-TTS(mlx-audio)로 합성하고 자막 시간을 기록합니다.

아주대 LLMOps 14주차 scripts/build_week14_audio.py와 같은 방식입니다.
기준 음성과 일치 원고는 저장소 밖의 로컬 입력입니다.
"""
import argparse
from hashlib import sha256
import json
import re
from pathlib import Path
import wave

import mlx.core as mx
from mlx_audio.tts.utils import load_model
import numpy as np

from content import BUILD, SPOKEN, slides

HERE = Path(__file__).resolve().parent
OUT = BUILD / 'audio'
RATE = 24000
GAP = .28          # 문장 사이
LEAD, TAIL = .5, .7  # 장표 전환 앞뒤 여유


DIGIT = '영일이삼사오육칠팔구'


def sino(n):
    """정수를 한자어 수로 읽습니다. 14 → 십사, 2015 → 이천십오."""
    if n == 0:
        return '영'
    out = ''
    for unit, name in ((1000, '천'), (100, '백'), (10, '십'), (1, '')):
        d, n = divmod(n, unit)
        if d:
            out += ('' if d == 1 and unit > 1 else DIGIT[d]) + name
    return out


def number(m):
    whole, _, frac = m.group(1).partition('.')
    said = sino(int(whole)) + (' 점 ' + ''.join(DIGIT[int(c)] for c in frac) if frac else '')
    return said + {'%': ' 퍼센트', '%p': ' 퍼센트포인트'}.get(m.group(2), ' ' + m.group(2) if m.group(2) else '')


def speakable(text):
    for shown, said in SPOKEN:
        text = text.replace(shown, said)
    # SPOKEN에 없는 숫자는 한자어로 읽습니다. 고유어로 읽을 수(열 건 등)는 SPOKEN에 적습니다.
    return re.sub(r'(\d+(?:\.\d+)?)(%p|%)?', number, text)


def key(text):
    return sha256(text.encode()).hexdigest()[:14]


def pcm_for(item):
    audio = np.asarray(item.audio).reshape(-1)
    if item.sample_rate != RATE or item.token_count >= 256 or not 1.0 <= len(audio) / RATE <= 21:
        return None
    if not np.isfinite(audio).all() or np.sqrt(np.mean(audio ** 2)) <= 0.003:
        return None
    return (audio.clip(-1, 1) * 32767).astype('<i2')


def write_page(page, cache):
    parts = [np.zeros(round(RATE * LEAD), dtype='<i2')]
    at = LEAD
    cues = []
    for idx, line in enumerate(page['narration'], 1):
        data = np.load(cache / f'{key(speakable(line))}.npy', allow_pickle=False)
        cues.append({'start': round(at, 3), 'end': round(at + len(data) / RATE, 3), 'text': line})
        last = idx == len(page['narration'])
        pause = np.zeros(round(RATE * (TAIL if last else GAP)), dtype='<i2')
        parts += [data, pause]
        at += (len(data) + len(pause)) / RATE
    with wave.open(str(OUT / f"{page['page']:02}.wav"), 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(RATE)
        f.writeframes(np.concatenate(parts).tobytes())
    return {'page': page['page'], 'seconds': round(at, 3), 'cues': cues}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--reference', required=True, type=Path)
    ap.add_argument('--transcript', required=True, type=Path)
    ap.add_argument('--model', required=True)
    ap.add_argument('--batch', type=int, default=8)
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    ref = args.transcript.read_text().strip()
    # 문장 내용으로 캐시를 찾습니다. 장표 순서가 바뀌어도 다시 합성하지 않습니다.
    items = list(dict.fromkeys((key(speakable(line)), speakable(line)) for s in slides for line in s['narration']))
    sig = sha256(args.reference.read_bytes())
    sig.update(json.dumps([args.model, ref], ensure_ascii=False).encode())
    cache = HERE / 'build/cues' / sig.hexdigest()[:16]
    cache.mkdir(parents=True, exist_ok=True)
    # 문장이 바뀐 구간만 다시 합성합니다.
    texts = cache / 'texts.json'
    known = json.loads(texts.read_text()) if texts.exists() else {}
    pending = [(n, t) for n, t in items if known.get(n) != t or not (cache / f'{n}.npy').exists()]
    pending.sort(key=lambda p: len(p[1]))
    model = load_model(args.model) if pending else None
    for at in range(0, len(pending), args.batch):
        batch = pending[at:at + args.batch]
        mx.random.seed(100 + at)
        outputs = model.batch_generate([t for _, t in batch], lang_code='korean', ref_audio=str(args.reference),
                                       ref_text=ref, temperature=.65, max_tokens=256)
        done = set()
        for item in outputs:
            name = batch[item.sequence_idx][0]
            pcm = pcm_for(item)
            if pcm is not None:
                np.save(cache / f'{name}.npy', pcm); done.add(name)
        for name, line in batch:
            if name in done:
                continue
            for temp in (.55, .75, .6):
                item = next(model.generate(line, lang_code='korean', ref_audio=str(args.reference), ref_text=ref,
                                           temperature=temp, max_tokens=256))
                pcm = pcm_for(item)
                if pcm is not None:
                    np.save(cache / f'{name}.npy', pcm); break
            else:
                raise RuntimeError(f'합성 실패: {name} {line}')
        for name, line in batch:
            known[name] = line
        texts.write_text(json.dumps(known, ensure_ascii=False, indent=1))
        print(f'{at + len(batch)}/{len(pending)} 문장', flush=True)
    manifest = [write_page(s, cache) for s in slides]
    (OUT / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    print(f'{len(manifest)}장, {sum(p["seconds"] for p in manifest) / 60:.1f}분')


if __name__ == '__main__':
    main()
