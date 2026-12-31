#!/bin/bash
# tüm kareleri 4 parça halinde paralel yakalar -> fr/
N=$(python3 -c "import json;print(int(json.load(open('tl.json'))['END']*30))"); mkdir -p fr; rm -f fr/f_*.jpg
for i in 0 1 2 3; do node cap.cjs frames $((N*i/4)) $((N*(i+1)/4)) fr > cap_$i.log 2>&1 & done; wait
echo "$N kare bekleniyor, $(ls fr | wc -l) var"; cat cap_*.log
