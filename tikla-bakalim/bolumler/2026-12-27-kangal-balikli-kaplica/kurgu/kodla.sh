#!/bin/bash
# yalnız kodlama (fr/ hazırken)
cd "$(dirname "$0")"
mkdir -p ../cikti; X="-c:v libx264 -preset slow -b:v 2800k -maxrate 6000k -bufsize 9000k -pix_fmt yuv420p"
ffmpeg -loglevel error -y -framerate 24 -i fr/f_%05d.jpg $X -pass 1 -passlogfile /tmp/bm -an -f null - && ffmpeg -loglevel error -y -framerate 24 -i fr/f_%05d.jpg -i mix.wav $X -pass 2 -passlogfile /tmp/bm -c:a aac -b:a 192k -shortest -movflags +faststart ../cikti/kangal_balikli_kaplica.mp4; ls -la ../cikti/kangal_balikli_kaplica.mp4
