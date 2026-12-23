# 8 adımlık düzen: abone bölümü (ses+görüntü+altyazı) 6. sn'den sona, logodan önceye taşınır. Kaynak: cut_eski.json, ../ses/vo.wav, ../ses/captions.json
import json, wave, numpy as np
F = 24; A, B, L = 153 / F, 259 / F, 1748 / F; D = B - A            # sessiz anlardaki kesim noktaları (kare)
w = wave.open('../ses/vo.wav'); r, nc = w.getframerate(), w.getnchannels(); x = np.frombuffer(w.readframes(-1), np.int16).reshape(-1, nc); i = lambda t: round(t * r)
P = [x[:i(A)], x[i(B):i(L)], x[i(A):i(B)], x[i(L):]]; q = int(.006 * r); g = np.linspace(0, 1, q)[:, None]; P = [p.astype(float) for p in P]
for k, p in enumerate(P):
    if k: p[:q] *= g
    if k < 3: p[-q:] *= g[::-1]
y = np.concatenate(P).astype(np.int16); o = wave.open('../ses/vo_yeni.wav', 'wb'); o.setnchannels(nc); o.setsampwidth(2); o.setframerate(r); o.writeframes(y.tobytes()); o.close(); assert len(y) == len(x)
yer = lambda t: t if t < A else t + (L - B) if t < B else t - D if t < L else t
cap = json.load(open('../ses/captions.json')); N = sorted([dict(c, s=round(yer(c['s']), 3), e=round(yer(c['s']) + c['e'] - c['s'], 3)) for c in cap], key=lambda c: c['s']); json.dump(N, open('../ses/captions_yeni.json', 'w'), ensure_ascii=False)
C = json.load(open('cut_eski.json')); O = []; cta = next(c for c in C if c[0] == 'cta')
for n, a, b in C:
    if n == 'cta': continue
    if n == 'harita': O.append([n, cta[1], b - D, 0])
    elif n == 'logo': s = L - D; O.append(['cta', s, a, round(cta[2] * F) - round(a * F)]); O.append([n, a, b, 0])
    elif a < cta[1]: O.append([n, a, b, 0])
    else: O.append([n, a - D, (L if n == 'final' else b) - D, round(D * F)])      # 4. alan: kaynak kare kayması
for p, k in zip(O, O[1:]): assert abs(p[2] - k[1]) < 1e-6, (p, k)
json.dump(O, open('cut.json', 'w')); [print(c[0], round(c[1], 2), round(c[2], 2), c[3]) for c in O if c[0] in ('rewind', 'harita', 'koy2', 'final', 'cta', 'logo')]
