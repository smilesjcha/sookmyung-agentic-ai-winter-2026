"""내레이션에 맞는 입 모양을 Wav2Lip으로 생성합니다(로컬 실행, vod/third_party/.venv).

입력: assets/presenter-color.png, build/narration.wav
출력: build/avatar2/lips.npy (프레임별 96×96 얼굴, RGB uint8)
Wav2Lip 가중치는 비상업·연구용 라이선스입니다. 정식 배포 전에 대체 모델 여부를 결정해야 합니다.
"""
from pathlib import Path
import sys
import wave

import librosa
import numpy as np
from PIL import Image
from scipy import signal
import torch

HERE = Path(__file__).resolve().parent
W2L = HERE.parent / 'third_party/Wav2Lip'
sys.path.insert(0, str(W2L))
from models import Wav2Lip  # noqa: E402

FACE = (204, 210, 619, 675)     # presenter-color.png 안의 얼굴 상자 (x1, y1, x2, y2)
FPS = int(sys.argv[3]) if len(sys.argv) > 3 else 25   # 50이면 입 모양을 두 배 촘촘하게 생성


def mel_of(path):
    with wave.open(str(path)) as f:
        rate = f.getframerate()
        wav = np.frombuffer(f.readframes(f.getnframes()), dtype='<i2').astype(np.float32) / 32768
    wav = librosa.resample(wav, orig_sr=rate, target_sr=16000)
    wav = wav / max(.01, np.abs(wav).max()) * .9
    d = librosa.stft(signal.lfilter([1, -.97], [1], wav), n_fft=800, hop_length=200, win_length=800)
    basis = librosa.filters.mel(sr=16000, n_fft=800, n_mels=80, fmin=55, fmax=7600)
    s = 20 * np.log10(np.maximum(1e-5, basis @ np.abs(d))) - 20
    return np.clip(8 * ((s + 100) / 100) - 4, -4, 4).astype(np.float32)


def main():
    wav = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'build/narration.wav'
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'build/avatar2/lips.npy'
    mel = mel_of(wav)
    with wave.open(str(wav)) as f:
        frames = int(np.ceil(f.getnframes() / f.getframerate() * FPS))
    dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
    model = Wav2Lip()
    state = torch.load(W2L / 'checkpoints/wav2lip_gan.pth', map_location='cpu', weights_only=True)['state_dict']
    model.load_state_dict({k.replace('module.', ''): v for k, v in state.items()})
    model = model.to(dev).eval()

    rgb = Image.open(HERE / 'assets/presenter-color.png').convert('RGB').crop(FACE).resize((96, 96), Image.LANCZOS)
    face = np.asarray(rgb, dtype=np.float32)[..., ::-1] / 255          # BGR
    masked = face.copy(); masked[48:] = 0
    img = torch.from_numpy(np.concatenate([masked, face], -1).transpose(2, 0, 1).copy())[None]
    result = np.lib.format.open_memmap(out, mode='w+', dtype=np.uint8, shape=(frames, 96, 96, 3))
    B = 64
    with torch.no_grad():
        for at in range(0, frames, B):
            idx = range(at, min(frames, at + B))
            chunks = []
            for i in idx:
                s = int(i * 80 / FPS)
                s = min(s, mel.shape[1] - 16)
                chunks.append(mel[:, s:s + 16])
            m = torch.from_numpy(np.stack(chunks))[:, None].to(dev)
            pred = model(m, img.expand(len(chunks), -1, -1, -1).to(dev))
            result[at:at + len(chunks)] = (pred.cpu().numpy().transpose(0, 2, 3, 1)[..., ::-1] * 255).clip(0, 255).astype(np.uint8)
            if at % (B * 20) == 0:
                print(f'{at}/{frames}', flush=True)
    result.flush()
    print('완료', frames, '프레임', dev)


if __name__ == '__main__':
    main()
