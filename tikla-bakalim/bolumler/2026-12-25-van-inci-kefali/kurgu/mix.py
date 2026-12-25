# ses karışımı: müzik + gerçek ortam sesleri (+ varsa ../ses/vo.wav); zamanlar cut.json'dan
import json, os, subprocess
C = {n: (a, b) for n, a, b in json.load(open('cut.json'))}; E = C['logo'][1]; X = 'sfx'; VO = os.path.exists('../ses/vo.wav')
bt = lambda N: '+'.join(f'between(t,{C[n][0]},{C[n][1]})' for n in N); hava = ['sodali', 'logo']; dere = ['bahar', 'kaya', 'atla', 'anne', 'agiz', 'soru']; oda = ['deney', 'yasa', 'rewind', 'h2', 'dunya']; su = [n for n in C if n not in hava + oda + dere]; hizli = ['akinti', 'guclen', 'don', 'yola']; g = 1 if VO else 1.8
f = f"""[0:a]aresample=48000,apad,atrim=0:{E},asplit=2[vo][sc];
[1:a]atrim=0:{E},volume='{g}*if({bt(['rewind'])},0.05,0.17)':eval=frame,afade=t=in:d=0.6,afade=t=out:st={E-1.3}:d=1.3[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[mus];
[2:a]atrim=0:{E},volume='if({bt(hava)},0.26,0)':eval=frame[lake];[3:a]atrim=0:{E},volume='if({bt(hizli)},0.52,if({bt(su)},0.32,0))':eval=frame[uw];
[4:a]atrim=0:0.25,volume=0.35,adelay={int((C['soru'][0]+2.6)*1000)}:all=1[pb];[5:a]atrim=0:1.05,afade=t=out:st=0.9:d=0.15,volume=-11dB,adelay={int(C['rewind'][0]*1000)}:all=1[rw];
[6:a]volume={1 if VO else 1.5}[fx];
[vo][mus][lake][uw][pb][rw][fx]amix=inputs=7:duration=first:normalize=0,loudnorm=I={-14 if VO else -20}:TP=-1.5:LRA=11,volume={0.7 if VO else 0}dB,alimiter=limit=0.82:level=false[a]"""
L = ['-stream_loop', '-1', '-i']; vo = ['-i', '../ses/vo.wav'] if VO else ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *vo, *L, f'{X}/muz.mp3', *L, f'{X}/lake.mp3', *L, f'{X}/uw.mp3', '-i', f'{X}/pop.mp3', '-i', f'{X}/gerisar.mp3', '-i', 'fx.wav', '-filter_complex', f.replace('\n', ''), '-map', '[a]', '-t', str(E), '-ar', '48000', 'mix.wav'], check=True); print(E, 'ses var' if VO else 'seslendirmesiz')
