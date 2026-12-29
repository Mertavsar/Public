# insan ve skafander dalgıç: eklemler + iki kemikli IK, her karede tüpler yeniden kurulur, voxel remesh kaynaştırır. Birim: metre; yerel x ileri, y sol, z yukarı
from ortak import *
from scipy.interpolate import PchipInterpolator
PI = math.pi; V3 = lambda *a: np.array(a, float)
def rotm(yaw=0., pitch=0., roll=0.):
    """pitch>0 öne eğilir"""
    cy, sy, cp, sp, cr, sr = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch), math.cos(roll), math.sin(roll)
    return np.array([[cy, -sy, 0], [sy, cy, 0], [0, 0, 1]]) @ np.array([[cp, 0, sp], [0, 1, 0], [-sp, 0, cp]]) @ np.array([[1, 0, 0], [0, cr, -sr], [0, sr, cr]])
def ik(a, b, l1, l2, pole):
    d = b - a; D = np.linalg.norm(d) + 1e-9; e = d / D; D = min(D, (l1 + l2) * .999); D = max(D, abs(l1 - l2) + .02); x = (l1 * l1 - l2 * l2 + D * D) / (2 * D); h = math.sqrt(max(l1 * l1 - x * x, 0)); p = pole - e * pole.dot(e); p = p / (np.linalg.norm(p) + 1e-9); return a + e * x + p * h, a + e * D
def tup(P, A, B=None, yan=(0, 1, 0), n=26, m=16, kivrim=0., kf=9., faz=0.):
    """merkez çizgisi P, yan yarıçap A, ön-arka yarıçap B; uçlar yuvarlak"""
    P = np.asarray(P, float); A = np.asarray(A, float); B = A if B is None else np.asarray(B, float); k = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1) + 1e-6)]; k /= k[-1]; q = np.linspace(0, 1, n); f = lambda X: PchipInterpolator(k, X)(q)
    C = f(P); a, b = f(A), f(B); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; Y = np.asarray(yan, float)[None] - T * (T @ np.asarray(yan, float))[:, None]; Y /= np.linalg.norm(Y, axis=1)[:, None] + 1e-9; X = np.cross(Y, T); th = np.linspace(0, 2 * PI, m, endpoint=False); c, s = np.cos(th), np.sin(th)
    if kivrim: w = 1 + kivrim * np.sin(q[:, None] * kf * 6.28 + faz + 1.3 * np.sin(th[None] + faz)) * np.sin(PI * q[:, None]) ** .4
    else: w = np.ones((n, m))
    G = C[:, None] + (Y[:, None] * c[None, :, None] * a[:, None, None] + X[:, None] * s[None, :, None] * b[:, None, None]) * w[..., None]; bas = []; son = []
    for i in range(1, 4): z = i / 3 * PI / 2; r = max(math.cos(z), .02); bas.insert(0, C[0] - T[0] * min(a[0], b[0]) * math.sin(z) + (Y[0] * c[:, None] * a[0] + X[0] * s[:, None] * b[0]) * r); son.append(C[-1] + T[-1] * min(a[-1], b[-1]) * math.sin(z) + (Y[-1] * c[:, None] * a[-1] + X[-1] * s[:, None] * b[-1]) * r)
    return np.concatenate([np.array(bas), G, np.array(son)]).reshape(-1, 3), grid_faces(n + 6, m, True)
def top(c, r, R=None, n=12, m=18):
    """elipsoit"""
    u = np.linspace(.02, PI - .02, n); th = np.linspace(0, 2 * PI, m, endpoint=False); V = np.stack([np.sin(u)[:, None] * np.cos(th)[None] * r[0], np.sin(u)[:, None] * np.sin(th)[None] * r[1], np.cos(u)[:, None] * r[2] * np.ones(m)[None]], -1).reshape(-1, 3); return (V if R is None else V @ np.asarray(R).T) + np.asarray(c), grid_faces(n, m, True)
class Orgu:
    """parçaları tek ağda toplar; vox verilirse kaynaştırır"""
    def __init__(s, name, mat, vox=None, it=4): s.name = name; s.mat = mat; s.vox = vox; s.it = it; s.o = None
    def set(s, parts):
        V = np.concatenate([p[0] for p in parts])
        if s.o is None:
            F = []; b = 0
            for p in parts: F.append(p[1] + b); b += len(p[0])
            s.o = mesh(s.name, V, np.concatenate(F), s.mat)
            if s.vox: md = s.o.modifiers.new('r', 'REMESH'); md.mode = 'VOXEL'; md.voxel_size = s.vox; md.use_smooth_shade = True; q = s.o.modifiers.new('s', 'SMOOTH'); q.iterations = s.it; q.factor = .5
        else: setco(s.o, V)
def ten_mat(c=(.40, .205, .115)):
    m, g = new_mat('ten'); p = g.add('ShaderNodeTexCoord').outputs['Object']; k = g.mix(g.ramp(g.noise(p, 7., 4), [(.35, (0, 0, 0)), (.65, (1, 1, 1))]), (*[v * .82 for v in c], 1), (*[min(1, v * 1.12) for v in c], 1)); finish(g, pbr(g, k, .42, g.bump(g.noise(p, 60., 4), .12, .01), .45)); return m
def kumas_mat(name, c, rough=.9, kir=.35):
    m, g = new_mat(name); p = g.add('ShaderNodeTexCoord').outputs['Object']; n = g.noise(p, 5., 5, .6); k = g.mix(g.math('MULTIPLY', g.ramp(n, [(.40, (0, 0, 0)), (.70, (1, 1, 1))]), kir), (*c, 1), (*[v * .45 for v in c], 1)); finish(g, pbr(g, k, rough, g.bump(g.math('ADD', g.math('MULTIPLY', g.noise(p, 9., 4), 1.), g.math('MULTIPLY', g.noise(p, 90., 2), .12)), .45, .03), .2)); return m
def metal_mat(name, c, rough=.3, yes=.0, m_=1.):
    m, g = new_mat(name); p = g.add('ShaderNodeTexCoord').outputs['Object']; n = g.noise(p, 9., 5, .65); k = g.mix(g.ramp(n, [(.38, (0, 0, 0)), (.66, (1, 1, 1))]), (*c, 1), (*[v * .50 for v in c], 1))
    if yes: k = g.mix(g.math('MULTIPLY', g.ramp(g.noise(p, 5., 6, .7), [(.50, (0, 0, 0)), (.66, (1, 1, 1))]), yes), k, (.10, .30, .24, 1))
    b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', k); g.set(b, 'Metallic', m_); g.set(b, 'Roughness', g.math('MULTIPLY_ADD', n, .35, rough - .1)); g.set(b, 'Normal', g.bump(g.noise(p, 26., 3), .10, .01))
    if FOG['on']: g.set(b, 'Emission Color', k); g.set(b, 'Emission Strength', g.math('MULTIPLY_ADD', caustic(g), .55, .10))
    finish(g, b.outputs[0]); return m
class Insan:
    """çıplak dalgıç / tekneci. pos(...): leğen konumu + gövde açısı; el ve ayak hedefleri dünya koordinatında"""
    OL = dict(kol=.29, on=.27, but=.43, bal=.42)
    def __init__(s, giy=False, sac=(.012, .009, .007), ten=(.40, .205, .115), gomlek=(.72, .70, .64), pan=(.10, .12, .16), kep=None, vox=.013):
        s.giy = giy; s.g = Orgu('govde', ten_mat(ten), vox); s.s = Orgu('sac', simple_mat('sac', sac, .7, caus=False)) if not kep else Orgu('kep', kumas_mat('kep', kep, .9, .1)); s.kep = kep; s.yuz = Orgu('yuz', simple_mat('kil', (.018, .012, .009), .6, caus=False)); s.p = Orgu('pantolon', kumas_mat('pan', pan), vox * 1.3, 6); s.t = Orgu('gomlek', kumas_mat('gom', gomlek), vox * 1.5, 6) if giy else None
    def poz(s, P, R, elL, elR, ayL, ayR, bas=(0., 0.), kL=None, kR=None, dL=None, dR=None, avuc=.3):
        w = lambda x, y, z: P + R @ V3(x, y, z); O = s.OL; f = R @ V3(1, 0, 0); y = R @ V3(0, 1, 0); up = R @ V3(0, 0, 1); T = []; Y = tuple(y)
        T.append(tup([w(0, 0, -.09), w(.005, 0, .02), w(0, 0, .15), w(.015, 0, .30), w(.01, 0, .42), w(0, 0, .49)], [.125, .158, .138, .168, .178, .095], [.085, .112, .092, .115, .105, .07], Y)); T.append(tup([w(0, 0, .47), w(.012, 0, .57), w(.02, 0, .63)], [.062, .054, .05], None, Y, 8, 14))
        Rb = R @ rotm(bas[0], bas[1]); h0 = w(.015, 0, .60); hb = lambda x, y_, z: h0 + Rb @ V3(x, y_, z); T.append(top(hb(.015, 0, .115), (.098, .076, .118), Rb)); T.append(top(hb(.055, 0, .055), (.062, .056, .062), Rb)); T.append(top(hb(.112, 0, .088), (.020, .015, .026), Rb)); T += [top(hb(0, k * .078, .095), (.020, .012, .030), Rb) for k in (-1, 1)]
        s.goz = hb(.10, 0, .12); s.R = R; s.P = P; pant = [tup([w(0, 0, -.10), w(.004, 0, .02), w(0, 0, .10)], [.140, .172, .156], [.10, .126, .110], Y, 14)]; gom = [tup([w(0, 0, -.06), w(0, 0, .04), w(0, 0, .15), w(.014, 0, .30), w(.01, 0, .42), w(0, 0, .50)], [.200, .200, .180, .192, .200, .10], [.160, .158, .128, .135, .126, .078], Y, kivrim=.03, kf=2.5)]; s.el = {}
        for k, el, pol, dr in ((1, elL, kL, dL), (-1, elR, kR, dR)):
            om = w(0, k * .185, .435); d = ik(om, np.asarray(el, float), O['kol'], O['on'], np.asarray(pol, float) if pol is not None else -f * .6 - up * .8 + y * k * .5); T.append(tup([w(0, k * .10, .44), om, lerp(om, d[0], .45), d[0], lerp(d[0], d[1], .35), d[1]], [.060, .068, .050, .043, .046, .029], None, Y)); a = (d[1] - d[0]) / np.linalg.norm(d[1] - d[0]); dr_ = np.asarray(dr, float) / np.linalg.norm(dr) if dr is not None else a
            pn = np.cross(dr_, up); pn = pn / (np.linalg.norm(pn) + 1e-6) if np.linalg.norm(pn) > .1 else y; T.append(tup([d[1], d[1] + dr_ * .05, d[1] + dr_ * .095], [.030, .044, .040], [.022, .019, .015], pn, 8, 12)); s.el[k] = d[1] + dr_ * .10; nz = np.cross(pn, dr_)
            for i in range(4): b0 = d[1] + dr_ * .095 + pn * (i - 1.5) * .021; T.append(tup([b0, b0 + dr_ * .035 + nz * k * .010 * avuc, b0 + dr_ * .068 + nz * k * .045 * avuc], [.0125, .0115, .0095], None, pn, 6, 8))
            b0 = d[1] + dr_ * .03 - pn * .03; T.append(tup([b0, b0 + dr_ * .035 - pn * .022, b0 + dr_ * .065 - pn * .025], [.015, .013, .010], None, pn, 6, 8)); gom.append(tup([w(0, k * .10, .44), om, lerp(om, d[0], .5), lerp(om, d[0], .95)], [.078, .088, .076, .070], None, Y, 14, kivrim=.05, kf=2., faz=k))
        for k, ay in ((1, ayL), (-1, ayR)):
            ay, par = (ay if isinstance(ay, tuple) and len(ay) == 2 else (ay, None)); ka = w(0, k * .092, -.03); d = ik(ka, np.asarray(ay, float), O['but'], O['bal'], f); T.append(tup([ka, lerp(ka, d[0], .3), lerp(ka, d[0], .7), d[0], lerp(d[0], d[1], .32), lerp(d[0], d[1], .7), d[1]], [.088, .090, .068, .054, .061, .044, .037], None, Y)); u = np.asarray(par, float) if par is not None else f; u = u / np.linalg.norm(u)
            ek = (d[1] - d[0]) / np.linalg.norm(d[1] - d[0]); T.append(tup([d[1] - u * .045 + ek * .03, d[1] + u * .05 + ek * .035, d[1] + u * .14 + ek * .045, d[1] + u * .185 + ek * .05], [.032, .038, .046, .032], [.030, .032, .020, .014], Y, 10, 12))
            uc = [ka, lerp(ka, d[0], .3), lerp(ka, d[0], .72)] if not s.giy else [ka, lerp(ka, d[0], .4), d[0], lerp(d[0], d[1], .5), lerp(d[0], d[1], .92)]; pant.append(tup(uc, [.106, .110, .098] if not s.giy else [.106, .108, .084, .078, .072], None, Y, 16, kivrim=.04, kf=2., faz=k))
        s.g.set(T); s.p.set(pant)
        if s.giy: s.t.set(gom)
        s.yuz.set([top(hb(.100, k * .034, .128), (.008, .014, .008), Rb, 6, 8) for k in (1, -1)] + [top(hb(.103, k * .036, .152), (.012, .024, .006), Rb, 6, 8) for k in (1, -1)] + [top(hb(.108, k * .016, .052), (.013, .024, .009), Rb, 6, 8) for k in (1, -1)] + ([top(hb(-.022, 0, .125), (.092, .082, .085), Rb)] if s.kep else []))
        s.s.set([top(hb(-.012, 0, .150), (.104, .087, .098), Rb)] if not s.kep else [top(hb(-.005, 0, .195), (.122, .108, .040), Rb), tup([hb(.07, 0, .180), hb(.13, 0, .172), hb(.165, 0, .160)], [.075, .070, .045], [.010, .008, .006], tuple(Rb @ V3(0, 1, 0)), 8, 12)])
def don_yuz(prof, m=40, ax=1., ay=1.):
    """z ekseni çevresinde döndürülmüş profil: [(r, z)]"""
    p = np.array(prof, float); th = np.linspace(0, 2 * PI, m, endpoint=False); return np.stack([p[:, :1] * np.cos(th) * ax, p[:, :1] * np.sin(th) * ay, np.repeat(p[:, 1:], m, 1)], -1).reshape(-1, 3), grid_faces(len(p), m, True)[:, ::-1]
def egri(P, n): k = np.linspace(0, 1, len(P)); return PchipInterpolator(k, np.array(P, float))(np.linspace(0, 1, n))
def simit(R, r, c, ax, m=36, k=12):
    """ax yönüne bakan halka"""
    ax = np.asarray(ax, float) / np.linalg.norm(ax); u = np.cross(ax, (0, 0, 1.)); u = u / np.linalg.norm(u) if np.linalg.norm(u) > .05 else V3(1, 0, 0); v = np.cross(ax, u); a = np.linspace(0, 2 * PI, m, endpoint=False); b = np.linspace(0, 2 * PI, k, endpoint=False); d = u[None] * np.cos(a)[:, None] + v[None] * np.sin(a)[:, None]
    V = np.asarray(c)[None, None] + d[:, None] * (R + r * np.cos(b))[None, :, None] + ax[None, None] * (r * np.sin(b))[None, :, None]; V = V.reshape(-1, 3); i = np.arange(m)[:, None]; j = np.arange(k)[None]; F = np.stack([i * k + j, i * k + (j + 1) % k, (i + 1) % m * k + (j + 1) % k, (i + 1) % m * k + j], -1).reshape(-1, 4); return V, F
def cubuk(a, b, r, n=4, m=10): return tup([a, b], [r, r], None, (0, 1, .01) if abs(np.asarray(b, float)[1] - np.asarray(a, float)[1]) < .5 * np.linalg.norm(np.asarray(b, float) - np.asarray(a, float)) else (1, 0, .01), n, m)
def toplu(parts):
    V = np.concatenate([p[0] for p in parts]); F = []; b = 0
    for p in parts: F.append(p[1] + b); b += len(p[0])
    return V, np.concatenate(F)
def baslik(par=None):
    """12 cıvatalı bakır dalgıç başlığı + göğüslük. orijin: boyun halkası, x ileri"""
    bak = metal_mat('bakir', (.80, .30, .13), .28, .22); pir = metal_mat('pirinc', (.80, .52, .17), .26, .12); r = bpy.data.objects.new('baslik', None); bpy.context.scene.collection.objects.link(r); r.parent = par
    pr = egri([(.128, .0), (.132, .02), (.150, .07), (.158, .135), (.150, .200), (.118, .255), (.065, .285), (.004, .293)], 46); mesh('kubbe', *don_yuz(pr, 56), bak, parent=r)
    g_ = egri([(.150, -.012), (.158, -.022), (.185, -.045), (.225, -.075), (.250, -.115), (.262, -.165), (.264, -.200)], 30); V, F = don_yuz(g_, 60, .74, 1.); V[:, 2] -= .05 * np.clip(np.abs(V[:, 1]) / .25, 0, 1) ** 2 - .012; mesh('goguslik', V, F, bak, parent=r)
    P = [simit(.140, .014, (0, 0, -.004), (0, 0, 1), 48), simit(.146, .010, (0, 0, .020), (0, 0, 1), 48)]
    for a in np.linspace(0, 2 * PI, 12, endpoint=False): x, y = .74 * .258 * math.cos(a), .258 * math.sin(a); z = -.180 - .05 * (abs(y) / .25) ** 2 + .012; P.append(cubuk((x * .97, y * .97, z), (x * 1.10, y * 1.10, z + .006), .011, 4, 8))
    kn = V3(0, 0, 0); cam = []
    for yon, R in (((1, 0, .02), .060), ((.12, 1, .02), .050), ((.12, -1, .02), .050), ((.70, 0, .75), .042)):
        d = V3(*yon); d /= np.linalg.norm(d); c = V3(0, 0, .135) + d * .150; P += [simit(R + .008, .013, c + d * .012, d), simit(R + .003, .008, c + d * .026, d)]; u = np.cross(d, (0, 0, 1.)); u /= np.linalg.norm(u); v = np.cross(d, u); a = np.linspace(0, 2 * PI, 28, endpoint=False); cam.append((np.r_[(c + d * .019)[None], c + d * .012 + (u[None] * np.cos(a)[:, None] + v[None] * np.sin(a)[:, None]) * R], np.array([[0, i + 1, (i + 1) % 28 + 1] for i in range(28)])))
        if R < .055:
            for q in (-.33, .33): P += [cubuk(c + d * .034 + u * q * R * 1.6 - v * R, c + d * .034 + u * q * R * 1.6 + v * R, .0045, 4, 8), cubuk(c + d * .034 + v * q * R * 1.6 - u * R, c + d * .034 + v * q * R * 1.6 + u * R, .0045, 4, 8)]
    P += [cubuk((-.10, -.07, .20), (-.19, -.11, .235), .022, 6, 14), cubuk((-.10, .07, .20), (-.17, .10, .225), .016, 6, 12), cubuk((.02, -.13, .06), (.035, -.185, .055), .022, 6, 14)]; V, F = toplu(P); mesh('halkalar', V, F, pir, parent=r); m, g = new_mat('cam_'); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', (.010, .022, .026, 1)); g.set(b, 'Roughness', .06); g.set(b, 'Specular IOR Level', .9); g.set(b, 'Coat Weight', 1.); finish(g, b.outputs[0]); V, F = toplu(cam); mesh('camlar', V, F, m, smooth_=False, parent=r); return r
def bot(par=None):
    """bakır burunlu, kurşun tabanlı dalgıç ayakkabısı; orijin bilek, x ileri"""
    r = bpy.data.objects.new('bot', None); bpy.context.scene.collection.objects.link(r); r.parent = par; kur = metal_mat('kursun', (.17, .18, .20), .52, 0., .7); der = kumas_mat('deri_', (.115, .055, .028), .6, .5); pir = metal_mat('pir2', (.72, .40, .16), .32, .15)
    a = np.linspace(0, 2 * PI, 40, endpoint=False); x = .055 + .165 * np.cos(a); y = (.062 + .016 * np.cos(a)) * np.sin(a); R = np.stack([x, y], -1); K = np.array([[1.0, -.118], [1.06, -.112], [1.06, -.082], [1.0, -.076]]); c = np.array([.055, 0]); V = np.concatenate([np.c_[c + (R - c) * k, np.full(40, z)] for k, z in np.r_[[[.02, -.118]], K, [[.02, -.076]]]]); mesh('taban', V, grid_faces(6, 40, True), kur, smooth_=False, parent=r)
    V, F = toplu([tup([(0, 0, .10), (0, 0, .02), (.01, 0, -.045)], [.066, .062, .064], None, (0, 1, 0), 12, 20), tup([(-.045, 0, -.045), (.03, 0, -.035), (.11, 0, -.050), (.17, 0, -.062)], [.060, .064, .066, .048], [.048, .055, .036, .022], (0, 1, 0), 18, 20)]); mesh('saya', V, F, der, parent=r); V, F = tup([(.125, 0, -.052), (.165, 0, -.058), (.200, 0, -.066)], [.071, .064, .040], [.042, .034, .022], (0, 1, 0), 12, 20); mesh('burun', V, F, pir, parent=r)
    V, F = toplu([simit(.067, .007, (0, 0, .045), (0, 0, 1)), simit(.064, .007, (.012, 0, .0), (.35, 0, 1))]); mesh('kayis', V, F, der, parent=r); return r
def yer(o, P, R): o.matrix_world = Matrix(np.r_[np.c_[np.asarray(R), np.asarray(P)], [[0, 0, 0, 1]]].tolist())
class Skaf:
    """başlıklı dalgıç"""
    def __init__(s, vox=.02, file=True):
        s.e = Orgu('elbise', kumas_mat('branda', (.36, .29, .18), .88, .55), vox, 5); s.h = Orgu('eller', ten_mat((.36, .185, .11)), .010, 3); s.b = baslik(); s.a = [bot(), bot()]; s.k = metal_mat('agirlik', (.20, .21, .23), .5, 0., .8); V, F = top((0, 0, 0), (.028, .070, .085), None, 14, 24); V = np.sign(V) * np.abs(V / [.028, .07, .085]) ** .55 * [.028, .07, .085]; s.w = [mesh('agr', V, F, s.k), mesh('agr2', V, F, s.k)]; s.ke = Orgu('kemer', kumas_mat('kem', (.09, .045, .022), .6))
    def poz(s, P, R, elL, elR, ayL, ayR, bas=0., kL=None, kR=None, dL=None, dR=None, yon=None):
        """ayL/ayR: bilek konumu veya (konum, 3x3 yön)"""
        w = lambda x, y, z: P + R @ V3(x, y, z); f, y, up = R[:, 0], R[:, 1], R[:, 2]; Y = tuple(y); T = [tup([w(0, 0, -.10), w(0, 0, .02), w(0, 0, .16), w(.01, 0, .32), w(0, 0, .43)], [.165, .205, .195, .212, .17], [.125, .160, .150, .158, .12], Y, kivrim=.045, kf=2.6)]; H = []; s.el = {}
        for k, el, pol, dr in ((1, elL, kL, dL), (-1, elR, kR, dR)):
            om = w(0, k * .205, .40); d = ik(om, np.asarray(el, float), .30, .28, np.asarray(pol, float) if pol is not None else -f * .6 - up * .7 + y * k * .7); T.append(tup([w(0, k * .10, .40), om, lerp(om, d[0], .5), d[0], lerp(d[0], d[1], .5), d[1]], [.085, .098, .086, .078, .070, .048], None, Y, 30, 18, .075, 5.5, k)); a = (d[1] - d[0]) / np.linalg.norm(d[1] - d[0]); q = np.asarray(dr, float) / np.linalg.norm(dr) if dr is not None else a; pn = np.cross(q, up); pn = pn / np.linalg.norm(pn) if np.linalg.norm(pn) > .1 else y; nz = np.cross(pn, q)
            H.append(tup([d[1] - a * .02, d[1] + q * .055, d[1] + q * .10], [.034, .046, .042], [.027, .021, .017], pn, 8, 12)); H += [tup([d[1] + q * .10 + pn * (i - 1.5) * .022, d[1] + q * .135 + pn * (i - 1.5) * .022 + nz * k * .006, d[1] + q * .170 + pn * (i - 1.5) * .022 + nz * k * .028], [.0135, .0125, .010], None, pn, 6, 8) for i in range(4)]; b0 = d[1] + q * .035 - pn * .03; H.append(tup([b0, b0 + q * .035 - pn * .024, b0 + q * .065 - pn * .028], [.016, .014, .011], None, pn, 6, 8)); s.el[k] = d[1] + q * .10
        for i, (k, ay) in enumerate(((1, ayL), (-1, ayR))):
            p, Rb = ay if isinstance(ay, tuple) and len(ay) == 2 else (ay, R if yon is None else yon); p = np.asarray(p, float); ka = w(0, k * .105, -.04); d = ik(ka, p, .43, .41, f); T.append(tup([ka, lerp(ka, d[0], .5), d[0], lerp(d[0], d[1], .4), lerp(d[0], d[1], .92)], [.125, .118, .100, .098, .070], None, Y, 34, 18, .07, 5.5, 2 * k)); yer(s.a[i], d[1], Rb)
        s.e.set(T); s.h.set(H); Rb = R @ rotm(0, bas); yer(s.b, w(.01, 0, .53), Rb); yer(s.w[0], w(.200, 0, .22), R); yer(s.w[1], w(-.195, 0, .22), R); V, F = simit(1., .10, (0, 0, 0), (0, 0, 1), 40, 10); V = V * [.172, .212, .24]; s.ke.set([(V @ R.T + w(0, 0, .055), F)]); s.hort = w(.01, 0, .53) + Rb @ V3(-.19, -.11, .235); s.vana = w(.01, 0, .53) + Rb @ V3(.04, -.20, .06); s.P = P; s.R = R; return s
def kafa_():
    """başlık takılmadan önceki dalgıç başı; orijin başlıkla aynı"""
    r = bpy.data.objects.new('kafa', None); bpy.context.scene.collection.objects.link(r); I = np.eye(3); g = Orgu('kafa', ten_mat(), .009); g.set([tup([(0, 0, -.12), (.005, 0, -.02), (.01, 0, .06)], [.085, .062, .056], None, (0, 1, 0), 10, 16), top((.015, 0, .150), (.098, .076, .118)), top((.055, 0, .090), (.062, .056, .062)), top((.112, 0, .123), (.020, .015, .026))] + [top((0, k * .078, .130), (.020, .012, .030)) for k in (1, -1)]); h = Orgu('kafas', simple_mat('kil2', (.018, .012, .009), .6, caus=False)); h.set([top((-.012, 0, .185), (.104, .087, .098))] + [top((.100, k * .034, .163), (.008, .014, .008), None, 6, 8) for k in (1, -1)] + [top((.103, k * .036, .187), (.012, .024, .006), None, 6, 8) for k in (1, -1)] + [top((.108, k * .016, .087), (.013, .024, .009), None, 6, 8) for k in (1, -1)]); g.o.parent = r; h.o.parent = r; return r
class Ip:
    def __init__(s, r=.018, c=(.10, .045, .025), n=70, bog=True, rough=.55):
        m, g = new_mat('ip'); a = g.attr('boy').outputs['Fac']; k = g.math('SINE', g.math('MULTIPLY', a, 420.)); col = g.mix(g.math('MULTIPLY_ADD', k, .3, .35), (*c, 1), (*[v * .4 for v in c], 1)); finish(g, pbr(g, col, rough, g.bump(k, .5, .006) if bog else None, .35)); s.r = r; s.n = n; s.m = m; s.o = None
    def set(s, P):
        V, F = tup(P, [s.r] * len(P), None, (.31, .9, .2), s.n, 10)
        if s.o is None: s.o = mesh('ip', V, F, s.m, dict(boy=np.repeat(np.linspace(0, 1, s.n + 6), 10)))
        else: setco(s.o, V)
KV = None
def kabarcik_mat():
    m, g = new_mat('kab'); e = g.add('ShaderNodeEmission'); g.set(e, 0, (.72, .97, 1., 1)); g.set(e, 1, 1.05); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY_ADD', g.math('POWER', g.add('ShaderNodeLayerWeight', i_0=.45).outputs['Facing'], 1.6), .85, .10)); tr = g.add('ShaderNodeBsdfTransparent'); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); finish(g, mx.outputs[0]); return m
class Kabar:
    """kabarcıklar: kaynak(t) noktasından doğar, yükselir, büyür. patla: t=0 anında toplu bulut"""
    def __init__(s, n=160, r=(.008, .035), v=.9, sac=.10, seed=3, omur=3., patla=False):
        q = s.q = np.random.default_rng(seed); s.V0, F0 = top((0, 0, 0), (1, 1, .82), None, 7, 9); s.n = n; s.r = q.uniform(*r, n) * q.choice([.5, .8, 1.3], n); s.d = q.random(n) * omur; s.om = omur; s.v = v * (.7 + 6 * s.r) * q.uniform(.8, 1.2, n); s.s = q.normal(0, 1, (n, 3)) * sac; s.f = q.uniform(0, 6.28, n); s.patla = patla; s.o = mesh('kab', np.zeros((n * len(s.V0), 3)), (F0[None] + np.arange(n)[:, None, None] * len(s.V0)).reshape(-1, 4), kabarcik_mat()); s.o.visible_shadow = False
    def set(s, t, kay, zmax=99., akis=(0, 0, 0)):
        """kay(t)->nokta"""
        if s.patla: w = np.full(s.n, t) - s.d * .06; K = np.tile(np.asarray(kay(0.), float), (s.n, 1))
        else: w = (t + s.d) % s.om if True else 0; K = np.array([kay(t - x) for x in w])
        w = np.maximum(w, 0); P = K + s.s * (1 + 1.6 * np.minimum(w, 2))[:, None] * [1, 1, .6 if not s.patla else 1.6]; P[:, 2] += s.v * w; P[:, 0] += .05 * np.sin(w * 7 + s.f); P[:, 1] += .05 * np.cos(w * 6 + s.f); P += np.asarray(akis) * w[:, None]; r = s.r * np.minimum(1, w * 9) * (1 + .15 * w) * (P[:, 2] < zmax); setco(s.o, (P[:, None] + s.V0[None] * r[:, None, None]).reshape(-1, 3))
