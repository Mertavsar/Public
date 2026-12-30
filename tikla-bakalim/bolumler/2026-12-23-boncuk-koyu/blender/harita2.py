# kabartmalı Akdeniz haritaları (gerçek kıyı çizgisi, kabartma ve derinlik rengi temsili)
import numpy as np; from PIL import Image; from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf, zoom; from harita import *
R = np.random.default_rng(4); P = rings('tex/land-10m.json')
def nz(h, w, k):
    o = 0; a = 1.
    for i in range(7): s = k * 2 ** i; g = R.random((int(h / w * s) + 4, s + 4)); o = o + a * zoom(g, (h / (g.shape[0] - 3), w / (g.shape[1] - 3)), order=3)[:h, :w]; a *= .52
    return (o - o.mean()) / o.std()
for ad, L0, L1, a0, a1, w in (('genis', 24., 40., 30., 46.5, 3600), ('yakin', 26.4, 29.6, 34.3, 39.4, 3000)):
    B0, B1 = merc(a0), merc(a1); h = int(w * (B1 - B0) / (L1 - L0)); m = np.asarray(raster(P, w * 2, h * 2, lambda x: (x - L0) / (L1 - L0) * w * 2, lambda y: (B1 - merc(np.clip(y, -80, 84))) / (B1 - B0) * h * 2).resize((w, h), Image.LANCZOS), float) / 255; pd = w / (L1 - L0)
    n = nz(h, w, 9 if ad == 'genis' else 4); n2 = nz(h, w, 26); L = m > .5; dl = edt(L) / pd; ds = edt(~L) / pd
    H = np.minimum(dl, 1.2) ** .6 * (.55 + .42 * np.abs(n)) * 1.0 + .03; H = gf(H * m, 1.2); gy, gx = np.gradient(H * pd * .075); sh = np.clip((-gx * .7 - gy * .7 + 1) / np.sqrt(gx ** 2 + gy ** 2 + 1), .25, 1.7)
    t = np.clip(H / 1.1, 0, 1)[..., None]; lo, mi, hi = np.array([[.36, .43, .22], [.62, .54, .34], [.80, .74, .62]]); C = np.where(t < .45, lo + (mi - lo) * t / .45, mi + (hi - mi) * (t - .45) / .55) * sh[..., None] ** 1.1
    d = np.clip(ds / 1.6, 0, 1) ** .55; d = np.clip(d + .10 * n2 * d, 0, 1)[..., None]; s0, s1, s2 = np.array([[.20, .66, .72], [.045, .32, .50], [.012, .10, .235]]); S = np.where(d < .4, s0 + (s1 - s0) * d / .4, s1 + (s2 - s1) * (d - .4) / .6); gy, gx = np.gradient(gf(n2, 2)); S = S * (1 + np.clip((-gx - gy) * 2.2, -.12, .12))[..., None]
    shd = gf(np.roll(m, (5, 5), (0, 1)), 5)[..., None] * .35; S = S * (1 - shd * (1 - m[..., None])); I = S * (1 - m[..., None]) + C * m[..., None]; ed = np.exp(-((ds * pd) / 2.2) ** 2) * (1 - m); I = I + ed[..., None] * np.array([.5, .55, .5]) * .7
    Image.fromarray((np.clip(I, 0, 1) * 255).astype(np.uint8)).save(f'../kurgu/harita_{ad}.jpg', quality=93); print(ad, w, h)
