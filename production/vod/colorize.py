"""흑백 프로필 사진에 피부색을 입히고 배경을 지웁니다.

피부색은 기존 컬러 프로필 사진의 얼굴에서 밝기별 색(Lab a*, b*)을 뽑아 옮깁니다.
밝기(L)는 원본 그대로 두므로 머리카락과 검정 티셔츠는 어둡게 남습니다.
"""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
REF = Path('/Users/sungjae-cha/sungjae-cha/how-to-work-better/lectures/20261013-samcheok-ai-docs/assets/profile_photo.jpg')
CROP = (236, 290, 1036, 1260)   # 발표자 영역(원본 좌표): 머리~가슴
WIDE = (0, 290, 1273, 1260)


def to_lab(rgb):
    c = rgb / 255
    c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92)
    xyz = c @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / [.95047, 1, 1.08883]
    f = np.where(xyz > .008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def to_rgb(lab):
    fy = (lab[..., 0] + 16) / 116
    f = np.stack([fy + lab[..., 1] / 500, fy, fy - lab[..., 2] / 200], -1)
    xyz = np.where(f > .206893, f ** 3, (f - 16 / 116) / 7.787) * [.95047, 1, 1.08883]
    c = xyz @ np.array([[3.2406, -.9689, .0557], [-1.5372, 1.8758, -.2040], [-.4986, .0415, 1.0570]])
    c = np.clip(c, 0, 1)
    return np.where(c > .0031308, 1.055 * c ** (1 / 2.4) - .055, 12.92 * c) * 255


def poly_mask(size, pts, blur, grow=0):
    m = Image.new('L', size, 0)
    ImageDraw.Draw(m).polygon([tuple(p) for p in pts], fill=255)
    if grow:
        m = m.filter(ImageFilter.MaxFilter(grow * 2 + 1))
    return np.asarray(m.filter(ImageFilter.GaussianBlur(blur)), dtype=np.float32) / 255


def skin_ramp():
    """기존 컬러 사진의 볼·이마에서 밝기별 a*, b* 중앙값."""
    lm = json.loads((HERE / 'build/avatar/landmarks.json').read_text())
    im = Image.open(REF).convert('RGB')
    lab = to_lab(np.asarray(im, dtype=np.float64))
    c = np.array(lm['faceContour']); top = np.array(lm['leftEye'] + lm['rightEye'])[:, 1].min() - 30
    face = poly_mask(im.size, [*c.tolist(), [c[-1][0], top], [c[0][0], top]], 0) > .5
    for k in ('outerLips', 'leftEye', 'rightEye'):
        face &= poly_mask(im.size, lm[k], 0, grow=3) < .5
    L, a, b = lab[face].T
    keep = (a > 4) & (b > 4)
    L, a, b = L[keep], a[keep], b[keep]
    print(f'기준 피부색: L {np.median(L):.0f}, a {np.median(a):.1f}, b {np.median(b):.1f}, 표본 {len(L)}')
    return float(np.median(a)), float(np.median(b))


def main():
    a0, b0 = skin_ramp()
    src = Image.open(HERE / 'assets/presenter-bw.png').convert('RGB')
    lm = json.loads((HERE / 'build/avatar2/landmarks.json').read_text())
    person = Image.open(HERE / 'build/avatar2/mask.png').convert('L')
    gray = np.asarray(src.convert('L'), dtype=np.float64)
    lab = to_lab(np.repeat(gray[..., None], 3, -1))
    L = lab[..., 0]
    # 피부: 인물 영역 중 밝은 부분. 어두운 머리·티셔츠에는 색이 거의 실리지 않습니다.
    w = np.clip((L - 30) / 28, 0, 1) ** 1.2 * (np.asarray(person, dtype=np.float64) / 255 > .5)
    w = np.asarray(Image.fromarray((w * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)), dtype=np.float64) / 255
    # 밝을수록 채도를 낮추고(하이라이트), 그늘은 조금 더 붉게.
    chroma = np.clip(1.78 - L / 95, .55, 1.3)
    a = (a0 + 1.5) * chroma * (1 + .18 * np.clip((70 - L) / 40, 0, 1))
    b = b0 * chroma
    for k in ('leftEye', 'rightEye'):               # 흰자는 무채색에 가깝게
        m = poly_mask(src.size, lm[k], 3)
        white = m * np.clip((L - 62) / 14, 0, 1)
        a *= 1 - .8 * white; b *= 1 - .8 * white
    lips = poly_mask(src.size, lm['outerLips'], 5)
    a += 9 * lips; b -= 3 * lips
    lab[..., 1], lab[..., 2] = a * w, b * w
    # 티셔츠는 검정으로: 얼굴 아래의 어두운 영역만 한 단계 더 낮춥니다.
    chin = np.array(lm['faceContour'])[:, 1].max()
    yy = np.arange(src.size[1])[:, None]
    shirt = np.clip((45 - L) / 20, 0, 1) * (yy > chin + 40)
    lab[..., 0] = L * (1 - .3 * shirt) - 3.5 * w
    rgb = Image.fromarray(np.clip(to_rgb(lab), 0, 255).astype(np.uint8))
    rgb.save(HERE / 'build/avatar2/color-full.png')
    alpha = person.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(2.2))
    rgba = rgb.copy(); rgba.putalpha(alpha)
    rgba.crop(CROP).save(HERE / 'assets/presenter-color.png')
    rgba.crop(WIDE).save(HERE / 'assets/presenter-wide.png')   # 어깨까지 보이는 작은 발표자용
    for name, bg in (('light', (233, 238, 246)), ('dark', (18, 30, 48))):
        base = Image.new('RGBA', rgba.size, bg + (255,))
        Image.alpha_composite(base, rgba).crop(CROP).convert('RGB').save(HERE / f'build/avatar2/preview-{name}.jpg', quality=90)


if __name__ == '__main__':
    main()
