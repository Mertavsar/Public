#!/bin/bash
# kullanım: bash tikla-bakalim/3d-kit/kur.sh <bölümün 3d klasörü>
# three.js + fontu kurar, bölüm klasörüne kalıp dosyalarını bağlar.
set -e
K="$(cd "$(dirname "$0")" && pwd)"; B="$(mkdir -p "$1" && cd "$1" && pwd)"
[ -d "$K/node_modules/three" ] || (cd "$K" && npm ci --silent)
for f in node_modules harita.json logo.jpg sfx; do ln -sfn "$K/$f" "$B/$f"; done
[ -f "$B/cap.cjs" ] || cp "$K/cap.cjs" "$B/cap.cjs"
echo "hazır: $B"
