# geçiş/an efektleri ve dere ortamı -> fx.wav; zamanlar cut.json'dan. Efektin en güçlü anı görüntüdeki ana denk gelir
import json, subprocess, numpy as np; from scipy.io import wavfile
SR = 48000; C = {n: (a, b) for n, a, b in json.load(open('cut.json'))}; E = C['logo'][1]; O = np.zeros((int(E * SR) + SR * 8, 2), np.float32); on = lambda n, d=0.: C[n][0] + d
def yuk(f, hiz=1.): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f'sfx/{f}.mp3', '-af', f'aresample={SR},asetrate={int(SR * hiz)},aresample={SR}', '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').reshape(-1, 2).copy()
def rms(a): n = len(a) // 2400; return np.sqrt((a[:n * 2400].reshape(n, -1) ** 2).mean(1))
def koy(f, an, db, hiz=1., son=None, bas=0.):
    a = yuk(f, hiz)[int(bas * SR):]; r = rms(a); p = int(r.argmax() * 2400); a = a * 10 ** (db / 20) / max(r.max(), np.abs(a).max() / 3.2)
    if f == 'splash': q = max(0, p - int(.10 * SR)); a = a[q:]; p -= q; a[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))[:, None]; son = son or .55
    if son: k = min(len(a), p + int(son * SR)); a = a[:k]; n = min(len(a), int(.12 * SR)); a[-n:] *= np.linspace(1, 0, n)[:, None]
    i = int(an * SR) - p
    if i < 0: a = a[-i:]; i = 0
    O[i:i + len(a)] += a[:len(O) - i]
def ekle(a, an, db):
    r = rms(a); p = int(r.argmax() * 2400); a = a * 10 ** (db / 20) / max(r.max(), np.abs(a).max() / 3.2); i = int(an * SR) - p
    if i < 0: a = a[-i:]; i = 0
    O[i:i + len(a)] += a[:len(O) - i]
def parca(f, b, e, an, db, hiz=1.): a = yuk(f, hiz)[int(b * SR):int(e * SR)].copy(); m = int(.04 * SR); a[:m] *= np.linspace(0, 1, m)[:, None]; a[-m:] *= np.linspace(1, 0, m)[:, None]; ekle(a, an, db)
koy('kdalis', on('h1', .04), -19, 1.25); koy('suhareket', on('h2', .5), -28, 1.1, .8)                                                          # yengeç suda kıpırdar
for n, db in (('gemi', -24), ('birak', -25), ('soru1', -25), ('goc', -26), ('sofra', -25), ('logo', -26)): koy('sayfa', on(n, .14), db, 1., .3, 2.22)            # kart kayması
for n, db in (('kiyi', -23), ('yasa', -24), ('ag', -23), ('sonuc', -24)): koy('makas', on(n, .10), db, .9); koy('kvus', on(n, .30), db - 5, 1.15)   # kıskaç kesiği
koy('makas', on('ag', 1.05), -21); koy('makas', on('ag', 2.15), -21, .92); koy('gicir', on('ag', 1.7), -33, 1.6, .5)                               # ağ ipleri kesilir
for k, d in enumerate((1.75, 2.2, 2.65)): koy('splash', on('birak', d), -23 - k, 1.1 + .08 * k)                                                     # yengeçler suya düşer
koy('suhareket', on('yuz', .8), -27, 1.1, .9); koy('suhareket', on('goc', 1.4), -28, .9, 1.); koy('splash', on('tur', .75), -27, 1.25)
parca('kabarcik', 16.0, 16.35, on('soru', 2.62), -26, 1.5)                                                                                          # yorum balonu
a_, b_ = C['rewind']                                                                                                                                # geri sarma: dia makinesi tıkları + ters sayfa
for q in range(5): koy('sayfa', a_ + (b_ - a_) * (q + .5) / 5, -23, 1.1 + .04 * q, .14, 1.78)
r = yuk('sayfa', .8)[::-1]; L = min(len(r), int((b_ - a_) * SR)); r = r[-L:].copy(); r /= np.abs(r).max(); m = int(.05 * SR); r[:m] *= np.linspace(0, 1, m)[:, None]; r[-m:] *= np.linspace(1, 0, m)[:, None]; O[int(a_ * SR):int(a_ * SR) + L] += r * 10 ** (-20 / 20)
parca('dia', 0., (b_ - a_), (a_ + b_) / 2, -30)
n = int(E * SR)
def yatak(f, tab, gec=.18):
    d = yuk(f); d = d / np.sqrt((d ** 2).mean()); d = 3 * np.tanh(d / 3); g = np.zeros(n)
    for k, db in tab.items(): g[int(C[k][0] * SR):int(C[k][1] * SR)] = 10 ** (db / 20)
    w = int(gec * SR); cs = np.cumsum(np.r_[np.zeros(w), g, np.zeros(w)]); g = (cs[w:] - cs[:-w])[w // 2:w // 2 + n] / w; O[:n] += np.tile(d, (n // len(d) + 1, 1))[:n] * g[:, None]
yatak('kamisci', dict(h1=-34, soru1=-37, kanal=-39, sofra=-37, tur=-38, sonuc=-37, logo=-34))                                                       # sazlıkta büyük kamışçın
yatak('sahil', dict(gemi=-32, birak=-34, kiyi=-36, karis=-33, tur=-39)); yatak('lake', dict(h1=-37, soru1=-39, kanal=-39, sofra=-38, sonuc=-38, logo=-36))
yatak('motor', dict(kanal=-41, tur=-37, logo=-34, gemi=-36)); yatak('gicir', dict(birak=-39))
O = O[:n]; O[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))[:, None]
wavfile.write('fx.wav', SR, np.clip(O, -1, 1).astype(np.float32)); print('fx', round(E, 2), 'tepe %.1f dB' % (20 * np.log10(np.abs(O).max())))
