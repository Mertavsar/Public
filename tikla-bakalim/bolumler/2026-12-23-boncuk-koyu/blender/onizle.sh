#!/bin/bash
# onizle.sh <an 0..1> <genişlik> <sahneler boşlukla> : 4 paralel tek kare denemesi + kontak sayfası
cd "$(dirname "$0")"; A=$1; W=$2; shift 2; printf '%s\n' "$@" | TH=1 xargs -P4 -I{} sh -c "$PY sahneler.py {} $A $W 2>&1 | grep -E 'KARE|Error|line [0-9]'"
python3 - $A $W "$@" <<'P'
import sys,os; from PIL import Image
a,w,*N=sys.argv[1:]; w=300; h=533; c=min(7,len(N)); r=-(-len(N)//c); K=Image.new('RGB',(c*w,r*h))
for i,n in enumerate(N):
    f=f'out/k_{n}_{a}.jpg'
    if os.path.exists(f): K.paste(Image.open(f).resize((w,h)),(i%c*w,i//c*h))
K.save('out/kontak.jpg',quality=88)
P
