#!/bin/bash
# PY=<bpy python> render.sh ; yarıda kalırsa kaldığı yerden sürer, kapanan işçi yeniden başlar
export PY=${PY:-/tmp/claude-0/s/510698787592/scratchpad/bl/bin/python}; cd "$(dirname "$0")"; for p in 0 1 2 3; do ( for d in 1 2 3 4 5; do P=$p NP=4 TH=1 SPP=3 $PY sahneler.py ${1:-hepsi} tam 540 >> out/log_$p.txt 2>&1 && break; sleep $((5 + p * 5)); done ) & done; wait
python3 -c "
import json,os,math
print('eksik',[(n,i) for n,a,b in json.load(open('cut.json')) for i in range(math.ceil(a*24-1e-6),math.ceil(b*24-1e-6)) if not os.path.exists(f'out/g_{i:05d}.jpg')][:50])"
