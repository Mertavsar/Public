# kullanım: sahneler.py <sahne,sahne|hepsi> [orta | 0..1 | tam] [genişlik] ; tam: out/g_%05d.jpg (24 fps, küresel kare no)
from cevre import *
FPS = 24; CUT = json.load(open(os.environ.get('CUTF', 'cut.json')))
KUM_K = [(.35, (.115, .100, .058)), (.65, (.26, .225, .135))]; KUM_D = [(.35, (.24, .20, .13)), (.65, (.46, .40, .28))]
KANAL = dict(kum=KUM_K, up=(.17, .47, .38), mid=(.035, .20, .17), dn=(.008, .050, .042)); DENIZ = dict(kum=KUM_D, up=(.10, .46, .62), mid=(.010, .15, .27), dn=(.002, .028, .07))
def dip(renk=KANAL, surf=7., k=.055, bright=1.05, grass=False, rays=12, fish=0, zemin=0., kamis=0, seed=2, bos=2.2):
    """yengeç ölçeğinde su altı (1 birim = 20 cm)"""
    FOG.update(renk); E = underwater(zemin, surf, fish=fish, grass=grass, rays=rays, k=k, bright=bright); z = lambda x, y: float(E['Z'](A3([float(x)]), A3([float(y)]))[0]); E['z'] = z; q = np.random.default_rng(seed)
    if kamis:
        mt, g = new_mat('kamis'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; mp = g.add('ShaderNodeMapping'); g.set(mp, 'Vector', p); mp.inputs['Scale'].default_value = (4, 4, .7); c = g.ramp(g.noise(mp.outputs[0], 1.5, 5), [(.35, (.055, .050, .018)), (.55, (.13, .13, .045)), (.72, (.25, .22, .10))]); finish(g, pbr(g, c, .7, g.bump(g.noise(p, 9., 4), .5, .03), .2)); P = []
        for i in range(kamis): a = q.uniform(.35, 2.8); r = bos + 5 * q.random() ** .8; x, y = r * math.cos(a), r * math.sin(a); e = q.normal(0, .35, 2); P.append(tup([(x, y, z(x, y) - .2), (x + e[0] * .5, y + e[1] * .5, surf * .5), (x + e[0], y + e[1], surf + .3)], [.036, .031, .027], None, (0, 1, 0), 10, 8))
        mesh('kamis', *toplu(P), mt)
    return E
def toz(n=160, seed=5, r=(.02, .09)):
    q = np.random.default_rng(seed); return q
def bak(p, c): d = A3(c, float) - A3(p, float); return math.atan2(d[1], d[0])
def yari(gun=(38, 170), sun=(.75, .1, .5), scol=(1, .95, .86), sst=4.0, sazlar=True, renk=KANAL, taban=-.42):
    """yarı su altı kadraj: altta yengeç, üstte Kaunos kaya mezarları (metre)"""
    sky(gun[0], gun[1], .12); sunlight(sst, sun, .02, scol); yamac().location = (4, 118, 0); q = np.random.default_rng(3); m, g = new_mat('nehir'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; tv = g.add('ShaderNodeValue'); n4 = g.add('ShaderNodeTexNoise', noise_dimensions='4D'); g.set(n4, 'Vector', p); g.set(n4, 'W', tv.outputs[0]); g.set(n4, 'Scale', 1.1); g.set(n4, 'Detail', 5.); finish(g, pbr(g, (.020, .075, .060, 1), .06, g.bump(n4.outputs[0], .45, .10), .5)); mesh('nehir', [(-300, .55, 0), (300, .55, 0), (300, 105, 0), (-300, 105, 0)], [[0, 1, 2, 3]], m, smooth_=False).visible_shadow = False
    if sazlar: sazlik([(x, 89 + q.uniform(0, 5), 0) for x in np.arange(-90, 91, 1.5)], boy=3.6); sazlik([(s * q.uniform(5, 13), q.uniform(16, 34), 0) for s in (-1, 1) for _ in range(26)], seed=7, boy=3.2)
    FOG.update(renk, on=True, k=.26, caus=.26, cs=5.); bm, g = new_mat('arka'); e = g.add('ShaderNodeEmission'); z = g.add('ShaderNodeSeparateXYZ', i_0=g.add('ShaderNodeNewGeometry').outputs['Position']).outputs[2]; g.set(e, 0, g.ramp(g.math('MULTIPLY_ADD', z, .55, 1.), [(.0, renk['dn']), (.55, renk['mid']), (1., renk['up'])])); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(e.outputs[0], ou.inputs[0]); o = mesh('arka', [(-9, 4.6, -5), (9, 4.6, -5), (9, 4.6, -.004), (-9, 4.6, -.004)], [[0, 1, 2, 3]], bm, smooth_=False); o.visible_shadow = False
    m2, g = new_mat('taban'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; c = g.ramp(g.noise(p, 3., 5), [(.35, (.15, .125, .072)), (.65, (.34, .285, .175))]); finish(g, pbr(g, c, .95, g.bump(g.noise(p, 14., 5), .6, .03), .1)); xs = np.linspace(-4, 4, 160); ys = np.linspace(-.6, 4.7, 110); X, Y = np.meshgrid(xs, ys, indexing='ij'); zf = lambda x, y: taban + .10 * fbm2(np.asarray(x) + 20, np.asarray(y) + 20, .9, 4); mesh('taban', np.stack([X, Y, zf(X, Y)], -1).reshape(-1, 3), grid_faces(160, 110), m2); mk = simple_mat('kamisalt', (.16, .17, .06), .7); P = []
    for i in range(34): x, y = q.choice([-1, 1]) * q.uniform(.45, 1.9), q.uniform(.9, 3.6); P.append(tup([(x, y, taban - .05), (x + q.normal(0, .03), y, -.2), (x + q.normal(0, .06), y, .0)], [.010, .009, .008], None, (0, 1, 0), 8, 7))
    mesh('kamisalt', *toplu(P), mk); return tv.outputs[0], (lambda x, y: float(zf(A3([[x]]), A3([[y]]))[0, 0]))
def s_h1():
    """Kaunos mezarlarının önünde, yarı su altı: mavi yengeç kameraya doğru yüzüyor"""
    tv, z = yari(); Y = Yengec(True, olcek=.2); S = YariSu()
    def fr(t, u):
        tv.default_value = t * .5; tick(t); e = sm(u); p = V3(lerp(.012, .0, e), lerp(.40, .345, e), lerp(-.100, -.118, e) + .007 * math.sin(t * 7)); w = .5 + .5 * math.sin(t * 2.6); Y.yuz(t, 1.5, {k: (.85 + .08 * math.sin(t * 2.2 + k), .18 + .12 * w, -.15 + .12 * math.sin(t * 2 + k), .55, .55, .15 + .35 * max(0, math.sin(t * 3 + k))) for k in (1, -1)}); Y.at(p, -PI / 2 + lerp(.30, -.22, e) , lerp(-.16, .04, e), .10 * math.sin(t * 3)); c = (lerp(-.02, .015, e), 0, .010); tg = (c[0] + lerp(.02, 0, e), 1, -.085); camera(c, tg, 21); S.set(c, tg, t, 0, .0045); bpy.context.scene.camera.data.clip_start = .01
    return fr
def s_h2():
    """dipte yakın plan: kıskaçlar açılıp kapanır, kameraya yürür"""
    E = dip(kamis=46, fish=6, seed=4); z = E['z']; Y = Yengec(True)
    def fr(t, u): e = sm(u); y = lerp(.9, .35, u); g0 = z(0, y); Y.yuru(t, .55, 1, z=-.205, kis={k: (1.05 + .10 * math.sin(t * 1.7 + k), .12 + .05 * math.sin(t * 1.3 + k * 2), .10 + .16 * math.sin(t * 1.9 + k), .40, .5, .12 + .45 * max(0, math.sin(t * 3 + k * 1.2))) for k in (1, -1)}); Y.at((.12 * math.sin(t * 1.1), y, g0 + .235), -PI / 2 + .30 * math.sin(t * .9), -.05); c = (lerp(-.50, .28, e), lerp(-.92, -.98, e), g0 + lerp(.62, .46, e)); camera(c, (0, y + .1, g0 + .20), 23); uw_tick(E, t, c, (0, 5, 2.5), .3)
    return fr
def kure_kam(la, lo, uz, L, on=None): p = kure_n(la, lo, uz); camera(tuple(p), tuple(kure_n(*on, 10.) if on else (0, 0, 0)), L); c = bpy.context.scene.camera; return p
def dunya_kur(gun=(20, -60)):
    world_flat((.002, .004, .010), 1.); FOG['on'] = False; dunya(); d = kure_n(*gun, 1.); s = sunlight(3.6, (0, 0, 0), .01, (1, .97, .92)); s.rotation_euler = Vector(d).to_track_quat('Z', 'Y').to_euler(); q = np.random.default_rng(2); v = q.normal(0, 1, (900, 3)); v = v / np.linalg.norm(v, axis=1)[:, None] * 160; V0, F0 = ikure(1); m = simple_mat('yildiz', (0, 0, 0), 1., 0, ((1, .97, .9, 1), 1.2), False); r = q.uniform(.05, .16, 900); mesh('yildiz', (v[:, None] + V0[None] * r[:, None, None]).reshape(-1, 3), (F0[None] + np.arange(900)[:, None, None] * len(V0)).reshape(-1, 3), m)
def dik(o, la, lo, r, s, yaw=0.):
    """yüzeye dik duran nesne"""
    n = kure_n(la, lo, 1.); d = V3(0, 0, 1) - n * n[2]; d /= np.linalg.norm(d); R = np.stack([d, np.cross(n, d), n], 1) @ rotm(yaw); M = np.eye(4); M[:3, :3] = R * s; M[:3, 3] = n * r; o.matrix_basis = Matrix(M.tolist()); bpy.context.view_layer.update()
def s_asil():
    """uzaydan Kuzey Amerika'nın Atlantik kıyısına iniş, kıyıda mavi yengeç"""
    dunya_kur((25, -65)); Y = Yengec(True, isik=.26); Y.r.scale = (1, 1, 1)
    def fr(t, u): e = sm(u); Y.yuru(t, .4, 1, z=-.21); dik(Y.r, 31.0, -72.5, 10.0 + .42, 1.75 * sm(t / .5), PI + .5 + .15 * math.sin(t)); la, lo = lerp(26, 20, e), lerp(-30, -66, e); kure_kam(la, lo, lerp(25, 17.2, e), 34, (lerp(20, 32, e), lerp(-45, -74, e)))
    return fr
def s_belirsiz():
    """Atlantik üstünden Akdeniz'e: kesik kesik beliren ve sönen yollar"""
    dunya_kur((30, -25)); q = np.random.default_rng(1); a, b = (36, -74), (36.2, 24); m = simple_mat('yol', (0, 0, 0), 1., 0, ((1., .93, .75, 1), 1.6), False); V0, F0 = ikure(2); n = 34; rota = [[(35, -72), (38, -50), (38, -25), (35.9, -5.6), (38, 5), (36.5, 14), (35, 23)], [(27, -78), (27, -55), (30, -30), (35.9, -5.6), (38, 5), (36.5, 14), (35, 23)], [(41, -66), (47, -42), (46, -20), (38, -11), (35.9, -5.6), (38, 5), (36.5, 14), (35, 23)]]; P = []
    for r in rota: r = A3(r); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(r, axis=0), axis=1))]; f = PchipInterpolator(s / s[-1], r); P.append(A3([kure_n(*f(x), 10.09) for x in np.linspace(0, 1, n)]))
    P = np.concatenate(P); o = mesh('yol', np.zeros((len(P) * len(V0), 3)), (F0[None] + np.arange(len(P))[:, None, None] * len(V0)).reshape(-1, 3), m)
    def fr(t, u): i = np.arange(len(P)); k = i // n; x = (i % n) / n; g = np.clip((t * 1.05 - x * 1.7 - k * .22) * 6, 0, 1); r = .062 * g * (1 - .55 * (.5 + .5 * np.sin(t * 5 + k * 2.1 + i))); setco(o, (P[:, None] + V0[None] * r[:, None, None]).reshape(-1, 3)); e = sm(u); kure_kam(lerp(16, 20, e), lerp(-58, 6, e), lerp(18.5, 17, e), 34, (34, lerp(-52, 10, e)))
    return fr
def s_gemi():
    """yük gemisi, gövdesinden boşalan denge suyu"""
    sky(30, 120, .12); sunlight(3.4, (.9, .1, -.5), .02, (1, .94, .84)); G = gemi_yuk(); m = ocean(200, .9, 7, 11, (5, 5), (-500, -500, 0), (.004, .034, .055))[1]; o, V0, f, d, rr = suj(3600); ag = [(x, -13.1, 3.4) for x in (24, 29)]; j = (np.arange(3600) % 2)
    def fr(t, u): m.time = t * .9 + 3; G.location = (lerp(-4, 5, u), 0, .15 * math.sin(t)); a = (f + t * .75) % 1; T = a * 1.05; p = A3(ag)[j] + [G.location[0], 0, 0]; P = p + np.c_[d[:, 0] * .25 * a, -5.2 * T + d[:, 1] * .18 * a, -.5 * 9.8 * T ** 2 * .75 + d[:, 2] * .30 * a]; k = P[:, 2] < .1; P[k] = p[k] + np.c_[d[k, 0] * 1.5, -4.9 + d[k, 1] * 1.3, np.abs(d[k, 2]) * .7 - 3.35]; r = (.045 + .095 * rr) * (1 + .8 * a); setco(o, (P[:, None] + V0[None] * r[:, None, None]).reshape(-1, 3)); e = sm(u); camera((lerp(150, 66, sm(u * 1.15)), lerp(-88, -36, sm(u * 1.15)), lerp(17, 6, e)), (lerp(22, 27.5, e), -6, lerp(15, 6.0, e)), 29)
    return fr
def s_birak():
    """eski ahşap tekneden suya bırakılan yengeçler"""
    sky(26, 215, .12); sunlight(3.4, (.85, .2, .6), .02, (1, .90, .76)); m = nehir(boy=.16, renk=(.006, .050, .062), size=60, rep=(7, 7), loc=(-210, -210, 0))[1]; T = Tirhandil((.10, .26, .30), (.55, .52, .42), 8., direk=False); i = Insan(True, kep=(.16, .12, .08), gomlek=(.62, .56, .44), pan=(.14, .11, .08)); km = ahsap('sepet', (.42, .27, .11), None, 14.); V, F = don_yuz(egri([(.02, 0), (.20, .01), (.245, .10), (.27, .22), (.262, .23), (.235, .10), (.18, .03), (.01, .025)], 34), 44); w = 1 + .025 * np.sign(np.sin(np.arctan2(V[:, 1], V[:, 0]) * 22)) * np.sign(np.sin(V[:, 2] * 110)); sp = mesh('sepet', V * np.c_[w, w, np.ones(len(w))], F, km); Ys = [Yengec(i_ % 2 == 0, olcek=.30) for i_ in range(4)]; o, V0, f, d, rr = suj(420, 6)
    def fr(t, u):
        m.time = 3 + t; P0, R0 = T.yuz(t, .6, .0, (0, 0)); eg = 1.05 * sm((t - .3) / .9); P = P0 + R0 @ V3(.25, -.42, T.dz + .84); R = R0 @ rotm(-PI / 2, .42 + .22 * sm(t / .9)); c = P + R @ V3(.52, 0, .27); Rs = R0 @ rotm(-PI / 2, eg + .15); el = [c + Rs @ V3(.0, .27 * k, .12) for k in (1, -1)]; ay = [(P0 + R0 @ V3(.25 + .15 * k, -.46, T.dz + .075), R0 @ V3(0, -1, 0)) for k in (1, -1)]; i.poz(P, R, el[0], el[1], ay[0], ay[1], (0, .35)); M = np.eye(4); M[:3, :3] = Rs; M[:3, 3] = c; sp.matrix_world = Matrix(M.tolist()); S = [0] * 0; hp = []
        for n_, Y in enumerate(Ys):
            t0 = 1.05 + .48 * n_; ic = c + Rs @ V3((n_ % 2 - .5) * .16, (n_ // 2 - .5) * .18, .10 + .06 * (n_ // 2)); bas = c + Rs @ V3(.16, (n_ - 1.5) * .09, .24); s = t - t0; Y.yuz(t + n_, 1.6)
            if s < 0: q = sm((s + .35) / .35); p = lerp(ic, bas, q); a = eg * q
            else: p = bas + V3(0, -.55 * s, -.2 * s - 4.9 * s * s); a = eg + 1.4 * s
            tc = t0 + .34
            if p[2] < .02: hp.append((p[0], bas[1] - .55 * .36, t - tc)); p = V3(p[0], bas[1] - .30, max(-1.5, -.05 - 1.2 * (s - .3)))
            Y.at(p, -PI / 2 + .3 * (n_ - 1.5), a * .8, .3 * math.sin(n_ * 2 + 3 * max(0, s)))
        r = np.zeros(420); Pp = np.zeros((420, 3))
        for h_, (x, y, s) in enumerate(hp): k = np.arange(420) % 4 == h_; s = max(0, s); Pp[k] = np.c_[x + d[k, 0] * .55 * s, y + d[k, 1] * .55 * s, .02 + (1.0 + 1.7 * f[k]) * s - 4.9 * s * s]; r[k] = (.004 + .008 * rr[k]) * (Pp[k][:, 2] > 0) * (s > 0)
        setco(o, (Pp[:, None] + V0[None] * r[:, None, None]).reshape(-1, 3)); e = sm(u); camera((lerp(1.9, 1.35, e), lerp(-3.5, -2.9, e), lerp(1.55, 1.15, e)), (.22, -.62, lerp(1.0, .62, e)), 30)
    return fr
def s_kiyi():
    """Ege ve Akdeniz kabartması, kıyılarda mavi yengeçler"""
    FOG['on'] = False; world_flat((.45, .60, .72), .75); sunlight(3.3, (.7, -.35, 0), .03, (1, .95, .87)); Z = np.load(os.path.join(HERE, 'tex/tr_z.npy')); n = Z.shape[0]; L = 60.; Y_, X = np.meshgrid(np.linspace(0, -L, n), np.linspace(0, L, n), indexing='ij'); o = mesh('tr', np.stack([X, Y_, Z * .00042], -1).reshape(-1, 3), grid_faces(n, n)[:, ::-1], resim_mat('tr', 'tr_col.jpg', None, .75, .1)); izgara_uv(o, n, n)
    def xy(la, lo): return ((lo + 180) / 360 * 64 - 36) / 3 * L, -((1 - math.asinh(math.tan(math.radians(la))) / PI) / 2 * 64 - 23) / 3 * L
    K = [(39.1, 26.6), (38.35, 26.0), (37.1, 27.0), (36.55, 28.55), (36.25, 30.55), (36.6, 31.6), (36.1, 33.2), (36.55, 35.0)]; Y = [Yengec(i % 2 == 0, isik=.12) for i in range(len(K))]
    def fr(t, u):
        for i, (c, y) in enumerate(zip(K, Y)): x, w = xy(*c); s = sm((t - .10 - .16 * i) / .30); s = s * (1 + .25 * math.sin(PI * min(1, max(0, (t - .10 - .16 * i) / .45)))); y.yuru(t + i, .5, 1, z=-.21); y.olc = 3.5 * max(s, .001); y.r.scale = (1, 1, 1); y.at((x, w, .23 * 3.5 + .03), -PI / 2 + .5 * math.sin(i * 1.7) + .15 * math.sin(t + i))
        e = sm(u); a, b = xy(37.7, 27.6), xy(36.9, 31.0); camera((lerp(a[0], b[0], e), lerp(a[1] - 13, b[1] - 16, e), lerp(17, 22, e)), (lerp(a[0], b[0], e), lerp(a[1] + 1.2, b[1] + .6, e), 0), 29)
    return fr
def gokmavi(k=1.): FOG['on'] = False; sky(40, 160, .115 * k); sunlight(3.5, (.75, -.25, .3), .02, (1, .95, .86))
def pus(k=.0018, c=(.58, .72, .84)):
    """uzaklık pusu: arazi malzemesine"""
    m = bpy.data.materials['arazi']; g = N(m.node_tree); ou = [n for n in m.node_tree.nodes if n.type == 'OUTPUT_MATERIAL'][0]; sh = ou.inputs[0].links[0].from_socket; d = g.add('ShaderNodeCameraData').outputs['View Distance']; f = g.math('SUBTRACT', 1., g.math('EXPONENT', g.math('MULTIPLY', d, -k))); e = g.add('ShaderNodeEmission'); g.set(e, 0, (*c, 1)); g.set(e, 1, .85); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, f); g.l.new(sh, mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); g.l.new(mx.outputs[0], ou.inputs[0])
def s_soru1():
    """havadan Dalyan: kanal, belde, sazlık"""
    gokmavi(); arazi(); pus(.0010)
    def fr(t, u): e = sm(u); p = AR['yol'](lerp(.20, .33, e)); q = AR['yol'](lerp(.42, .50, e)); camera((p[0] + lerp(16, 9, e), p[1] + lerp(46, 26, e), lerp(40, 17, e)), (q[0], q[1], 0), 28)
    return fr
def s_kanal():
    """Köyceğiz Gölü'nden denize kanal boyunca uçuş"""
    gokmavi(); arazi(); pus(.0010)
    def fr(t, u): e = lerp(u, sm(u), .5); p = AR['yol'](lerp(.02, .62, e)); q = AR['yol'](min(1, lerp(.30, .98, e))); y = lerp(26, 0, sm(u / .25)); camera((p[0] + lerp(3, 10, e), p[1] + y + lerp(6, 16, e), lerp(17, 15, e)), (q[0] + lerp(0, -4, e), q[1], 0), 27)
    return fr
def s_karis():
    """boğazda tatlı ve tuzlu suyun buluşması, İztuzu"""
    gokmavi(1.05); arazi(); pus(.0008); K = AR['K']; g = K[-2]
    def fr(t, u): e = sm(u); a = lerp(-2.45, -1.75, e); r = lerp(30, 23, e); camera((g[0] + r * math.cos(a), g[1] + r * math.sin(a), lerp(19, 12.5, e)), (g[0] + 3.0, g[1] + .5, 0), 30)
    return fr
def s_yasa():
    """kamış dipleri arasında yürüyen yengeç, sular iki tonda"""
    E = dip(kamis=90, fish=10, seed=6, bos=1.9); z = E['z']; Y = Yengec(False)
    def fr(t, u): x = lerp(-.55, .55, u); g0 = z(x, .2); Y.yuru(t, .75, 1, z=-.205); Y.at((x, .2, g0 + .235), PI / 2 + PI + .10 * math.sin(t), -.04); e = sm(u); c = (lerp(-.9, .75, e), lerp(-1.35, -1.25, e), g0 + lerp(.75, .55, e)); camera(c, (x * .85, .25, g0 + .30), 26); uw_tick(E, t, c, (.4, 3.6, 2.2), .1)
    return fr
def s_kurek():
    """arkadan yakın plan: kürek ayaklar"""
    E = dip(renk=KANAL, grass=True, fish=0, seed=8); Y = Yengec(True)
    def fr(t, u): e = sm(u); Y.yuz(t, 1.05); Y.at((0, 0, 2.2 + .03 * math.sin(t * 6.6)), .9 + .10 * math.sin(t), -.28); R = rotm(.9 + .10 * math.sin(t)); c = R @ V3(lerp(-1.15, -1.0, e), lerp(.70, .15, e), 0) + V3(0, 0, 2.2 + lerp(.62, .75, e)); camera(c, tuple(R @ V3(-.20, 0, 0) + V3(0, 0, 2.17)), 38); uw_tick(E, t, c)
    return fr
def s_yuz():
    """yan takip: yüzerek uzaklaşır"""
    E = dip(renk=KANAL, grass=True, fish=14, seed=9, rays=16); Y = Yengec(True)
    def fr(t, u): y = lerp(-.9, 1.0, u); Y.yuz(t, 1.6); Y.at((y, .5, 2.1 + .5 * u + .05 * math.sin(t * 10)), -PI / 2 + .55, -.10, .22 + .1 * math.sin(t * 3)); c = (lerp(-1.0, .3, u), -1.55, lerp(2.75, 3.0, u)); camera(c, (y * .85, .5, 2.12 + .45 * u), 30); uw_tick(E, t, c, (.5, 4, 3), .2)
    return fr
def s_goc():
    """dişi, kanaldan derinleşen mavi suya doğru gider"""
    E = dip(renk=DENIZ, grass=False, fish=16, seed=10, rays=18, surf=9., k=.050); z = E['z']; Y = Yengec(True); Y2 = [Yengec(True) for _ in range(2)]
    def fr(t, u):
        y = lerp(-.3, 1.5, u); Y.yuz(t, 1.4); Y.at((.05, y, 1.15 + .04 * math.sin(t * 9)), PI / 2 + .25 * math.sin(t * .8), -.22, .08 * math.sin(t * 2))
        for i, q in enumerate(Y2): p = (-1.35 + 2.5 * i, y + 1.9 + 1.0 * i, 1.55 - .3 * i + .05 * math.sin(t * 8 + i)); q.yuz(t + i * .4, 1.4); q.at(p, PI / 2 + .1 * i, -.2)
        c = (lerp(.55, -.35, sm(u)), y - 1.65, 1.85); camera(c, (.0, y + .55, 1.22), 28); uw_tick(E, t, c, (-.5, 6, 3.2), 1.4)
    return fr
def s_yumurta():
    """karnında turuncu yumurta kümesi taşıyan dişi"""
    E = dip(renk=DENIZ, fish=6, seed=11, rays=14, bright=1.12); z = E['z']; g0 = z(0, 0); Y = Yengec(True, yumurta=True)
    def fr(t, u): Y.yuru(t, 0, 1, z=-.34, kis={k: (1.0 + .05 * math.sin(t * 1.6 + k), .10 + .06 * math.sin(t * 1.3 + k), -.45, .15, .6, .15) for k in (1, -1)}); e = sm(u); a = lerp(-1.05, -1.95, e); Y.at((0, 0, g0 + .44 + .012 * math.sin(t * 2)), -PI / 2 , -.62, 0); r = lerp(1.45, 1.05, e); c = (r * math.cos(a), r * math.sin(a), g0 + lerp(.42, .26, e)); camera(c, (0, -.05, g0 + .40), 23); uw_tick(E, t, c, (.6, 3.4, 2.4), .3)
    return fr
def s_yavru():
    """açık suda yavrular; ardından küçük yengeçler kıyıya döner"""
    E = dip(renk=DENIZ, grass=True, fish=0, seed=12, rays=18, surf=8.); q = np.random.default_rng(5); (V, F), (VG, FG) = zoea_ag(); m, g = new_mat('zoea'); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', (.85, .72, .52, 1)); g.set(b, 'Roughness', .25); g.set(b, 'Emission Color', (.75, .62, .40, 1)); g.set(b, 'Emission Strength', .35); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY_ADD', g.add('ShaderNodeLayerWeight', i_0=.35).outputs['Facing'], .55, .42)); g.l.new(g.add('ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1]); g.l.new(b.outputs[0], mx.inputs[2]); finish(g, mx.outputs[0]); o = mesh('zoea', V, F, m); gm = simple_mat('zgoz', (.015, .012, .02), .15); og = mesh('zgoz', VG, FG, gm); Z = []
    for i in range(26): r = bpy.data.objects.new('z', None); bpy.context.scene.collection.objects.link(r); [setattr(kopya(k, (0, 0, 0)), 'parent', r) for k in (o, og)]; Z.append((r, A3([q.uniform(-1.1, 1.1), q.uniform(-.6, 2.6), q.uniform(-1.0, 1.0)]), q.uniform(0, 6.28, 3), q.uniform(.085, .15)))
    o.location = og.location = (0, 0, -900); Z[0] = (Z[0][0], V3(.10, -.62, .05), Z[0][2], .17); Z[1] = (Z[1][0], V3(-.30, -.30, .36), Z[1][2], .14); Ys = [Yengec(True) for _ in range(6)]; yr = [(.05, -.35, .02), (-.50, .25, .42), (.45, .35, .50), (-.35, .9, -.12), (.65, 1.0, .05), (.1, 1.6, .62)]
    def fr(t, u):
        e = sm((u - .38) / .30); zc = lerp(4.4, 1.15, sm((u - .30) / .45))
        for r, p, a, s in Z: r.location = (p[0] + .10 * math.sin(t * .9 + a[0]), p[1] + .1 * math.sin(t * .7 + a[1]), 4.4 + p[2] + .10 * math.sin(t * 1.3 + a[2])); r.rotation_euler = (.5 * math.sin(t * .8 + a[0]), .5 * math.sin(t * 1.1 + a[1]), a[2] + t * .5); r.scale = (s,) * 3
        for i, (y, p) in enumerate(zip(Ys, yr)): y.olc = .42; y.r.scale = (1, 1, 1); y.yuz(t * 1.2 + i, 2.); y.at((p[0] + lerp(-1.7, .0, sm((u - .30) / .62)), p[1] + .2, 1.15 + p[2] + .04 * math.sin(t * 9 + i)), .1 + .2 * math.sin(i), -.2)
        c = (0, -1.75, zc + .05); camera(c, (0, .5, zc - .05 * e), 29); uw_tick(E, t, c)
    return fr
def s_ag():
    """ağda yengeç; kıskaç ipleri keser"""
    E = dip(renk=DENIZ, fish=0, seed=13, rays=12); Y = Yengec(True); N_ = Ag(); N_.kesik(V3(.33, 0, .26), .27, .95, .22); N_.kesik(V3(-.42, 0, -.02), .24, 2.05, .22); zz = 1.9
    def bul(P, t): x, z = P[:, 0], P[:, 2]; g = np.exp(-((x / .55) ** 2 + (z / .42) ** 2)); return np.c_[x, .13 * g + .06 * np.sin(x * 2.2 + t * 1.2) + .04 * np.sin(z * 3 - t), z + zz + .02 * np.sin(t * 1.5 + x * 3)]
    def fr(t, u):
        a = lambda t0: math.exp(-((t - t0) / .22) ** 2); s1, s2 = a(1.0) + a(1.35), a(2.1) + a(2.45); kis = {1: (.95 + .15 * math.sin(t * 5) * s1, .50, .10 + .05 * math.sin(t * 2.2), .70, .4, .62 - .62 * min(1, s1)), -1: (1.0 + .15 * math.sin(t * 5) * s2, .12, .15 + .05 * math.sin(t * 1.9), .10, .4, .62 - .62 * min(1, s2))}; Y.yuru(t, .25, 1, z=-.16, kis=kis); sl = .03 * math.sin(t * 6) * (s1 + s2); Y.at((sl, .20, zz + .02 * math.sin(t * 1.5)), -PI / 2 + .05 * math.sin(t * 2), -.55, sl); N_.set(t, bul); e = sm(u); c = (lerp(-.55, .45, e), lerp(-1.45, -1.25, e), zz + lerp(.28, .10, e)); camera(c, (0, .1, zz + .05), 27); uw_tick(E, t, c)
    return fr
def nehir_kiyi(gun=(36, 170), renk=(.012, .062, .050), boy=.10, yam=(0, 95, 0)):
    """arkada Kaunos, önde kanal ve sazlık (metre)"""
    sky(gun[0], gun[1], .12); yamac().location = yam; q = np.random.default_rng(4); sazlik([(x, yam[1] - 28 + q.uniform(0, 5), 0) for x in np.arange(-80, 81, 1.6)], boy=3.6); return ocean(50, boy, 3., 10, (6, 6), (-150, -170, 0), renk)[1]
def s_sofra():
    """nehir kıyısında masada pişmiş mavi yengeç tabağı"""
    m = nehir_kiyi((34, 165)); sunlight(3.3, (.85, .1, .55), .03, (1, .92, .80)); bpy.ops.mesh.primitive_plane_add(size=1, location=(0, .1, 0)); ms = kutu(0, .15, 2.6, 1.3, .76, .80); mesh('masa', *ms, ahsap('masa', (.46, .27, .13), None, 6.), smooth_=False); mesh('isk', *kutu(0, 1.2, 14, 5.0, -.2, .02), ahsap('isk', (.36, .24, .14), None, 5.), smooth_=False); pr = simple_mat('porselen', (.86, .86, .84), .12, caus=False); V, F = don_yuz(egri([(.002, .012), (.10, .012), (.15, .020), (.205, .040), (.212, .042), (.205, .032), (.15, .008), (.09, .0), (.002, 0)], 50), 64); t1 = mesh('tabak', V * [1.2, 1.2, 1], F, pr); t1.location = (0, 0, .80); FOG['on'] = False; Y = Yengec(True, pismis=True, olcek=.235, parlak=.26); Y.yuru(.3, 0, 1, z=-.14); Y.at((.0, -.01, .862), -PI / 2 + .25, 0); Y2 = Yengec(True, pismis=True, olcek=.215, parlak=.26); Y2.yuru(1.1, 0, 1, z=-.12); Y2.at((.05, .075, .918), -PI / 2 - .5, -.12, .10); li = simple_mat('limon', (.90, .66, .05), .35, caus=False); ic = simple_mat('limonic', (.95, .82, .30), .3, caus=False)
    for a in (-2.55, -.55, -.95): V, F = top((0, 0, 0), (.034, .026, .026), None, 12, 16); k = V[:, 2] > 0; V[k, 2] *= .08; o = mesh('limon', V, F, li); o.location = (.185 * math.cos(a), .185 * math.sin(a), .842); o.rotation_euler = (.5, .2, a); o2 = mesh('lic', *top((0, 0, .001), (.030, .022, .003), None, 8, 16), ic); o2.location = o.location; o2.rotation_euler = o.rotation_euler
    ym = simple_mat('maydanoz', (.05, .20, .03), .6, caus=False); q = np.random.default_rng(3); [setattr(mesh('may', *top((0, 0, 0), (.022, .016, .004), None, 5, 7), ym), 'matrix_world', Matrix.Translation((.17 * math.cos(a) + q.normal(0, .015), .17 * math.sin(a) + q.normal(0, .015), .835 + q.uniform(0, .02))) @ Matrix.Rotation(q.uniform(-.8, .8), 4, 'X') @ Matrix.Rotation(a * 3, 4, 'Z')) for a in q.uniform(1.6, 3.4, 26)]; cm, g = new_mat('bardak'); b = g.add('ShaderNodeBsdfGlossy'); g.set(b, 'Roughness', .02); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY_ADD', g.add('ShaderNodeLayerWeight', i_0=.4).outputs['Facing'], .6, .06)); tr = g.add('ShaderNodeBsdfTransparent'); g.set(tr, 0, (.92, .97, .97, 1)); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(b.outputs[0], mx.inputs[2]); finish(g, mx.outputs[0]); V, F = don_yuz(egri([(.002, .006), (.030, .006), (.034, .06), (.037, .13), (.0385, .13), (.036, .06), (.033, .0), (.002, 0)], 30), 36); o = mesh('bardak', V, F, cm); o.location = (.36, .28, .80); o.visible_shadow = False
    def fr(t, u): m.time = 2 + t; e = sm(u); a = lerp(-1.95, -1.42, e); r = lerp(.80, .60, e); c = (r * math.cos(a), r * math.sin(a), lerp(1.24, 1.10, e)); camera(c, (0, .06, lerp(.93, .90, e)), 28, 2.0, r * .98 + .05)
    return fr
def s_tur():
    """gezi teknesi: ipin ucunda sudan çıkan yengeç, bakan yolcular"""
    m = nehir_kiyi((38, 190), yam=(-14, 92, 0)); sunlight(3.4, (.70, .25, .4), .02, (1, .95, .86)); K = KanalTekne(); T = K.r; A = oturan(T, (.55, -.72, .80), -PI / 2, (.62, .16, .10), seed=1, ayo=.14, kep=(.72, .68, .56)); B_ = oturan(T, (-.35, -.72, .80), -PI / 2, (.10, .32, .42), seed=2, ayo=.14, ten=(.52, .30, .19)); C_ = oturan(T, (1.75, .72, .80), PI / 2, (.70, .62, .30), seed=3, ayo=.14); D_ = oturan(T, (-1.9, .72, .80), PI / 2, (.66, .66, .66), seed=4, ayo=.14); Y = Yengec(True, olcek=.36); ip = Ip(.0045, (.80, .80, .74), 40, False); o, V0, f, d, rr = suj(170, 8)
    def fr(t, u):
        m.time = 4 + t; PR = K.yuz(t, .7); y = sm((t - .15) / 1.7); p = V3(.62 + .03 * math.sin(t * 2.2), -1.95 + .03 * math.sin(t * 1.7), lerp(-.10, .72, y)); el = V3(.62, -1.58, lerp(1.0, 1.42, y)); A(t, PR, [el + V3(-.10, 0, -.03), el + V3(.06, 0, .02)], .62, (0, .15)); B_(t, PR, None, .28, (-.45, .30)); C_(t, PR); D_(t, PR); uc_ = V3(p[0], p[1], p[2] + .17); ip.set(np.array([el, lerp(el, uc_, .33), lerp(el, uc_, .66), uc_])); Y.yuz(t * .8, 1., {k: (.75 if k > 0 else 1.3, .85 if k > 0 else .1, .1 if k > 0 else -.3, 1.25 if k > 0 else .1, .4, .05 if k > 0 else .4 + .3 * math.sin(t * 5)) for k in (1, -1)}); Y.at(p, -PI / 2 + .35 * math.sin(t * 1.3), -.75, .15 * math.sin(t * 2.4)); a = (f + t * 1.3) % 1; w = max(0, 1 - max(0, p[2]) / .7); P = p + np.c_[d[:, 0] * .06, d[:, 1] * .05, -.05 - a * max(.05, p[2])]; r = (.004 + .005 * rr) * (w > .02) * (P[:, 2] > 0) * (p[2] > 0) * (rr < .25 + .75 * w); setco(o, (P[:, None] + V0[None] * r[:, None, None]).reshape(-1, 3)); e = sm(u); camera((lerp(1.9, 1.25, e), lerp(-4.5, -3.7, e), lerp(1.15, .95, e)), (lerp(.40, .50, e), -1.4, lerp(.95, .98, e)), 31)
    return fr
def s_sonuc():
    """akşam ışığında yarı su altı: dipte yürüyen yengeç, üstte Kaunos"""
    tv, z = yari((13, 252), (1.02, .0, .80), (1, .74, .48), 6.5, renk=dict(up=(.36, .44, .27), mid=(.055, .17, .13), dn=(.010, .040, .034)), taban=-.27); Y = Yengec(True, olcek=.2); S = YariSu()
    def fr(t, u): tv.default_value = t * .5; tick(t); e = u; x = lerp(-.10, .085, e); y = .50; g0 = z(x, y); Y.yuru(t, .55, 1, z=-.205, f=1.4); Y.at((x, y, g0 + .048), -PI / 2 + .2 * math.sin(t * .7), -.10); c = (lerp(.05, -.03, sm(u)), 0, .010); tg = (c[0] + lerp(-.05, .03, sm(u)), 1, -.09); camera(c, tg, lerp(26, 24, sm(u))); S.set(c, tg, t, 0, .004); bpy.context.scene.camera.data.clip_start = .01
    return fr
def s_soru():
    """kameraya bakan yengeç kıskacını sallar"""
    E = dip(kamis=60, fish=8, seed=14, bos=2.0); z = E['z']; g0 = z(0, 0); Y = Yengec(True)
    def fr(t, u): w = math.sin(t * 4.2); Y.yuru(t, 0, 1, z=-.26, kis={1: (1.05, .55 + .18 * w, .35 + .25 * w, 1.05, .5, .18 + .22 * max(0, w)), -1: (.75, .10, -.60, .10 + .04 * math.sin(t), .55, .12)}); Y.at((0, 0, g0 + .30 + .01 * math.sin(t * 2)), -PI / 2 + .12 * math.sin(t * .9), -.30, .05 * math.sin(t * 2.1)); e = sm(u); c = (lerp(.28, -.10, e), lerp(-1.75, -1.62, e), g0 + lerp(.50, .44, e)); camera(c, (.04, 0, g0 + .44), 26); uw_tick(E, t, c, (-.6, 4, 2.6), .2)
    return fr
def s_cta():
    """ışığa doğru yükselen yengeçler, üstte teknenin gölgesi"""
    E = dip(rays=24, fish=14, seed=15, surf=8.5, bright=.62); T = Tirhandil(L=9., direk=False); T.r.scale = (1.0,) * 3; T.r.rotation_euler = (0, 0, .8); q = np.random.default_rng(8); Ys = [Yengec(i % 2 == 0) for i in range(6)]; yr = [(-.55, .3, 0.), (.65, .9, .55), (-.9, 1.9, 1.3), (.35, 2.3, 2.0), (1.2, 3.0, 1.5), (-.3, 3.4, 3.1)]
    def fr(t, u):
        T.r.location = (.9, 3.6, 8.75 + .04 * math.sin(t))
        for i, (y, p) in enumerate(zip(Ys, yr)): y.yuz(t + i * .7, 1.5 + .1 * i); y.at((p[0] + .1 * math.sin(t + i), p[1], 1.6 + p[2] + .36 * t + .05 * math.sin(t * 8 + i)), -PI / 2 + .6 * math.sin(i * 2.1) + .2 * math.sin(t + i), -.55, .15 * math.sin(t * 1.5 + i))
        c = (lerp(.5, -.25, u), -1.9, lerp(1.0, 1.9, u)); camera(c, (.05, 1.6, lerp(2.7, 4.2, u)), 25); uw_tick(E, t, c, (.2, 4, 4.5), .5)
    return fr
def s_logo():
    """gün batımında kanaldan süzülen tekne, arkada Kaunos"""
    m = nehir_kiyi((8, 250), (.008, .045, .048), .12, (0, 90, 0)); sunlight(5.2, (1.20, 0, .75), .02, (1, .60, .32)); K = KanalTekne(); T = K.r; A = oturan(T, (-2.2, .5, .80), 0., (.7, .68, .6), seed=2)
    def fr(t, u): m.time = 5 + t; x = t * 1.0; PR = K.yuz(t, .6, .10, (-3.0 + x, 22)); A(t, PR); e = sm(u); camera((lerp(5, 1, e), lerp(3, -4, e), lerp(2.6, 5.5, e)), (lerp(0, 0, e), 40, lerp(9.0, 12., e)), 27)
    return fr
def kur(nm, a, b, D0, W_, th):
    DUR[0] = b - a; CAUS.clear(); CIMG.clear(); FOG.clear(); FOG.update(D0); S = reset(W_, W_ * 16 // 9, int(os.environ.get('SPP', 3)))
    if th: S.render.threads_mode = 'FIXED'; S.render.threads = th
    import ortak; AR.clear(); lib.rng = ortak.rng = globals()['rng'] = np.random.default_rng(7); fr = globals()['s_' + nm](); S.cycles.denoising_prefilter = 'ACCURATE'; S.cycles.denoising_quality = 'BALANCED'; S.cycles.transparent_max_bounces = 32; S.cycles.max_bounces = 3; S.cycles.diffuse_bounces = 1; S.cycles.glossy_bounces = 1; S.cycles.transmission_bounces = 1; return S, fr
if __name__ == '__main__':
    who = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'orta'; W_ = int(sys.argv[3]) if len(sys.argv) > 3 else 540; th = int(os.environ.get('TH', 0)); names = [c[0] for c in CUT] if who == 'hepsi' else who.split(','); os.makedirs('out', exist_ok=True); D0 = dict(FOG); p, P = int(os.environ.get('P', 0)), int(os.environ.get('NP', 1)); tam = mode == 'tam'
    for nm in names:
        a, b = next((c[1], c[2]) for c in CUT if c[0] == nm); F = range(math.ceil(a * FPS - 1e-6), math.ceil(b * FPS - 1e-6)); ms = [None] if tam else mode.split('+'); L = [n for n in F if (n // 2) % P == p and not os.path.exists(f'out/g_{n:05d}.jpg')] if tam else [F[min(len(F) - 1, int(len(F) * (.5 if q == 'orta' else float(q))))] for q in ms]
        if not L: continue
        t0 = time.time()
        try:
            S, fr = kur(nm, a, b, D0, W_, th); tb = time.time() - t0
            for i, n in enumerate(L):
                fp = os.path.join(HERE, 'out', f'g_{n:05d}.jpg' if tam else f'k_{nm}_{ms[i]}.jpg')
                if tam and os.path.exists(fp): continue
                t = n / FPS - a; t1 = time.time(); fr(t, t / (b - a)); S.render.filepath = f'{fp}.{p}.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(f'{fp}.{p}.tmp.jpg', fp)
                if not tam: print('KARE', nm, n, round(time.time() - t1, 1), 'kurulum', round(tb, 1), flush=True)
        except Exception as e:
            if tam: raise
            import traceback; print('HATA', nm, traceback.format_exc()[-700:], flush=True); continue
        if tam: print('SAHNE TAMAM', nm, round(time.time() - t0), flush=True)
