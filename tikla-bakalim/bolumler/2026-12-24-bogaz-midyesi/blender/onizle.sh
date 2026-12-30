#!/bin/bash
# onizle.sh <an 0..1|orta> [sahne,...]: her sahneden bir kare, 4 paralel -> out/kontak_<an>.jpg
cd "$(dirname "$0")"; M=${1:-orta}; S=${2:-hepsi}; for p in 0 1 2 3; do P=$p NP=4 TH=1 $PY sahneler.py $S $M 360 2>&1 | grep -E "KARE|HATA|Error|File" & done; wait
python3 - "$M" "$S" <<'PY'
import sys, json, os; from PIL import Image
m, s = sys.argv[1:3]; N = [c[0] for c in json.load(open('cut.json'))] if s == 'hepsi' else s.split(','); N = [n for n in N if os.path.exists(f'out/k_{n}_{m}.jpg')]; k = 9 if len(N) > 9 else len(N); w = 220 if len(N) > 9 else 300; h = w * 16 // 9; K = Image.new('RGB', (k * w, h * -(-len(N) // k)))
for i, n in enumerate(N): K.paste(Image.open(f'out/k_{n}_{m}.jpg').resize((w, h)), (i % k * w, i // k * h))
K.save(f'out/kontak_{m}.jpg', quality=90)
PY
