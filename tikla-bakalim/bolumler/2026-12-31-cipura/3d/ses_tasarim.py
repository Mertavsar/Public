# Ses tasarımı: temel katman Python + numpy sentezi, üstüne CC0 Wyzowl SFX Kit (3d-kit/sfx-kit) vuruş/geçiş katmanı. Anlar olay.json + sahne.json'dan = animasyon kodunun kendi zamanları.
# çıktı: ../ses/tasarim.wav (müzik+efekt), mix.wav (seslendirmeyle son hal), ../ses-listesi.md
import json, os, subprocess, wave, numpy as np
SR = 48000; S = json.load(open('sahne.json')); J = json.load(open('olay.json')); E = json.load(open('tl.json'))['END']; N = int(E * SR); PAY = 3 * SR
G = np.random.default_rng(7); TA = 2 * np.pi; ss = lambda d: np.arange(int(d * SR)) / SR; son = lambda f, d: np.sin(TA * f * ss(d))
def bant(x, a, b):                                              # FFT ile yumuşak kenarlı bant geçiren
    f = np.fft.rfftfreq(len(x), 1 / SR); H = 1 / (1 + (a / np.maximum(f, 1)) ** 6) / (1 + (f / b) ** 6); return np.fft.irfft(np.fft.rfft(x) * H, len(x))
gur = lambda d: G.standard_normal(int(d * SR)); nrm = lambda x: x / (np.abs(x).max() + 1e-9)
def ucla(x, a=.004, b=.02): x = x.copy(); m, n = int(a * SR), int(b * SR); x[:m] *= np.linspace(0, 1, m); x[-n:] *= np.linspace(1, 0, n); return x
def oku(f): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-ar', str(SR), '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').reshape(-1, 2).astype(float)
# ---------- 1-9: ses taşları ----------
def fare():
    def vur(k, tiz): t = ss(.05); y = sum(g * np.sin(TA * f * tiz * t + i) * np.exp(-t / s) for i, (f, g, s) in enumerate([(310, .8, .006), (1450, 1, .004), (2750, .8, .003), (4600, .5, .002), (7300, .3, .001)])); y[:int(.0006 * SR)] += 1.2 * G.standard_normal(int(.0006 * SR)); return k * y
    o = np.zeros(int(.16 * SR)); a, b = vur(1, 1), vur(.55, 1.13); o[:len(a)] += a; i = int(.082 * SR); m = min(len(b), len(o) - i); o[i:i + m] += b[:m]; return nrm(o)
def tik(p=1.): t = ss(.09); return nrm(sum(g * np.sin(TA * f * p * t) * np.exp(-t / s) for f, g, s in [(820, 1, .007), (1900, .8, .005), (3900, .5, .003), (6400, .3, .002), (190, .9, .02)]))
def damla(p=1.):
    t = ss(.4); f = p * (520 + 900 * (1 - np.exp(-t / .035))); y = np.sin(TA * np.cumsum(f) / SR) * np.exp(-t / .045)
    for _ in range(5): i = int(G.uniform(.012, .09) * SR); u = ss(.05); q = p * G.uniform(1500, 3400); w = np.sin(TA * np.cumsum(q * (1 + 6 * u)) / SR) * np.exp(-u / .009) * G.uniform(.15, .4); y[i:i + len(w)] += w
    n = bant(gur(.4), 1200, 9000); return nrm(ucla(y + .35 * nrm(n) * np.exp(-t / .018), .001))
def kagit(d=.34, vurus=True):                                   # hışırtı + kırışma taneleri; konma anı = d
    L = d + .2; n = int(L * SR); t = ss(L); ov = np.interp(t, np.linspace(0, L, 26), G.uniform(.15, 1, 26)); y = .5 * nrm(bant(gur(L), 900, 9500))[:n] * ov * np.clip(t / d, 0, 1) ** 1.3 * np.where(t < d, 1, np.exp(-(t - d) / .035))
    for _ in range(26): i = int(G.uniform(.1, 1) * d * SR); m = int(G.uniform(.002, .009) * SR); y[i:i + m] += (nrm(bant(gur(.02), 1600, 12500))[:m] * np.hanning(m) * G.uniform(.2, .8))[:max(0, n - i)]
    if vurus: i = int(d * SR); u = ss(.12); w = nrm(bant(gur(.12), 140, 620)) * np.exp(-u / .03); y[i:i + len(w)] += .9 * w
    return nrm(ucla(y))
def hava(d=.6, f0=300, f1=2600, bas=-1, bit=1, tepe=.5):       # kayan bant geçiren gürültü, kulaktan kulağa
    n = int(d * SR); B = 1024; w = np.hanning(2 * B); o = np.zeros(n + 4 * B); x = G.standard_normal(n + 4 * B); f = np.fft.rfftfreq(2 * B, 1 / SR)
    for i in range(0, n + B, B): k = np.clip(i / n, 0, 1); q = k / tepe if k < tepe else (1 - k) / (1 - tepe); c = f0 * (f1 / f0) ** np.clip(q, 0, 1); o[i:i + 2 * B] += np.fft.irfft(np.fft.rfft(x[i:i + 2 * B] * w) * np.exp(-(np.log2(np.maximum(f, 20) / c) / .75) ** 2), 2 * B)
    o = o[:n]; k = np.arange(n) / n; zarf = np.where(k < tepe, k / tepe, (1 - k) / (1 - tepe)) ** 1.6; return pan(nrm(o * zarf), np.interp(k, [0, 1], [bas, bit]))
def bas(d=.42): t = ss(d); return ucla(np.sin(TA * np.cumsum(45 + 75 * np.exp(-t / .055)) / SR) * np.exp(-t / .13), .002)
def govde(): t = ss(.16); return nrm(bant(gur(.16), 120, 520) * np.exp(-t / .032) + .012 * np.sin(TA * 170 * t) * np.exp(-t / .04))
def cam(f=880, d=1.6): t = ss(d); return nrm(ucla(sum(g * np.sin(TA * f * k * t) * np.exp(-t / s) for k, g, s in [(1, 1, .55), (2.01, .5, .38), (2.76, .38, .27), (5.4, .2, .13), (8.93, .1, .06)]), .001, .1))
def marimba(f=440, d=.8): t = ss(d); y = np.sin(TA * f * t) * np.exp(-t / .2) + .3 * np.sin(TA * 3.93 * f * t) * np.exp(-t / .045) + .1 * np.sin(TA * 9.4 * f * t) * np.exp(-t / .014); y[:int(.003 * SR)] += .25 * G.standard_normal(int(.003 * SR)); return nrm(ucla(y, .0006, .05))
def telli(f, d=1.3, par=.5):                                    # Karplus-Strong (yalnız müzik)
    P = SR / f - .5; n = int(P); b = G.uniform(-1, 1, n); b = par * b + (1 - par) * np.roll(b, 1); out = np.zeros(int(d * SR) + n); out[:n] = b
    for i in range(n, len(out), n - 1 if n > 2 else 1): m = min(n - 1, len(out) - i); s = out[i - n:i - n + m]; q = np.r_[out[i - n - 1] if i > n else 0., s[:-1]]; out[i:i + m] = .4985 * (s + q)
    return nrm(ucla(out[:int(d * SR)], .001, .15))
def pan(x, p): a = (np.asarray(p) + 1) * np.pi / 4; return np.stack([x * np.cos(a), x * np.sin(a)], 1) * 1.2
# ---------- yerleştirme ----------
FX = np.zeros((N + PAY, 2)); MZ = np.zeros((N + PAY, 2)); LIS = []; BUYUK = []
def koy(K, x, t, db, p=0.):
    if x.ndim == 1: x = pan(x, p)
    i = int(round(t * SR)); 
    if i < 0: x = x[-i:]; i = 0
    x = x[:len(K) - i]; K[i:i + len(x)] += x * 10 ** (db / 20)
px = lambda x: float(np.clip((x - 540) / 540, -1, 1)) * .75
def yaz(t, ne, ses): LIS.append((t, ne, ses))
NOT = dict(A3=220., C4=261.63, D4=293.66, E4=329.63, G4=392., A4=440., C5=523.25, E5=659.25, A5=880.)
def uclu(t, p, db=-15): [koy(FX, cam(f), t + i * .11, db + i * .6, p + .12 * (i - 1)) for i, f in enumerate((440, 659.25, 880))]      # La-Mi-La
def konus(t, p, db=0, hv=1):                                     # 3 katman: hava 0,31 sn önce, kâğıt 0,17 sn önce, gövde+bas tam karede
    h = hava(.44, 350, 2300, -p - .4 if p else -.7, p, .7); koy(FX, h, t - .31, -17 + db + hv); koy(FX, kagit(.17), t - .17, -20 + db, p); koy(FX, govde(), t, -13 + db, p); koy(FX, bas(), t, -13 + db, p * .4)
for i, (n, s) in enumerate(S):                                   # geçişler: hareketten 70 ms önce hava başlar; çizgi ekranın ortasındayken en yüksek (0,25. sn)
    g = J['gec'].get(n)
    if g:
        a, b = dict(halka=(-.35, .35), dalga=(-.7, .7), kuyruk=(.95, -.95))[g]; f1 = dict(halka=1900, dalga=1500, kuyruk=3000)[g]; koy(FX, hava(.68, 220, f1, a, b, .47), s - .07, -10); koy(FX, bas(.36), s + .25, -17)
        for k in range(5): koy(FX, damla(G.uniform(.75, 1.5)), s + .1 + k * .075, -26, a + (b - a) * (k + .5) / 5)
        yaz(s, dict(halka='su halkası açılır', dalga='dalga ekranı kaplar', kuyruk='sağdan sola süpürme')[g] + f' → {n}', 'hava + bas + kabarcıklar')
    elif g == '' and n not in ('otuz', 'iki', 'don'): koy(FX, hava(.34, 400, 1700, .5 * (-1) ** i, -.5 * (-1) ** i, .35), s - .07, -18); koy(FX, tik(.8), s, -25); yaz(s, f'düz kesme → {n}', 'kısa hava + tık')
for o in J['olay']:
    t, tip, p = o['t'], o['tip'], px(o['x']); k = o.get('k'); ad = ''
    if tip == 'vurus':
        bu = o.get('buyuk'); konus(t, p, 1.5 if bu else -1.5); ad = 'hava + kâğıt + tok gövde + bas'
        if bu: BUYUK.append(t)
        if o.get('basari'): uclu(t, p); koy(FX, damla(1.1), t, -19, p); ad += ' + damla + cam (La-Mi-La)'
        elif k == 1: koy(FX, cam(659.25, 1.2), t, -18, p); koy(FX, damla(1.2), t, -21, p); ad += ' + damla + cam'
        elif k == 0: koy(FX, marimba(330), t, -15, p); koy(FX, marimba(220), t + .09, -18, p); ad += ' + marimba'
        else: koy(FX, marimba(440), t, -16, p); koy(FX, damla(.9), t, -20, p); ad += ' + marimba + damla'
    elif tip == 'fare': koy(FX, fare(), t, -8, p); koy(FX, govde(), t, -22, p); koy(FX, hava(.2, 500, 1600, p - .3, p, .7), t - .14, -26); ad = 'fare: basma + 82 ms sonra bırakma'
    elif tip == 'basari': uclu(t, p, -16); ad = 'cam, yükselen 3 nota (La-Mi-La)'
    elif tip == 'tarama': h = hava(o['d'] + .1, 700, 5200, -.8, .8, .6); koy(FX, h, t - .07, -18); [koy(FX, cam(f, .9), t + o['d'] * q, -27, -.5 + q) for q, f in ((.3, 1318.5), (.55, 1760), (.8, 2093))]; ad = 'tiz hava + ince cam'
    elif tip == 'geri': koy(FX, tik(1.25 - .06 * o['i']), t, -14, -.5 + .2 * o['i']); koy(FX, hava(.2, 600, 2600, .6, -.6, .8)[::-1], t - .02, -17); ad = 'çark tıkı + ters hava'
    elif tip == 'zum': koy(FX, hava(o['d'] + .25, 160, 1500, -.5, .3, .72), t - .07, -13); koy(FX, kagit(.5, False), t, -27); ad = 'uzun alçalan hava + kâğıt hışırtısı'
    elif tip == 'belir': koy(FX, damla(.8), t, -13, p); koy(FX, cam(587.33, 1.2), t, -19, p); koy(FX, bas(.3), t, -18); koy(FX, hava(.4, 400, 1500, -.4, p, .75), t - .3, -23); ad = 'hava + damla + cam + bas'
    elif tip == 'gecis_balik': koy(FX, hava(.42, 180, 750, p - .4, p + .4), t - .21, -19); koy(FX, damla(G.uniform(.6, 1.)), t, -24, p); ad = 'alçak hava + damla'
    elif tip == 'kirilma': koy(FX, hava(.4, 200, 900, -.5, p, .8), t - .31, -20); [koy(FX, tik(q), t + d, -12 - 2 * j, p + .1 * j) for j, (d, q) in enumerate(((0, 1.3), (.018, 1.75), (.041, 1.1), (.07, 2.1)))]; koy(FX, kagit(.03), t - .03, -13, p); koy(FX, govde(), t, -12, p); koy(FX, bas(.25), t, -18); ad = 'hava + tık demeti + kırışma + gövde'
    elif tip == 'kirik': [koy(FX, tik(G.uniform(1.4, 2.3)), t + j * .03, -20 - j, p) for j in range(3)]; koy(FX, kagit(.04, False), t - .02, -22, p); ad = 'küçük tıklar + kırışma'
    elif tip == 'uc': koy(FX, hava(.33, 500, 2400, -p, p, .85), t - .3, -23); koy(FX, tik(1.2), t, -16, p); koy(FX, damla(1.4), t, -24, p); ad = 'ince hava + tık + damla'
    elif tip == 'cetvel': koy(FX, kagit(.28, False), t - .3, -23, p); [koy(FX, tik(1 + .08 * j), t - .28 + j * .04, -27, -.6 + .18 * j) for j in range(7)]; ad = 'kâğıt + çark tıkları'
    elif tip == 'tik': koy(FX, tik(.85 + .07 * o['i']), t, -15, p); koy(FX, marimba(196 * 2 ** (o['i'] / 6), .5), t, -22, p); ad = 'çark tıkı + marimba'
    elif tip == 'damla': koy(FX, damla(.8 + .14 * o['i']), t, -17, p); koy(FX, marimba([440, 493.88, 587.33, 659.25, 783.99][o['i']], .5), t, -24, p); ad = 'damla + marimba (giderek tiz)'
    elif tip == 'nota': koy(FX, marimba([659.25, 440, 293.66][o['i']]), t, -19 if o.get('hafif') else -14, p); koy(FX, tik(1.1), t, -26, p); koy(FX, hava(.26, 400, 1600, -p, p, .75), t - .2, -25); o.get('hafif') or koy(FX, bas(.3), t, -26 + 4 * o['i']); ad = 'hava + tık + marimba'
    yaz(t, o['ne'], ad)
# ---------- hazır CC0 katman: yükseliş -> sessizlik -> büyük vuruş, her geçişe ayrı ses ----------
KD = '../../../3d-kit/sfx-kit/'; KB = json.load(open(KD + 'bilgi.json')); _o = {}
def hz(a, t, db=0., ad=None):
    if a not in _o: _o[a] = oku(KD + a + '.flac')
    b = KB[a]; koy(FX, _o[a], t - b['at'], db - 3 + b['vo'] * .5); yaz(t, ad or b['ad'], 'arşiv: ' + a)
s0 = dict((n, s) for n, s in S); OL = lambda ne, k=0: [o['t'] for o in J['olay'] if o['ne'] == ne][k]
hz('boom-hit-soft', .03, 1, 'açılış vuruşu'); hz('whoosh-medium-hard', .22, -1, 'çipura öne çıkar')
GS = dict(soru='whoosh-medium-hard', cta='transform-fill', harita='reverse-whoosh-short-soft', gecit='props-splash', ic='whoosh-slow-medium', erkek='whoosh-fast-hard', buyu='whoosh-medium-medium', degis='zip-in-medium', neden='swish-hard', yumurta='props-splash', tart='whoosh-medium-hard', suru='reverse-whoosh-short-soft', yorum='whoosh-medium-medium', logo='appear-flip-slow')
for n, a in GS.items(): hz(a, s0[n] + .25, -1, 'geçişin en hızlı anı → ' + n)
d1, d2, o3 = OL('dişi simgesi'), OL('artık dişi'), OL('balık otuz santimi geçer')
hz('riser-2s-soft', d1, 0, 'gerilim yükselir, "dişi" anında biter'); hz('boom-hit-strong', d1, 2, 'BÜYÜK VURUŞ: dişi olabilir'); hz('shimmer-medium-bright', d1, 0, 'dişi simgesi parlar')
hz('reverse-whoosh-medium-strong', s0['cta'], 0, 'geri sarma biter'); hz('shimmer-short-bright', OL('Abone olundu'), 0, 'Abone olundu')
hz('move-zoom-in', OL('lagün haritada belirir'), 1, 'haritada lagüne varış'); hz('pop-large-bubble', OL('lagün haritada belirir'), 1, 'lagün belirir'); hz('impact-medium-hard', OL('midye kabuğu kırılır'), 1, 'midye kırılır')
for ne in ('sperm bölümü işaretlenir', 'yumurta bölümü işaretlenir'): hz('pop-large-in', OL(ne), 1, ne)
hz('transform-morph', s0['ic'] + .5, 0, 'balığın içi açılır'); hz('riser-1s-soft', o3, 0, '30 cm çizgisine yaklaşır'); hz('boom-hit-medium', o3, 1, 'VURUŞ: 30 cm geçilir')
hz('transform-shrink', s0['degis'] + .55, 0, 'sperm bölümü küçülür'); hz('transform-grow', OL('dişi simgesi büyür'), 1, 'yumurta bölümü büyür')
hz('riser-2s-soft', d2, 0, 'gerilim yükselir, dönüşümle biter'); hz('boom-hit-strong', d2, 2, 'BÜYÜK VURUŞ: artık dişi'); hz('bass-sub-drop-short', d2, -3, 'vuruşun derin tabanı'); hz('shimmer-long-soft', d2, 0, 'dişi simgesi parlar')
hz('impact-heavy-soft', OL('büyük balık'), 0, 'büyük balık'); hz('pop-large-bubble', OL('yorum balonu'), 1, 'yorum balonu'); hz('sting-playful-short', OL('logo'), 1, 'logo')
for o in J['olay']:
    if o['tip'] == 'damla': hz('pop-small-bubble', o['t'], -1, o['ne'])
    if o['tip'] == 'gecis_balik': hz('pop-medium-bubble', o['t'], -4, o['ne'])
SUS = [d1, o3, d2]
# ---------- müzik: 120 vuruş/dk, 4 akor (Am9 F C G), telli desen + yumuşak davul + ince zil ----------
V = .5; DOL = next(s for n, s in S if n == 'soru'); AK = [(110., 220., 261.63, 329.63, 493.88), (87.31, 174.61, 220., 261.63, 329.63), (130.81, 196., 261.63, 329.63, 392.), (98., 196., 246.94, 293.66, 392.)]
TEL = {}; tel = lambda f: TEL.setdefault(f, telli(f)); DES = [1, 3, 2, 4, 1, 3, 4, 2]; t = 0.; i = 0
dv = (lambda t: ucla(np.sin(TA * np.cumsum(48 + 60 * np.exp(-t / .03)) / SR) * np.exp(-t / .09), .003))(ss(.3)); zl = nrm(bant(gur(.07), 7000, 14000) * np.exp(-ss(.07) / .013)); firca = nrm(bant(gur(.12), 1500, 6000) * np.exp(-ss(.12) / .03))
while t < E - .3:
    a = AK[int(t // 4) % 4]; v = i % 8; seyrek = t < 5; dolu = t >= DOL
    if not seyrek or v in (0, 3): koy(MZ, tel(a[DES[v]]), t, -15 - (2 if v % 2 else 0) - (0 if dolu else 2), (-.35, .3, -.15, .45)[v % 4])
    if v == 0 and not seyrek: koy(MZ, tel(a[0]), t, -14, 0)
    if dolu and v % 2 == 0: koy(MZ, dv, t, -15 - (0 if v % 4 == 0 else 4), 0)
    if dolu and v % 4 == 2: koy(MZ, firca, t, -30, .1)
    if dolu and v % 2: koy(MZ, zl, t, -33, .3)
    i += 1; t = i * V / 2
# su altı zemini: süzülmüş gürültü (sentez), yavaş dalgalı
z = np.stack([nrm(bant(gur(len(MZ) / SR + .001)[:len(MZ)], 60, 420)) for _ in range(2)], 1); y = np.arange(len(MZ)) / SR; ZM = z * (10 ** (-27 / 20) * (1 + .4 * np.sin(TA * .13 * y)))[:, None]
cek = np.ones(len(MZ))
for b in BUYUK: d = y - b; cek = np.minimum(cek, 1 - .55 * np.where(d < 0, np.clip(1 + d / .06, 0, 1), np.exp(-np.clip(d - .15, 0, None) / .45)))
for b in SUS: d = y - b; cek *= 1 - .92 * np.clip((d + .5) / .12, 0, 1) * (d < 0)      # büyük vuruştan önce yarım saniye müzik susar
MZ *= np.convolve(cek, np.ones(480) / 480, 'same')[:, None]
# ---------- oda yankısı: 1,5 sn, 220-6500 Hz, iki kanal ayrı ----------
tp = ss(1.5); IR = np.stack([bant(gur(1.5), 220, 6500) * np.exp(-tp / .22) for _ in range(2)], 1); IR /= np.sqrt((IR ** 2).sum(0))
def yanki(x): L = len(x) + len(IR); M = 1 << int(np.ceil(np.log2(L))); return np.stack([np.fft.irfft(np.fft.rfft(x[:, c], M) * np.fft.rfft(IR[:, c], M), M)[:len(x)] for c in (0, 1)], 1)
MUZIK = os.environ.get("MUZIK") == "1"      # kullanıcı müziği istemedi (2026-12-31): kapalı, yalnız su altı zemini kalır
KM = .68 * (MZ * MUZIK + ZM); KE = 1.1 * FX; TAS = KM + KE + .7 * .35 * yanki(KE + .35 * KM)
def kaydet(f, x): x = np.clip(x, -1, 1); w = wave.open(f, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); w.close()
def bitir(x): x = x[:N].copy(); m = SR // 2; x[-m:] *= (np.cos(np.linspace(0, np.pi, m)) * .5 + .5)[:, None]; return x
def usta(gir, cik, I): 
    zin = 'acompressor=threshold=-20dB:ratio=3:attack=8:release=160'
    def olc(ek): e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', gir, '-af', ek + ',ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float(e.split('I:')[-1].split('LUFS')[0])
    g = I - olc(zin)
    for _ in range(2): son_ = f'{zin},volume={g:.2f}dB,aresample=192000,alimiter=limit=0.933:attack=3:release=60:level=false,aresample=48000'; g += I - olc(son_)
    son_ = f'{zin},volume={g:.2f}dB,aresample=192000,alimiter=limit=0.933:attack=3:release=60:level=false,aresample=48000'; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', gir, '-af', son_, '-ar', '48000', '-c:a', 'pcm_s16le', cik], check=True)
T_ = bitir(TAS); kaydet('ham.wav', T_ * .7 / np.abs(T_).max()); usta('ham.wav', '../ses/tasarim.wav', -15)
vo = oku('../ses/vo.wav'); vo = np.r_[vo, np.zeros((max(0, N - len(vo)), 2))][:N]; w = int(.05 * SR); c = np.cumsum(np.r_[np.zeros(w), (vo ** 2).mean(1), np.zeros(w)]); zr = np.sqrt((c[w:] - c[:-w])[w // 2:w // 2 + N] / w); vr = np.sqrt((vo[zr > .02] ** 2).mean())
kon = np.convolve((zr > .02).astype(float)[::480], np.hanning(41) / np.hanning(41).sum(), 'same'); kon = np.interp(np.arange(N), np.arange(len(kon)) * 480, kon)   # konuşma varken altlık hafif çekilir
def seviye(x): return np.sqrt((x[:N][zr > .02] ** 2).mean())
A = TAS[:N] * (1 - .32 * kon)[:, None]; HED = float(os.environ.get('ALT', 10)); A *= vr / seviye(A) * 10 ** (-HED / 20) if MUZIK else vr / seviye((TAS[:N] + .68 * MZ[:N]) * (1 - .32 * kon)[:, None]) * 10 ** (-HED / 20)   # müzik gidince efektler yükselmesin
# konuşma bandı kalkanı: 300-4500 Hz'de altlık sesin en az 8 dB altında kalır; bas ve parlaklık dokunulmaz
BM = np.stack([bant(A[:, c], 300, 4500) for c in (0, 1)], 1); w = int(.06 * SR); zf = lambda x: np.sqrt(np.convolve((x ** 2).reshape(len(x), -1).mean(1), np.ones(w) / w, 'same') + 1e-12) if 0 else np.sqrt(np.maximum((lambda c: (c[w:] - c[:-w])[w // 2:w // 2 + N] / w)(np.cumsum(np.r_[np.zeros(w), (x ** 2).reshape(len(x), -1).mean(1), np.zeros(w)])), 1e-12))
sv, sa = zf(bant(vo.mean(1), 300, 4500)), zf(BM); kz = np.where(zr > .012, np.minimum(1, sv * 10 ** (-8 / 20) / sa), 1); kz = np.min([np.roll(kz, q) for q in range(-1920, 1921, 480)], 0); w = int(.03 * SR); kz = (lambda c: (c[w:] - c[:-w])[w // 2:w // 2 + N] / w)(np.cumsum(np.r_[np.ones(w), kz, np.ones(w)])); A -= BM * (1 - np.clip(kz, .12, 1))[:, None]
M = bitir(vo + A); kaydet('ham.wav', M * .8 / np.abs(M).max()); usta('ham.wav', 'mix.wav', -14.5)
LIS.sort(); open('../ses-listesi.md', 'w').write('# Ses listesi (saniye → görüntü → ses)\nTemel katman `3d/ses_tasarim.py` ile numpy\'da üretildi; "arşiv" yazanlar Wyzowl SFX Kit (CC0). Anlar `film.js`den otomatik geliyor.\n\n| sn | görüntü | ses |\n|---|---|---|\n' + ''.join(f'| {t:.2f} | {a} | {b} |\n' for t, a, b in LIS))
W0 = lambda t: 20 * np.log10(np.abs(A[int(t * SR):int((t + .12) * SR)]).max() / np.abs(vo).max() + 1e-9)
print(len(LIS), 'ses anı; büyük vuruşların sese göre tepe seviyesi (dB):', [round(W0(b), 1) for b in BUYUK]); os.remove('ham.wav')
# konuşma netliği: 300-4000 Hz bandında, ses konuşurken altlığın sese göre seviyesi
b1, b2 = bant(vo.mean(1), 300, 4000), bant(A.mean(1), 300, 4000); w = int(.25 * SR); f = [(i / SR, 10 * np.log10((b2[i:i + w] ** 2).mean() / (b1[i:i + w] ** 2).mean() + 1e-9)) for i in range(0, N - w, w) if zr[i:i + w].mean() > .04]
v = np.array([q for _, q in f]); print('konuşma bandında altlık: ortanca %.1f dB, en yüksek %.1f dB; -6 dB üstü anlar:' % (np.median(v), v.max()), [(round(t, 1), round(q, 1)) for t, q in f if q > -6])
