# kıyı verisi (Natural Earth, world-atlas) -> dünya dokusu ve harita maskesi
import json, sys, numpy as np, os; from PIL import Image, ImageDraw
def rings(fn):
    d = json.load(open(fn)); sx, sy = d['transform']['scale']; tx, ty = d['transform']['translate']; A = []
    for a in d['arcs']:
        q = np.cumsum(np.array(a), 0); A.append(np.stack([q[:, 0] * sx + tx, q[:, 1] * sy + ty], -1))
    out = []
    for g in d['objects']['land']['geometries']:
        for poly in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]):
            R = []
            for r in poly: R.append(np.concatenate([(A[i] if i >= 0 else A[~i][::-1])[(0 if k == 0 else 1):] for k, i in enumerate(r)]))
            out.append(R)
    return out
merc = lambda la: np.degrees(np.log(np.tan(np.pi / 4 + np.radians(la) / 2)))
def raster(P, w, h, fx, fy):
    im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im)
    for R in P:
        for k, r in enumerate(R):
            if len(r) > 2: d.polygon([(float(a), float(b)) for a, b in zip(fx(r[:, 0]), fy(r[:, 1]))], fill=255 if k == 0 else 0)
    return im
if __name__ == '__main__':
    raster(rings('tex/land-50m.json'), 8192, 4096, lambda x: (x + 180) / 360 * 8192, lambda y: (90 - y) / 180 * 4096).resize((4096, 2048), Image.LANCZOS).save('tex/dunya.png')
    L0, L1, B0, B1 = 9., 33., merc(33.2), merc(46.6); w = 6000; h = int(w * (B1 - B0) / (L1 - L0)); print(w, h, B0, B1)
    raster(rings('tex/land-10m.json'), w, h, lambda x: (x - L0) / (L1 - L0) * w, lambda y: (B1 - merc(np.clip(y, -80, 84))) / (B1 - B0) * h).resize((w // 2, h // 2), Image.LANCZOS).save('tex/akdeniz.png')
