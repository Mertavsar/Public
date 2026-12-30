# Dalyan çevresi: Kaunos kaya mezarları, sazlık, kanal teknesi, yük gemisi, ağ, gerçek harita arazisi, dünya, yavrular, yarı su altı kadraj
from yengec import *
from esya import *
from mathutils import Matrix
A3 = np.array
def kutular(L): return toplu([kutu(*k) for k in L])
def kire_mat(ad='kire', c=(.36, .305, .225), ot_=True):
    m, g = new_mat(ad); p = g.add('ShaderNodeNewGeometry').outputs['Position']; mp = g.add('ShaderNodeMapping'); g.set(mp, 'Vector', p); mp.inputs['Scale'].default_value = (.22, .22, .035); st = g.noise(mp.outputs[0], 1., 6, .65); n = g.noise(p, .35, 6, .62); k = g.ramp(st, [(.32, tuple(v * .42 for v in c)), (.50, c), (.68, tuple(min(1, v * 1.30) for v in c))]); k = g.mix(g.math('MULTIPLY', g.ramp(n, [(.48, (0, 0, 0)), (.62, (1, 1, 1))]), .6), k, (.36, .19, .085, 1)); yz = g.add('ShaderNodeSeparateXYZ', i_0=g.add('ShaderNodeNewGeometry').outputs['Normal']).outputs[2]; ot = g.ramp(g.math('MULTIPLY_ADD', g.math('SUBTRACT', g.noise(p, .28, 5, .7), .5), 1.5, yz), [(.34, (0, 0, 0)), (.52, (1, 1, 1))]) if ot_ else 0.; k = g.mix(ot, k, g.ramp(g.noise(p, .8, 5, .7), [(.35, (.030, .048, .014)), (.55, (.085, .105, .035)), (.72, (.24, .21, .095))])); finish(g, pbr(g, k, .93, g.bump(g.math('ADD', g.noise(p, 1.1, 6, .7), g.math('MULTIPLY', st, .8)), .9, .5), .15, caus=False)); return m
MEZ = [(-37, 27, 7.5, 10), (-24, 29, 8, 11.5), (-9, 30.5, 9, 13), (7, 30, 8.5, 12), (21, 28, 8, 11), (35, 26, 9, 12.5)]
def cali_mat():
    m, g = new_mat('cali'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; k = g.ramp(g.noise(p, .9, 5, .7), [(.32, (.012, .026, .008)), (.55, (.045, .078, .020)), (.75, (.12, .15, .045))]); finish(g, pbr(g, k, .85, g.bump(g.noise(p, 3.2, 4), 1., .4), .2, caus=False)); return m
def yamac(par=None, z0=0., cali=620, seed=4):
    """Kaunos'un nehre bakan kireçtaşı yamacı; tapınak cepheli mezarlar kayaya oyulu. Metre; yüzü -y"""
    q = np.random.default_rng(seed); xs = np.arange(-150, 150, .5); zs = np.arange(-2, 96, .5); X, Z = np.meshgrid(xs, zs, indexing='ij'); t = 48 + 36 * np.exp(-((X + 22) / 48) ** 2) + 15 * np.exp(-((X - 75) / 30) ** 2) + 16 * fbm2(X + 200, X * 0 + 3, .035, 5); Y = np.interp(Z, [-2, 0, 14, 22, 46, 60, 96], [-26, -24, -4, 0, 4, 16, 60]) + 13. * fbm2(X + 300, Z * .6 + 40, .040, 6) + 3.2 * np.abs(fbm2(X + 90, Z * .35 + 9, .16, 5)); Z2 = np.minimum(Z, t + (Z - t) * .12)
    for x, z, w, h in MEZ: ic = (np.abs(X - x) < w / 2 + .6) & (Z > z - .5) & (Z < z + h + .8); cev = np.exp(-(np.maximum(0, np.abs(X - x) - w / 2 - .6) / 2.5) ** 2 - (np.maximum(0, np.maximum(z - Z, Z - z - h)) / 2.5) ** 2); Y = Y * (1 - cev) + 1. * cev; Y = np.where(ic, 5.2, Y)
    ku = [(x, z, 2., 2.7) for x, z in ((-46, 17), (-41, 19.5), (-33, 16), (-28.5, 18.5), (-17, 17), (-12, 19.5), (-3, 18), (3, 16), (13, 18), (18, 20), (29, 17), (43, 18), (46, 21), (28, 44), (-30, 43), (-1, 47))]
    for x, z, w, h in ku: Y = np.where((np.abs(X - x) < w / 2) & (Z > z) & (Z < z + h), Y + 3.2, Y)
    r = bpy.data.objects.new('yamac', None); bpy.context.scene.collection.objects.link(r); r.location = (0, 0, z0); km = kire_mat(); mesh('kaya', np.stack([X, Y, Z2], -1).reshape(-1, 3), grid_faces(len(xs), len(zs)), km, parent=r); P = []; K = []
    for x, z, w, h in MEZ:
        g0 = h * .62; K += [kutu(x, 1.4, w + .6, 3.6, z - .6, z), kutu(x, 1.2, w, 2.6, z + g0, z + g0 + .55), kutu(x, 1.0, w + .5, 3.1, z + g0 + .55, z + g0 + .95), kutu(x - w / 2 + .5, 1.3, .9, 2.2, z, z + g0), kutu(x + w / 2 - .5, 1.3, .9, 2.2, z, z + g0), kutu(x, 4.4, w, .5, z, z + g0)]; K += [kutu(x + i * w / 13, -.35, w / 30, .4, z + g0 + .25, z + g0 + .55) for i in range(-6, 7)]; b = z + g0 + .95; tp = z + h; V = A3([(x - w / 2 - .25, -.6, b), (x + w / 2 + .25, -.6, b), (x, -.6, tp), (x - w / 2 - .25, 3.2, b), (x + w / 2 + .25, 3.2, b), (x, 3.2, tp)]); K.append((V, A3([[0, 1, 2, 2], [0, 3, 4, 1], [1, 4, 5, 2], [2, 5, 3, 0], [3, 5, 4, 4]]))); K += [kutu(x + s, -.45, .5, .5, tp - .35 if s == 0 else b, tp + .55 if s == 0 else b + .85) for s in (-w / 2, 0, w / 2)]
        for k in (-1, 1): c = x + k * w * .16; P += [tup([(c, .4, z), (c, .4, z + g0 * .5), (c, .4, z + g0 - .25)], [.42, .40, .34], None, (1, 0, 0), 10, 14)]; K += [kutu(c, .4, 1.15, .95, z, z + .28), kutu(c, .4, 1.25, .9, z + g0 - .38, z + g0)]
    mm = kire_mat('mez', (.58, .49, .36), False); mesh('mezar', *toplu(K), mm, smooth_=False, parent=r); mesh('sutun', *toplu(P), mm, parent=r); ko = simple_mat('kapi', (.030, .022, .016), .95, caus=False); mesh('kapi', *kutular([(x, 4.12, w * .20, .12, z, z + h * .40) for x, z, w, h in MEZ]), ko, smooth_=False, parent=r)
    cm = cali_mat(); V, F = ikure(3); src = []
    for s in range(3): o = mesh('cali', V * (1 + .55 * vn3(V, 2.2, 3, s))[:, None] * [1, 1, .85], F, cm); o.location = (0, 0, -900); src.append(o)
    from scipy.ndimage import map_coordinates as mc
    for i in range(cali):
        x = q.uniform(-148, 148); z = q.choice([q.uniform(-1, 14), q.uniform(46, 92), q.uniform(14, 48)], p=[.40, .44, .16])
        if any(abs(x - a) < c / 2 + 3 and b - 3 < z < b + d + 4 for a, b, c, d in MEZ): continue
        ij = [[(x + 150) / .5], [(z + 2) / .5]]; y = mc(Y, ij, order=1)[0]; zz = mc(Z2, ij, order=1)[0]; kopya(src[i % 3], (x, y - .3, zz + .4), (0, 0, x), q.uniform(.8, 2.6) if z < 14 or z > 46 else q.uniform(.5, 1.4), r)
    return r
def saz_kaynak(seed=1, boy=3.0, n=46, fog=False, R=.9):
    """kamış öbeği: ince gövde, yana sarkan yapraklar, kahverengi püskül"""
    q = np.random.default_rng(seed); V = []; F = []; C = []; b = 0
    for i in range(n):
        p = q.normal(0, R * .5, 2); H = boy * q.uniform(.72, 1.1); e = q.normal(0, .10, 2) * H; s = np.linspace(0, 1, 6); ax = np.c_[p[0] + e[0] * s ** 2, p[1] + e[1] * s ** 2, H * s]; a = q.uniform(0, 6.28); d = np.array([math.cos(a), math.sin(a), 0]) * .013 * boy / 3; V.append(np.stack([ax - d, ax + d], 1).reshape(-1, 3)); F.append(np.array([[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(5)]) + b); C += list(np.repeat(s * .35, 2)); b += 12
        for l in range(6):
            t0 = q.uniform(.25, .92); o = np.array([np.interp(t0, s, ax[:, k]) for k in range(3)]); a = q.uniform(0, 6.28); L = q.uniform(.45, .85) * boy / 3; u = np.linspace(0, 1, 5); dr = np.array([math.cos(a), math.sin(a), 0]); yn = np.array([-dr[1], dr[0], 0]); c = o + dr * (L * u)[:, None] * .75 + np.array([0, 0, 1]) * (L * (.75 * u - .85 * u ** 2.2))[:, None]; w = (.024 * boy / 3 * np.sin(np.clip(u * .9 + .1, 0, 1) * PI) ** .6)[:, None] * yn; V.append(np.stack([c - w, c + w], 1).reshape(-1, 3)); F.append(np.array([[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(4)]) + b); C += list(np.full(10, q.uniform(.25, .75))); b += 10
        if q.random() < .45: V2, F2 = top(ax[-1] + [0, 0, .08], (.035 * boy / 3, .035 * boy / 3, .16 * boy / 3), None, 6, 7); V.append(V2); F.append(F2 + b); C += [1.] * len(V2); b += len(V2)
    m, g = new_mat('saz'); k = g.ramp(g.attr('c').outputs['Fac'], [(.0, (.10, .085, .030)), (.25, (.045, .085, .016)), (.5, (.10, .17, .030)), (.8, (.24, .26, .070)), (1., (.22, .12, .055))]); finish(g, pbr(g, k, .6, None, .25, caus=fog)); return mesh('saz', np.concatenate(V), np.concatenate(F), m, dict(c=np.array(C)), smooth_=False)
def sazlik(yer, seed=2, boy=3.0, s=(.8, 1.25), par=None, fog=False):
    q = np.random.default_rng(seed); src = [saz_kaynak(i + seed, boy, fog=fog) for i in range(3)]
    for o in src: o.location = (0, 0, -900)
    for i, p in enumerate(yer): kopya(src[i % 3], tuple(p), (0, 0, q.uniform(0, 6.28)), q.uniform(*s), par)
def nehir(z=0., boy=.35, renk=(.012, .055, .045), loc=(-300, -300, 0), size=100, rep=(7, 7)): return ocean(size, boy, 3.2, 10, rep, loc, renk)
class KanalTekne:
    """Dalyan'ın üstü gölgelikli gezi teknesi"""
    def __init__(s, boya=(.78, .79, .77), serit=(.02, .13, .36), L=9.):
        s.T = Tirhandil(boya, serit, L, direk=False); T = s.T; w = simple_mat('beyaz', (.80, .80, .77), .5, caus=False); a = ahsap('otr', (.42, .24, .11), None, 5.); D = [cubuk((x, k * 1.12, .75), (x, k * 1.12, 2.35), .028) for x in (-2.7, -.9, .9, 2.7) for k in (1, -1)]; mesh('direkler', *toplu(D), w, parent=T.r); n, m = 30, 16; X, Y = np.meshgrid(np.linspace(-3.0, 3.0, n), np.linspace(-1.32, 1.32, m), indexing='ij'); Z = 2.44 - .10 * (Y / 1.3) ** 2 + .012 * np.sin(X * 6); V = np.stack([X, Y, Z], -1).reshape(-1, 3); mesh('golgelik', np.r_[V, V - [0, 0, .05]], np.r_[grid_faces(n, m), grid_faces(n, m)[:, ::-1] + len(V)], kumas_mat('glg', (.80, .78, .70), .85, .1), parent=T.r); mesh('oturak', *kutular([(0, k * .98, 5.4, .36, .42, .74) for k in (1, -1)]), a, smooth_=False, parent=T.r); mesh('minder', *kutular([(0, k * .98, 5.3, .34, .74, .80) for k in (1, -1)]), kumas_mat('mnd', (.05, .16, .36)), smooth_=False, parent=T.r); s.r = T.r; s.dz = T.dz
    def yuz(s, *a, **k): return s.T.yuz(*a, **k)
def oturan(T, yer, yaw, gom, pan=(.10, .12, .20), kep=None, ten=(.40, .205, .115), seed=0, ayo=.40):
    """teknede oturan yolcu; f(t, PR, eller)"""
    i = Insan(True, kep=kep, gomlek=gom, pan=pan, ten=ten); y0 = V3(*yer)
    def f(t, PR, eller=None, egim=.0, bas=(0., 0.)):
        P0, R0 = PR; q = R0 @ rotm(yaw); P = P0 + R0 @ (y0 + V3(0, 0, .11)); R = q @ rotm(0, egim); ay = [(P0 + R0 @ (y0 + rotm(yaw) @ V3(ayo, .12 * k, -.42)), q[:, 0]) for k in (1, -1)]; e = eller or [P + R @ V3(.34, .16 * k, .12 + .01 * math.sin(t + k)) for k in (1, -1)]; i.poz(P, R, e[0], e[1], ay[0], ay[1], (bas[0] + .06 * math.sin(t * .9 + seed), bas[1])); return i
    return f
def gemi_yuk(L=170., B_=26.):
    """yük gemisi, su hattı z=0; burnu +x"""
    r = bpy.data.objects.new('gemi', None); bpy.context.scene.collection.objects.link(r); n, m = 140, 40; u = np.linspace(-1, 1, n); v = np.linspace(0, 1, m); U, W = np.meshgrid(u, v, indexing='ij'); g = np.where(U > .55, np.clip(1 - ((U - .55) / .45) ** 2.2, 0, 1) ** .8, np.where(U < -.82, 1 - .25 * ((-.82 - U) / .18) ** 2, 1.)); alt = np.where(U > .5, np.clip(1 - ((U - .5) / .44), 0, 1) ** 1.2, np.where(U < -.7, np.clip(1 - ((-.7 - U) / .32), 0.05, 1), 1.)); k = np.clip(W * 1.5, 0, 1); Y = B_ / 2 * (g * k + alt * (1 - k)) * np.clip(W * 9, 0, 1) ** .35; Z = -9 + (22 + 4 * np.clip((U - .75) / .25, 0, 1) ** 2) * W; X = U * L / 2 + 5 * np.clip((U - .5) / .5, 0, 1) * W ** 2
    mt, gg = new_mat('gemi'); p = gg.add('ShaderNodeTexCoord').outputs['Object']; z = gg.add('ShaderNodeSeparateXYZ', i_0=p).outputs[2]; c = gg.ramp(gg.math('MULTIPLY_ADD', z, .02, .5), [(.0, (.26, .035, .022)), (.519, (.26, .035, .022)), (.521, (.55, .55, .52)), (.531, (.55, .55, .52)), (.533, (.020, .055, .11)), (1., (.020, .055, .11))], 'CONSTANT'); pa = gg.math('MULTIPLY', gg.ramp(gg.noise(p, .16, 7, .7), [(.52, (0, 0, 0)), (.70, (1, 1, 1))]), .55); c = gg.mix(pa, c, (.16, .075, .035, 1)); finish(gg, pbr(gg, c, .5, gg.bump(gg.noise(p, .5, 3), .15, .3), .4, caus=False))
    for s in (1, -1): V = np.stack([X, s * Y, Z], -1).reshape(-1, 3); F = grid_faces(n, m); mesh('gvd', V, F if s > 0 else F[:, ::-1], mt, parent=r)
    dk = np.stack([np.stack([X[:, -1], s * Y[:, -1] * .99, Z[:, -1] - .6], -1) for s in (-1, 1)], 1).reshape(-1, 3); mesh('gvt', dk, grid_faces(n, 2), simple_mat('gvt', (.20, .06, .04), .8, caus=False), parent=r); mesh('kic', np.stack([np.stack([X[0], s * Y[0], Z[0]], -1) for s in (-1, 1)], 1).reshape(-1, 3), grid_faces(m, 2), mt, parent=r); w = simple_mat('kosk', (.78, .78, .74), .5, caus=False); K = [kutu(-L * .40, 0, 16, 24, 12, 30), kutu(-L * .40, 0, 12, 27, 30, 34), kutu(-L * .44, 0, 6, 7, 34, 41)]; mesh('kosk', *toplu(K), w, smooth_=False, parent=r); mesh('cam', *kutular([(-L * .40 + 6.2, 0, .3, 24, 31.3, 32.9)] + [(-L * .40 + 8.1, y, .2, 1.4, z, z + 1.4) for z in (15, 19, 23, 27) for y in range(-10, 11, 4)]), simple_mat('cam', (.02, .03, .04), .1, caus=False), smooth_=False, parent=r); q = np.random.default_rng(4); pal = [(.30, .05, .03), (.03, .12, .26), (.05, .20, .12), (.42, .26, .06), (.45, .45, .42), (.28, .11, .04)]; mats = [simple_mat('kn' + str(i), c, .6, caus=False) for i, c in enumerate(pal)]; KK = [[] for _ in pal]
    for i in range(8):
        for j in range(9):
            for h_ in range(q.integers(2, 5)): KK[q.integers(0, 6)].append(kutu(-L * .30 + i * 13.2, -10.3 + j * 2.58, 12.2, 2.44, 12.6 + 2.62 * h_, 15.1 + 2.62 * h_))
    [mesh('knt', *toplu(k), mats[i], smooth_=False, parent=r) for i, k in enumerate(KK)]; return r
def suj(n=700, seed=2, mat=None):
    """fışkıran su: küre parçacıkları"""
    q = np.random.default_rng(seed); V0, F0 = top((0, 0, 0), (1, 1, 1), None, 5, 7); m = mat or simple_mat('kopuk', (.86, .92, .94), .25, caus=False); o = mesh('su', np.zeros((n * len(V0), 3)), (F0[None] + np.arange(n)[:, None, None] * len(V0)).reshape(-1, 4), m); return o, V0, q.random(n), q.normal(0, 1, (n, 3)), q.random(n)
class Ag:
    """balıkçı ağı: ip örgü, bazı ipleri kesilir"""
    def __init__(s, W=3.4, H=3.0, adim=.20, r=.0050, seed=3, bos=None):
        q = np.random.default_rng(seed); s.q = q; nx, nz = int(W / adim), int(H / adim); g = lambda i, j: V3((i - nx / 2) * adim + (.5 * adim if j % 2 else 0), 0, (j - nz / 2) * adim * .5 * 1.7); S = []; nz2 = int(H / (adim * .85)); g = lambda i, j: V3((i - nx / 2) * adim + (.5 * adim if j % 2 else 0), 0, (j - nz2 / 2) * adim * .85)
        for j in range(nz2):
            for i in range(nx):
                S.append((g(i, j), g(i, j + 1))); i2 = i - 1 if j % 2 == 0 else i + 1; S.append((g(i, j), g(i2, j + 1)))
        s.a = A3([x[0] for x in S]); s.b = A3([x[1] for x in S]); s.n = len(S); s.r = r; s.k = 5; s.m = 4; s.kes = np.full(s.n, 99.); m = simple_mat('agip', (.50, .56, .50), .6, caus=True); F = grid_faces(s.k, s.m, True); s.F = (F[None] + np.arange(s.n * 2)[:, None, None] * s.k * s.m).reshape(-1, 4); s.o = mesh('ag', np.zeros((s.n * 2 * s.k * s.m, 3)), s.F, m); mid = (s.a + s.b) / 2; s.mid = mid; s.sal = q.normal(0, 1, (s.n, 3))
    def kesik(s, c, R, t0, dt=.16):
        d = np.linalg.norm((s.mid - c)[:, [0, 2]], axis=1); i = np.where(d < R)[0]; s.kes[i] = t0 + d[i] / R * dt * len(i) / 4
    def set(s, t, bul):
        """bul(P): düzlem noktasını 3B kumaş konumuna taşır"""
        A, B = bul(s.a, t), bul(s.b, t); c = np.clip((t - s.kes) * 4, 0, 1)[:, None]; M = (A + B) / 2 + s.sal * .0; g = c * .72; sark = V3(0, 0, -.09) * c; a2 = np.concatenate([np.stack([A, A + (M - A) * (1 - g) + sark + s.sal * .02 * c], 1), np.stack([B, B + (M - B) * (1 - g) + sark - s.sal * .02 * c], 1)]); u = np.linspace(0, 1, s.k)[None, :, None]; C = a2[:, :1] + (a2[:, 1:] - a2[:, :1]) * u; d = a2[:, 1] - a2[:, 0]; d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; x = np.cross(d, V3(0, 1, .1)); x /= np.linalg.norm(x, axis=1)[:, None] + 1e-9; y = np.cross(d, x); th = np.arange(s.m) / s.m * 2 * PI; setco(s.o, (C[:, :, None] + s.r * (x[:, None, None] * np.cos(th)[None, None, :, None] + y[:, None, None] * np.sin(th)[None, None, :, None])).reshape(-1, 3))
def resim_mat(ad, dosya, su=None, puruz=.9, sup=.08, isik=0., dalga=8.):
    m, g = new_mat(ad); uv = g.add('ShaderNodeUVMap', uv_map='uv').outputs[0]; t = g.add('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(HERE, 'tex', dosya), check_existing=True); t.interpolation = 'Cubic'; g.set(t, 0, uv); r = puruz; p = g.add('ShaderNodeNewGeometry').outputs['Position']; nr = None
    if su: s = g.add('ShaderNodeTexImage'); s.image = bpy.data.images.load(os.path.join(HERE, 'tex', su), check_existing=True); s.image.colorspace_settings.name = 'Non-Color'; g.set(s, 0, uv); r = g.math('MULTIPLY_ADD', s.outputs[0], sup - puruz, puruz); nr = g.bump(g.math('MULTIPLY', g.noise(p, dalga, 4), g.math('MULTIPLY_ADD', s.outputs[0], -.9, 1.)), .5, .10)
    finish(g, pbr(g, t.outputs[0], r, nr, .4, caus=False, emis=(t.outputs[0], isik) if isik else None)); return m
def izgara_uv(o, n, m):
    U, V = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing='ij'); uv = np.stack([V, 1 - U], -1).reshape(-1, 2); l = o.data.uv_layers.new(name='uv'); vi = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', vi); l.data.foreach_set('uv', uv[vi].astype(np.float32).ravel())
AR = {}
def arazi(b=1.6):
    """gerçek yükseklik + gerçek harita: 1 birim = 10 doku pikseli = 76,5 m; kuzey +y"""
    Z = np.load(os.path.join(HERE, 'tex/arazi_z.npy')); I = np.load(os.path.join(HERE, 'tex/arazi_bilgi.npz')); w, h, st = int(I['w']), int(I['h']), int(I['st']); n, m = Z.shape; Y, X = np.meshgrid(np.linspace(0, -h / 10, n), np.linspace(0, w / 10, m), indexing='ij'); o = mesh('arazi', np.stack([X, Y, Z / 76.5 * b], -1).reshape(-1, 3), grid_faces(n, m)[:, ::-1], resim_mat('arazi', 'arazi_col.jpg', 'arazi_su.png', .95, .10)); izgara_uv(o, n, m); K = I['kanal'] / 10 * [1, -1]; AR['K'] = K; q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))]; q /= q[-1]; from scipy.ndimage import gaussian_filter1d; s = np.linspace(0, 1, 400); C = np.stack([gaussian_filter1d(np.interp(s, q, K[:, i]), 9) for i in (0, 1)], 1); AR['yol'] = lambda u: A3([np.interp(u, s, C[:, 0]), np.interp(u, s, C[:, 1])]); return o
def dunya(R=10.):
    n, m = 300, 600; la = np.radians(np.linspace(89.9, -89.9, n)); lo = np.radians(np.linspace(-180, 180, m)); Z = np.load(os.path.join(HERE, 'tex/dunya_z.npy')); from scipy.ndimage import map_coordinates as mc; LA, LO = np.meshgrid(la, lo, indexing='ij'); q = mc(Z, [(90 - np.degrees(LA)) / 180 * Z.shape[0], (np.degrees(LO) + 180) / 360 * Z.shape[1]], order=1, mode='nearest'); r = R * (1 + np.maximum(q, 0) / 6371e3 * 18); o = mesh('dunya', np.stack([r * np.cos(LA) * np.cos(LO), r * np.cos(LA) * np.sin(LO), r * np.sin(LA)], -1).reshape(-1, 3), grid_faces(n, m)[:, ::-1], resim_mat('dunya', 'dunya_col.jpg', 'dunya_su.png', .9, .62, .05, .8)); izgara_uv(o, n, m)
    mt, g = new_mat('hava'); f = g.add('ShaderNodeLayerWeight', i_0=.5).outputs['Facing']; e = g.add('ShaderNodeEmission'); g.set(e, 0, (.25, .55, 1., 1)); g.set(e, 1, g.math('MULTIPLY', g.ramp(f, [(.0, (0, 0, 0)), (.55, (.10, .10, .10)), (.86, (.55, .55, .55)), (1., (0, 0, 0))]), .8)); ad = g.add('ShaderNodeAddShader'); g.l.new(e.outputs[0], ad.inputs[0]); g.l.new(g.add('ShaderNodeBsdfTransparent').outputs[0], ad.inputs[1]); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(ad.outputs[0], ou.inputs[0]); bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=R * 1.035); h = bpy.context.object; bpy.ops.object.shade_smooth(); h.data.materials.append(mt); h.visible_shadow = h.visible_diffuse = h.visible_glossy = False; return o
def kure_n(la, lo, r=10.): la, lo = math.radians(la), math.radians(lo); return V3(r * math.cos(la) * math.cos(lo), r * math.cos(la) * math.sin(lo), r * math.sin(la))
def zoea_ag():
    """mavi yengeç yavrusu (zoea): iri göz, sırt ve alın dikeni, boğumlu karın"""
    P = [top((0, 0, 0), (.50, .36, .42), None, 14, 18), tup([(-.05, 0, .34), (-.10, 0, .80), (-.32, 0, 1.30)], [.10, .05, .012], None, (0, 1, 0), 12, 8), tup([(.40, 0, -.10), (.62, 0, -.50), (.66, 0, -1.0)], [.10, .045, .010], None, (0, 1, 0), 12, 8)]; b = V3(-.36, 0, -.12)
    for i in range(6): a = -.2 - .16 * i; P.append(top(b, (.17, .10, .10), rotm(0, a), 8, 12)); b = b + V3(-.24 * math.cos(a), 0, .24 * math.sin(a))
    for k in (1, -1): P.append(tup([b, b + V3(-.22, k * .10, .10), b + V3(-.40, k * .20, .22)], [.05, .03, .006], None, (0, 0, 1), 8, 6)); P += [tup([(.12 - .14 * i, k * .16, -.30), (.16 - .14 * i, k * .34, -.60), (.10 - .16 * i, k * .55, -.86)], [.05, .032, .008], None, (1, 0, 0), 8, 6) for i in range(2)]
    G = toplu([top((.30, k * .27, .06), (.13, .10, .14), None, 10, 12) for k in (1, -1)]); return toplu(P), G
class YariSu:
    """kameranın önündeki su çizgisi: altı sulu, üstü açık"""
    def __init__(s, d=.16, renk=(.42, .80, .76)):
        s.d = d; s.n = 90; m, g = new_mat('cizgi'); tr = g.add('ShaderNodeBsdfTransparent'); g.set(tr, 0, (*renk, 1)); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(tr.outputs[0], ou.inputs[0]); s.p = mesh('perde', np.zeros((s.n * 2, 3)), grid_faces(s.n, 2), m); m2, g = new_mat('menisk'); h = g.attr('h').outputs['Fac']; e = g.add('ShaderNodeEmission'); g.set(e, 0, g.ramp(h, [(0., (.10, .40, .42)), (.45, (.55, .90, .90)), (.62, (1., 1., 1.)), (1., (.16, .34, .36))])); g.set(e, 1, .75); a = g.ramp(h, [(0., (0, 0, 0)), (.30, (.55, .55, .55)), (.60, (.95, .95, .95)), (.86, (.6, .6, .6)), (1., (0, 0, 0))]); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, a); g.l.new(g.add('ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(mx.outputs[0], ou.inputs[0]); s.c = mesh('menisk', np.zeros((s.n * 6, 3)), grid_faces(s.n, 6), m2, dict(h=np.tile(np.linspace(0, 1, 6), s.n)))
        for o in (s.p, s.c): o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
    def set(s, cam, tgt, t, z=0., a=.006, kay=0.):
        c = A3(cam, float); f = A3(tgt, float) - c; f[2] = 0; f /= np.linalg.norm(f); r = V3(f[1], -f[0], 0); x = np.linspace(-.7, .7, s.n) * s.d * 1.2; ln = z + kay + a * np.sin(x * 38 / s.d * .16 + t * 2.6) + a * .5 * np.sin(x * 90 / s.d * .16 - t * 4.1) + a * .8 * math.sin(t * 1.9); b = c + f * s.d + r * x[:, None]; s.ln = ln; U = b.copy(); U[:, 2] = ln; D = b.copy(); D[:, 2] = c[2] - 1.5; setco(s.p, np.stack([D, U], 1).reshape(-1, 3)); h = np.linspace(-1, 1, 6); w = .0030 * s.d / .16 * (1 + .5 * np.sin(x * 60 / s.d * .16 + t * 3)); q = (b - f * .002)[:, None] + 0; q = np.repeat(q, 6, 1); q[:, :, 2] = ln[:, None] + h[None] * w[:, None]; setco(s.c, q.reshape(-1, 3))
