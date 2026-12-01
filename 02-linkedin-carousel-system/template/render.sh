#!/bin/zsh
# Render every slide-*.html in a draft folder to PNG (1200x1500).
# Usage: template/render.sh drafts/2026-11-30
set -e
dir="${1:?usage: render.sh <draft-folder>}"
chrome="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
cd "$dir"
for f in slide-*.html; do
  out="${f%.html}.png"
  "$chrome" --headless=new --disable-gpu --hide-scrollbars --window-size=1200,1500 \
    --screenshot="$PWD/$out" "file://$PWD/$f" >/dev/null 2>&1
  echo "$dir/$out"
done
