#!/usr/bin/env bash
# Render an SVG diagram to light.png and dark.png (1.5x) with headless Chrome,
# exactly as a browser shows it in an <img> tag, so you can look at both themes.
# Usage: render.sh <diagram.svg> <outdir> [scale]
set -euo pipefail
svg="$1"; out="$2"; scale="${3:-1.5}"
mkdir -p "$out"
w=$(sed -n 's/.*<svg[^>]* width="\([0-9.]*\)".*/\1/p' "$svg" | head -1)
h=$(sed -n 's/.*<svg[^>]* height="\([0-9.]*\)".*/\1/p' "$svg" | head -1)
[ -n "$w" ] && [ -n "$h" ] || { echo "the <svg> tag needs width and height attributes" >&2; exit 2; }
cp "$svg" "$out/light.svg"
# Force the dark palette by making the dark media query always match.
sed 's/@media (prefers-color-scheme: dark)/@media all/' "$svg" > "$out/dark.svg"
chrome=""
for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" google-chrome chromium chromium-browser; do
  if [ -x "$c" ] || command -v "$c" >/dev/null 2>&1; then chrome="$c"; break; fi
done
[ -n "$chrome" ] || { echo "no Chrome or Chromium found" >&2; exit 3; }
for m in light dark; do
  printf '<html><body style="margin:0;background:#888"><img src="%s.svg" width="%s" height="%s"></body></html>' "$m" "$w" "$h" > "$out/$m.html"
  "$chrome" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor="$scale" \
    --window-size="$w,$h" --screenshot="$out/$m.png" "file://$(cd "$out" && pwd)/$m.html" 2>/dev/null
done
echo "$out/light.png"; echo "$out/dark.png"
