#!/bin/bash
# ses: ../ses/vo_tarik.mp3, efektler sfx/ (CC0)
X=sfx; E=80.11
ffmpeg -loglevel error -y -i ../ses/vo_tarik.mp3 -stream_loop -1 -i $X/muz.mp3 -stream_loop -1 -i $X/lake.mp3 -stream_loop -1 -i $X/uw.mp3 -i $X/splash.mp3 -i $X/pop.mp3 -i $X/gerisar.mp3 -filter_complex "
[0:a]aresample=48000,asplit=2[vo][sc];
[1:a]atrim=0:$E,volume='if(between(t,4.8,5.95),0.05,if(between(t,36.3,41),0.09,0.17))':eval=frame,afade=t=in:d=0.6,afade=t=out:st=78.8:d=1.3[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[mus];
[2:a]atrim=0:$E,volume='if(between(t,9.88,12.47)+between(t,16.13,23.64)+between(t,36.3,41)+between(t,43.4,54.2)+between(t,56.57,62.55)+between(t,65.28,67.02)+between(t,75.35,78.15),0.26,0)':eval=frame[lake];
[3:a]atrim=0:$E,volume='if(between(t,0,4.8)+between(t,5.95,9.88)+between(t,25.55,27.15)+between(t,41,43.4)+between(t,54.2,56.57)+between(t,62.55,65.28)+between(t,72,75.35)+between(t,78.15,80.2),0.34,0)':eval=frame[uw];
[4:a]volume=0.28,adelay=21300:all=1[sp];
[5:a]atrim=0:0.25,asplit=6[p1][p2][p3][p4][p5][p6];[p1]volume=0.45,adelay=9970:all=1[pa];[p2]volume=0.45,adelay=14990:all=1[pb];[p3]volume=0.45,adelay=36760:all=1[pc];[p4]volume=0.45,adelay=42310:all=1[pd];[p5]volume=0.45,adelay=53060:all=1[pe];[p6]volume=0.45,adelay=70220:all=1[pf];
[6:a]atrim=0:1.05,afade=t=out:st=0.9:d=0.15,volume=-11dB,adelay=4850:all=1[rw];
[vo][mus][lake][uw][sp][pa][pb][pc][pd][pe][pf][rw]amix=inputs=12:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[a]" -t $E -ar 48000 mix.wav
