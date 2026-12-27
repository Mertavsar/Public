#!/bin/bash
# yap.sh [seslendirme.wav] -> video.mp4   GECICI: 3D kareler, MUZIK: mp3 yolu
set -e; D=$(cd "$(dirname "$0")"; pwd); O=$D/../../seri/ortak; K=../hikaye/$(basename "$D"); V=${1:--}; I=$(mktemp -d)
if [ "$V" != - ]; then ffmpeg -v error -y -i "$V" -ac 1 -ar 16000 "$I/v.wav"; python3 "$O/zaman.py" "$D" "$I/v.wav"; ffmpeg -v error -y -i "$V" -ac 1 -ar 48000 -c:a pcm_s16le "$I/h.wav"; python3 "$D/bosluk.py" "$D/zaman.json" "$I/h.wav" "$I/f.wav"; V=$I/f.wav
else python3 "$O/zaman.py" "$D"; python3 "$D/bosluk.py" "$D/zaman.json"; fi
node "$O/render.js" "$K" ses "$I/ses.json"
for i in 0 1 2 3; do node "$O/render.js" "$K" video "$I/$i.mp4" $i 4 & P="$P $!"; done; for p in $P; do wait $p; done
YS=$(python3 -c "import json;print(json.load(open('$D/zaman.json'))['satir'][4][0]['t'])")
python3 "$D/ses.py" "$I/ses.json" "$MUZIK" "$I/m.wav" "$V" "${BAS:-0}" "$YS"
printf "file '%s'\n" "$I"/{0,1,2,3}.mp4 > "$I/l.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$I/l.txt" -i "$I/m.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$D/video.mp4"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$D/video.mp4"
