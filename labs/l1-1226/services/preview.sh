#!/bin/sh
# chachalabs.ai와 같은 모양으로 로컬에서만 엽니다. 원본 저장소는 읽기만 합니다.
# ./preview.sh [포트]   기본 5199
set -e
here=$(cd "$(dirname "$0")" && pwd)
site=${CHACHALABS_SITE:-$HOME/sungjae-cha/chachalabs/site}
[ -e "$site/class" ] && { echo "이미 site/class가 있습니다. 덮어쓰지 않도록 멈춥니다."; exit 1; }
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
cp -R "$site/." "$out/"
cp -R "$here/class" "$out/class"
echo "http://localhost:${1:-5199}/class/"
python3 -m http.server "${1:-5199}" --bind 127.0.0.1 --directory "$out"
