#!/bin/bash
# tüm film: 24 fps, 4 paralel parça -> fr/ ; ardından iki geçişli kodlama
cd "$(dirname "$0")"; N=$(python3 -c "import json;print(round(json.load(open('cut.json'))[-1][2]*24))"); rm -rf fr; for i in 0 1 2 3; do F=kurgu.html FPS=24 node cap.cjs seq $((N*i/4)) $((N*(i+1)/4)) fr > cap_$i.log 2>&1 & done; wait; echo "$(ls fr | wc -l) / $N"
mkdir -p ../cikti; X="-c:v libx264 -preset slow -b:v 2800k -maxrate 6000k -bufsize 9000k -pix_fmt yuv420p"
ffmpeg -loglevel error -y -framerate 24 -i fr/f_%05d.jpg $X -pass 1 -passlogfile /tmp/bm -an -f null - && ffmpeg -loglevel error -y -framerate 24 -i fr/f_%05d.jpg -i mix.wav $X -pass 2 -passlogfile /tmp/bm -c:a aac -b:a 192k -shortest -movflags +faststart ../cikti/kangal_balikli_kaplica.mp4; ls -la ../cikti/kangal_balikli_kaplica.mp4
