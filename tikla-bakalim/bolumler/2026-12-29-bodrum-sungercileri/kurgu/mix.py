# ses karışımı: müzik + gerçek ortam sesleri (+ varsa ../ses/vo.wav); zamanlar cut.json'dan
import json, os, subprocess
C = {n: (a, b) for n, a, b in json.load(open('cut.json'))}; E = C['logo'][1]; X = 'sfx'; VO = os.path.exists('../ses/vo.wav')
bt = lambda N: '+'.join(f'between(t,{C[n][0]},{C[n][1]})' for n in N); ust = ['hayvan', 'soru1', 'skaf', 'pompa', 'siyah', 'yika', 'iskele', 'gemi', 'muze', 'kale', 'soru', 'logo']; su = [n for n in C if n not in ust + ['rewind']]; hizli = ['tas', 'cta']; g = 1 if VO else 1.8
f = f"""[0:a]aresample=48000,apad,atrim=0:{E},asplit=2[vo][sc];
[1:a]atrim=0:{E},volume='{g}*if({bt(['rewind'])},0.05,0.17)':eval=frame,afade=t=in:d=0.6,afade=t=out:st={E-1.3}:d=1.3[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[mus];
[2:a]atrim=0:{E},volume='if({bt(hizli)},0.52,if({bt(su)},0.32,0))':eval=frame[uw];
[3:a]volume={0.7 if VO else 1.5}[fx];
[vo][mus][uw][fx]amix=inputs=4:duration=first:normalize=0,loudnorm=I={-14 if VO else -20}:TP=-1.5:LRA=11,volume=0dB,alimiter=limit=0.82:level=false[a]"""
L = ['-stream_loop', '-1', '-i']; vo = ['-i', '../ses/vo.wav'] if VO else ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *vo, *L, f'{X}/muz4.mp3', *L, f'{X}/uw.mp3', '-i', 'fx.wav', '-filter_complex', f.replace('\n', ''), '-map', '[a]', '-t', str(E), '-ar', '48000', 'mix.wav'], check=True); print(E, 'ses var' if VO else 'seslendirmesiz')
