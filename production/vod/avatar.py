"""사진 한 장으로 말하는 발표자 프레임을 만듭니다(모델 없이 음성 크기에 맞춰 입을 여닫는 방식).

- 인물 마스크·입·눈 위치: face_probe.swift (macOS Vision)
- 입: 입술선 아래를 음성 크기만큼 내려 벌어진 틈을 구강 색으로 채움
- 눈: 3~6초마다 깜빡임, 상체: 느린 좌우 흔들림
"""
import json
from pathlib import Path
import wave

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
AV = HERE / 'build/avatar'
PHOTO = Path('/Users/sungjae-cha/sungjae-cha/how-to-work-better/lectures/20261013-samcheok-ai-docs/assets/profile_photo.jpg')
X0, Y0, X1, Y1 = 440, 40, 759, 427      # 사진에서 쓰는 영역
S = 4                                    # 워핑용 확대 배율
OUT_W = 372                              # 장표 우측 열 폭
OUT_H = round(OUT_W * (Y1 - Y0) / (X1 - X0))
FPS = 25
LEVELS = 20
MAX_GAP = 6.5                            # 입이 가장 크게 열릴 때의 틈(원본 px)


def _load():
    lm = json.loads((AV / 'landmarks.json').read_text())
    rgb = Image.open(PHOTO).convert('RGB').crop((X0, Y0, X1, Y1))
    mask = Image.open(AV / 'mask.png').convert('L').crop((X0, Y0, X1, Y1))
    size = ((X1 - X0) * S, (Y1 - Y0) * S)
    big = np.asarray(rgb.resize(size, Image.LANCZOS), dtype=np.float32)
    m = mask.resize(size, Image.BICUBIC).filter(ImageFilter.MinFilter(2 * S + 1)).filter(ImageFilter.GaussianBlur(S * .9))
    to = lambda pts: (np.array(pts) - [X0, Y0]) * S
    return big, np.asarray(m, dtype=np.float32) / 255, {k: to(v) for k, v in lm.items() if isinstance(v, list) and k != 'box'}


def _sample_rows(img, ys):
    """열마다 세로 위치 ys(H×W)에서 선형 보간으로 색을 가져옵니다."""
    h = img.shape[0]
    ys = np.clip(ys, 0, h - 1.001)
    y0 = ys.astype(np.int32); f = (ys - y0)[..., None]
    cols = np.broadcast_to(np.arange(img.shape[1]), ys.shape)
    return img[y0, cols] * (1 - f) + img[y0 + 1, cols] * f


def mouth_levels(big, lm):
    inner, outer, contour = lm['innerLips'], lm['outerLips'], lm['faceContour']
    xl, xr = outer[:, 0].min() + 1.5 * S, outer[:, 0].max() - .5 * S
    xc, half = (xl + xr) / 2, (xr - xl) / 2
    line_pts = sorted([(xl, outer[np.argmin(outer[:, 0]), 1]), (xr, outer[np.argmax(outer[:, 0]), 1])]
                      + [(x, y) for x, y in inner[:3]])
    chin = contour[:, 1].max()
    H, W = big.shape[:2]
    x = np.arange(W, dtype=np.float32)
    ym = np.interp(x, [p[0] for p in line_pts], [p[1] for p in line_pts]).astype(np.float32) + .2 * S
    top, bot = int(ym.min() - 12 * S), int(chin + 30 * S)
    left, right = int(xc - 60 * S), int(xc + 60 * S)
    xs, ymr = x[left:right], ym[left:right]
    yy = np.arange(top, bot, dtype=np.float32)[:, None] + np.zeros((1, right - left), np.float32)
    depth = chin - ymr
    jaw_half = 44 * S

    def shift(ysrc, gap):
        u = np.clip((ysrc - ymr) / depth, 0, 1.6)
        h = half + (jaw_half - half) * np.clip(u * 1.6, 0, 1)
        prof = np.cos(np.pi / 2 * np.clip(np.abs(xs - xc) / h, 0, 1)) ** 2
        amp = np.clip(1 - (u - 1) / .6, 0, 1)
        return gap * prof * amp

    lip = np.maximum(np.cos(np.pi / 2 * np.clip(np.abs(xs - xc) / half, 0, 1)), 0) ** 1.3
    out = []
    for n in range(LEVELS):
        a = n / (LEVELS - 1)
        gap = a * MAX_GAP * S
        frame = big.copy()
        if n:
            g = gap * lip                       # 입술선에서의 틈
            up = .22 * g                        # 윗입술은 조금만 올라감
            ys = yy.copy()
            below = yy > ymr
            for _ in range(8):
                ys = np.where(below, np.maximum(yy - shift(ys, gap), ymr), ys)
            above = ~below
            lift = up * np.clip(1 - (ymr - yy) / (7 * S), 0, 1)
            ys = np.where(above, np.minimum(yy + lift, ymr), ys)
            warped = _sample_rows(big[:, left:right], ys)
            inside = (yy > ymr - up) & (yy < ymr + g) & (g + up > .35 * S)
            # 구강: 가운데가 더 어둡고, 틈이 넓으면 윗니가 조금 보임
            t = np.clip((yy - (ymr - up)) / np.maximum(g + up, 1), 0, 1)
            cavity = np.stack([58 - 30 * np.sin(np.pi * t), 22 - 10 * np.sin(np.pi * t), 24 - 10 * np.sin(np.pi * t)], -1)
            teeth = (t < .42) & (np.abs(xs - xc) < half * .62) & (g + up > 2.4 * S)
            cavity = np.where(teeth[..., None], np.array([214, 204, 196], np.float32) * (1 - .25 * t[..., None]), cavity)
            soft = np.asarray(Image.fromarray((inside * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(S * .45)),
                              dtype=np.float32)[..., None] / 255
            frame[top:bot, left:right] = warped * (1 - soft) + cavity * soft
        out.append(frame)
    return out


def eye_patches(big, lm):
    """눈꺼풀 피부를 아래로 늘려 덮는 깜빡임 패치 (영역, [반쯤, 완전히])."""
    pts = np.vstack([lm['leftEye'], lm['rightEye']])
    patches = []
    for eye in (lm['leftEye'], lm['rightEye']):
        ex0, ex1 = eye[:, 0].min() - 3 * S, eye[:, 0].max() + 3 * S
        et, eb = eye[:, 1].min() - .6 * S, eye[:, 1].max() + .8 * S
        h = 6 * S
        top, bot, left, right = int(et - h), int(eb + 2), int(ex0), int(ex1)
        yy = np.arange(top, bot, dtype=np.float32)[:, None] + np.zeros((1, right - left), np.float32)
        xs = np.arange(left, right, dtype=np.float32)
        prof = np.maximum(np.sin(np.pi * np.clip((xs - ex0) / (ex1 - ex0), 0, 1)), 0) ** .6
        levels = []
        for b in (.55, 1.0):
            cover = b * prof * (eb - et)
            ys = np.where(yy < et + cover, (et - h) + (yy - (et - h)) * h / (h + cover), yy)
            patch = _sample_rows(big[:, left:right], ys)
            lash = np.exp(-((yy - (et + cover)) / (1.1 * S)) ** 2) * (cover > S)
            patch *= (1 - .24 * lash)[..., None]
            levels.append(patch)
        patches.append(((top, bot, left, right), levels))
    return patches


def envelope(wav_path, frames):
    with wave.open(str(wav_path)) as f:
        rate = f.getframerate()
        pcm = np.frombuffer(f.readframes(f.getnframes()), dtype='<i2').astype(np.float32) / 32768
    win = int(rate * .04)
    centers = (np.arange(frames) + .5) * rate / FPS
    e = np.array([np.sqrt(np.mean(pcm[max(0, int(c) - win // 2): int(c) + win // 2] ** 2) + 1e-9) for c in centers])
    e = np.clip(e / np.percentile(e[e > .01], 92), 0, 1.3)
    slow = np.convolve(e, np.ones(7) / 7, mode='same')
    a = np.clip(.5 * e + 1.1 * (e - slow), 0, 1) ** .8
    a[e < .07] = 0
    a = np.clip(.65 * a + .35 * np.concatenate([[0], a[:-1]]), 0, 1)
    return a


def frames(wav_path, total_frames, seed=7):
    """RGBA 프레임(OUT_H×OUT_W uint8)을 차례로 냅니다."""
    big, alpha, lm = _load()
    levels = mouth_levels(big, lm)
    eyes = eye_patches(big, lm)
    a = envelope(wav_path, total_frames)
    rng = np.random.default_rng(seed)
    blink = np.zeros(total_frames)
    t = int(FPS * 2)
    while t < total_frames - 6:
        blink[t:t + 5] = [.55, 1, 1, .55, 0][:len(blink[t:t + 5])]
        t += int(FPS * rng.uniform(2.8, 6.0))
    W2, H2 = OUT_W, OUT_H
    alpha_img = (alpha * 255).astype(np.uint8)
    cache = {}
    for i in range(total_frames):
        lv = int(round(a[i] * (LEVELS - 1)))
        b = 0 if blink[i] == 0 else (1 if blink[i] < 1 else 2)
        key = (lv, b)
        if key not in cache:
            f = levels[lv]
            if b:
                f = f.copy()
                for (top, bot, left, right), pl in eyes:
                    f[top:bot, left:right] = pl[b - 1]
            rgba = np.dstack([np.clip(f, 0, 255).astype(np.uint8), alpha_img])
            cache[key] = Image.fromarray(rgba, 'RGBA').resize((W2, H2), Image.LANCZOS)
        sec = i / FPS
        ang = np.deg2rad(.42 * np.sin(2 * np.pi * sec / 7.3) + .22 * np.sin(2 * np.pi * sec / 3.1 + 1) + .12 * a[i])
        sc = 1 + .003 * np.sin(2 * np.pi * sec / 4.6)
        px, py = W2 * .5, H2 * 1.0                      # 화면 아래 가운데를 축으로 흔들림
        c, s = np.cos(ang) / sc, np.sin(ang) / sc
        coef = (c, s, px - c * px - s * py, -s, c, py + s * px - c * py)
        img = cache[key].transform((W2, H2), Image.AFFINE, coef, resample=Image.BICUBIC)
        yield np.asarray(img)


if __name__ == '__main__':
    big, alpha, lm = _load()
    lv = mouth_levels(big, lm)
    eyes = eye_patches(big, lm)
    tiles = []
    for n in (0, 5, 10, 15, 19):
        tiles.append(lv[n])
    closed = lv[0].copy()
    for (top, bot, left, right), pl in eyes:
        closed[top:bot, left:right] = pl[1]
    tiles.append(closed)
    x0, x1, y0, y1 = 40 * S, 230 * S, 30 * S, 240 * S
    row = np.hstack([t[y0:y1, x0:x1] for t in tiles])
    Image.fromarray(np.clip(row, 0, 255).astype(np.uint8)).resize((row.shape[1] // 2, row.shape[0] // 2), Image.LANCZOS).save(AV / 'levels.jpg', quality=90)
    print('saved', OUT_W, OUT_H)
