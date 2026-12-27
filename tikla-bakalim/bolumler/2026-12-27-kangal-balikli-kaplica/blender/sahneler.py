from vadi import *
FPS = 24; CUT = json.load(open(os.environ.get('CUTF', 'cut.json')))
UFUK = .40   # yarı su üstü yarı su altı karelerde su çizgisinin yeri (üstten oran)
BOL = {'h2': ('h2u', 'h2a'), 'kapan': ('kapu', 'kapa')}
def kabar(n=140, c=(0, 0, 3), seed=3):
    """elin suya girişinde yükselen hava kabarcıkları"""
    V0, F0 = damla_ag(); q = np.random.default_rng(seed); P0 = q.normal(0, 1, (n, 3)) * [.42, .35, .8] + c; R = q.uniform(.010, .040, n) * q.choice([.6, 1., 1.5], n); vz = 1.6 + 10 * R; d = q.uniform(0, .5, n); m, g = new_mat('kab'); gl = g.add('ShaderNodeBsdfGlass'); gl.inputs['Roughness'].default_value = 0.; gl.inputs['IOR'].default_value = .75; e = g.add('ShaderNodeEmission'); g.set(e, 0, (.8, 1., .95, 1)); g.set(e, 1, .9); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY_ADD', g.add('ShaderNodeLayerWeight', i_0=.4).outputs['Facing'], .8, .10)); tr = g.add('ShaderNodeBsdfTransparent'); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); finish(g, mx.outputs[0]); o = mesh('kab', np.zeros((n * len(V0), 3)), (F0[None] + np.arange(n)[:, None, None] * len(V0)).reshape(-1, 3), m)
    def f(t, dip, surf): w = np.maximum(t - d, 0); P = P0 + 0.; P[:, 2] += np.minimum(-dip, 0) + vz * w; P[:, 0] += .06 * np.sin(w * 9 + d * 40); r = R * (P[:, 2] < surf - .02) * (t > d * .4); setco(o, (P[:, None] + V0[None] * r[:, None, None]).reshape(-1, 3))
    return f
def tepe_kam(c, tx, lens): camera((c[0], c[1], c[2]), (tx, c[1] + 10, c[2]), lens, shift=-(.5 - UFUK))
AVUC = lambda a: (0, 0, PI / 2 + a)   # avuç kameraya; -PI/2 sırt kameraya
# ================= SAHNELER =================
def el_h1(t): return lerp(1.75, -.30, 1 - (1 - clamp01(t / .55)) ** 3) + .04 * math.sin(t * 1.6)
def s_h2u():
    """yarı su altı: el suya dalar, balıklar dört yandan üşüşür"""
    F = 4.4; W = havuz(surf=F, k=.040, bright=1.35, rays=8, n=700, box=(5, 5), c=(0, 2)); e = El('right'); e.pose(0, .16, .9); e.at((0, 0, F - .30), AVUC(-.35)); S = KSuru(64, 'g', 1.2, 3., K=12, hi=True); mt = S.mats; C = KSuru(14, 'c', 1.2, 2.8, K=10, seed=5, hi=True); A = ElSuru(e, 34, S, 4, (.62, .84), (-.75, 1.15), .85, (2.3, 3.8), sec=lambda P, N_, y: (P[:, 2] < F - .35), zmax=F - .16); B = ElSuru(e, 9, C, 9, (.70, .90), (-.4, 1.4), .95, (2.6, 4.), sec=lambda P, N_, y: (P[:, 2] < F - .5), zmax=F - .2); kb = kabar(170, (0, 0, F - 1.3)); sp = spot((-2.5, -4, F - .3), (0, 0, F - 1.6), 420, .8, (1, .97, .88)); m = A.n
    def fr(t, u):
        z = F + el_h1(t); e.pose(t, .16 + .05 * math.sin(t * 2), .9, .05); e.at((0, 0, z), AVUC(-.35 + .10 * math.sin(t * .8))); A.tick(t); B.tick(t); dolas(S, m, 64 - m, t, (0, 1.9, F - 2.2), (2.4, 1.4, 1.3), .9, 6, (.6, .8)); dolas(C, B.n, 14 - B.n, t, (0, 2.4, F - 2.4), (2.6, 1.2, 1.2), .7, 8, (.7, .85)); kb(t, .4, F); c = (lerp(-.5, .15, u), lerp(-6.3, -5.4, sm(u)), F); tepe_kam(c, lerp(-.3, .05, u), 33); W.tick(t, c)
    return fr
ZS = -.22 * 12.5   # havuz su yüzeyi (12.5 birim = 1 m)
def s_h2a():
    """üst yarı: gerçek vadinin havuzunda, güney kenardan kuzeye bakış"""
    W = vadi(K=12.5, Rm=4000, elev=40, gunes=3.8, gr=(.55, -.70, 0), agac=420, nr=1.25); e = El('right'); e.pose(0, .16, .9); sp = spot((-3, -5, ZS + 3.), (0, 0, ZS + .8), 700, .8, (1, .95, .88))
    def fr(t, u): e.pose(t, .16 + .05 * math.sin(t * 2), .9, .05); e.at((0, 0, ZS + el_h1(t)), AVUC(-.35 + .10 * math.sin(t * .8))); c = (lerp(-.5, .15, u), lerp(-6.3, -5.4, sm(u)), ZS + .015); tepe_kam(c, lerp(-.3, .05, u), 33); W.tick(t, c)
    return fr
def kapa_uc(v=1.): bpy.context.scene.camera.data.clip_end = 2e7; bpy.context.scene.camera.data.clip_start = .05
def s_h1():
    """uzaydan gerçek konuma tek nefeste iniş: Türkiye > Sivas > Kangal > dere vadisi > havuz"""
    W = vadi(uzak=True, agac=520, elev=44, gunes=3.6, gr=(-.30, -.75, 0), dm=.22); SB = KSuru(320, 'g', 1.1, 2.7); xy = W.xy; D = iller(); P = lambda a: np.stack(xy(a[:, 0], a[:, 1]) if False else [REF[0] + (a[:, 0] - 37.47110367) * 111319.49 * math.cos(math.radians(39.31145668)), REF[1] + (mrc(a[:, 1]) - float(mrc(39.31145668))) * 111319.49 * math.cos(math.radians(39.31145668))], -1); C = collections.Counter(); R = []
    for n, L in D.items():
        for a in L:
            for p, q in zip(a[:-1], a[1:]): C[tuple(sorted((tuple(p), tuple(q))))] += 1
            if n == IL: R += list(zip(a[:-1], a[1:]))
    f = lambda L: P(np.array(L).reshape(-1, 2)).reshape(-1, 2, 2); yk = lambda p: np.full(len(p), 3200.); ic = serit('ic', f([k for k, v in C.items() if v > 1]), yk, (1, 1, 1), .55); ds = serit('ds', f([k for k, v in C.items() if v == 1]), yk, (1, 1, 1), 2.2); rz = serit('rz', f(R), yk, (1, .16, .10), 3.2); sx, sy = xy(36.95, 39.72); kx, ky = xy(37.3885, 39.2373); o1 = yazi('SİVAS', (sx, sy), 1., 4000.); o2 = yazi('Kangal', (kx, ky), 1., 4000.); pn = kure(1., simple_mat('pn', (1, 1, 1), .4, emis=((1, 1, 1, 1), 2.)), 20); mx_, my_ = xy(35.45, 39.3); T1 = np.array([0., 0, 0]); T0 = np.array([mx_, my_, 0.]); h0, h1 = 2.35e6, 17.
    def fr(t, u):
        e = .50 * u + .50 * (u * u * (3 - 2 * u)); e = clamp01(e / .93); h = math.exp(lerp(math.log(h0), math.log(h1), e)); w = clamp01((h - 300) / (h0 - 300)); tg = T0 * w + T1 * (1 - w); q = sm(math.log(8e4 / h) / math.log(8e4 / 26.)) if h < 8e4 else 0.; tl = lerp(.012, .62, q); az = lerp(-PI / 2, -PI * 1.0, sm(math.log(2.5e4 / h) / math.log(2.5e4 / 22.)) if h < 2.5e4 else 0.); d = sm((u - .885) / .115); hh = lerp(h, .30, d ** 1.25); tl2 = lerp(tl, .35, d); r = hh * math.tan(tl2); c = tg + [r * math.cos(az), r * math.sin(az), hh - .22 * d]; g_ = tg + [0, 0, -.22 * d + (0 if d < 1e-6 else 0)]; camera(tuple(c), tuple(g_), 30); kapa_uc(); W.ya.outputs[0].default_value = clamp01(1.25 - math.log10(max(h, 1) / 900.)); W.tick(t, c); dolas(SB, 0, 160, t, (0, 0, -.36), (1.3, 1.0, .07), .6, 6, (.12, .15)); dolas(SB, 160, 160, t, (0, 0, -.42), (4.2, 2.6, .10), .3, 9, (.12, .15))
        g = h * 1.; a1 = clamp01((g - 1.1e4) / 1.2e4); ic(max(1., g * .00055 * (g > 1.5e5)), 0.); ds(max(1., g * .0012 * (g > 1.5e4)), h * .001); rz(max(1., g * .0019 * (g > 4e4)), h * .002)
        s1 = sm((u - .05) / .10) * sm((h - 2.6e5) / 1.5e5); s2 = sm((7.5e5 - h) / 2.5e5) * sm((h - 1.6e4) / 1.2e4)
        o1.scale = (max(1e-3, h * .070 * s1),) * 3; o1.location = (sx, sy + h * .012, 4000. + h * .003); o2.scale = (max(1e-3, h * .060 * s2),) * 3; o2.location = (kx, ky + h * .048, 4000. + h * .003); pn.scale = (max(1e-3, h * .0085 * s2),) * 3; pn.location = (kx, ky, 3400.); [setattr(o, 'hide_render', s < 1e-3) for o, s in ((o1, s1), (o2, s2), (pn, s2))]
    return fr
YOLU = np.array([(228, 1500), (262, 1468), (300, 1447), (350, 1425), (380, 1400), (398, 1380), (399, 1355), (440, 1312), (485, 1273), (520, 1253), (537, 1235), (538, 1207), (546, 1188), (570, 1177), (632, 1181), (652, 1170), (668, 1148), (700, 1129), (735, 1100), (743, 1084), (741, 1068), (720, 1044), (712, 1020), (709, 995), (700, 972), (692, 955), (685, 935), (672, 922), (663, 908)], float)   # OSM z13 pikselleri
def s_harita():
    """Kangal'dan kaplıcaya gerçek yolun üstünden uçuş: gerçek arazi, gerçek uydu görüntüsü"""
    W = vadi(Rm=60000, agac=0, elev=34, gunes=3.6, gr=(.95, .65, 0), puslu=.000009, nr=1.2); mp = 156543.03392 * math.cos(math.radians(39.31145668)) / 2 ** 13; L = np.stack([REF[0] + (YOLU[:, 0] - 685) * mp, REF[1] - (YOLU[:, 1] - 940) * mp], -1); L = sik(L, 60.); L = gf(L, (3, 0)); z = gf(W.Y.Z(L), 4) + 45; m, g = new_mat('yolc'); e = g.add('ShaderNodeEmission'); g.set(e, 0, (1, .82, .30, 1)); g.set(e, 1, 2.6); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(e.outputs[0], ou.inputs[0]); n = len(L); tn = np.gradient(L, axis=0); tn /= np.linalg.norm(tn, axis=1)[:, None]; nn = np.stack([-tn[:, 1], tn[:, 0]], -1); yo = mesh('yolc', np.zeros((n * 2, 3)), grid_faces(n, 2), m); yo.visible_shadow = False; A = L[0]; za = float(W.Y.Z(A[None])[0]); o1 = yazi('Kangal', (A[0], A[1]), 1., za); o2 = yazi('Balıklı Kaplıca', (0, 0), 1., 300.); pm = simple_mat('pn', (1, .1, .08), .4, emis=((1, .06, .04, 1), 1.6)); p1, p2 = kure(1., pm, 24), kure(1., pm, 24); yn = np.array([0., 0.]) - A; yn /= np.linalg.norm(yn); yv = np.array([yn[1], -yn[0]])
    def fr(t, u):
        q = sm(u); c = np.r_[A - yn * lerp(5200, -3600, q) + yv * lerp(1500, 2100, q), lerp(3900, 2100, q)]; tg = np.r_[A * (1 - q) * .75 + yn * lerp(900, -200, q) * 0, lerp(-300, 0, q)]; tg[:2] = lerp(A + yn * 2600, np.array([0, 0.]) - yn * 500, q); camera(tuple(c), tuple(tg), 28); kapa_uc(); k = int(n * sm((u - .12) / .62)); w = np.linalg.norm(np.c_[L, z] - c, axis=1) * .0042; V = np.stack([np.c_[L - nn * w[:, None], z], np.c_[L + nn * w[:, None], z]], 1); V[k:] = V[max(0, k - 1)] if k else V[0, :1]; setco(yo, V.reshape(-1, 3)); W.tick(t, c); W.ya.outputs[0].default_value = .5
        for o, p, b, zz, s in ((o1, p1, A, za, 1 - sm((u - .62) / .15)), (o2, p2, np.zeros(2), 0., sm((u - .50) / .16))): d = float(np.linalg.norm(np.r_[b, zz] - c)); s = max(1e-4, s); p.location = (*b, zz + d * .012); p.scale = (d * .011 * s,) * 3; o.location = (*b, zz + d * .070); o.scale = (d * (.075 if o is o1 else .062) * s,) * 3; dd = np.r_[b, zz] - c; o.rotation_euler = (PI / 2 - .25, 0, math.atan2(dd[1], dd[0]) - PI / 2)
    return fr
def s_kaplica():
    """vadinin içinden havuza iniş: dere, ağaçlar, binalar gerçek yerlerinde"""
    W = vadi(agac=620, elev=36, gunes=3.8, gr=(-.25, -.80, 0))
    def fr(t, u): q = sm(u) * .7 + u * .3; a = lerp(1.95, 2.60, q); r = lerp(230, 62, q ** .85); c = (r * math.cos(a), r * math.sin(a), lerp(105, 40, q ** .8)); camera(c, (lerp(20, 6, q), lerp(-45, -10, q), lerp(2, 0, q)), 27); W.tick(t, c)
    return fr
def met3(txt, p, s, m): c = bpy.data.curves.new('mt', 'FONT'); c.body = txt; c.font = bpy.data.fonts.load('/home/user/Public/tikla-bakalim/bolumler/2026-11-26-ciftlik-istakozu/render/fonts/Poppins-SemiBold.ttf'); c.size = s; c.align_x = 'RIGHT'; c.align_y = 'CENTER'; o = bpy.data.objects.new('mt', c); bpy.context.scene.collection.objects.link(o); o.location = p; o.rotation_euler = (PI / 2, 0, 0); c.materials.append(m); return o
def s_otuzbes():
    """suya sarkıtılmış cam termometre: kırmızı sütun otuz beşe çıkar"""
    W = havuz(surf=4.2, k=.04, n=600, rays=9); R = bpy.data.objects.new('ter', None); bpy.context.scene.collection.objects.link(R); ah, g = new_mat('ahsap'); p = g.attr('rest').outputs['Vector']; mp = g.add('ShaderNodeMapping', i_Vector=p); mp.inputs['Scale'].default_value = (14, 14, .8); c = g.ramp(g.noise(mp.outputs[0], 2., 5), [(.3, (.42, .22, .09)), (.7, (.72, .45, .22))]); finish(g, pbr(g, c, .5, None, .4)); si = simple_mat('siy', (.03, .02, .015), .6, caus=False); b_ = lambda x, y, z, dx, dy, dz, m: (lambda o: (setattr(o, 'parent', R), o)[1])(mesh('kt', np.array([[a * dx + x, b * dy + y, c * dz + z] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], float), np.array([[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]), m, dict(rest=np.array([[a * dx + x, b * dy + y, c * dz + z] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], float)), smooth_=False))
    b_(0, .06, 0, .42, .05, 1.75, ah); zv = lambda d: -1.0 + d * .052
    for d in range(0, 51, 1): w = .13 if d % 10 == 0 else (.09 if d % 5 == 0 else .05); b_(.13 + w, 0, zv(d), w, .008, .005 if d % 10 else .009, si)
    for d in (10, 20, 30, 40): met3(str(d), (-.12, -.002, zv(d)), .21, si).parent = R
    kr, g = new_mat('kirm'); e = g.add('ShaderNodeEmission'); g.set(e, 0, (.95, .02, .015, 1)); g.set(e, 1, 1.0); finish(g, e.outputs[0]); q = np.linspace(0, 2 * PI, 20, endpoint=False); cyl = lambda r, m: (lambda o: (setattr(o, 'parent', R), o)[1])(mesh('cy', np.array([[r * math.cos(a), r * math.sin(a) - .05, z] for z in (0, 1) for a in q]), grid_faces(2, 20, True), m)); su = cyl(.034, kr); su.location = (0, 0, -1.25); tup = kure(.10, kr, 30); tup.parent = R; tup.location = (0, -.07, -1.32); gm, g = new_mat('cam'); gl = g.add('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .03; tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY_ADD', g.add('ShaderNodeLayerWeight', i_0=.35).outputs['Facing'], .55, .05)); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(gl.outputs[0], mx.inputs[2]); finish(g, mx.outputs[0]); cm = cyl(.062, gm); cm.location = (0, 0, -1.3); cm.scale = (1, 1, 2.85); hal = simple_mat('ip', (.75, .70, .58), .9, caus=False); P, f = boru(np.array([[0, .06, z] for z in np.linspace(1.7, 4.5, 6)]) + np.array([[.001 * i, 0, 0] for i in range(6)]), np.full(6, .022), 8); mesh('ip', P, f, hal, parent=R)
    S = KSuru(26, 'g', 1., 2.6, hi=True); C = KSuru(8, 'c', 1., 2.4, seed=3, hi=True); sp = spot((-2, -4, 3.8), (0, 0, 2), 240, .8, (1, .96, .88))
    def fr(t, u):
        d = lerp(8, 35, sm((u - .08) / .62)); su.scale = (1, 1, zv(d) + 1.25); R.location = (.02 * math.sin(t), 0, 2.05 + .03 * math.sin(t * 1.4)); R.rotation_euler = (.04 * math.sin(t * .9), .05 * math.sin(t * 1.1), -.12 + .06 * math.sin(t * .7)); dolas(S, 0, 26, t, (0, .7, 1.9), (2.1, 1.5, 1.3), .55, 5, (.6, .85)); dolas(C, 0, 8, t, (0, 1.4, 1.9), (2.1, 1.0, 1.2), .45, 7, (.7, .9)); c = (lerp(.9, .25, sm(u)), lerp(-4.9, -3.5, sm(u)), lerp(1.6, 2.35, sm(u))); camera(c, (0, 0, lerp(1.9, 2.35, sm(u))), 34); W.tick(t, c)
    return fr
def s_dayan():
    """serin sudaki başka bir balık (alabalık) ılık suya varınca döner"""
    W = havuz(surf=3.2, k=.05, serin=True, n=900, r=(.06, .28), yos=.3, akn=90); k = Ala('k', 1.9, genc=False, gum=0.); m, g = new_mat('sic'); uv = g.attr('uvw').outputs['Vector']; sp_ = g.add('ShaderNodeSeparateXYZ', i_0=uv); tv = g.add('ShaderNodeValue'); cv = g.add('ShaderNodeCombineXYZ'); g.set(cv, 0, g.math('MULTIPLY', sp_.outputs[0], 3.)); g.set(cv, 1, g.math('SUBTRACT', g.math('MULTIPLY', sp_.outputs[1], 1.5), tv.outputs[0])); g.set(cv, 2, tv.outputs[0]); n = g.noise(cv.outputs[0], 2.4, 5, .6, 1.2); a = g.math('MULTIPLY', g.math('MULTIPLY_ADD', n, .75, .02), g.ramp(sp_.outputs[0], [(.0, (0, 0, 0)), (.45, (.9, .9, .9)), (1., (1, 1, 1))])); e = g.add('ShaderNodeEmission'); g.set(e, 0, (1., .40, .12, 1)); g.set(e, 1, .85); tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY', a, .46)); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(mx.outputs[0], ou.inputs[0])
    for y in (-1.0, -.2, .8, 2.0): o = mesh('sic', np.array([[.15, y, -.2], [4.4, y + .4, -.2], [4.4, y + .4, 3.3], [.15, y, 3.3]], float), [[0, 1, 2, 3]], m, dict(uvw=[[0, 0, y], [1, 0, y], [1, 1, y], [0, 1, y]])); o.visible_shadow = o.visible_diffuse = False
    sw = spot((3.2, -1.5, 2.8), (.6, 0, 1.2), 190, .9, (1, .50, .20))
    def yol(t, T): w = t / T; a = sm((w - .34) / .34) * PI; x = lerp(-1.9, -.10, sm(w / .42)) if w < .42 else lerp(-.10, -2.3, sm((w - .42) / .75) ** 1.2); return np.array([x, .10 + .55 * math.sin(a * .5) ** 2, 1.25 + .06 * math.sin(t * 2)]), a
    def fr(t, u): T = DUR[0]; p, a = yol(t, T); tv.outputs[0].default_value = t * .5; k.pose(t, 1.1 + .5 * math.sin(a), 2.4, turn=.95 * math.sin(a), pec=.7); k.at(p, a, 0, -.12 * math.sin(a)); c = (lerp(-.5, -.15, u), lerp(-4.1, -3.4, u), 1.5); camera(c, (-.15, .2, 1.32), 33); W.tick(t, c, 1.5)
    return fr
def s_iki():
    """iki tür yan yana: önde Kangal balığı taşta, arkada beni balığı yüzer; kamera öbürüne geçer"""
    W = havuz(surf=3., k=.05, n=900, r=(.07, .30), rays=11); me = ico(5, 77, (1.5, .9, .42), .30); me.materials.append(W.mt); o = bpy.data.objects.new('ts', me); bpy.context.scene.collection.objects.link(o); o.location = (0, 0, .42); k = Kb('k', 1.25, 'g'); b = Kb('b', 1.35, 'c'); S = KSuru(16, 'g', 1., 2.4, hi=True); C = KSuru(8, 'c', 1., 2.4, seed=4, hi=True); sp = spot((-2.2, -3, 2.8), (0, 0, 1.2), 210, .8, (1, .96, .88))
    def fr(t, u):
        q = sm((u - .52) / .26); k.pose(t, .45, 1.8, pec=.4); k.at((lerp(-.10, -.18, u), -.42, 1.02), PI + .10 + .04 * math.sin(t * 1.3), -.02); b.pose(t, .75, 1.7, pec=.8); b.at((lerp(.55, -.10, sm(u)), .34, 1.78 + .03 * math.sin(t * 1.6)), PI - .06, .02); dolas(S, 0, 16, t, (0, 2.0, 1.4), (2.4, .8, .7), .5, 5, (.6, .85)); dolas(C, 0, 8, t, (0, 2.6, 1.6), (2.4, .7, .7), .45, 7, (.7, .9)); c = (lerp(-.95, .20, sm(u)), lerp(-3.0, -2.75, u), lerp(1.05, 1.75, q)); camera(c, (lerp(-.12, .05, u), 0, lerp(1.06, 1.66, q)), 34); W.tick(t, c)
    return fr
def s_baska():
    """başka bir akarsu: tepeden, berrak suda akıntıya karşı giden karışık sürü"""
    W = havuz(surf=6.5, k=.035, serin=True, bright=1.2, n=1500, box=(4, 6), c=(0, .5), r=(.10, .50), yos=.45, akn=200, rays=5, iri=5, seed=9, ton=1.); S = KSuru(26, 'g', 1.2, 2.6, seed=7); C = KSuru(16, 'c', 1.2, 2.4, seed=8)
    def fr(t, u): suru_yol(S, t, (.9, .2, .75), PI + .55, .55, (2.4, 1.6, .22), 3, (.75, 1.), 1.1); suru_yol(C, t, (1.2, .5, 1.05), PI + .55, .62, (2.4, 1.6, .22), 5, (.85, 1.1), 1.1); c = (lerp(1.0, -.9, u), lerp(-2.5, -1.6, u), lerp(5.0, 4.5, u)); camera(c, (c[0] * .5, .4, .5), 32); W.tick(t, c, -2.6)
    return fr
def s_neden():
    """meraklı balıklar merceğe kadar gelir"""
    W = havuz(surf=3.2, k=.05, n=700, rays=12); K = [Kb(f'k{i}', 1., 'c' if i == 2 else 'g') for i in range(5)]; P = [(.02, 1.18, .34, 0.), (-.42, 1.50, .75, .35), (.44, 1.62, .95, .6), (-.24, .82, 1.1, .8), (.30, .86, 1.25, .2)]; S = KSuru(30, 'g', 1., 2.6, hi=True); sp = spot((.6, -2.6, 2.7), (0, .6, 1.2), 150, .9, (1, .97, .9))
    def fr(t, u):
        for i, (k, (x, z, y, d)) in enumerate(zip(K, P)): w = 1 - (1 - clamp01((t - d * .8 + .55) / 1.7)) ** 2; yy = lerp(3.6, y, w); xx = x * lerp(2.2, 1, w) + .03 * math.sin(t * 2 + i); k.pose(t + i * .3, 1., 2.6 - .8 * w, pec=.8); k.at((xx, yy, z + .03 * math.sin(t * 1.7 + i * 2)), -PI / 2 + .30 * math.sin(t * 1.5 + i * 1.9) * w + x * .5, .06 * math.sin(t + i), 0)
        dolas(S, 0, 30, t, (0, 3.2, 1.4), (2.2, 1.2, 1.1), .6, 5, (.7, .9)); c = (lerp(-.12, .06, u), lerp(-1.55, -1.30, u), 1.18); camera(c, (0, .6, 1.24), 27); W.tick(t, c)
    return fr
def yosun_tas(W, loc, sc, seed, n=17000, H=(.016, .045), col=((.030, .060, .012), (.17, .25, .045)), genis=.0042):
    """üstü yosun iplikli taş"""
    me = ico(5, seed, (1.25, .95, .60), .30); V = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); N_ = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('normal', N_); N_ = N_.reshape(-1, 3); me.materials.append(tas_mat('yt', .8, .95)); o = bpy.data.objects.new('yt', me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.scale = (sc,) * 3; q = np.random.default_rng(seed); I = np.flatnonzero((N_[:, 2] > .15) & (fbm2(V[:, 0] * 2 + 30, V[:, 1] * 2 + 30, 1.2, 4) > -.22)); I = q.choice(I, n); P = V[I] * sc + loc + q.normal(0, .045 * sc, (n, 3)) * [1, 1, .1]; h = q.uniform(*H, n) * sc; A = q.uniform(0, 6.28, n); m, g = new_mat('yos'); hh = g.attr('h').outputs['Fac']; r = g.attr('r').outputs['Fac']; c = g.mix(hh, (*col[0], 1), (*col[1], 1)); c = g.mix(g.math('MULTIPLY', r, .45), c, (.30, .26, .05, 1)); b = pbr(g, c, .5, caus=True); finish(g, b); K = np.linspace(0, 1, 4); F = (np.array([[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(3)])[None] + np.arange(n)[:, None, None] * 8).reshape(-1, 4); y = mesh('yos', np.zeros((n * 8, 3)), F, m, dict(h=np.tile(np.repeat(K, 2), n), r=np.repeat(q.random(n), 8))); Ni = N_[I]
    def f(t, ruz=.35): s = K[None, :, None]; ek = np.stack([np.cos(A) * .35 + ruz * (1 + .5 * np.sin(t * 2.4 + P[:, 0] * 5)), np.sin(A) * .35 + .10 * np.sin(t * 1.9 + P[:, 1] * 6), 0 * A], -1); B_ = P[:, None] + (Ni[:, None] * s + ek[:, None] * s ** 1.8 * .8) * h[:, None, None]; d = np.stack([-np.sin(A), np.cos(A), 0 * A], -1)[:, None] * (genis * sc * (1 - s * .75)); setco(y, np.stack([B_ - d, B_ + d], 2).reshape(-1, 3))
    return o, f, (V * sc + loc, N_)
def s_yosun():
    """yosunlu taşın üstünde otlayan Kangal balıkları, yakın plan"""
    W = havuz(surf=3., k=.055, serin=True, n=900, r=(.05, .20), yos=.6, akn=70); o, yf, (V, N_) = yosun_tas(W, (0, 0, .55), .95, 41); K = [Kb(f'k{i}', 1.0 - .1 * (i % 3), 'g') for i in range(5)]; P = [(-.10, -.42, 2.9, 0), (.38, -.02, 3.5, .9), (-.45, .22, -.35, .4), (.10, .46, 2.6, 1.2), (.62, .50, 3.3, .7)]; sp = spot((-1.8, -2.6, 2.7), (0, 0, 1.), 170, .8, (1, .97, .86)); Zt = lambda x, y: float(V[np.argmin((V[:, 0] - x) ** 2 + (V[:, 1] - y) ** 2 - .02 * V[:, 2])][2])
    def fr(t, u):
        yf(t)
        for i, (k, (x, y, a, d)) in enumerate(zip(K, P)): il = .09 * t + .02 * abs(math.sin(t * 5 + d * 9)); h = np.array([math.cos(a), math.sin(a)]); x_, y_ = x + h[0] * il, y + h[1] * il; bx, by = x_ + h[0] * .36 * k.L, y_ + h[1] * .36 * k.L; pt = .34 + .06 * math.sin(t * 6 + d * 7); z = Zt(bx, by) + .055 * k.L + math.sin(pt) * .36 * k.L; k.pose(t + d, .55, 2.6, pec=.5); k.at((x_, y_, z), a + .10 * math.sin(t * 3 + d * 5), -pt)
        c = (lerp(-.75, .25, sm(u)), lerp(-1.75, -1.45, u), lerp(2.35, 2.15, u)); camera(c, (0, .05, 1.0), 33); W.tick(t, c, 1.8)
    return fr
def s_az():
    """sıcak havuzun çıplak taşları üstünde süzülen kamera; tek tük balık boşuna yoklar"""
    W = havuz(surf=2.6, k=.055, n=900, r=(.12, .55), box=(5, 6), c=(0, 2), iri=10, rays=14); K = [Kb(f'k{i}', .95, 'g') for i in range(3)]; P = [(-.32, .35, .5, 0), (.50, 1.25, 2.2, 1.), (-.65, 2.2, -.4, 2.)]; C = KSuru(5, 'c', 1., 2.2, hi=True)
    def fr(t, u):
        for k, (x, y, a, d) in zip(K, P): h = np.array([math.cos(a), math.sin(a)]); il = .16 * t; k.pose(t + d, .8, 2.3, pec=.6); pt = .22 + .20 * max(0, math.sin(t * 2.2 + d)); k.at((x + h[0] * il, y + h[1] * il, .62 + .05 * math.sin(t * 2.2 + d)), a + .25 * math.sin(t * 1.1 + d), -pt)
        dolas(C, 0, 5, t, (0, 3.2, 1.2), (2., 1., .5), .4, 3); c = (lerp(.55, -.35, u), lerp(-2.6, -1.35, sm(u)), lerp(1.75, 1.40, u)); camera(c, (lerp(-.1, .05, u), 1.6, .55), 28); W.tick(t, c)
    return fr
def el_su(e, W, rot, loc, kiv=.15, acik=.7): e.pose(0, kiv, acik); e.at(loc, rot)
def s_deri():
    """yandan: avuç içi yukarı açık el suda durur, balıklar gelip parmaklara değer"""
    W = havuz(surf=3.4, k=.045, n=700, rays=12, bright=1.3); e = El('right'); rot = (0, PI / 2 - .10, 0); e.pose(0, .22, .8); e.at((1.35, .1, 1.75), (0, PI / 2 - .12, 0)); S = KSuru(44, 'g', 1.1, 2.8, hi=True); C = KSuru(12, 'c', 1.1, 2.6, hi=True, seed=4); A = ElSuru(e, 26, S, 5, (.62, .84), (-1.4, 1.6), 1.1, (2.0, 3.2)); B = ElSuru(e, 6, C, 7, (.72, .9), (-.8, 1.8), 1.2, (2.2, 3.2)); sp = spot((-1.5, -3.5, 3.2), (0, 0, 1.6), 300, .9, (1, .97, .9))
    def fr(t, u): e.pose(t, .22 + .04 * math.sin(t * 1.4), .8, .06); e.at((1.35, .1, 1.75 + .03 * math.sin(t * 1.3)), (0, PI / 2 - .12 + .03 * math.sin(t), 0)); A.tick(t); B.tick(t); dolas(S, A.n, 44 - A.n, t, (0, 1.8, 1.7), (2.2, 1., 1.), .6, 6, (.6, .8)); dolas(C, B.n, 12 - B.n, t, (0, 2.2, 1.6), (2.2, .9, .9), .5, 8, (.7, .85)); c = (lerp(-.6, .35, sm(u)), lerp(-4.0, -3.2, u), lerp(2.7, 2.15, u)); camera(c, (.05, 0, 1.72), 32); W.tick(t, c)
    return fr
def s_nasil():
    """parmak ucuna yaklaşan tek balık, çok yakın"""
    W = havuz(surf=3.2, k=.05, n=700, rays=11); e = El('right'); e.pose(0, .12, .5); e.at((.62, .10, 3.15), (0, .42, PI / 2 - .5)); k = Kb('k', 1.0, 'g'); S = KSuru(18, 'g', 1., 2.5, hi=True); bpy.context.view_layer.update(); b = e.a.pose.bones['index-finger-tip'].matrix; uc = np.array((e.a.matrix_world @ b).translation); sp = spot((-1.5, -2.2, 2.6), tuple(uc), 110, .8, (1, .96, .88))
    def fr(t, u): e.pose(t, .12, .5, .03); w = sm(u / .75); d = lerp(1.2, .085, w) + .02 * math.sin(t * 9) * (w > .97); k.pose(t, .9 - .3 * w, 2.4, pec=1.); k.at((uc[0] - d - .40, uc[1] - .02, uc[2] - .06), .04 * math.sin(t * 2), .05); dolas(S, 0, 18, t, (0, 2.2, 1.6), (2.1, 1., .9), .5, 5, (.7, .9)); c = (uc[0] - lerp(.75, .35, u), uc[1] - lerp(1.55, 1.15, sm(u)), uc[2] + .22); camera(c, (uc[0] - .22, uc[1], uc[2] - .03), 34); W.tick(t, c)
    return fr
def temas(tur, seed, L, n, vur, rt, sn=.0):
    """yakın plan: iri modeller elin sırtında; vur: didikleme şiddeti"""
    W = havuz(surf=3.6, k=.045, n=600, rays=10, bright=1.3); e = El('right'); e.pose(0, .20, .7); e.at((0, .15, 2.95), rt); sec = lambda P, N_, y: (N_[:, 1] < -.35) & (P[:, 2] < 2.75) & (P[:, 2] > 1.0); K = [Kb(f'k{i}', L * (1 - .10 * (i % 3)), tur) for i in range(n)]
    class Y:   # ElSuru arayüzü: kahraman balıklar
        def yon(s, i, t, bas, d, l=1., roll=0., hiz=1.): d = np.asarray(d) / np.linalg.norm(d); p = np.asarray(bas) - d * .40 * K[i].L; K[i].pose(t + i * .27, .8, 2.6 * hiz, pec=.7); K[i].at(p, math.atan2(d[1], d[0]), math.asin(max(-1, min(1, d[2]))))
    ElSuru.ara = .42 * L; A = ElSuru(e, n, Y(), seed, (1, 1), (-2.2, .4), 1.1, (2., 3.), sec=sec, dik=.35); ElSuru.ara = .20; S = KSuru(30, 'g', 1., 2.5, hi=True, seed=3); C = KSuru(12, 'c', 1., 2.4, hi=True, seed=6); sp = spot((-1.8, -3.2, 3.3), (0, 0, 2.), 230, .8, (1, .96, .88)); return W, e, A, S, C
def s_beni():
    W, e, A, S, C = temas('c', 3, .95, 6, 1, (0, 0, -PI / 2 + .3))
    def fr(t, u): e.pose(t, .20, .7, .03); A.tick(t); dolas(S, 0, 20, t, (0, 2.2, 1.8), (2.2, .9, 1.), .6, 6, (.6, .8)); dolas(C, 0, 12, t, (0, 1.6, 1.8), (2.2, .7, 1.), .5, 8, (.7, .85)); c = (lerp(1.0, .1, sm(u)), lerp(-2.5, -2.15, u), lerp(1.7, 2.15, u)); camera(c, (.0, .0, 1.85), 34); W.tick(t, c)
    return fr
def s_kangal():
    W, e, A, S, C = temas('g', 6, .80, 12, 1, (0, 0, PI / 2 - .25))
    def fr(t, u): e.pose(t, .20, .7, .03); A.tick(t); dolas(S, 0, 30, t, (0, 1.9, 1.8), (2.2, .9, 1.), .6, 6, (.6, .8)); dolas(C, 0, 6, t, (0, 2.4, 1.8), (2.2, .7, 1.), .5, 8, (.7, .85)); c = (lerp(-1.1, -.25, sm(u)), lerp(-1.95, -2.35, u), lerp(2.35, 1.75, u)); camera(c, (.0, .0, 1.75), 34); W.tick(t, c)
    return fr
def s_agiz():
    """alttan bakış: balık kameranın üstünden geçer, hilal ağız ve disk görünür"""
    W = havuz(surf=3.6, k=.05, n=300, rays=8, bright=.80, tavan=(.30, .72, .62)); k = Kb('k', 1.5, 'g'); S = KSuru(20, 'g', 1., 2.4, hi=True); sp = spot((-1.0, -1.4, .3), (-.3, 0, 1.6), 60, .9, (1, .95, .86)); s2 = spot((.8, .9, .3), (-.2, 0, 1.6), 26, .9, (.85, 1, .95))
    def fr(t, u): q = sm(u); x = lerp(.75, .22, q); k.pose(t, .6, 1.8, pec=.6); k.at((x, 0, 1.62 + .02 * math.sin(t * 2)), PI + .05 * math.sin(t * 1.2), .05, .10 * math.sin(t * .9)); dolas(S, 0, 20, t, (0, .4, 2.7), (2., 1.8, .4), .5, 5, (.6, .85)); c = (lerp(.10, -.34, q), lerp(-.95, -.52, q), lerp(.70, .62, q)); camera(c, (lerp(.12, -.20, q), 0, 1.60), 34); W.tick(t, c)
    return fr
def s_disk():
    """akıntıda taşa tutunan balıklar; su ve kum yanlarından hızla geçer"""
    W = havuz(surf=2.8, k=.055, n=800, r=(.06, .25), akn=700, rays=8, serin=True, yos=.25); me = ico(6, 91, (1.35, 1.0, .75), .26); me.materials.append(tas_mat('bt', .9, .35)); o = bpy.data.objects.new('bt', me); bpy.context.scene.collection.objects.link(o); o.location = (0, .1, .55); bpy.context.view_layer.update(); V = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3) + [0, .1, .55]; Zt = lambda x, y: float(np.max(V[np.hypot(V[:, 0] - x, V[:, 1] - y) < .07][:, 2])); K = [Kb(f'k{i}', L, 'g') for i, L in enumerate((1.25, .95, .85, .9))]; P = [(-.05, -.34, 3.02), (.55, .10, 3.25), (-.55, .28, 2.95), (.15, .55, 3.1)]; sp = spot((-1.8, -2.6, 2.6), (0, 0, 1.2), 190, .8, (1, .97, .9)); Q = []
    for k, (x, y, a) in zip(K, P): zb, zk = Zt(x + math.cos(a) * .30 * k.L, y + math.sin(a) * .30 * k.L), Zt(x - math.cos(a) * .20 * k.L, y - math.sin(a) * .20 * k.L); Q.append((zb, math.atan2(zb - zk, .50 * k.L)))
    def fr(t, u):
        for i, (k, (x, y, a), (zb, pt)) in enumerate(zip(K, P, Q)): sars = .05 * math.sin(t * 7 + i * 2); k.pose(t + i * .2, .95, 3.4, turn=.25 * math.sin(t * 2.6 + i), pec=.15); pp = pt * .6 - .04; k.at((x, y, zb + .060 * k.L - math.sin(pp) * .32 * k.L), a + sars, pp)
        c = (lerp(-1.75, -.75, sm(u)), lerp(-1.65, -2.05, u), lerp(1.50, 1.62, u)); camera(c, (.02, -.05, 1.22), 33); W.tick(t, c, 5.5)
    return fr
def s_fark():
    """kaplıca balığı döner, uzaklardan gelen dere akrabasıyla burun buruna gelir"""
    W = havuz(surf=3., k=.06, n=800, r=(.08, .35), rays=12); a = Kb('a', .82, 'g'); b = Kb('b', 1.0, 'g'); sp = spot((0, -3, 2.8), (0, 0, 1.2), 150, .8, (1, .97, .9))
    def fr(t, u): q = sm(u / .55); a.pose(t, .7, 2., pec=.8); a.at((lerp(-1.15, -.44, q), 0, 1.20 + .02 * math.sin(t * 2)), .05 * math.sin(t * 1.5), .02); b.pose(t + .3, .7, 1.9, pec=.8); b.at((lerp(1.5, .50, q), .02, 1.24 + .02 * math.sin(t * 1.8 + 1)), PI + .05 * math.sin(t * 1.3), .02); c = (lerp(-.5, .25, u), lerp(-2.35, -1.75, u), lerp(1.35, 1.25, u)); camera(c, (0, 0, 1.24), 34); W.tick(t, c)
    return fr
def s_dere():
    """karlı kıyıların arasındaki serin derenin içi: akıntı, iri taşlar, büyük balıklar"""
    W = havuz(surf=2.4, k=.075, serin=True, bright=1.05, n=1300, r=(.08, .45), yos=.55, akn=520, rays=5, iri=12, seed=21); K = [Kb(f'k{i}', L, 'g') for i, L in enumerate((1.25, 1.1, 1.0))]; S = KSuru(14, 'g', 1.1, 2.8, hi=True)
    def fr(t, u):
        for i, (k, (x, y, z)) in enumerate(zip(K, ((.05, -.1, 1.02), (.75, .7, .82), (-.70, .95, 1.25)))): k.pose(t + i * .3, 1., 2.9, pec=.4); k.at((x + .10 * math.sin(t * 1.2 + i * 2) - .08 * t, y, z + .04 * math.sin(t * 1.7 + i)), PI + .09 * math.sin(t * 1.5 + i), .03)
        suru_yol(S, t, (.5, 2.4, 1.1), PI, .16, (2.4, .6, .4), 5, (.85, 1.1)); c = (lerp(-1.5, -.5, sm(u)), lerp(-2.3, -2.6, u), lerp(.62, .95, u)); camera(c, (.0, .4, 1.05), 29); W.tick(t, c, 5.)
    return fr
def s_boy():
    """aynı hizada iki balık: üstte dereden, altta kaplıcadan gelen; boy oranı 112,8 / 92,6 mm"""
    W = havuz(surf=3.4, k=.05, n=800, r=(.08, .30), rays=9); L = 1.72; b = Kb('b', L, 'g'); a = Kb('a', L * 92.6 / 112.8, 'g', mats=b.mats); m, g = new_mat('cz'); e = g.add('ShaderNodeEmission'); g.set(e, 1, 1.6); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(e.outputs[0], ou.inputs[0]); q = np.array([[-.007, 0, 0], [.007, 0, 0], [.007, 0, 1], [-.007, 0, 1]]); cz = [mesh('cz', q, [[0, 1, 2, 3]], m) for _ in range(2)]; sp = spot((-1.6, -3.4, 3.), (0, 0, 1.5), 260, .8, (1, .97, .9)); nx = -.84; [setattr(o, 'visible_shadow', False) for o in cz]
    def fr(t, u):
        w = sm(u / .45); zb, za = 1.98, 1.28
        for k, z, d in ((b, zb, 0.), (a, za, .4)): k.pose(t + d, .28, 1.5, pec=.6); k.at((nx + .40 * k.L + (1 - w) * (1.6 if k is a else -2.2) * (1), 0, z + .012 * math.sin(t * 1.7 + d * 5)), PI, 0)
        s = sm((u - .50) / .18); xa, xb = nx + .984 * a.L * .985, nx + .984 * b.L * .985
        for o, x, z0, z1 in ((cz[0], xa, za - .28, zb + .30), (cz[1], xb, za - .28, zb + .30)): o.location = (x, -.02, z0); o.scale = (1, 1, max(1e-3, (z1 - z0) * s))
        c = (lerp(-.25, .10, u), lerp(-4.0, -3.45, sm(u)), 1.70); camera(c, (0.02, 0, 1.63), 34); W.tick(t, c)
    return fr
def s_park():
    """aynı vadi yazdan kışa döner"""
    W = vadi(agac=620, elev=24, gunes=3.7, gcol=(1, .92, .82), gr=(.75, -.65, 0), puslu=.00012); kr = kar_yag(1500, (26, 26, 16), (0, 0, 0), (.035, .075), 3., 1.2)
    def fr(t, u): q = sm(u); a = lerp(-1.32, -1.02, u); r = lerp(265, 215, u); c = (30 + r * math.cos(a), -40 + r * math.sin(a), lerp(120, 82, q)); camera(c, (12, 0, 4), 29); k = sm((u - .10) / .62); W.karset(k * .97 if k > .01 else 0.); d = np.array([12, 0, 4.]) - c; d /= np.linalg.norm(d); kr(t, np.array(c) + d * 22 if k > .15 else (0, 0, -900)); W.tick(t, c)
    return fr
def s_kapu():
    """yarı su altı: sıcak suda sürü"""
    F = 4.4; W = havuz(surf=F, k=.045, bright=1.25, rays=10, n=900, box=(5, 6), c=(0, 2.4)); S = KSuru(70, 'g', 1.1, 2.6, hi=True); C = KSuru(22, 'c', 1.1, 2.4, hi=True, seed=5); H = [Kb('h0', .95, 'g'), Kb('h1', 1.0, 'c')]
    def fr(t, u): dolas(S, 0, 70, t, (0, .9, F - 2.2), (2.6, 2.0, 1.5), .55, 6, (.62, .85)); dolas(C, 0, 22, t, (0, 1.2, F - 2.2), (2.6, 1.8, 1.4), .45, 8, (.75, .95)); H[0].pose(t, .9, 2.2); H[0].at((lerp(1.5, -.9, u), -2.6, F - 1.35 + .04 * math.sin(t * 2)), PI, .03); H[1].pose(t, .9, 2.); H[1].at((lerp(-1.6, .7, u), -2.1, F - 2.35), .05, .02); c = (lerp(.9, -.5, u), lerp(-5.6, -5.0, u), F); tepe_kam(c, c[0] * .3, 31); W.tick(t, c)
    return fr
def s_kapa():
    W = vadi(K=12.5, kar=1., Rm=4000, elev=16, gunes=2.6, gcol=(1, .86, .74), st=.09, gr=(.45, -.85, 0), agac=420, nr=1.25, puslu=.0011, renk=((.55, .62, .76), (.68, .72, .80), (.55, .60, .70))); kr = kar_yag(1500, (5, 8, 4), (0, 2, ZS + 2), (.012, .034), 1.3, .5); q = np.random.default_rng(3); bh = buhar([(q.uniform(-9, 9), q.uniform(5, 30), ZS - .3, q.uniform(2.5, 5.5)) for _ in range(20)], .40)
    def fr(t, u): c = (lerp(.9, -.5, u), lerp(-5.6, -5.0, u), ZS + .015); tepe_kam(c, c[0] * .3, 31); W.tick(t, c); kr(t); bh(t, c)
    return fr
def s_soru():
    """izleyicinin gözünden: havuz kenarından eğilip elini suya uzatır"""
    K = 12.5; W = vadi(K=K, kar=1., Rm=1500, elev=34, gunes=4.2, gr=(.05, -.60, 0), agac=160, nr=1.5, dm=.10, su=((.050, .30, .25), (.30, .56, .46))); FOG['caus'] = 0; O = np.array([0., -46., ZS]); mt = tas_mat('dp', 1.7, 0.); cakil(lambda x, y: 0 * np.asarray(x) + ZS - 1.06, 620, (4.2, 4.2), (.10, .34), (0, O[1] + 1.8), mat=mt); e = El('right'); mansonu(e); e.root.rotation_mode = 'ZYX'; R0 = (1.12, 0, PI / 2 - .15); e.pose(0, .15, .8); e.at(tuple(O + (.40, .25, .28)), R0); S = KSuru(44, 'g', 1.1, 2.7, hi=True); A = ElSuru(e, 18, S, 4, (.62, .8), (.5, 2.2), 1., (1.8, 2.8), sec=lambda P, N_, y: P[:, 2] < ZS - .12, zmin=ZS - .80, zmax=ZS - .14); kr = kar_yag(260, (3, 4, 3), tuple(O + (0, 1, 2)), (.008, .022), .9)
    def fr(t, u): w = sm((t - .1) / 1.1); e.pose(t, .15, .8, .05); e.at(tuple(O + (.40, lerp(-1.3, .25, w), lerp(1.2, .28, w))), R0); A.tick(t); dolas(S, A.n, 44 - A.n, t, tuple(O + (.1, 1.6, -.55)), (1.8, 1.5, .18), .6, 6, (.6, .8)); c = O + (lerp(-.7, -.35, u), lerp(-2.2, -1.9, u), lerp(4.9, 4.5, sm(u))); W.tick(t, c); kr(t); camera(tuple(c), tuple(O + (.20, 1.45, -.3)), 30)
    return fr
def s_cta():
    """dipten yukarı: ışığa karşı dönen balık halkası"""
    W = havuz(surf=6., k=.06, bright=.95, rays=20, n=0, iri=0, zemin=False, tavan=(.45, .88, .76)); S = KSuru(110, 'g', 1.1, 2.7, hi=False); C = KSuru(30, 'c', 1.1, 2.5, seed=4); q = np.random.default_rng(3); a0 = q.uniform(0, 6.28, 140); R = .9 + 1.5 * q.random(140) ** .7; z = q.uniform(2.4, 5.0, 140); L = q.uniform(.55, .85, 140)
    def fr(t, u):
        for i in range(140): a = a0[i] + .85 * t / R[i] ** .6; r = R[i] * (1 + .06 * math.sin(t + i)); (S if i < 110 else C).set(i if i < 110 else i - 110, t, (r * math.cos(a), r * math.sin(a), z[i] + .08 * math.sin(t * 1.4 + i)), a + PI / 2 + .12, .05, L[i], -.35)
        c = (lerp(.5, -.3, u), lerp(-1.5, -1.1, u), lerp(-.7, .1, sm(u))); camera(c, (0, .15, 4), 25); W.tick(t, c)
    return fr
def s_logo():
    """mavi saatte karlı vadi, geri çekilen kamera"""
    W = vadi(kar=1., agac=620, elev=22, st=.036, gunes=1.5, gcol=(.62, .72, 1.), gr=(.8, -.6, 0), puslu=.0011, renk=((.10, .15, .28), (.22, .28, .42), (.12, .16, .26)), buh=.35); kr = kar_yag(1100, (22, 22, 14), (0, 0, 0), (.03, .06), 2.6, .8)
    def fr(t, u): q = sm(u); a = lerp(-1.18, -1.05, q); r = lerp(150, 235, q); c = np.array([18 + r * math.cos(a), -20 + r * math.sin(a), lerp(46, 88, q)]); camera(tuple(c), (8, 20, 16), 28); d = np.array([8, 20, 16.]) - c; d /= np.linalg.norm(d); kr(t, c + d * 20); W.tick(t, c)
    return fr
def birlestir(u, a, cikti, t):
    """alt kare + üst kare: dalgalı su çizgisi, kalın su kenarı"""
    from PIL import Image; from scipy.ndimage import gaussian_filter as gf
    U = np.asarray(Image.open(u).convert('RGB'), np.float32); A = np.asarray(Image.open(a).convert('RGB'), np.float32); H, W, _ = U.shape; x = np.arange(W) / W; y = np.arange(H)[:, None] / H; ek = .020 * math.exp(-t * 1.6); L = UFUK + (.006 + ek) * np.sin(x * 9 + t * 5.5) + (.003 + ek * .5) * np.sin(x * 23 - t * 8) ; d = (y - L[None]) * H; k = H / 960; M = np.clip(d / 1.5 / k + .5, 0, 1)[..., None]; O = A * (1 - M) + U * M; bant = np.clip(1 - np.abs(d - 9 * k) / (9 * k), 0, 1)[..., None]; ys = np.clip((np.arange(H)[:, None] + bant[..., 0] * 26 * k).astype(int), 0, H - 1); O = O * (1 - bant * .75) + U[ys, np.arange(W)[None]] * bant * .75 * .82; O += 85 * np.exp(-(d / (1.8 * k)) ** 2)[..., None] * np.array([.9, 1., 1.]); O *= 1 - .22 * np.exp(-((d - 16 * k) / (7 * k)) ** 2)[..., None]; Image.fromarray(np.clip(O, 0, 255).astype(np.uint8)).save(cikti + '.tmp.jpg', quality=95); os.replace(cikti + '.tmp.jpg', cikti)
def kur(nm, a, b, D0, W_, th, tam):
    DUR[0] = b - a; CAUS.clear(); CIMG.clear(); FOG.clear(); FOG.update(D0); S = reset(W_, W_ * 16 // 9, int(os.environ.get('SPP', 3)))
    if th: S.render.threads_mode = 'FIXED'; S.render.threads = th
    import ortak; lib.rng = ortak.rng = globals()['rng'] = np.random.default_rng(7); fr = globals()['s_' + nm](); S.cycles.denoising_prefilter = 'ACCURATE'; S.cycles.denoising_quality = 'BALANCED'; S.cycles.transparent_max_bounces = 14; S.cycles.max_bounces = 3; S.cycles.diffuse_bounces = 1; S.cycles.glossy_bounces = 1; S.cycles.transmission_bounces = 1; return S, fr
if __name__ == '__main__':
    who = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'orta'; W_ = int(sys.argv[3]) if len(sys.argv) > 3 else 540; th = int(os.environ.get('TH', 0)); names = [c[0] for c in CUT] if who == 'hepsi' else who.split(','); os.makedirs('out', exist_ok=True); D0 = dict(FOG); p, P = int(os.environ.get('P', 0)), int(os.environ.get('NP', 1)); tam = mode == 'tam'
    if not tam: names = names[p::P]
    for nm in names:
        a, b = next((c[1], c[2]) for c in CUT if c[0] == nm); F = range(math.ceil(a * FPS - 1e-6), math.ceil(b * FPS - 1e-6)); ad = lambda n, x='g': f'out/{x}_{n:05d}.jpg' if tam else f'out/{"k" if x == "g" else x}_{nm}_{mode}.jpg'; L = [F[min(len(F) - 1, int(len(F) * (.5 if mode == 'orta' else float(mode))))]] if not tam else [n for n in F if (n // 2) % P == p and not os.path.exists(ad(n))]
        if not L: continue
        t0 = time.time()
        try:
            for alt in BOL.get(nm, (nm,)):
                x = 'g' if nm not in BOL else alt; S, fr = kur(alt, a, b, D0, W_, th, tam); tb = time.time() - t0
                for n in L:
                    fp = os.path.join(HERE, ad(n, x))
                    if tam and os.path.exists(fp): continue
                    t = n / FPS - a; t1 = time.time(); fr(t, t / (b - a)); S.render.filepath = fp + '.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(fp + '.tmp.jpg', fp)
                    if not tam: print('KARE', alt, n, round(time.time() - t1, 1), 'kurulum', round(tb, 1), flush=True)
            if nm in BOL:
                for n in L: birlestir(ad(n, BOL[nm][0]), ad(n, BOL[nm][1]), ad(n), n / FPS - a)
        except Exception as e:
            if tam: raise
            import traceback; print('HATA', nm, traceback.format_exc()[-700:], flush=True); continue
        if tam: print('SAHNE TAMAM', nm, round(time.time() - t0), flush=True)
