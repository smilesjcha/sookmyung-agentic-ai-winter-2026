"""장표 PNG + 내레이션 + 말하는 발표자를 MP4 한 편으로 합칩니다.

python3 build_video.py            # 전체
python3 build_video.py --pages 2  # 앞의 2장만(빠른 확인)
"""
import argparse
import json
from pathlib import Path
import subprocess
import wave

import numpy as np

import importlib

HERE = Path(__file__).resolve().parent
from content import BUILD as B, NAME
FPS = 50
RATE = 24000


def stamp(sec, sep=','):
    ms = round(sec * 1000)
    return f'{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02}{sep}{ms % 1000:03}'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pages', type=int)
    ap.add_argument('--out', default=f'{NAME}-1080p.mp4')
    ap.add_argument('--crf', default='20')
    ap.add_argument('--avatar', default='avatar2', help='avatar(사진+음량) 또는 avatar2(실사진+립싱크 모델)')
    ap.add_argument('--plain', action='store_true', help='커서·시연 없이 정지 장표만 사용')
    ap.add_argument('--audio-only', action='store_true', help='narration.wav와 자막만 만들고 끝냅니다')
    args = ap.parse_args()
    avatar = importlib.import_module(args.avatar)
    assert avatar.FPS == FPS, '발표자 모듈과 영상의 프레임 수가 다릅니다'
    manifest = json.loads((B / 'audio/manifest.json').read_text())[:args.pages]
    out = HERE / 'output'
    out.mkdir(exist_ok=True)

    # 1) 음성 이어 붙이기. 장표 길이는 프레임 경계에 맞춥니다.
    pcm, cues, plan, frame_at = [], [], [], 0
    for p in manifest:
        with wave.open(str(B / f"audio/{p['page']:02}.wav")) as f:
            data = np.frombuffer(f.readframes(f.getnframes()), dtype='<i2')
        start = frame_at / FPS
        end_frame = int(np.ceil((start + len(data) / RATE) * FPS))
        want = round((end_frame - frame_at) / FPS * RATE)
        pcm.append(np.concatenate([data, np.zeros(want - len(data), dtype='<i2')]))
        cues += [(start + c['start'], start + c['end'], c['text']) for c in p['cues']]
        plan.append((p['page'], end_frame - frame_at))
        frame_at = end_frame
    wav = B / 'narration.wav'
    with wave.open(str(wav), 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(RATE)
        f.writeframes(np.concatenate(pcm).tobytes())
    stem = Path(args.out).stem
    (out / f'{stem}.srt').write_text(''.join(
        f'{n}\n{stamp(a)} --> {stamp(b)}\n{t}\n\n' for n, (a, b, t) in enumerate(cues, 1)), encoding='utf-8')
    (out / f'{stem}.vtt').write_text('WEBVTT\n\n' + ''.join(
        f'{stamp(a, ".")} --> {stamp(b, ".")}\n{t}\n\n' for a, b, t in cues), encoding='utf-8')
    (B / 'slides.txt').write_text(''.join(
        f"file 'slides/{page:02}.png'\nduration {n / FPS:.3f}\n" for page, n in plan)
        + f"file 'slides/{plan[-1][0]:02}.png'\n")

    if args.audio_only:
        print(f'narration.wav {frame_at / FPS:.1f}초')
        return

    # 2) 합성. 발표자 프레임은 파이프로 넘깁니다.
    rail = getattr(avatar, 'RAIL_W', avatar.OUT_W)             # 우측 열 가운데 아래에 둡니다
    x, y = 1920 - rail + (rail - avatar.OUT_W) // 2, 1080 - avatar.OUT_H + 3
    cmd = ['ffmpeg', '-v', 'error', '-stats', '-y',
           '-f', 'concat', '-safe', '0', '-i', str(B / ('slides.txt' if args.plain else 'stage.txt')),
           '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{avatar.OUT_W}x{avatar.OUT_H}', '-r', str(FPS), '-i', '-',
           '-i', str(wav), '-i', str(out / f'{stem}.srt'),
           '-filter_complex', f'[0:v]fps={FPS},format=yuv420p[bg];[bg][1:v]overlay={x}:{y}:shortest=1[v];'
                              '[2:a]loudnorm=I=-18:TP=-1.5:LRA=8,aresample=48000[a]',
           '-map', '[v]', '-map', '[a]', '-map', '3:0',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', args.crf, '-pix_fmt', 'yuv420p', '-g', '250',
           '-c:a', 'aac', '-b:a', '96k', '-ac', '1',
           '-c:s', 'mov_text', '-metadata:s:s:0', 'language=kor', '-metadata:s:a:0', 'language=kor',
           '-movflags', '+faststart', str(out / args.out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for frame in avatar.frames(wav, frame_at):
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    if proc.wait():
        raise SystemExit('ffmpeg 실패')
    print(f'\n{args.out}: {frame_at / FPS:.1f}초, {(out / args.out).stat().st_size / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
