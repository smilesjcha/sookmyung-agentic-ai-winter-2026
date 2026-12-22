"""완성된 MP4를 처음부터 끝까지 풀어서 점검합니다.   EP=3 CH=1 python3 qa.py
1) 길이: 화면·음성·자막·입 모양   2) 자막 = 원고   3) 강조 동작이 예정된 시각에 실제로 화면에 나타나는지
4) 본문이 비어 있는 시간   5) 발표자 영상이 멈춘 구간   6) 2.5초를 넘는 무음"""
import json, re, subprocess
import numpy as np
from content import BUILD as B, NAME, slides
from build_stage import page_times

F, W, H, R = 50, 480, 270, 10                   # 원본 프레임 수, 축소 크기, 검사 프레임 수
mp4 = f'output/{NAME}-1080p.mp4'
bad = []
def say(ok, *a):
    print('  ' if ok else '✗ ', *a)
    if not ok: bad.append(a)

st = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', mp4], capture_output=True, text=True).stdout)['streams']
dur = {s['codec_type']: float(s['duration']) for s in st}
times = page_times(); starts = np.cumsum([0] + [n for n, _ in times]) / F; total = starts[-1]
lips = len(np.load(B / 'lips50.npy', mmap_mode='r')) / F
say(abs(dur['video'] - dur['audio']) < .1 and abs(dur['video'] - total) < .1 and abs(lips - total) < .5,
    f"길이 {total / 60:.1f}분: 화면 {dur['video']:.2f} 음성 {dur['audio']:.2f} 계획 {total:.2f} 입 모양 {lips:.2f}초")
v = next(s for s in st if s['codec_type'] == 'video'); say((v['width'], v['height'], v['r_frame_rate']) == (1920, 1080, '50/1'), v['width'], v['height'], v['r_frame_rate'])

srt = [re.sub(r'\s+', ' ', b.split('\n', 2)[2]).strip() for b in open(f'output/{NAME}-1080p.srt').read().strip().split('\n\n')]
want = [re.sub(r'\s+', ' ', t).strip() for s in slides for t in s['narration']]
say(srt == want, f'자막 {len(srt)}줄, 원고 {len(want)}문장')

p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', mp4, '-vf', f'fps={R},scale={W}:{H}:flags=area,format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
prev, change, ink, face = None, [], [], []
while len(buf := p.stdout.read(W * H)) == W * H:
    f = np.frombuffer(buf, np.uint8).reshape(H, W).astype(np.int16)
    main = f[:, :387]; body = f[62:248, 22:378]
    ink.append(body.std()); d = np.abs(f - prev) if prev is not None else np.zeros_like(f)
    change.append(int((d[:, :387] > 8).sum())); face.append(float(d[130:, 387:].mean())); prev = f
change, ink, face = map(np.array, (change, ink, face)); t = np.arange(len(ink)) / R
say(abs(len(t) / R - total) < .3, f'끝까지 풀림 {len(t)}프레임')

lag = []
for i, (s, (n, cues)) in enumerate(zip(slides, times)):
    for a in s.get('acts', []):
        if a[1] not in ('point', 'click', 'step'): continue
        o = a[3] if len(a) > 3 else {}
        at = starts[i] + cues[a[0] - 1] + o.get('dt', .15)
        near = np.where((change > 12) & (t > at - .3) & (t < at + 2.5))[0]
        lag.append((t[near[0]] - at if len(near) else 99, i + 1, a[0], a[2]))
x = np.array([l[0] for l in lag]); say((x < 1.5).all(), f'강조 동작 {len(x)}개, 예정 시각과의 차이 가운데값 {np.median(x):.2f}초, 최대 {x.max():.2f}초', [l for l in lag if l[0] >= 1.5][:8])

empty = ink < 2.2; runs = []; k = 0
while k < len(empty):
    if empty[k]:
        j = k
        while j < len(empty) and empty[j]: j += 1
        runs.append((round((j - k) / R, 1), int(np.searchsorted(starts, k / R + .05)), round(k / R, 1))); k = j
    else: k += 1
say(not any(r[0] > 1.6 for r in runs), f'본문이 빈 구간 합계 {sum(r[0] for r in runs):.1f}초, 가장 긴 것 {max(runs)[0] if runs else 0}초', [r for r in runs if r[0] > 1.6])

still = face < .02; m = c = 0
for q in still: c = c + 1 if q else 0; m = max(m, c)
say(m / R < 3, f'발표자가 멈춘 가장 긴 구간 {m / R:.1f}초')
out = subprocess.run(['ffmpeg', '-v', 'info', '-i', mp4, '-vn', '-af', 'silencedetect=n=-45dB:d=1.2,ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
g = [float(q) for q in re.findall(r'silence_duration: ([\d.]+)', out)]
say(max(g, default=0) < 2.5, f'가장 긴 무음 {max(g, default=0):.1f}초, 음량', re.findall(r'I:\s+(-[\d.]+ LUFS)', out)[-1:])
print(NAME, '문제 없음' if not bad else f'확인할 것 {len(bad)}건')
