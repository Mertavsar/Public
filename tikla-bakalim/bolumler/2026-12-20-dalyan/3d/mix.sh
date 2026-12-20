#!/bin/bash
# kullanım: mix.sh <geri sarma seviyesi, örn -11dB>
S=/tmp/claude-0/s/510698787592/scratchpad; X=$S/sfx
ffmpeg -loglevel error -y -i ../dalyan/vo.mp3 -stream_loop -1 -i $X/muz.wav -stream_loop -1 -i $X/lake.wav -stream_loop -1 -i $X/uw.wav -i $X/gate.wav -i $X/splash.wav -i $X/pop.wav -i $S/rw/r5.wav -filter_complex "
[0:a]aresample=48000,asplit=2[vo][sc];
[1:a]atrim=0:76.93,volume='if(between(t,6.8,7.95),0.05,0.16)':eval=frame,afade=t=in:d=1,afade=t=out:st=75.9:d=1[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[mus];
[2:a]atrim=0:76.93,volume='if(between(t,24.57,27.06)+between(t,35.58,38.76)+between(t,6.8,7.95),0,0.22)':eval=frame[lake];
[3:a]atrim=0:76.93,volume='if(between(t,24.57,27.06)+between(t,35.58,38.76),0.35,0)':eval=frame[uw];
[4:a]asplit=2[g1][g2];[g1]atrim=0:1.4,volume=0.3,afade=t=out:st=1.1:d=0.3,adelay=27600:all=1[ga];[g2]atrim=0:1.2,asetpts=PTS-STARTPTS,volume=0.3,afade=t=out:st=0.9:d=0.3,adelay=34300:all=1[gb];
[5:a]asplit=4[s1][s2][s3][s4];[s1]volume=0.3,adelay=24450:all=1[sa];[s2]volume=0.3,adelay=26950:all=1[sb];[s3]volume=0.3,adelay=35460:all=1[sc2];[s4]volume=0.3,adelay=38650:all=1[sd];
[6:a]atrim=0:0.25,asplit=3[p1][p2][p3];[p1]volume=0.5,adelay=9200:all=1[pa];[p2]volume=0.5,adelay=10050:all=1[pb];[p3]volume=0.5,adelay=41820:all=1[pc];
[7:a]atrim=0:1.05,afade=t=out:st=0.9:d=0.15,volume=$1,adelay=6880:all=1[rw];
[vo][mus][lake][uw][ga][gb][sa][sb][sc2][sd][pa][pb][pc][rw]amix=inputs=14:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[a]" -t 76.93 -ar 48000 mix.wav
