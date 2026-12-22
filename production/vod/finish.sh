#!/bin/zsh
# CH=N ./finish.sh : 음성이 이어지면 화면을 캡처하고, 입 모양이 끝나면 영상과 웹을 만듭니다
[ ${EP:-1} = 1 ] && { B=build_ch$CH; V=V01; } || { V=V0$EP; B=build_v0${EP}_ch$CH; }
until [ -f $B/narration.wav ]; do sleep 10; done; sleep 5
python3 build_slides.py && python3 build_stage.py | tail -2 || exit 1
until [ -f $B/lips50.npy ]; do sleep 10; done; sleep 20
python3 build_video.py --out $V-ch$CH-1080p.mp4 --crf 22 2>&1 | tr '\r' '\n' | tail -2
echo "영상 완료 $CH"
