"""채색한 실제 사진 + 립싱크 모델 출력으로 발표자 프레임을 만듭니다.

- 입: lipsync.py가 만든 프레임별 얼굴(build/avatar2/lips.npy)의 입 주변만 원본 위에 합성
- 쉬는 구간에서는 원본의 다문 입으로 돌아가고, 상체는 아주 느리게 흔들립니다
- 눈 깜빡임은 넣지 않습니다(사진 변형 방식이 어색해 제외)
"""
from pathlib import Path
import wave

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
AV = HERE / 'build/avatar2'
CROP = (0, 290, 1273, 1260)              # colorize.py의 WIDE: 어깨까지 보이는 영역
FACE = (204 + 236, 210, 619 + 236, 675)  # lipsync.py의 얼굴 상자를 이 영역 좌표로 옮긴 값
OUT_W = 280                              # 발표자 폭(장표 우측 열 372px 안에 작게)
OUT_H = round(OUT_W * (CROP[3] - CROP[1]) / (CROP[2] - CROP[0]))
RAIL_W = 372
K = 2 * OUT_W / (CROP[2] - CROP[0])      # 크롭 → 작업 해상도(출력의 2배)
FPS = 50                                 # 입 모양을 부드럽게 하려고 초당 50프레임
SMOOTH = (.1, .2, .4, .2, .1)            # 앞뒤 프레임을 섞는 비율


def speech_gate(wav_path, frames):
    """말하는 구간은 1, 쉬는 구간은 0에 가까운 값. 쉬는 동안 입이 떨리지 않게 합니다."""
    if wav_path is None:
        return np.ones(frames, np.float32)
    with wave.open(str(wav_path)) as f:
        rate = f.getframerate()
        pcm = np.frombuffer(f.readframes(f.getnframes()), dtype='<i2').astype(np.float32) / 32768
    win = int(rate * .05)
    c = ((np.arange(frames) + .5) * rate / FPS).astype(int)
    e = np.array([np.sqrt(np.mean(pcm[max(0, a - win // 2): a + win // 2] ** 2) + 1e-9) for a in c])
    e = e / np.percentile(e[e > .01], 90)
    g = np.clip((e - .05) / .12, 0, 1)
    g = np.maximum(g, np.roll(g, -3))                 # 소리보다 입이 조금 먼저 열립니다
    return np.convolve(g, np.ones(7) / 7, mode='same').astype(np.float32)


def _rows(img, ys):
    ys = np.clip(ys, 0, img.shape[0] - 1.001)
    y0 = ys.astype(np.int32); f = (ys - y0)[..., None]
    cols = np.broadcast_to(np.arange(img.shape[1]), ys.shape)
    return img[y0, cols] * (1 - f) + img[y0 + 1, cols] * f


def frames(wav_path, total_frames):
    src = Image.open(HERE / 'assets/presenter-wide.png').convert('RGBA')
    W2, H2 = OUT_W * 2, OUT_H * 2
    work = src.resize((W2, H2), Image.LANCZOS)
    base = np.asarray(work.convert('RGB'), dtype=np.float32)
    alpha = np.asarray(work.getchannel('A'))
    fx1, fy1, fx2, fy2 = [round(v * K) for v in FACE]
    fw, fh = fx2 - fx1, fy2 - fy1
    # 입술과 그 둘레만 합성합니다. 턱선과 볼은 원본을 그대로 둡니다.
    yy, xx = np.mgrid[0:fh, 0:fw].astype(np.float32)
    d = ((xx / fw - .5) / .30) ** 2 + ((yy / fh - .715) / .21) ** 2
    blend = np.clip((1.0 - d) / .6, 0, 1)[..., None]
    face0 = base[fy1:fy2, fx1:fx2]
    ref96 = np.asarray(Image.fromarray(face0.astype(np.uint8)).resize((96, 96), Image.LANCZOS), dtype=np.float32)
    from content import LIPS
    lips = np.load(LIPS, mmap_mode='r')
    gate = speech_gate(wav_path, total_frames)
    rgba = np.dstack([base.astype(np.uint8), alpha])
    n = len(lips) - 1
    for i in range(total_frames):
        f = rgba.copy()
        pred = sum(w * lips[min(max(i + k - 2, 0), n)].astype(np.float32) for k, w in enumerate(SMOOTH))
        # 모델 출력의 색을 원본 윗얼굴에 맞추고, 쉬는 구간에서는 원본의 다문 입으로 돌아갑니다.
        pred *= ref96[8:44].mean((0, 1)) / np.maximum(pred[8:44].mean((0, 1)), 1)
        pred = ref96 + (pred - ref96) * (.92 * gate[i])
        up = np.asarray(Image.fromarray(np.clip(pred, 0, 255).astype(np.uint8)).resize((fw, fh), Image.BICUBIC),
                        dtype=np.float32)
        f[fy1:fy2, fx1:fx2, :3] = np.clip(face0 * (1 - blend) + up * blend, 0, 255)
        sec = i / FPS
        ang = np.deg2rad(.3 * np.sin(2 * np.pi * sec / 7.3) + .15 * np.sin(2 * np.pi * sec / 3.1 + 1))
        px, py = W2 * .5, H2 * 1.0
        c, s = np.cos(ang), np.sin(ang)
        coef = (c, s, px - c * px - s * py, -s, c, py + s * px - c * py)
        yield np.asarray(Image.fromarray(f).transform((W2, H2), Image.AFFINE, coef, resample=Image.BICUBIC).reduce(2))

if __name__ == '__main__':
    import sys
    picks = [int(a) for a in sys.argv[1:]] or [0, 52]
    got = {}
    for n, fr in enumerate(frames(HERE / 'build/narration.wav', max(picks) + 1)):
        if n in picks:
            got[n] = fr
    for name, bg in (('light', (233, 238, 246)), ('dark', (18, 30, 48))):
        row = []
        for n in picks:
            a = got[n][..., 3:] / 255
            row.append((got[n][..., :3] * a + np.array(bg) * (1 - a)).astype(np.uint8))
        Image.fromarray(np.hstack(row)).save(AV / f'frames-{name}.jpg', quality=92)
    print(OUT_W, OUT_H)
