#!/bin/bash
# kullanım: mix.sh <geri sarma seviyesi, örn -11dB>   (ses: ../ses/vo.mp3, efektler sfx/, hepsi CC0)
X=sfx
ffmpeg -loglevel error -y -i ../ses/vo.mp3 -stream_loop -1 -i $X/muz.mp3 -stream_loop -1 -i $X/lake.mp3 -stream_loop -1 -i $X/uw.mp3 -i $X/splash.mp3 -i $X/pop.mp3 -i $X/gerisar.mp3 -filter_complex "
[0:a]aresample=48000,asplit=2[vo][sc];
[1:a]atrim=0:97.8,volume='if(between(t,8.21,9.31),0.05,0.16)':eval=frame,afade=t=in:d=1,afade=t=out:st=96.6:d=1.2[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[mus];
[2:a]atrim=0:97.8,volume='if(between(t,0,5.15)+between(t,8.21,9.47)+between(t,15.28,17.07)+between(t,48.67,55.86)+between(t,93.45,97.8),0.22,if(between(t,74.85,81.1),0.10,0))':eval=frame[lake];
[3:a]atrim=0:97.8,volume='if(between(t,5.15,8.21)+between(t,17.07,25.14)+between(t,28.2,30.48)+between(t,34.98,39.91)+between(t,45.28,48.67)+between(t,55.86,61.53)+between(t,65.37,74.85)+between(t,81.1,85.47)+between(t,90.06,93.45),0.35,0)':eval=frame[uw];
[4:a]volume=0.3,adelay=54360:all=1[sp];
[5:a]atrim=0:0.25,asplit=3[p1][p2][p3];[p1]volume=0.5,adelay=10720:all=1[pa];[p2]volume=0.5,adelay=11570:all=1[pb];[p3]volume=0.5,adelay=51640:all=1[pc];
[6:a]atrim=0:1.05,afade=t=out:st=0.9:d=0.15,volume=$1,adelay=8210:all=1[rw];
[vo][mus][lake][uw][sp][pa][pb][pc][rw]amix=inputs=9:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[a]" -t 97.8 -ar 48000 mix.wav
