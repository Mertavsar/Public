#!/bin/bash
# kullanım: kontak.sh "t1,t2,..." çıktı.jpg sütun
K=k_$$; node cap.cjs at "$1" $K && ffmpeg -loglevel error -y -framerate 1 -i $K/k_%02d.jpg -vf "scale=360:-1,tile=$3" -frames:v 1 $2; rm -rf $K
