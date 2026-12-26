# geçiş/an efektleri ve dere ortamı -> fx.wav; zamanlar cut.json'dan. Efektin en güçlü anı görüntüdeki ana denk gelir
import json, subprocess, numpy as np; from scipy.io import wavfile
SR = 48000; C = {n: (a, b) for n, a, b in json.load(open('cut.json'))}; E = C['logo'][1]; O = np.zeros((int(E * SR) + SR * 8, 2), np.float32); on = lambda n, d=0.: C[n][0] + d
def yuk(f, hiz=1.): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f'sfx/{f}.mp3', '-af', f'aresample={SR},asetrate={int(SR * hiz)},aresample={SR}', '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').reshape(-1, 2).copy()
def rms(a): n = len(a) // 2400; return np.sqrt((a[:n * 2400].reshape(n, -1) ** 2).mean(1))
def koy(f, an, db, hiz=1., son=None, bas=0.):
    a = yuk(f, hiz)[int(bas * SR):]; r = rms(a); p = int(r.argmax() * 2400); a = a * 10 ** (db / 20) / max(r.max(), np.abs(a).max() / 3.2)
    if f == 'splash': q = max(0, p - int(.10 * SR)); a = a[q:]; p -= q; a[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))[:, None]; son = son or .55
    if son: k = min(len(a), p + int(son * SR)); a = a[:k]; n = int(.12 * SR); a[-n:] *= np.linspace(1, 0, n)[:, None]
    i = int(an * SR) - p
    if i < 0: a = a[-i:]; i = 0
    O[i:i + len(a)] += a[:len(O) - i]
# geçişler: gerçek su altı hareketi kaydından her geçişe ayrı bir parça (SU: kayıttaki an, sn)
def su(n, k, db, hiz=1., d=.10, son=.55):
    a = yuk('suhareket')[int((k - .45) * SR):int((k + son) * SR)].copy(); m = int(.06 * SR); a[:m] *= np.linspace(0, 1, m)[:, None]; a[-m * 3:] *= np.linspace(1, 0, m * 3)[:, None]
    if hiz != 1.: x = np.arange(0, len(a) - 1, hiz); a = np.stack([np.interp(x, np.arange(len(a)), a[:, c]) for c in (0, 1)], -1).astype(np.float32)
    ekle(a, on(n, d), db)
def ekle(a, an, db):
    r = rms(a); p = int(r.argmax() * 2400); a = a * 10 ** (db / 20) / max(r.max(), np.abs(a).max() / 3.2); i = int(an * SR) - p
    if i < 0: a = a[-i:]; i = 0
    O[i:i + len(a)] += a[:len(O) - i]
def parca(f, b, e, an, db, hiz=1.): a = yuk(f, hiz)[int(b * SR):int(e * SR)].copy(); m = int(.04 * SR); a[:m] *= np.linspace(0, 1, m)[:, None]; a[-m:] *= np.linspace(1, 0, m)[:, None]; ekle(a, an, db)
parca('dalis', .40, 1.6, on('h1', .10), -25, 1.25); koy('dalis', on('h2', .10), -21, .95, .9)                       # açılış köpüğü; suya dalış
for n, k, db, hz in (('rize', 43.7, -23, 1.), ('dogum', 12.95, -25, .9), ('hazir', 1.8, -28, 1.), ('iner', 55.25, -24, 1.15), ('deniz', 48.45, -24, .85), ('agiz', 7.1, -27, 1.), ('tirman', 18.25, -28, 1.1), ('don', 27.05, -26, .9), ('hepsi', 32.5, -26, 1.), ('ikisi', 52.05, -28, .85), ('logo', 29.1, -25, .8)): su(n, k, db, hz)
parca('sahil', 5.2, 7.6, on('cunku', .25), -25)                                                                      # Karadeniz çakıl sahili dalgası
b = yuk('kabarcik')
for n, d, k, db in (('h2', .75, 13.2, -33), ('dogum', .6, 20.3, -33), ('gumus', 1.2, 5.6, -34), ('hazir', .9, 17.3, -35)): parca('kabarcik', k, k + 1.3, on(n, d), db)
for d, k in ((.35, 8.6), (.95, 12.4), (1.5, 15.4)): parca('cakil', k, k + .7, on('kazi', d), -29)                    # taş sesleri
for d, k in ((.4, 18.4), (.9, 21.1), (1.4, 8.6), (1.9, 15.4)): parca('cakil', k, k + .7, on('ort', d), -30, 1.1)
parca('dalis', .40, 1.3, on('engel', .65), -24, 1.1); koy('splash', on('engel', 1.75), -28, .85); koy('splash', on('kalan', .9), -31, 1.3); koy('dalis', on('soru', 1.0), -29, 1.2, .5); koy('splash', on('soru', 2.1), -27, .8)
parca('kabarcik', 16.0, 16.35, on('soru', 2.62), -26, 1.5)                                                            # yorum balonu
r = np.concatenate([yuk('dalis', 1.1)[int(.35 * SR):int(1.45 * SR)][::-1], np.zeros((10, 2), np.float32)]); q = yuk('dere')[:len(r)][::-1]; r = (r / np.abs(r).max() + .35 * q / np.abs(q).max() * np.linspace(.2, 1, len(q))[:, None]).astype(np.float32); m = int(.08 * SR); r[:m] *= np.linspace(0, 1, m)[:, None]; r[-m:] *= np.linspace(1, 0, m)[:, None]; k = int(C['rewind'][0] * SR); O[k:k + len(r)] += r * 10 ** (-14 / 20)   # geri sarma: ters akan su
# dere: su üstünde belirgin, su altında hafif; sahneler arasında yumuşak geçiş
d = yuk('dere'); d = d / np.sqrt((d ** 2).mean()); n = int(E * SR); g = np.zeros(n)
for k, db in dict(h1=-25, h2=-38, vadi=-27, dogum=-40, benek=-39, yavru=-37, hazir=-40, gumus=-39, iner=-34, cunku=-34, agiz=-36, tirman=-33, engel=-25, kazi=-37, ort=-39, don=-28, hepsi=-38, kalan=-37, omur=-38, ikisi=-39, ayni=-37, soru=-28, logo=-31).items(): g[int(C[k][0] * SR):int(C[k][1] * SR)] = 10 ** ((db - 5) / 20)
w = int(.16 * SR); cs = np.cumsum(np.r_[np.zeros(w), g, np.zeros(w)]); g = (cs[w:] - cs[:-w])[w // 2:w // 2 + n] / w; O[:n] += np.tile(d, (n // len(d) + 1, 1))[:n] * g[:, None]; O = O[:n]; O[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))[:, None]
wavfile.write('fx.wav', SR, np.clip(O, -1, 1).astype(np.float32)); print('fx', round(E, 2), 'tepe %.1f dB' % (20 * np.log10(np.abs(O).max())))
