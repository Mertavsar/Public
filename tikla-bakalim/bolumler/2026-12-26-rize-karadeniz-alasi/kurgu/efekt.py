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
for n, db, h in (('h2', -23, .85), ('rize', -23, .80), ('vadi', -25, 1.), ('iner', -25, 1.08), ('deniz', -25, .92), ('cunku', -24, 1.), ('don', -27, 1.1), ('hepsi', -25, .9), ('ikisi', -27, 1.1), ('logo', -25, .85)): koy('vus', on(n, -.05), db, h)
for n, db, h in (('dogum', -29, .9), ('hazir', -29, .7), ('kazi', -29, .8)): koy('kisa', on(n, .05), db, h)
koy('vurus', on('h2', -.02), -21, 1., 1.6); koy('vurus', on('rize') + .75 * (C['rize'][1] - on('rize')), -23, 1.1, 1.4); koy('vurus', on('buyu', .3), -27, .9, 1.2); koy('vurus', on('ikisi', .9), -27, .95, 1.4); koy('vurus', on('logo', -.02), -23, 1., 2.)
koy('yuksel', on('gumus') + .75 * (C['gumus'][1] - on('gumus')), -28, 1.15, .15)
for d, db, h in ((.05, -23, 1.), (.72, -27, 1.15), (1.18, -28, .95), (1.75, -26, 1.25)): koy('splash', on('engel', d), db, h)
koy('splash', on('h1', .06), -21, .95); koy('splash', on('h1', 1.45), -25, 1.1); koy('splash', on('kalan', .9), -31, 1.3); koy('splash', on('soru', 1.0), -28, 1.); koy('splash', on('soru', 2.1), -26, .92)
# dere: su üstünde belirgin, su altında hafif; sahneler arasında yumuşak geçiş
d = yuk('dere'); d = d / np.sqrt((d ** 2).mean()); n = int(E * SR); g = np.zeros(n)
for k, db in dict(h1=-25, h2=-38, vadi=-27, dogum=-40, benek=-39, yavru=-37, hazir=-40, gumus=-39, iner=-34, cunku=-34, agiz=-36, tirman=-33, engel=-25, kazi=-37, ort=-39, don=-28, hepsi=-38, kalan=-37, omur=-38, ikisi=-39, ayni=-37, soru=-28, logo=-31).items(): g[int(C[k][0] * SR):int(C[k][1] * SR)] = 10 ** ((db - 5) / 20)
w = int(.16 * SR); cs = np.cumsum(np.r_[np.zeros(w), g, np.zeros(w)]); g = (cs[w:] - cs[:-w])[w // 2:w // 2 + n] / w; O[:n] += np.tile(d, (n // len(d) + 1, 1))[:n] * g[:, None]; O = O[:n]; O[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))[:, None]
wavfile.write('fx.wav', SR, np.clip(O, -1, 1).astype(np.float32)); print('fx', round(E, 2), 'tepe %.1f dB' % (20 * np.log10(np.abs(O).max())))
