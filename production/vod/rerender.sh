#!/bin/zsh
# 음성은 그대로 두고 V01의 화면과 영상을 다시 만듭니다 (두 장씩)
r(){ for c in $@; do [ $c = 1 ] && B=build || B=build_ch$c; CH=$c ./render.sh > $B/render.log 2>&1 || echo "실패 $c" >> $B/render.log; done }
r 1 3 & r 2 4 & wait
