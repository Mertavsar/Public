#!/usr/bin/env python3
"""Kağıttaki çizimi hareketlendirir. Gerekenler: numpy, Pillow, (video için) ffmpeg.

  python3 canlandir.py foto.jpg eklem.json --kontrol kontrol.png
  python3 canlandir.py foto.jpg eklem.json --hareket dans --cikti dans.mp4
"""
import argparse, json, math, shutil, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

ZORUNLU = ["kafa", "boyun", "kalca"]
KOL = {s: [f"{s}_omuz", f"{s}_dirsek", f"{s}_el"] for s in ("sol", "sag")}
BACAK = {s: [f"{s}_kalca", f"{s}_diz", f"{s}_ayak"] for s in ("sol", "sag")}
HAREKETLER = ["salla", "zipla", "dans", "yuru"]


def hata(m):
    sys.exit("HATA: " + m)


def oku(foto, eklem, boy):
    im = ImageOps.exif_transpose(Image.open(foto)).convert("RGB")
    d = json.loads(Path(eklem).read_text(encoding="utf-8"))
    J = {k: np.array(v, float) for k, v in d["eklemler"].items() if v is not None}
    for k in ZORUNLU:
        if k not in J:
            hata(f"'{k}' eklemi eksik")
    uzuv = [u for g in (KOL, BACAK) for u in g.values() if all(k in J for k in u)]
    if not uzuv:
        hata("en az bir tam kol ya da bacak gerekli")
    W, H = im.size
    for k, v in J.items():
        if not (0 <= v[0] < W and 0 <= v[1] < H):
            hata(f"'{k}' resmin dışında: {v.tolist()} (resim {W}x{H})")
    x0, y0, x1, y1 = d.get("kutu") or [0, 0, W, H]
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    for k, v in J.items():
        if not (x0 <= v[0] <= x1 and y0 <= v[1] <= y1):
            hata(f"'{k}' kutunun dışında kalıyor, kutuyu büyüt")
    o = boy / (y1 - y0)
    im = im.crop((int(x0), int(y0), int(x1), int(y1)))
    im = im.resize((max(8, round(im.width * o)), max(8, round(im.height * o))), Image.LANCZOS)
    J = {k: (v - [x0, y0]) * o for k, v in J.items()}
    return im, J, uzuv


def kemikler(J, uzuv):
    b = [("kalca", "boyun"), ("boyun", "kafa")]
    for u in uzuv:
        b.append(("boyun" if "omuz" in u[0] else "kalca", u[0]))
        b += [(u[0], u[1]), (u[1], u[2])]
    return b


def maske(im, J, bones, esik):
    """Kalem izini zeminden ayırır, içini doldurur, karaktere ait parçayı tutar."""
    H, W = im.height, im.width
    a = np.asarray(im, float)
    k = max(1, H // 90)
    kucuk = im.resize((max(4, W // k), max(4, H // k)), Image.BILINEAR)
    zemin = kucuk.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MedianFilter(9))
    zemin = zemin.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BICUBIC)
    fark = np.asarray(zemin, float) - a
    # Gölge üç kanalı birlikte koyultur, boya renk farkı da yapar.
    iz = (fark.mean(2) > esik) | ((fark.max(2) - fark.min(2)) > esik * .75)
    r = max(1, round(H / 260))
    m = Image.fromarray((iz * 255).astype("uint8")).filter(ImageFilter.MedianFilter(3))
    d = ImageDraw.Draw(m)
    for p, q in bones:
        d.line([tuple(J[p]), tuple(J[q])], fill=255, width=max(3, H // 110))
    m = m.filter(ImageFilter.MaxFilter(2 * r * 2 + 1)).filter(ImageFilter.MinFilter(2 * r * 2 - 1))
    m = m.point(lambda v: 255 if v > 127 else 0)
    # karaktere bağlı parça
    ImageDraw.floodfill(m, tuple(int(v) for v in (J["kalca"] + J["boyun"]) / 2), 128)
    kar = np.asarray(m) == 128
    # dışarıdan doldur: ulaşılamayan yer karakterin içidir
    dis = Image.new("L", (W + 2, H + 2), 0)
    dis.paste(Image.fromarray((kar * 255).astype("uint8")), (1, 1))
    ImageDraw.floodfill(dis, (0, 0), 128)
    return np.asarray(dis)[1:-1, 1:-1] != 128


def doldur(a, bos):
    """Boş yerleri çevredeki kağıttan tamamlar."""
    kat = [(a * ~bos[..., None], (~bos).astype(float))]
    while min(kat[-1][1].shape) > 2:
        c, w = kat[-1]
        h2, w2 = (w.shape[0] + 1) // 2, (w.shape[1] + 1) // 2
        c2, ww = np.zeros((h2, w2, 3)), np.zeros((h2, w2))
        for dy in (0, 1):
            for dx in (0, 1):
                s, t = c[dy::2, dx::2], w[dy::2, dx::2]
                c2[:s.shape[0], :s.shape[1]] += s
                ww[:s.shape[0], :s.shape[1]] += t
        n = np.maximum(ww, 1e-9)
        dolu = ww > 0
        kat.append((c2 / n[..., None] * dolu[..., None], dolu.astype(float)))
    orta = np.median(a[~bos], 0) if (~bos).any() else np.array([235., 235, 235])
    c, w = kat[-1]
    ust = c * w[..., None] + orta * (1 - w[..., None])
    for c, w in reversed(kat[:-1]):
        b = np.stack([np.asarray(Image.fromarray(ust[..., i].astype("float32")).resize(
            (w.shape[1], w.shape[0]), Image.BILINEAR)) for i in range(3)], -1)
        ust = c * w[..., None] + b * (1 - w[..., None])
    return ust


def sahne(im, m, J):
    """Karakteri kağıttan kaldırır, çevresine hareket payı ekler."""
    H, W = m.shape
    ys, xs = np.nonzero(m)
    bh = ys.max() - ys.min() + 1
    ust = int(max(0, .42 * bh - ys.min()))
    alt = int(max(0, .12 * bh - (H - ys.max())))
    yan = int(max(0, .30 * bh - min(xs.min(), W - xs.max())))
    a = np.zeros((H + ust + alt, W + 2 * yan, 3))
    bos = np.ones(a.shape[:2], bool)
    r = max(3, H // 90) | 1
    gen = np.asarray(Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.MaxFilter(2 * r + 1))) > 0
    a[ust:ust + H, yan:yan + W] = np.asarray(im, float)
    ic = np.zeros_like(gen)
    ic[2:-2, 2:-2] = True
    bos[ust:ust + H, yan:yan + W] = gen | ~ic
    zem = doldur(a, bos)
    yum = np.asarray(Image.fromarray(zem.clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(r)), float)
    acik = np.zeros(bos.shape)
    acik[bos] = 1
    acik = np.asarray(Image.fromarray((acik * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(r / 2)), float)[..., None] / 255
    gren = np.random.default_rng(1).normal(0, 1.3, bos.shape)[..., None]
    zem = zem * (1 - acik) + (yum + gren) * acik
    return zem, np.array([yan, ust], float), {k: v.copy() for k, v in J.items()}


class Kukla:
    def __init__(self, im, m, J, uzuv):
        self.J, self.uzuv, self.bones = J, uzuv, kemikler(J, uzuv)
        H, W = m.shape
        ys, xs = np.nonzero(m)
        self.bh = ys.max() - ys.min() + 1
        c = max(6, self.bh / 46)
        nx, ny = int(W / c) + 2, int(H / c) + 2
        ad, V, T = {}, [], []

        def v(i, j):
            if (i, j) not in ad:
                ad[i, j] = len(V)
                V.append((i * c, j * c))
            return ad[i, j]
        for j in range(ny):
            for i in range(nx):
                y0, x0 = int(j * c), int(i * c)
                if m[y0:int(y0 + c) + 1, x0:int(x0 + c) + 1].any():
                    p, q, r, s = v(i, j), v(i + 1, j), v(i + 1, j + 1), v(i, j + 1)
                    T += [(p, q, r), (p, r, s)] if (i + j) % 2 else [(p, q, s), (q, r, s)]
        self.V, self.T = np.array(V), np.array(T)
        al = Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(.8))
        self.tex = np.dstack([np.asarray(im, float), np.asarray(al, float)])
        # köşe -> kemik ağırlığı
        D = []
        for p, q in self.bones:
            a, b = J[p], J[q]
            t = np.clip(((self.V - a) @ (b - a)) / max(1e-6, (b - a) @ (b - a)), 0, 1)
            D.append(np.linalg.norm(self.V - (a + t[:, None] * (b - a)), axis=1))
        D = np.array(D).T
        w = 1 / (D + .012 * self.bh) ** 4
        self.w = w / w.sum(1, keepdims=True)
        en = D.argmin(1)
        kat = np.array([1, 1] + [2 if "omuz" in u[0] else 0 for u in uzuv for _ in range(3)])
        self.T = self.T[np.argsort(kat[en[self.T]].max(1), kind="stable")]
        # olabildiğince katı biçim değiştirme (Sorkine ve Alexa, 2007)
        E = {tuple(sorted(e)) for t in self.T for e in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))}
        self.E = np.array(sorted(E))
        n = len(self.V)
        L = np.zeros((n, n))
        i, j = self.E.T
        L[i, j] = L[j, i] = -1
        L[np.arange(n), np.arange(n)] = -L.sum(1)
        # iğneler: kemik üstündeki noktalar
        P = []
        for k, (p, q) in enumerate(self.bones):
            for t in np.linspace(0, 1, 6):
                x = J[p] * (1 - t) + J[q] * t
                d = np.linalg.norm(self.V - x, axis=1)
                for e in np.argsort(d)[:2]:
                    if d[e] < 1.5 * c:
                        P.append((e, k))
        P = sorted(set(P))
        self.pi, self.pk = np.array([p[0] for p in P]), np.array([p[1] for p in P])
        self.g = 1.5
        np.add.at(L, (self.pi, self.pi), self.g)
        self.inv = np.linalg.inv(L + 1e-6 * np.eye(n))
        self.e0 = self.V[j] - self.V[i]
        self.nn = n

    def poz(self, ac, egim=0.):
        """Hedef açılar: 0 aşağı, 90 dışa, 180 yukarı. (ust, alt) çifti."""
        J, Y, R = self.J, {}, {}

        def don(v, t):
            c, s = math.cos(t), math.sin(t)
            return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])
        Y["kalca"] = J["kalca"].copy()
        Y["boyun"] = Y["kalca"] + don(J["boyun"] - J["kalca"], egim)
        R["kalca", "boyun"] = egim
        ke = egim * .4 + ac.get("kafa", 0)
        Y["kafa"] = Y["boyun"] + don(J["kafa"] - J["boyun"], ke)
        R["boyun", "kafa"] = ke
        for u in self.uzuv:
            kol = "omuz" in u[0]
            kok, kt = ("boyun", egim) if kol else ("kalca", egim * .3)
            Y[u[0]] = Y[kok] + don(J[u[0]] - J[kok], kt)
            R[kok, u[0]] = kt
            yon = -1 if J[u[0]][0] < (J["kalca"][0] + J["boyun"][0]) / 2 else 1
            hed = ac.get(("kol" if kol else "bacak", yon))
            for n, (p, q) in enumerate(((u[0], u[1]), (u[1], u[2]))):
                b = J[q] - J[p]
                dur = math.atan2(b[0] * yon, b[1])
                if hed is None:
                    t = kt
                else:
                    h = hed[n]
                    if h[0] == "mutlak":
                        d = math.radians(h[1]) - dur
                        d = (d + math.pi) % (2 * math.pi) - math.pi
                    else:
                        d = math.radians(h[1])
                    t = -yon * d
                Y[q] = Y[p] + don(b, t)
                R[p, q] = t
        return Y, R

    def coz(self, Y, R):
        X = np.zeros((self.nn, 2))
        hed = np.zeros((len(self.pi), 2))
        for k, (p, q) in enumerate(self.bones):
            t = R[p, q]
            M = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
            x = (self.V - self.J[p]) @ M.T + Y[p]
            X += self.w[:, k:k + 1] * x
            s = self.pk == k
            hed[s] = x[self.pi[s]]
        i, j = self.E.T
        for _ in range(6):
            e = X[j] - X[i]
            C = np.zeros((self.nn, 2))
            a = (self.e0 * e).sum(1)
            b = self.e0[:, 0] * e[:, 1] - self.e0[:, 1] * e[:, 0]
            for v in (i, j):
                np.add.at(C, v, np.stack([a, b], 1))
            C /= np.maximum(np.linalg.norm(C, axis=1, keepdims=True), 1e-9)
            c, s = (C[i] + C[j]).T / 2
            r = np.stack([c * self.e0[:, 0] - s * self.e0[:, 1], s * self.e0[:, 0] + c * self.e0[:, 1]], 1)
            B = np.zeros((self.nn, 2))
            np.add.at(B, j, r)
            np.add.at(B, i, -r)
            np.add.at(B, self.pi, self.g * hed)
            X = self.inv @ B
        return X

    def ciz(self, X, boyut):
        W, H = boyut
        C, A = np.zeros((H, W, 3), "float32"), np.zeros((H, W), "float32")
        tx = self.tex.astype("float32")
        th, tw = tx.shape[:2]
        for t in self.T:
            p, s = X[t], self.V[t]
            x0, y0 = np.floor(p.min(0)).astype(int)
            x1, y1 = np.ceil(p.max(0)).astype(int) + 1
            x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
            if x1 <= x0 or y1 <= y0:
                continue
            (ax, ay), (bx, by), (cx, cy) = p
            d = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(d) < 1e-6:
                continue
            gx, gy = np.arange(x0, x1) - cx, (np.arange(y0, y1) - cy)[:, None]
            u = ((by - cy) * gx + (cx - bx) * gy) / d
            v = ((cy - ay) * gx + (ax - cx) * gy) / d
            ic = (u >= -1e-4) & (v >= -1e-4) & (u + v <= 1.0001)
            if not ic.any():
                continue
            u, v = u[ic], v[ic]
            q = u[:, None] * s[0] + v[:, None] * s[1] + (1 - u - v)[:, None] * s[2]
            q = np.clip(q, 0, [tw - 1.001, th - 1.001])
            xi, yi = q[:, 0].astype(int), q[:, 1].astype(int)
            fx, fy = (q[:, 0] - xi)[:, None], (q[:, 1] - yi)[:, None]
            r = (tx[yi, xi] * (1 - fx) + tx[yi, xi + 1] * fx) * (1 - fy) + \
                (tx[yi + 1, xi] * (1 - fx) + tx[yi + 1, xi + 1] * fx) * fy
            a = r[:, 3:] / 255
            Y, Z = C[y0:y1, x0:x1], A[y0:y1, x0:x1]
            Y[ic] = r[:, :3] * a + Y[ic] * (1 - a)
            Z[ic] = a[:, 0] + Z[ic] * (1 - a[:, 0])
        return C, A


def hareket(ad, t):
    """t saniyesindeki açılar, eğim, kayma (boya oranla) ve zıplama."""
    S, m = math.sin, lambda v: ("mutlak", v)
    g = lambda v: ("goreli", v)
    pi = math.pi
    if ad == "salla":
        s = S(2 * pi * 1.5 * t)
        return ({("kol", 1): (m(128 + 6 * s), m(158 + 30 * s)), ("kol", -1): (m(28 + 4 * S(pi * t)), m(20 + 6 * S(pi * t))),
                 "kafa": .07 * S(pi * 1.5 * t)}, .035 * S(pi * 1.5 * t), 0, 0)
    if ad == "zipla":
        f = t % 1.
        hava = .30 * 4 * ((f - .3) / .5) * (1 - (f - .3) / .5) if .3 < f < .8 else 0
        ini = f - .8 if f >= .8 else f + .2
        cok = S(pi * min(1, ini / .5)) if ini < .5 else 0
        ac = 55 + 90 * min(1, hava / .2) - 25 * cok
        ay = 26 * min(1, hava / .22)
        b = (g(34 * cok + ay), g(-30 * cok + ay * .4))
        return ({("kol", 1): (m(ac), m(ac + 18)), ("kol", -1): (m(ac), m(ac + 18)),
                 ("bacak", 1): b, ("bacak", -1): b}, 0, 0, hava)
    if ad == "dans":
        w = 2 * pi * t
        s, c = S(w), S(2 * w)
        return ({("kol", 1): (m(100 + 45 * s), m(130 + 50 * s)), ("kol", -1): (m(100 - 45 * s), m(130 - 50 * s)),
                 ("bacak", 1): (g(14 + 20 * max(0, s)), g(-16 * max(0, s))),
                 ("bacak", -1): (g(14 + 20 * max(0, -s)), g(-16 * max(0, -s))),
                 "kafa": -.13 * s}, .13 * s, .07 * s, .035 * abs(c))
    w = 2 * pi * 1.1 * t  # yuru
    s, c = S(w), math.cos(w)
    # yürüyüş sağa: iki bacak aynı yöne savrulur
    return ({("kol", 1): (g(-32 * s), g(-40 * s)), ("kol", -1): (g(-32 * s), g(-40 * s)),
             ("bacak", 1): (g(22 * s), g(22 * s - 26 * max(0, c))),
             ("bacak", -1): (g(22 * s), g(22 * s + 26 * max(0, -c))),
             "kafa": .05 * S(2 * w)}, .05 + .03 * S(2 * w), None, 0)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("foto"), a.add_argument("eklem")
    a.add_argument("--hareket", default="dans", choices=HAREKETLER)
    a.add_argument("--cikti", default="canli.mp4")
    a.add_argument("--kontrol", help="yalnızca maskeyi ve eklemleri çizip dur")
    a.add_argument("--sure", type=float, default=6)
    a.add_argument("--fps", type=int, default=24)
    a.add_argument("--boy", type=int, default=800, help="çizimin işlendiği yükseklik")
    a.add_argument("--esik", type=float, default=22, help="soluk kalemde düşür, gölgeli kağıtta yükselt")
    a.add_argument("--kol", default="sag", choices=["sol", "sag"], help="salla hareketinde sallanan kol")
    a.add_argument("--saydam", help="saydam PNG karelerini bu klasöre yaz")
    a = a.parse_args()

    im, J, uzuv = oku(a.foto, a.eklem, a.boy)
    bones = kemikler(J, uzuv)
    m = maske(im, J, bones, a.esik)
    oran = m.mean()
    if a.kontrol:
        o = np.asarray(im, float)
        o[~m] = o[~m] * .35
        o = Image.fromarray(o.astype("uint8"))
        d = ImageDraw.Draw(o)
        for p, q in bones:
            d.line([tuple(J[p]), tuple(J[q])], fill=(255, 60, 60), width=4)
        for k, v in J.items():
            d.ellipse([*(v - 6), *(v + 6)], fill=(60, 255, 160))
            d.text(tuple(v + 8), k, fill=(255, 255, 0))
        o.save(a.kontrol)
        print(f"{a.kontrol} yazıldı. Karakter alanın %{oran * 100:.0f}'i.")
        return
    if oran > .85:
        hata("zemin karakterden ayrılamadı. --esik yükselt ya da kutuyu düzelt")

    zem, kay, _ = sahne(im, m, J)
    k = Kukla(im, m, J, uzuv)
    H, W = zem.shape[:2]
    W, H = W // 2 * 2, H // 2 * 2
    zem = zem[:H, :W]
    ayak = [u[2] for u in uzuv if "ayak" in u[2]]
    yer = max(J[u][1] for u in ayak) if ayak else np.nonzero(m)[0].max()
    n = max(1, round(a.sure * a.fps))
    mp4 = a.cikti.lower().endswith(".mp4") and shutil.which("ffmpeg")
    if a.saydam:
        Path(a.saydam).mkdir(parents=True, exist_ok=True)
    elif mp4:
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(a.fps), "-i", "-", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                              "-movflags", "+faststart", a.cikti], stdin=subprocess.PIPE)
    kare = []
    for f in range(n):
        t = f / a.fps
        ac, egim, dx, zip_ = hareket(a.hareket, t)
        if a.hareket == "salla" and a.kol == "sol":
            ac["kol", 1], ac["kol", -1], egim, ac["kafa"] = ac["kol", -1], ac["kol", 1], -egim, -ac["kafa"]
        Y, R = k.poz(ac, egim)
        X = k.coz(Y, R)
        taban = max(Y[u][1] for u in ayak) if ayak else yer
        if dx is None:  # yürüyüş: soldan gir, sağdan çık
            dx = 0 if a.saydam else (-.5 + f / n) * (W + k.bh * .9) / k.bh - (kay[0] + J["kalca"][0] - W / 2) / k.bh
        X = X + kay + [dx * k.bh, yer - taban - zip_ * k.bh]
        C, A = k.ciz(X, (W, H))
        if a.saydam:
            r = np.where(A[..., None] > 0, C / np.maximum(A[..., None], 1e-3), 0)
            Image.fromarray(np.dstack([r, A * 255]).clip(0, 255).astype("uint8"), "RGBA").save(f"{a.saydam}/{f:04d}.png")
            continue
        sy, sx = max(2, H // 130), max(2, H // 160)
        g = np.zeros_like(A)
        g[sy:, sx:] = A[:-sy, :-sx]
        g = np.asarray(Image.fromarray((g * 255).clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(H / 150)), float) / 255
        out = (zem * (1 - .32 * g[..., None])) * (1 - A[..., None]) + C
        out = out.clip(0, 255).astype("uint8")
        if mp4:
            p.stdin.write(out.tobytes())
        else:
            kare.append(Image.fromarray(out).resize((W // 2, H // 2), Image.LANCZOS))
    if a.saydam:
        print(f"{n} saydam kare: {a.saydam}")
    elif mp4:
        p.stdin.close()
        if p.wait():
            hata("ffmpeg videoyu yazamadı")
        print(f"{a.cikti} hazır: {W}x{H}, {n / a.fps:.1f} sn")
    else:
        yol = str(Path(a.cikti).with_suffix(".gif"))
        kare[0].save(yol, save_all=True, append_images=kare[1:], duration=1000 // a.fps, loop=0)
        print(f"{yol} hazır (ffmpeg yok, GIF yazıldı)")


if __name__ == "__main__":
    main()
