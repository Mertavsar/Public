# geçiş/an efektleri ve dere ortamı -> fx.wav; zamanlar cut.json'dan. Efektin en güçlü anı görüntüdeki ana denk gelir
import json, subprocess, numpy as np; from scipy.io import wavfile
SR = 48000; C = {n: (a, b) for n, a, b in json.load(open('cut.json'))}; E = C['logo'][1]; O = np.zeros((int(E * SR) + SR * 8, 2), np.float32); on = lambda n, d=0.: C[n][0] + d
def yuk(f, hiz=1.): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f'sfx/{f}.mp3', '-af', f'aresample={SR},asetrate={int(SR * hiz)},aresample={SR}', '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').reshape(-1, 2).copy()
def rms(a): n = len(a) // 2400; return np.sqrt((a[:n * 2400].reshape(n, -1) ** 2).mean(1))
def koy(f, an, db, hiz=1., son=None, bas=0.):
    a = yuk(f, hiz)[int(bas * SR):]; r = rms(a); p = int(r.argmax() * 2400); a = a * 10 ** (db / 20) / r.max()
    if f == 'splash': q = max(0, p - int(.10 * SR)); a = a[q:]; p -= q; a[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))[:, None]; son = son or .55
    if son: k = min(len(a), p + int(son * SR)); a = a[:k]; n = int(.12 * SR); a[-n:] *= np.linspace(1, 0, n)[:, None]
    i = int(an * SR) - p
    if i < 0: a = a[-i:]; i = 0
    O[i:i + len(a)] += a[:len(O) - i]
# geçişler: her kesmede değil, konu değişen yerlerde
for n, db, h in (('h2', -23, .85), ('dunya', -23, .80), ('sodali', -25, 1.), ('bahar', -25, 1.08), ('agiz', -26, .92), ('kaya', -24, 1.), ('don', -27, 1.1), ('deney', -25, .9), ('buyu', -27, 1.1), ('ayni', -25, .92), ('logo', -25, .85)): koy('vus', on(n, -.05), db, h)
for n, db, h in (('yumurta', -29, .9), ('hazir', -27, .7), ('minik', -29, .75)): koy('kisa', on(n, .05), db, h)
koy('vurus', on('h2', -.02), -21, 1., 1.6); koy('vurus', on('dunya') + .87 * (C['dunya'][1] - on('dunya')), -23, 1.1, 1.4); koy('vurus', on('yasa', .05), -27, .9, 1.2); koy('vurus', on('logo', -.02), -23, 1., 2.)
koy('yuksel', on('atla') - .08, -28, 1.15, .15)
for d, db, h in ((.05, -23, 1.), (.70, -27, 1.15), (1.18, -28, .95), (1.98, -25, 1.25)): koy('splash', on('atla', d), db, h)
koy('splash', on('h1', .06), -21, .95); koy('splash', on('h1', 1.72), -25, 1.1); koy('splash', on('anne', .06), -23, .92); koy('splash', on('deney', .62), -30, 1.5)
# dere: su üstünde belirgin, su altında hafif; sahneler arasında yumuşak geçiş
d = yuk('dere'); d = d / np.sqrt((d ** 2).mean()); n = int(E * SR); g = np.zeros(n)
for k, db in dict(h1=-25, h2=-38, bahar=-31, kaya=-27, atla=-26, anne=-27, agiz=-34, soru=-34, yumurta=-40, hemen=-37, hazir=-40, akinti=-34, cakil=-37, yumurtla=-39, don=-36, arka=-40, buyu=-38, guclen=-35).items(): g[int(C[k][0] * SR):int(C[k][1] * SR)] = 10 ** ((db - 5) / 20)
w = int(.16 * SR); cs = np.cumsum(np.r_[np.zeros(w), g, np.zeros(w)]); g = (cs[w:] - cs[:-w])[w // 2:w // 2 + n] / w; O[:n] += np.tile(d, (n // len(d) + 1, 1))[:n] * g[:, None]; O = O[:n]; O[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))[:, None]
wavfile.write('fx.wav', SR, np.clip(O, -1, 1).astype(np.float32)); print('fx', round(E, 2), 'tepe %.1f dB' % (20 * np.log10(np.abs(O).max())))
