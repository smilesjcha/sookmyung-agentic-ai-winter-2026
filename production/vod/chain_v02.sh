#!/bin/zsh
# ./chain_v02.sh 앞장 이번장 : 앞 장의 입 모양까지 끝나면 이번 장의 음성과 영상을 시작
until [ -f build_v02_ch$1/lips50.npy ]; do sleep 10; done; sleep 5
export EP=2 CH=$2; mkdir -p build_v02_ch$2
./finish.sh > build_v02_ch$2/finish.log 2>&1 &
./voice.sh > build_v02_ch$2/voice.log 2>&1
wait
