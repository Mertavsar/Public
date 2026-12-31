# geçiş/an efektleri + su altı yatağı + müzik (+ varsa ../ses/vo.wav) -> mix.wav; zamanlar sahne.json'dan
import json, os, subprocess, numpy as np; from scipy.io import wavfile
SR = 48000; S = json.load(open('sahne.json')); E = json.load(open('tl.json'))['END']; C = {n: (s, S[i + 1][1] if i + 1 < len(S) else E) for i, (n, s) in enumerate(S)}
O = np.zeros((int(E * SR) + SR * 8, 2), np.float32); on = lambda n, d=0.: C[n][0] + d
def yuk(f, hiz=1.): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f'sfx/{f}.mp3', '-af', f'aresample={SR},asetrate={int(SR * hiz)},aresample={SR}', '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').reshape(-1, 2).copy()
def rms(a): n = len(a) // 2400; return np.sqrt((a[:n * 2400].reshape(n, -1) ** 2).mean(1))
def koy(f, an, db, hiz=1., once=.35, son=.6, ters=False):
    a = yuk(f, hiz); a = a[::-1].copy() if ters else a; r = rms(a); p = int(r.argmax() * 2400); b = max(0, p - int(once * SR)); a = a[b:p + int(son * SR)].copy(); p -= b
    a *= 10 ** (db / 20) / max(r.max(), np.abs(a).max() / 3.2); m = min(len(a) // 3, int(.1 * SR)); a[:m] *= np.linspace(0, 1, m)[:, None]; a[-m:] *= np.linspace(1, 0, m)[:, None]
    i = int(an * SR) - p
    if i < 0: a = a[-i:]; i = 0
    O[i:i + len(a)] += a[:len(O) - i]
koy('suhareket', on('hook', .35), -23, 1.1)
for n in ('harita', 'ic', 'degis', 'suru', 'logo'): koy('kabarcik', on(n, .24), -22, 1.1, .25, .5); koy('vus', on(n, .22), -29, .9)      # su halkası
for n in ('cta', 'gecit', 'buyu', 'yumurta', 'yorum'): koy('dalis', on(n, .22), -23, 1.15, .25, .55)                                              # dalga çizgisi
for n in ('soru', 'erkek', 'neden', 'tart'): koy('suhareket', on(n, .2), -22, 1.3, .3, .5)                                                 # kuyruk süpürmesi
koy('yuksel', on('disi') - .1, -29, 1., 1.3, .3); koy('cakil', on('midye', 1.35), -23, 1.5, .05, .22); koy('cakil', on('midye', 1.62), -25, 1.7, .05, .2)
for q in range(4): koy('pop', on('ama', .55 + q * .14), -30, 1. + .07 * q, .03, .2)
koy('pop', on('hook', 2.2), -26, 1., .03, .25); koy('pop', C['don'][1] - .75, -25, 1.2, .03, .25); koy('kabarcik', on('yorum', .8), -25, 1.5, .1, .3)
a, b = C['rewind']                                                                                                                         # geri sarma: ters su + adım adım kabarcık
koy('dalis', b - .12, -20, .85, b - a - .1, .1, True)
for q in range(6): koy('kabarcik', a + (b - a) * (q + .5) / 6, -24, 1.6 - .1 * q, .06, .12)
n = int(E * SR); O = O[:n]; O[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]; wavfile.write('fx.wav', SR, np.clip(O, -1, 1).astype(np.float32))
VO = os.path.exists('../ses/vo.wav'); g = 1 if VO else 1.8; L = ['-stream_loop', '-1', '-i']; vo = ['-i', '../ses/vo.wav'] if VO else ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']
f = f"[0:a]aresample=48000,apad,atrim=0:{E},asplit=2[vo][sc];[1:a]atrim=0:{E},volume='{g}*if(between(t,{a},{b}),0.05,0.17)':eval=frame,afade=t=in:d=0.5,afade=t=out:st={E-1.2}:d=1.2[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[mus];[2:a]atrim=0:{E},volume='if(between(t,{C['harita'][0]},{C['harita'][1]}),0.05,0.32)':eval=frame[uw];[3:a]volume={0.75 if VO else 1.5}[fx];[vo][mus][uw][fx]amix=inputs=4:duration=first:normalize=0,loudnorm=I={-14 if VO else -20}:TP=-1.5:LRA=11,alimiter=limit=0.82:level=false[a]"
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *vo, *L, 'sfx/muz6.mp3', *L, 'sfx/uw.mp3', '-i', 'fx.wav', '-filter_complex', f, '-map', '[a]', '-t', str(E), '-ar', '48000', 'mix.wav'], check=True); print(E, 'ses var' if VO else 'seslendirmesiz')
