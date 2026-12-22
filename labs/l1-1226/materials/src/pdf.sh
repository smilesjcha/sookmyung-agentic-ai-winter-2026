#!/bin/sh
# 설치된 Chrome으로 HTML을 PDF로 만듭니다. ./pdf.sh 이름...
cd "$(dirname "$0")/.."
for n in "$@"; do
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --user-data-dir="$(mktemp -d)" --no-pdf-header-footer --print-to-pdf="$PWD/$n.pdf" "file://$PWD/$n.html" 2>/dev/null
done
