# gerçek kıyı ve göl çizgisi (GSHHS) + akarsular (WDBII); kabartma temsilidir, zirvelerin yeri gerçektir
import numpy as np, sys, zipfile, io; from PIL import Image, ImageDraw; from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf, zoom
WD = sys.argv[1]; Z1 = zipfile.ZipFile(WD + '/basemap_data-2.0.0-py3-none-any.whl'); Z2 = zipfile.ZipFile(WD + '/basemap_data_hires-2.0.0-py3-none-any.whl'); rd = lambda n: next(z for z in (Z2, Z1) if any(n in q for q in z.namelist())).read('mpl_toolkits/basemap_data/' + n)
merc = lambda la: np.degrees(np.log(np.tan(np.pi / 4 + np.radians(la) / 2))); R = np.random.default_rng(4)
def polys(nm, res, box):
    B = rd(f'{nm}_{res}.dat'); out = []
    for l in rd(f'{nm}meta_{res}.dat').decode().splitlines():
        q = l.split(); ty, n, s, no, of, by = int(q[0]), int(q[2]), float(q[3]), float(q[4]), int(q[5]), int(q[6])
        if no < box[2] or s > box[3]: continue
        p = np.frombuffer(B[of:of + by], '<f4').reshape(-1, 2)
        if p[:, 0].max() < box[0] or p[:, 0].min() > box[1]: continue
        out.append((ty, float(q[1]), p))
    return out
def nz(h, w, k):
    o = 0; a = 1.
    for i in range(7): s = k * 2 ** i; g = R.random((int(h / w * s) + 4, s + 4)); o = o + a * zoom(g, (h / (g.shape[0] - 3), w / (g.shape[1] - 3)), order=3)[:h, :w]; a *= .52
    return (o - o.mean()) / o.std()
PEAK = [(42.83, 38.93, 1.5, .13), (42.23, 38.65, .9, .13), (44.30, 39.70, 1.9, .16), (43.87, 39.36, 1.1, .12), (42.98, 38.20, .9, .2), (43.9, 38.0, .9, .3), (41.0, 40.8, .9, .4), (35.45, 38.53, 1.3, .16)]
for ad, L0, L1, a0, a1, w, res, k in (('tr', 25., 47., 17., 55.5, 3000, 'h', 10), ('van', 41.9, 44.5, 37.8, 39.8, 2600, 'f', 5)):
    B0, B1 = merc(a0), merc(a1); h = int(w * (B1 - B0) / (L1 - L0)); fx = lambda x: (x - L0) / (L1 - L0) * w * 2; fy = lambda y: (B1 - merc(np.clip(y, -80, 84))) / (B1 - B0) * h * 2; im = Image.new('L', (w * 2, h * 2), 0); d = ImageDraw.Draw(im); van = Image.new('L', im.size, 0); dv = ImageDraw.Draw(van)
    G = sorted(polys('gshhs', res, (L0, L1, a0, a1)), key=lambda q: q[0])
    for ty, ar, p in G:
        q = list(zip(fx(p[:, 0].astype(float)), fy(p[:, 1].astype(float)))); d.polygon(q, fill=255 if ty in (1, 3) else 0)
        if ty == 2 and abs(p[:, 0].mean() - 43) < .5 and abs(p[:, 1].mean() - 38.65) < .3 and ar > 1500: dv.polygon(q, fill=255); print(ad, 'Van Gölü', ar, 'km²', p.min(0), p.max(0))
    m = np.asarray(im.resize((w, h), Image.LANCZOS), float) / 255; mv = np.asarray(van.resize((w, h), Image.LANCZOS), float) / 255; pd = w / (L1 - L0); L = m > .5; dl = edt(L) / pd; ds = edt(~L) / pd; n = nz(h, w, k * 2); n2 = nz(h, w, 26); X, Y = np.meshgrid(np.linspace(L0, L1, w), np.linspace(B1, B0, h))
    rv = Image.new('L', (w * 2, h * 2), 0); dr = ImageDraw.Draw(rv)
    for ty, ar, p in polys('rivers', res, (L0, L1, a0, a1)): dr.line(list(zip(fx(p[:, 0].astype(float)), fy(p[:, 1].astype(float)))), fill=255, width=7 if ad == 'van' else 3)
    rv = np.asarray(rv.resize((w, h), Image.LANCZOS), float) / 255 * m; sc = 1.2 if ad == 'tr' else .35
    H = np.minimum(dl, sc) ** .6 / sc ** .6 * (.30 + .55 * np.abs(n)) + .03
    for a, b, q, r in PEAK: rr = np.hypot((X - a) * .78, (Y - merc(b)) * .78) / (r * (1.7 if ad == 'tr' else 1.)); H = H + q * .8 * np.exp(-rr * 1.6) * (rr < 5)
    H = gf(H * m, 1.4) * (1 - .5 * gf(rv, 3)); gy, gx = np.gradient(H * pd * (.10 if ad == 'tr' else .055)); sh = np.clip((-gx * .7 - gy * .7 + 1) / np.sqrt(gx ** 2 + gy ** 2 + 1), .3, 1.6); t = np.clip(H / 1.5, 0, 1)[..., None]; lo, mi, hi = np.array([[.30, .40, .17], [.56, .49, .29], [.90, .90, .90]]); C = np.where(t < .5, lo + (mi - lo) * t / .5, mi + (hi - mi) * (t - .5) / .5) * sh[..., None]
    d_ = np.clip(ds / (1.6 if ad == 'tr' else .22), 0, 1) ** .55; d_ = np.clip(d_ + .06 * n2 * d_, 0, 1)[..., None]; s0, s1, s2 = np.array([[.22, .70, .74], [.03, .36, .56], [.012, .13, .30]]); S = np.where(d_ < .4, s0 + (s1 - s0) * d_ / .4, s1 + (s2 - s1) * (d_ - .4) / .6); C = C * (1 - rv[..., None] * .85) + np.array([.16, .62, .78]) * rv[..., None] * .85; I = S * (1 - m[..., None]) + C * m[..., None]; ed = np.exp(-((ds * pd) / 2.2) ** 2) * (1 - m); I = I + ed[..., None] * .35
    Image.fromarray((np.clip(I, 0, 1) * 255).astype(np.uint8)).save(f'tex/h_{ad}.jpg', quality=94); np.save(f'tex/h_{ad}.npy', zoom(H, 700 / w, order=1).astype(np.float32)); Image.fromarray((gf(mv, 1.) * 255).astype(np.uint8)).save(f'tex/v_{ad}.png'); print(ad, w, h, B0, B1)
