#!/bin/bash
# dene.sh <çıktı.jpg> <zamanlar .15+.5+.85> sahne... ; 3 paralel, 2 örnek
PY=/tmp/claude-0/s/510698787592/scratchpad/bl/bin/python; o=$1; z=$2; shift 2; rm -f out/d_*.log; python3 -m py_compile sahneler.py insan.py esya.py yengec.py cevre.py || exit 1; for w in "$@"; do rm -f out/k_${w}_*.jpg; done
printf '%s\n' "$@" | SPP=2 TH=2 xargs -P3 -I{} sh -c "$PY sahneler.py {} $z 360 > out/d_{}.log 2>&1"
grep -hE "^KARE" out/d_*.log | awk '{print $2,$4,$6}' | sort -u -k1,1 | tr '\n' ';'; echo; grep -h -A9 "^HATA" out/d_*.log | grep -E "HATA|Error|sahneler.py\"" | cut -c1-260
L=""; for w in "$@"; do for q in ${z//+/ }; do [ -f out/k_${w}_$q.jpg ] && L="$L out/k_${w}_$q.jpg"; done; done; montage $L -tile 9x -geometry 270x480+2+2 $o
