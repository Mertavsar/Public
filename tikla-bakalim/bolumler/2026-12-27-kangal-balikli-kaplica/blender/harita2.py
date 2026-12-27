# sınırları net Türkiye haritası: gerçek il ve ülke sınırları (amCharts geodata turkeyHigh.json), kabartma temsili
import json, collections, math, numpy as np
from orman import *
L0, L1, B0, B1 = 25., 47., 17.25506, 67.00998   # kaynak doku
A0, A1 = 22., 63.   # kullanılan bant (merkator)
IL = 'Sivas'
mrc = lambda la: np.degrees(np.log(np.tan(np.pi / 4 + np.radians(la) / 2)))
def iller():
    D = {}
    for x in json.load(open('turkeyHigh.json'))['features']: G = x['geometry']; P = G['coordinates'] if G['type'] == 'MultiPolygon' else [G['coordinates']]; D[x['properties']['name']] = [np.round(np.array(r, float), 4) for p in P for r in p]
    return D
def doku_yap():
    """zemin: Türkiye canlı, komşular soluk, deniz koyu ve düz"""
    from PIL import Image, ImageDraw; from scipy.ndimage import gaussian_filter as gf
    im = Image.open('tex/h_tr.jpg'); w, h = im.size; K = 1.5; im = im.crop((0, int((B1 - A1) / (B1 - B0) * h), w, int((B1 - A0) / (B1 - B0) * h))); w, h = im.size; im = im.resize((int(w * K), int(h * K)), Image.LANCZOS); w, h = im.size; m = Image.new('L', (w, h), 0); r = Image.new('L', (w, h), 0); dm, dr = ImageDraw.Draw(m), ImageDraw.Draw(r); px = lambda a: list(zip((a[:, 0] - L0) / (L1 - L0) * w, (A1 - mrc(a[:, 1])) / (A1 - A0) * h))
    for n, R in iller().items():
        for a in R: dm.polygon(px(a), fill=255); (dr.polygon(px(a), fill=255) if n == IL else None)
    A = np.asarray(im, np.float32) / 255; M = gf(np.asarray(m, np.float32) / 255, 1.)[..., None]; g = A.mean(-1, keepdims=True); sea = np.clip((A[..., 2:] - A[..., :1] - .02) * 6, 0, 1) * (1 - M); lum = gf(g[..., 0], 5)[..., None]
    tr = np.clip(np.array([.47, .60, .28]) * (.55 + .95 * lum) + (A - lum) * .55, 0, 1); ko = np.clip(np.array([.30, .32, .33]) * (.70 + .5 * lum), 0, 1); dz = np.array([.035, .17, .31]) * (.80 + .9 * lum); O = tr * M + (1 - M) * (dz * sea + ko * (1 - sea)); Image.fromarray((np.clip(O, 0, 1) * 255).astype(np.uint8)).save('tex/h_tr2.jpg', quality=93); Image.fromarray((gf(np.asarray(r, np.float32) / 255, 1.) * 255).astype(np.uint8)).save('tex/v_il.png')
def boru2(P, r, k=6):
    T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; A = np.stack([-T[:, 1], T[:, 0], 0 * T[:, 0]], -1); th = np.linspace(0, 2 * np.pi, k, endpoint=False); return (P[:, None] + r * (A[:, None] * np.cos(th)[None, :, None] + np.array([0, 0, 1.])[None, None] * np.sin(th)[None, :, None])).reshape(-1, 3), grid_faces(len(P), k, True)
def serit(name, S, H, col, em, kapali=False):
    """S: (n,2,2) parçalar; genişlik her karede verilir"""
    a, b = S[:, 0], S[:, 1]; d = b - a; l = np.hypot(*d.T)[:, None] + 1e-9; d = d / l; nr = np.stack([-d[:, 1], d[:, 0]], -1); za, zb = H(a), H(b); m, g = new_mat(name); e = g.add('ShaderNodeEmission'); g.set(e, 0, (*col, 1)); g.set(e, 1, em); o_ = g.add('ShaderNodeOutputMaterial'); g.l.new(e.outputs[0], o_.inputs[0]); n = len(a); o = mesh(name, np.zeros((n * 4, 3)), np.arange(n * 4).reshape(-1, 4), m); o.visible_shadow = False
    def gen(w, dz): v = np.stack([np.c_[a - d * w * .5 - nr * w, za + dz], np.c_[b + d * w * .5 - nr * w, zb + dz], np.c_[b + d * w * .5 + nr * w, zb + dz], np.c_[a - d * w * .5 + nr * w, za + dz]], 1); setco(o, v.reshape(-1, 3))
    return gen
def harita2():
    import os
    if not os.path.exists('tex/h_tr2.jpg'): doku_yap()
    world_flat((.55, .70, .85), .8); sunlight(2.4, (.5, -.4, 0), .02, (1, .98, .94)); H = np.load('tex/h_tr.npy'); h, w = H.shape; H = H[int((B1 - A1) / (B1 - B0) * h):int((B1 - A0) / (B1 - B0) * h)][::2, ::2]; h, w = H.shape; W = Set(); W.h = 10. * (A1 - A0) / (L1 - L0); X, Y = np.meshgrid(np.linspace(-5, 5, w), np.linspace(W.h / 2, -W.h / 2, h)); W.xy = lambda lo, la: ((lo - L0) / (L1 - L0) * 10 - 5, float((mrc(la) - A0) / (A1 - A0) * W.h - W.h / 2)); kz = .045
    P = lambda a: np.stack([(a[:, 0] - L0) / (L1 - L0) * 10 - 5, (mrc(a[:, 1]) - A0) / (A1 - A0) * W.h - W.h / 2], -1)
    def yuk(p): from scipy.ndimage import map_coordinates as mc; return mc(H, [(W.h / 2 - p[:, 1]) / W.h * (h - 1), (p[:, 0] + 5) / 10 * (w - 1)], order=1) * kz
    m, g = new_mat('harita'); uv = g.attr('uvw').outputs['Vector']; t = g.add('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(HERE, 'tex/h_tr2.jpg')); g.set(t, 0, uv); mk = g.add('ShaderNodeTexImage'); mk.image = bpy.data.images.load(os.path.join(HERE, 'tex/v_il.png')); mk.image.colorspace_settings.name = 'Non-Color'; g.set(mk, 0, uv); W.par = g.add('ShaderNodeValue'); c = g.mix(g.math('MULTIPLY', mk.outputs[0], W.par.outputs[0]), t.outputs[0], (.80, .035, .03, 1)); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', c); g.set(b, 'Roughness', .75); g.set(b, 'Emission Color', c); g.set(b, 'Emission Strength', .34); finish(g, b.outputs[0]); mesh('harita', np.stack([X, Y, H * kz], -1).reshape(-1, 3), grid_faces(h, w)[:, ::-1], m, dict(uvw=np.stack([(X + 5) / 10, (Y + W.h / 2) / W.h, 0 * X], -1).reshape(-1, 3)))
    C = collections.Counter(); R = []
    for n, L in iller().items():
        for a in L:
            for p, q in zip(a[:-1], a[1:]): C[tuple(sorted((tuple(p), tuple(q))))] += 1
            if n == IL: R += list(zip(a[:-1], a[1:]))
    f = lambda L: P(np.array(L).reshape(-1, 2)).reshape(-1, 2, 2); dis = f([k for k, v in C.items() if v == 1]); ic = f([k for k, v in C.items() if v > 1]); W.ic = serit('ic', ic, yuk, (1, 1, 1), .75); W.dk = serit('dk', dis, yuk, (.01, .02, .03), 1.); W.ds = serit('ds', dis, yuk, (1, 1, 1), 2.4); W.rz = serit('rz', f(R), yuk, (1, 1, 1), 3.)
    from mathutils.geometry import tessellate_polygon as tp
    a = P(max(iller()[IL], key=len)); a = a[:-1] if np.allclose(a[0], a[-1]) else a; n = len(a); T = np.array([[t for t in q] for q in tp([[Vector((*p, 0)) for p in a]])]); zz = float(np.max(yuk(a))) + .012; V = np.vstack([np.c_[a, np.zeros(n)], np.c_[a, np.ones(n)]]); m, g = new_mat('blok'); nz = g.add('ShaderNodeSeparateXYZ', i_0=g.add('ShaderNodeNewGeometry').outputs['Normal']).outputs[2]; c = g.mix(g.math('GREATER_THAN', g.math('ABSOLUTE', nz), .7), (.30, .008, .010, 1), (.62, .012, .014, 1)); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', c); g.set(b, 'Roughness', .6); g.set(b, 'Emission Color', c); g.set(b, 'Emission Strength', .18); finish(g, b.outputs[0]); W.blok = mesh('blok', V, T + n, m, smooth_=False); i = np.arange(n); j = (i + 1) % n; W.yan = mesh('yan', V, np.stack([i, j, j + n, i + n], -1), m, smooth_=False); W.zz = zz
    e, g = new_mat('kn'); q = g.add('ShaderNodeEmission'); g.set(q, 1, 2.6); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(q.outputs[0], ou.inputs[0]); L_ = np.vstack([a, a[:1]]); W.kn, fk = None, None; pk, fk = boru2(np.c_[L_, np.zeros(len(L_))], .006); W.kn = mesh('kn', pk, fk, e)
    return W
