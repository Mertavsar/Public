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
koy('kdalis', on('h1', .02), -15, .85); koy('cakil', on('h1', 1.05), -30, .7, .5)                                                    # suya düşüş, dibe basış
for n, db, hz in (('soru1', -23, .95), ('yuru', -21, 1.05), ('siyah', -23, .85), ('gemi', -24, .78), ('logo', -26, .72)): koy('splash', on(n, .22), db, hz)   # dalga geçişi
for n, db, hz in (('hayvan', -27, 1.1), ('skaf', -26, .9), ('batik', -25, .8), ('muze', -27, 1.)): koy('kvus', on(n, .30), db, hz); koy('gicir', on(n, .12), db - 7, 1.5, .35)   # lumboz açılır
koy('kdalis', on('tas', .06), -19, 1.1)
parca('suhareket', .5, 2.4, on('hayvan', 1.2), -29); parca('suhareket', .5, 3.0, on('yika', 1.0), -25, 1.1); parca('suhareket', 1., 2.2, on('ip', 1.6), -30, .8)
parca('kabarcik', 16.0, 16.35, on('soru', 2.62), -26, 1.5)                                                                          # yorum balonu
r = yuk('dalgic')[int(20 * SR):int(24 * SR)][::-1]; L = min(len(r), int((C['rewind'][1] - C['rewind'][0]) * SR)); r = r[:L].copy(); w_ = yuk('kdalis', .8)[:L][::-1]; w_ = np.pad(w_, ((0, L - len(w_)), (0, 0))); r = r / np.abs(r).max() * .6 + w_ / np.abs(w_).max() * .7; m = int(.05 * SR); r[:m] *= np.linspace(0, 1, m)[:, None]; r[-m * 3:] *= np.linspace(1, 0, m * 3)[:, None]; k = int(C['rewind'][0] * SR); O[k:k + L] += r.astype(np.float32) * 10 ** (-17 / 20)   # geri sarma: ters çalınan kabarcık + dalış
n = int(E * SR)
def yatak(f, tab, gec=.18):
    d = yuk(f); d = d / np.sqrt((d ** 2).mean()); d = 3 * np.tanh(d / 3); g = np.zeros(n)
    for k, db in tab.items(): g[int(C[k][0] * SR):int(C[k][1] * SR)] = 10 ** (db / 20)
    w = int(gec * SR); cs = np.cumsum(np.r_[np.zeros(w), g, np.zeros(w)]); g = (cs[w:] - cs[:-w])[w // 2:w // 2 + n] / w; O[:n] += np.tile(d, (n // len(d) + 1, 1))[:n] * g[:, None]
yatak('dalgic', {**{k: -29 for k in ('h1', 'h2', 'yuru', 'topla', 'batik')}, 'cta': -33})                                             # dalgıç nefesi ve kabarcıkları
yatak('gicir', dict(skaf=-37, pompa=-37, siyah=-40, soru1=-39, gemi=-35, soru=-42)); yatak('pompa', dict(pompa=-32))                 # tekne gıcırtısı, el pompası
yatak('sahil', dict(soru1=-37, skaf=-39, pompa=-39, siyah=-39, yika=-40, iskele=-35, gemi=-35, kale=-36, soru=-39, logo=-34))        # deniz
O = O[:n]; O[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))[:, None]
wavfile.write('fx.wav', SR, np.clip(O, -1, 1).astype(np.float32)); print('fx', round(E, 2), 'tepe %.1f dB' % (20 * np.log10(np.abs(O).max())))
