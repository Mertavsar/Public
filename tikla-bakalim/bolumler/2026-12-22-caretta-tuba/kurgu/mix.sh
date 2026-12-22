#!/bin/bash
# ses: ../ses/vo.mp3, efektler sfx/ (CC0)
X=sfx; E=90.36
ffmpeg -loglevel error -y -i ../ses/vo.mp3 -stream_loop -1 -i $X/muz.mp3 -stream_loop -1 -i $X/lake.mp3 -stream_loop -1 -i $X/uw.mp3 -i $X/splash.mp3 -i $X/pop.mp3 -i $X/gerisar.mp3 -filter_complex "
[0:a]aresample=48000,asplit=2[vo][sc];
[1:a]atrim=0:$E,volume='if(between(t,6.05,7.2),0.05,if(between(t,40.95,46.1),0.09,0.17))':eval=frame,afade=t=in:d=0.6,afade=t=out:st=89.0:d=1.3[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[mus];
[2:a]atrim=0:$E,volume='if(between(t,11.55,14.3)+between(t,18.3,26.6)+between(t,40.95,46.1)+between(t,48.85,60.9)+between(t,63.8,70.35)+between(t,73.55,75.65)+between(t,85.2,88.45),0.26,0)':eval=frame[lake];
[3:a]atrim=0:$E,volume='if(between(t,0,6.05)+between(t,7.2,11.55)+between(t,28.8,31)+between(t,46.1,48.85)+between(t,60.9,63.8)+between(t,70.35,73.55)+between(t,81.05,85.2)+between(t,88.45,90.4),0.34,0)':eval=frame[uw];
[4:a]volume=0.28,adelay=24000:all=1[sp];
[5:a]atrim=0:0.25,asplit=6[p1][p2][p3][p4][p5][p6];[p1]volume=0.45,adelay=11650:all=1[pa];[p2]volume=0.45,adelay=17050:all=1[pb];[p3]volume=0.45,adelay=41450:all=1[pc];[p4]volume=0.45,adelay=47600:all=1[pd];[p5]volume=0.45,adelay=59870:all=1[pe];[p6]volume=0.45,adelay=79150:all=1[pf];
[6:a]atrim=0:1.05,afade=t=out:st=0.9:d=0.15,volume=-11dB,adelay=6100:all=1[rw];
[vo][mus][lake][uw][sp][pa][pb][pc][pd][pe][pf][rw]amix=inputs=12:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[a]" -t $E -ar 48000 mix.wav
