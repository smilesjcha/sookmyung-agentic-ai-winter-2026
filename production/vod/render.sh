#!/bin/zsh
# CH=N ./render.sh : 장표 → 화면 캡처 → 영상 → 웹(음성과 입 모양은 이미 있어야 합니다)
set -e
[ ${EP:-1} = 1 ] && { B=build_ch$CH; V=V01; } || { V=V0$EP; B=build_v0${EP}_ch$CH; }
python3 build_slides.py
python3 build_stage.py
python3 build_video.py --out $V-ch$CH-1080p.mp4 --crf 22 2>&1 | tr '\r' '\n' | tail -3
echo "완료 $CH"
