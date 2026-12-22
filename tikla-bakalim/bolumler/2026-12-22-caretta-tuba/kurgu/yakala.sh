#!/bin/bash
# 24 fps, 80,12 sn = 1923 kare, 4 parça
cd "$(dirname "$0")"; for r in "0 481" "481 962" "962 1443" "1443 1923"; do set -- $r; F=kurgu.html FPS=24 node cap.cjs seq $1 $2 fr > cap_$1.log 2>&1 & done; wait; ls fr | wc -l
