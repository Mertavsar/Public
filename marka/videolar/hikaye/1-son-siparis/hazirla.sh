#!/bin/bash
# hazirla.sh <bos klasor> : repodaki 3D kareleri GECICI klasorune acar, ara kareleri uretir (12 -> 24), muzigi indirir
set -e; D=$(cd "$(dirname "$0")"; pwd); G=$1; mkdir -p "$G"; cp "$D"/gorsel/*.jpg "$D"/gorsel/*.json "$G/"
for k in ko pe gi; do mkdir -p "$G/x$k" "$G/y$k"; i=0; for f in "$D/gorsel/$k"/*.jpg; do i=$((i+1)); cp "$f" "$G/x$k/$(printf %04d $i).jpg"; done
ffmpeg -v error -y -framerate 12 -i "$G/x$k/%04d.jpg" -vf "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=1080:1920:flags=lanczos,unsharp=5:5:.5" -q:v 2 "$G/y$k/%04d.jpg"; echo $k $(ls "$G/y$k" | wc -l); done
[ -s "$G/muzik.mp3" ] || curl -fsSL -o "$G/muzik.mp3" "https://incompetech.com/music/royalty-free/mp3-royaltyfree/Unseen%20Horrors.mp3"
echo "GECICI=$G MUZIK=$G/muzik.mp3 BAS=20 $D/yap.sh ses.mp3"
