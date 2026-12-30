# gerçek yer dokuları: Copernicus Sentinel-2 (uydu) + AWS Terrain Tiles (yükselti) -> tex/z0..z3.jpg ; kaynak karolar tex/s0..s3
import numpy as np, math; from PIL import Image, ImageDraw; from scipy.ndimage import gaussian_filter as gf
from harita2 import iller, mrc, L0, L1, B0, B1, A0, A1
LA, LO = 39.31145668, 37.47110367
def oku(p): return np.asarray(Image.open(p).convert('RGB'), np.float32) / 255
def ton(A, hm, hs):   # ortalama/yayılım eşleme
    m, s = A.reshape(-1, 3).mean(0), A.reshape(-1, 3).std(0); return (A - m) * (hs / s) + hm
def kaydet(A, p): Image.fromarray((np.clip(A, 0, 1) * 255).astype(np.uint8)).save(p, quality=94)
def yap():
    im = Image.open('tex/h_tr.jpg'); w, h = im.size; K = 5600 / w; im = im.crop((0, int((B1 - A1) / (B1 - B0) * h), w, int((B1 - A0) / (B1 - B0) * h))); W = 5600; H = round(im.size[1] * K); g = np.asarray(im.resize((W, H), Image.LANCZOS), np.float32) / 255; sea = np.clip((g[..., 2:] - g[..., :1] - .02) * 6, 0, 1); lum = g.mean(-1, keepdims=True); kom = (np.array([.40, .34, .24]) * (.45 + 1.0 * lum)) * (1 - sea) + np.array([.012, .075, .15]) * sea
    s = Image.open('tex/s0.jpg'); y0, y1 = (A1 - mrc(42.8)) / (A1 - A0) * H, (A1 - mrc(35.2)) / (A1 - A0) * H; x1 = 21 / 22 * W; s = np.asarray(s.resize((round(x1), round(y1 - y0)), Image.LANCZOS), np.float32) / 255; m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    for R in iller().values():
        for a in R: d.polygon(list(zip((a[:, 0] - L0) / (L1 - L0) * W, (A1 - mrc(a[:, 1])) / (A1 - A0) * H)), fill=255)
    M = np.asarray(m, np.float32) / 255; sh, sw, _ = s.shape; q = np.ones((sh, sw), np.float32); f = 60; ry = np.arange(sh); rx = np.arange(sw); q *= np.clip((ry - .055 * sh) / f, 0, 1)[:, None] * np.clip((.985 * sh - ry) / f, 0, 1)[:, None] * np.clip((.955 * sw - rx) / f, 0, 1)[None]; j = round(y0); q = gf(M, 2.5)[j:j + sh, :sw][..., None]; O = kom; O[j:j + sh, :sw] = O[j:j + sh, :sw] * (1 - q) + s * q
    M = gf(M, 1.5)[..., None]; l = O.mean(-1, keepdims=True); dis = (l + (O - l) * .6) * .75; sea2 = np.clip((O[..., 2:] - O[..., :1] - .01) * 9, 0, 1); O = O * M * 1.06 + (1 - M) * (dis * (1 - sea2) + O * sea2)
    # Tuz Gölü: gerçek beyaz tuz düzlüğü (deniz maskesi yanlış yakaladı)
    px = lambda lo, la: ((lo - L0) / (L1 - L0) * W, (A1 - mrc(la)) / (A1 - A0) * H); cx, cy = px(33.38, 38.76); Y, X = np.mgrid[0:H, 0:W]; r = np.exp(-(((X - cx) / 62) ** 2 + ((Y - cy) / 95) ** 2) ** 2)[..., None] * np.clip((O[..., 2:] - O[..., :1] + .02) * 9, 0, 1); O = O * (1 - r) + np.array([.80, .76, .70]) * r; kaydet(O, 'tex/z0.jpg')
    x, y = px(LO, LA); sat = O; k = math.cos(math.radians(LA)); mpp = (L1 - L0) * 111319.49 * k / W; ust = sat; uR = None
    def yama(T, n_mpp, cx, cy, R): r = int(R / n_mpp); a = T[int(cy) - r:int(cy) + r, int(cx) - r:int(cx) + r].reshape(-1, 3); return a.mean(0), a.std(0)
    B = oku('tex/s1.jpg'); m0, s0 = yama(sat, mpp, x, y, 125e3); c = B.shape[0] / 2; B = ton(B, np.array([.52, .425, .30]), s0 * 1.1); kaydet(B, 'tex/z1.jpg'); m1, s1 = yama(B, 260e3 / B.shape[0], c, c, 12e3)
    C = oku('tex/s2.jpg'); C = np.clip(C, 0, 1) ** 1.35; C = ton(C, np.array([.55, .45, .31]), C.reshape(-1, 3).std(0) * .45); kaydet(C, 'tex/z2.jpg'); c = C.shape[0] / 2; m2, s2 = yama(C, 26e3 / C.shape[0], c, c, 1500); D = oku('tex/s3.png') ** 1.35; D = ton(D, np.array([.56, .465, .32]), D.reshape(-1, 3).std(0) * .45); kaydet(D, 'tex/z3.jpg'); g_ = D.mean(-1, keepdims=True); kaydet(g_ * np.array([1.21, 1.03, .76]) * .55 + D * .45, 'tex/z3.jpg'); g_ = C.mean(-1, keepdims=True); kaydet(g_ * np.array([1.21, 1.03, .76]) * .4 + C * .6, 'tex/z2.jpg'); print(m0, m1, m2, O.shape)
if __name__ == '__main__': yap()
