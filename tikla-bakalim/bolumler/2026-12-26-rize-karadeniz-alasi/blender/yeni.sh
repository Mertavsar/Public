#!/bin/bash
# değişen sahneleri çizer; harita (rize) tek başına
cd "$(dirname "$0")"; TH=4 SPP=4 $PY sahneler.py rize tam 540 > out/log_rize2.txt 2>&1
for p in 0 1 2 3; do ( for d in 1 2 3; do P=$p NP=4 TH=1 SPP=3 $PY sahneler.py h1,h2,dogum,yavru,hazir,engel,omur tam 540 >> out/log_y$p.txt 2>&1 && break; sleep 5; done ) & done; wait
python3 -c "
import json,os,math
print('eksik',[(n,i) for n,a,b in json.load(open('cut.json')) for i in range(math.ceil(a*24-1e-6),math.ceil(b*24-1e-6)) if not os.path.exists(f'out/g_{i:05d}.jpg')])"
