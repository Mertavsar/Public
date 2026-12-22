#!/bin/bash
# kullanım: mix.sh <geri sarma seviyesi, örn -11dB>   (ses: ../ses/vo.mp3, efektler sfx/, hepsi CC0)
X=sfx; E=87.88
ffmpeg -loglevel error -y -i ../ses/vo.mp3 -stream_loop -1 -i $X/muz.mp3 -stream_loop -1 -i $X/lake.mp3 -stream_loop -1 -i $X/uw.mp3 -i $X/splash.mp3 -i $X/pop.mp3 -i $X/gerisar.mp3 -filter_complex "
[0:a]aresample=48000,asplit=2[vo][sc];
[1:a]atrim=0:$E,volume='if(between(t,5.74,6.84),0.05,0.16)':eval=frame,afade=t=in:d=1,afade=t=out:st=86.6:d=1.2[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[mus];
[2:a]atrim=0:$E,volume='if(between(t,16.0,18.7)+between(t,75.22,77.78),0.22,0)':eval=frame[lake];
[3:a]atrim=0:$E,volume='if(between(t,27.05,30.1)+between(t,50.0,53.08)+between(t,62.29,64.43),0.35,if(between(t,1.5,5.7)+between(t,20.1,27.05)+between(t,55.7,62.29)+between(t,66.75,68.68)+between(t,77.78,82.8),0.12,0))':eval=frame[uw];
[4:a]volume=0.25,adelay=67300:all=1[sp];
[5:a]atrim=0:0.25,asplit=4[p1][p2][p3][p4];[p1]volume=0.5,adelay=12300:all=1[pa];[p2]volume=0.5,adelay=39950:all=1[pb];[p3]volume=0.5,adelay=53650:all=1[pc];[p4]volume=0.5,adelay=73150:all=1[pd];
[6:a]atrim=0:1.05,afade=t=out:st=0.9:d=0.15,volume=$1,adelay=5740:all=1[rw];
[vo][mus][lake][uw][sp][pa][pb][pc][pd][rw]amix=inputs=10:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[a]" -t $E -ar 48000 mix.wav
