#!/bin/bash
# ortak/yap.sh <klasor> [seslendirme.wav]  -> <klasor>/video.mp4 (gorseller GECICI klasorunden okunur)
# seslendirmeyi once ortak/ses_temiz.py ile hazirla (esnetme yok)
set -e; cd "$(dirname "$0")/.."; K=$1; V=${2:--}; I=$(mktemp -d)
. "$K/muzik.env"
[ "$V" != - ] && ffmpeg -v error -y -i "$V" -ac 1 -ar 16000 "$I/v.wav" && python3 ortak/zaman.py "$K" "$I/v.wav"
node ortak/render.js "$K" ses "$I/ses.json"
for i in 0 1 2 3; do node ortak/render.js "$K" video "$I/$i.mp4" $i 4 & P="$P $!"; done; for p in $P; do wait $p; done
HAZIR=${HAZIR:-1} python3 ortak/miks.py "$I/ses.json" "$MUZIK_KLASOR/$MUZIK" "$I/m.wav" "$V" "${BAS:-0}"
printf "file '%s'\n" "$I"/{0,1,2,3}.mp4 > "$I/l.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$I/l.txt" -i "$I/m.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$K/video.mp4"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$K/video.mp4"
