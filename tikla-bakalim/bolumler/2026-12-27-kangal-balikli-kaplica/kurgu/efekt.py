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
def ekle(a, an, db):
    r = rms(a); p = int(r.argmax() * 2400); a = a * 10 ** (db / 20) / max(r.max(), np.abs(a).max() / 3.2); i = int(an * SR) - p
    if i < 0: a = a[-i:]; i = 0
    O[i:i + len(a)] += a[:len(O) - i]
def parca(f, b, e, an, db, hiz=1.): a = yuk(f, hiz)[int(b * SR):int(e * SR)].copy(); m = int(.04 * SR); a[:m] *= np.linspace(0, 1, m)[:, None]; a[-m:] *= np.linspace(1, 0, m)[:, None]; ekle(a, an, db)
D = C['h1'][1] - C['h1'][0]
koy('kvus', on('h1', .10), -27, .75); koy('kvus', on('h1', .62 * D), -25, .85); koy('kdalis', on('h2', .02), -16, 1.)           # uzaydan iniş: derin hava akışı, sonra suya dalış
koy('kvus', on('harita', .9), -30, .7); koy('kesinti', on('kaplica', .3), -30, .9)                                                  # uçuşlar
for n, db, hz in (('otuzbes', -24, 1.12), ('dere', -21, .92)): koy('kdalis', on(n, .10), db, hz)                                   # suya dalış geçişleri
for n, db, hz in (('neden', -29, 1.), ('nasil', -29, 1.15), ('fark', -26, .88), ('park', -25, .78), ('logo', -26, .95)): koy('kesinti', on(n, .28), db, hz)   # buhar: yumuşak esinti
for n, d, k, db in (('h2', .9, 4., -30), ('deri', .8, 11., -31), ('soru', 1.0, 17., -29)): parca('ksicak', k, k + 1.6, on(n, d), db)  # sıcak suyun kaynaması
koy('kdalis', on('soru', .75), -28, 1.25, .8)
parca('kabarcik', 16.0, 16.35, on('soru', 2.62), -26, 1.5)                                                                          # yorum balonu
r = yuk('kgeri', 1.15); L = min(len(r), int((C['rewind'][1] - C['rewind'][0]) * SR)); r = r[:L].copy(); w_ = yuk('kruzgar')[:L][::-1]; r = r / np.abs(r).max() * .55 + w_ / np.abs(w_).max() * np.linspace(.2, .8, L)[:, None]; m = int(.05 * SR); r[:m] *= np.linspace(0, 1, m)[:, None]; r[-m * 3:] *= np.linspace(1, 0, m * 3)[:, None]; k = int(C['rewind'][0] * SR); O[k:k + L] += r.astype(np.float32) * 10 ** (-17 / 20)   # geri sarma: plak + ters rüzgâr
n = int(E * SR)
def yatak(f, tab, gec=.18):
    d = yuk(f); d = d / np.sqrt((d ** 2).mean()); g = np.zeros(n)
    for k, db in tab.items(): g[int(C[k][0] * SR):int(C[k][1] * SR)] = 10 ** (db / 20)
    w = int(gec * SR); cs = np.cumsum(np.r_[np.zeros(w), g, np.zeros(w)]); g = (cs[w:] - cs[:-w])[w // 2:w // 2 + n] / w; O[:n] += np.tile(d, (n // len(d) + 1, 1))[:n] * g[:, None]
yatak('kdere', dict(h2=-37, harita=-38, kaplica=-31, park=-34))                                                                    # orman deresi, kuş
yatak('kruzgar', dict(kapan=-39, soru=-41, logo=-35, park=-40)); yatak('ksicak', {k: -42 for k in ('h2', 'otuzbes', 'dayan', 'iki', 'az', 'deri', 'kapan')})
O = O[:n]; O[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))[:, None]
wavfile.write('fx.wav', SR, np.clip(O, -1, 1).astype(np.float32)); print('fx', round(E, 2), 'tepe %.1f dB' % (20 * np.log10(np.abs(O).max())))
