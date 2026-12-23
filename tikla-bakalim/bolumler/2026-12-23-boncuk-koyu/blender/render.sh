#!/bin/bash
# kullanım: PY=<bpy kurulu python> render.sh <adım: 2=12 fps ana kareler, 1=24 fps hepsi> ; yarıda kalırsa kaldığı yerden sürer
cd "$(dirname "$0")"; for p in 0 1 2 3; do P=$p NP=4 STEP=$1 TH=1 SPP=5 $PY sahneler.py hepsi tam 540 > out/log_$p.txt 2>&1 & done; wait; ls out/g_*.jpg | wc -l
