#!/bin/zsh
# CH=N ./voice.sh : 음성 합성 → 이어 붙이기 → 받아쓰기 점검 → 입 모양
set -e
[ ${EP:-1} = 1 ] && { B=build_ch$CH;  } || {  B=build_v0${EP}_ch$CH; }
V=/Users/sungjae-cha/sungjae-cha/llmops-16week/output/validation/week14/voice
H=~/.cache/huggingface/hub
export HF_HUB_OFFLINE=1
$V/.venv/bin/python build_audio.py --reference $V/reference.wav --transcript $V/reference.txt --model $H/models--mlx-community--Qwen3-TTS-12Hz-0.6B-Base-8bit/snapshots/50f45ef0047cde7e84c2ef04326acb8ada2436a7 2>&1 | tail -4
python3 build_video.py --audio-only
$V/.venv/bin/python verify_audio.py $H/models--mlx-community--whisper-large-v3-turbo/snapshots/a4aaeec0636e6fef84abdcbe3544cb2bf7e9f6fb > $B/verify.log 2>&1 || true
tail -40 $B/verify.log
../third_party/.venv/bin/python lipsync.py $B/narration.wav $B/lips50.npy 50 2>&1 | tail -2
echo "음성 완료 $CH"
