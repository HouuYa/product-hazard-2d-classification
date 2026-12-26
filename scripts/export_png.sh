#!/usr/bin/env bash
# Turn assets/svg/*.svg into 1920 x 1080 PNG files with headless Chrome.
# Usage: bash scripts/export_png.sh     (needs npm for the font; set CHROME for another browser)
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
chrome="${CHROME:-google-chrome}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

cd "$tmp"
npm pack @fontsource/noto-sans-kr --silent >/dev/null
tar xzf ./*.tgz
mkdir -p "$root/assets/png"

for svg in "$root"/assets/svg/*.svg; do
  name="$(basename "$svg" .svg)"
  {
    echo '<meta charset="utf-8"><link rel="stylesheet" href="package/400.css"><link rel="stylesheet" href="package/700.css">'
    echo '<style>body{margin:0}svg{display:block}</style>'
    cat "$svg"
  } > page.html
  "$chrome" --headless --no-sandbox --disable-gpu --allow-file-access-from-files --hide-scrollbars \
    --user-data-dir="$tmp/profile" --force-device-scale-factor=1.5 --window-size=1280,720 \
    --virtual-time-budget=4000 --screenshot="$root/assets/png/$name.png" "file://$tmp/page.html" 2>/dev/null
done
echo "$(ls "$root"/assets/png/*.png | wc -l) PNG files in assets/png"
