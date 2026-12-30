# ses karışımı: vo + müzik + gerçek ortam sesleri; zamanlar cut.json'dan
import json, subprocess
C = {n: (a, b) for n, a, b, *_ in json.load(open('cut.json'))}; E = max(b for _, b in C.values()); X = 'sfx'
bt = lambda N: '+'.join(f'between(t,{C[n][0]},{C[n][1]})' for n in N); hava = ['h1', 'harita', 'koy2', 'soru', 'logo']; su = [n for n in C if n not in hava + ['rewind']]; rw = C['rewind'][0]; po = [C['harita'][0] + 1.2, C['final'][0] + 1.25]; fl = [C['foto'][0] + t for t in (.95, 1.75, 2.45)]
f = f"""[0:a]aresample=48000,apad,atrim=0:{E},asplit=2[vo][sc];
[1:a]atrim=0:{E},volume='if({bt(['rewind'])},0.05,if({bt(['gece','nerede'])},0.12,0.17))':eval=frame,afade=t=in:d=0.6,afade=t=out:st={E-1.3}:d=1.3[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[mus];
[2:a]atrim=0:{E},volume='if({bt(hava)},0.26,0)':eval=frame[lake];[3:a]atrim=0:{E},volume='if({bt(su)},0.34,0)':eval=frame[uw];
[4:a]atrim=0:0.25,asplit=2[p0][p1];[p0]volume=0.35,adelay={int(po[0]*1000)}:all=1[pa];[p1]volume=0.35,adelay={int(po[1]*1000)}:all=1[pb];
[5:a]atrim=0:1.05,afade=t=out:st=0.9:d=0.15,volume=-11dB,adelay={int(rw*1000)}:all=1[rw];
anoisesrc=d=0.05:c=white:r=48000:a=0.5,highpass=f=1800,afade=t=out:d=0.05,asplit=3[s0][s1][s2];""" + ''.join(f"[s{i}]asplit[a{i}][b{i}];[b{i}]adelay=70:all=1[c{i}];[a{i}][c{i}]amix=2:normalize=0,volume=0.22,adelay={int(t*1000)}:all=1[f{i}];" for i, t in enumerate(fl)) + f"[vo][mus][lake][uw][pa][pb][rw][f0][f1][f2]amix=inputs=10:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,volume=0.7dB,alimiter=limit=0.82:level=false[a]"
L = ['-stream_loop', '-1', '-i']; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', '../ses/vo_yeni.wav', *L, f'{X}/muz.mp3', *L, f'{X}/lake.mp3', *L, f'{X}/uw.mp3', '-i', f'{X}/pop.mp3', '-i', f'{X}/gerisar.mp3', '-filter_complex', f.replace('\n', ''), '-map', '[a]', '-t', str(E), '-ar', '48000', 'mix.wav'], check=True); print(E)
