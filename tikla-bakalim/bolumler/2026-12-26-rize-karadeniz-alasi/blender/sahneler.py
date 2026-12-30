from orman import *
from harita2 import *
from plan import C as _P
FPS = 24; CUT = json.load(open(os.environ.get('CUTF', 'cut.json')))
GUMUS = 1.
def deniz(k=.045, bright=1., rays=12, surf=5., floor=None, center=(0, 0)):
    FOG.pop('yuz', None)
    FOG.update(up=(.12, .50, .62), mid=(.006, .135, .235), dn=(.001, .030, .075)); W = Set(); W.E = underwater(floor, surf, rays=rays, k=k, bright=bright, center=center); W.tick = lambda t, cam: uw_tick(W.E, t, cam); return W
def hamsi(n, seed=4): return Suru(n, 1., 3.2, K=10, seed=seed)
def kayalar(L, m=None, s0=40):
    m = m or tas_mat('ky2')
    for i, (x, y, z, s) in enumerate(L): me = ico(5, i + s0, (1, .85, .7), .5); me.materials.append(m); o = bpy.data.objects.new('ky', me); bpy.context.scene.collection.objects.link(o); o.scale = (s,) * 3; o.location = (x, y, z); o.rotation_euler = (0, 0, i * 1.7)
def ucus(ts, W):
    """ts: (başlangıç, süre, y, tepe, boy) ; balık -x yönüne basamağı aşar"""
    K = []
    for i, (t0, d, y, h, L) in enumerate(ts): a = (1.75, y, -.25); b = (-1.05, y * .85 + .05, 1.62); K.append((Ala(f'a{i}', L, gum=GUMUS, mats=K[0][0].mats if K else None), t0, d, a, b, h)); f = lambda u, a=a, b=b, h=h: np.array([lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + 4 * h * u * (1 - u)]); uu = np.linspace(0, .5, 200); u1 = uu[np.argmax([f(x)[2] > 0. for x in uu])]; W.sicra((*f(u1)[:2], .02), t0 + d * u1 - .02); W.sicra((b[0], b[1], 1.72), t0 + d * .97)
    def fr(t, v=.62):
        W.tick(t, v)
        for k, t0, d, a, b, h in K:
            u = (t - t0) / d
            if -.6 < u < 1.10: k.o.hide_render = False; k.pose(t, 1.35, 3.0, turn=.5 * math.sin(clamp01(u) * 7), pec=.6); atlayis(k, t, t0, d, a, b, h)
            else: k.o.hide_render = True
    return fr
def yer(t0, d, y, h, t): u = (t - t0) / d; return np.array([lerp(1.75, -1.05, u), lerp(y, y * .85 + .05, u), lerp(-.25, 1.62, u) + 4 * h * u * (1 - u)])
# ================= SAHNELER =================
def s_h1():
    """açılış: iri gümüş alabalık köprünün altından, sığ akıntıda sırtı suyun dışında kameraya doğru gelir"""
    W = dvadi(9.0, elev=48, rot=20, gr=(-.42, .22, 0), gunes=5.2, ince=(10.5, 20.5)); isk = spot((1.9, 16.2, 3.0), (0, 13.3, .75), 170, .8, (1, .97, .92)); k = Ala('k', 1.35, gum=1.); Xw, Yw = W.g; hz = 1.05
    for o in bpy.data.objects:
        if o.name.startswith('ky') and 9 < o.location.y < 24 and abs(o.location.x - float(W.cx(o.location.y))) < 1.9: o.hide_render = True
    q = np.random.default_rng(3); n = 520; tet, tf = damla_ag(); nt = len(tet); dm = simple_mat('damla', (.85, .93, .95), .1, emis=((.8, .9, .95, 1), .25)); sp = mesh('sp', np.zeros((n * nt, 3)), (tf[None] + np.arange(n)[:, None, None] * nt).reshape(-1, 3), dm); sg = q.choice([-1, 1], n); dv = np.stack([sg * np.abs(q.normal(.55, .35, n)), q.normal(-.1, .4, n), q.uniform(.5, 2.2, n)], -1); lf = q.uniform(.45, .85, n); ph = q.random(n); al = np.where(q.random(n) < .30, q.uniform(.22, .40, n), q.uniform(-.80, -.40, n)); rr = q.uniform(.004, .013, n); ST = W.so.data.attributes['st']
    yf = lambda t: 13.0 + hz * t; xf = lambda t: W.cx(yf(t)) + .10 * np.sin(np.asarray(t) * 2.1); zf = lambda t: W.eg(yf(t)) + .105 + .030 * np.sin(np.asarray(t) * 5.2)
    def fr(t, u):
        y0, x0 = float(yf(t)), float(xf(t)); dx, dy = Xw - x0, (Yw - y0) / 1.35; ic = np.exp(-(dx / .13) ** 2) * smooth(dy, -.62, -.45) * (1 - smooth(dy, .30, .42)); v = np.abs(np.abs(dx) - .10 - .42 * np.clip(.42 - dy, 0, None)); dal = np.exp(-(v / .085) ** 2) * np.exp(-np.clip(.42 - dy, 0, None) * .9) * (dy < .50); bas = np.exp(-(dx / .16) ** 2 - ((dy - .46) / .10) ** 2); iz = np.exp(-(dx / .22) ** 2) * (dy < -.45) * np.exp(-np.clip(-.45 - dy, 0, None) * .8)
        W.ek = lambda a, b: .045 * dal + .015 * bas - .03 * ic; W.tick(t, .9); st = W.stb.copy(); st[..., 2] = np.clip(st[..., 2] + .62 * dal + .30 * bas + .6 * iz, -.1, 1.05); ST.data.foreach_set('vector', st.astype(np.float32).ravel())
        k.pose(t, 1.5, 3.0, pec=.5); k.at((x0, y0, float(zf(t))), PI / 2 + .10 * math.sin(t * 5.0), .13 + .05 * math.sin(t * 5.2 + 1), .10 * math.sin(t * 5.0 + .6))
        a = ((t * 1.0 / lf + ph) % 1) * lf; tb = t - a; p = np.stack([xf(tb) + sg * .07, yf(tb) + al * 1.35, zf(tb) + .02], -1) + dv * a[:, None]; p[:, 2] -= 3.6 * a ** 2; setco(sp, (p[:, None] + tet[None] * (rr * (1 - .5 * a / lf))[:, None, None]).reshape(-1, 3))
        isk.location = (x0 + 1.9, y0 + 2.9, float(W.eg(y0)) + 2.4)
        e = sm(u); c = (x0 + lerp(1.45, .95, e), y0 + lerp(1.15, 1.62, e), float(W.eg(y0)) + lerp(.42, .60, e)); camera(c, (x0 + .02, y0 - .12, float(W.eg(y0)) + lerp(.36, .42, e)), 26)
    return fr
def s_h2():
    """zaman geriye: aynı kadrajda gümüş balık küçülür, benekleri geri gelir"""
    W = dere(2.0, .05, 1.45, 1300, (5, 4), (.04, .14), iri=5, akn=160, rays=3); k = Ala('k', 1., gum=1., parr=.45); sp = spot((-1.2, -2., 2.2), (0, 0, .95), 26, .6, (1, .96, .88))
    def fr(t, u): q = sm((u - .08) / .80); k.gum(1 - sm((u - .10) / .55)); s = lerp(1.10, .46, q); k.root.scale = (s,) * 3; k.pose(t, .9, 2.3, pec=.6); k.at((.02, 0, .95 + .02 * math.sin(t * 3)), PI + lerp(-.45, .22, q), .03); c = (lerp(.25, -.10, q), lerp(-2.35, -1.25, q), lerp(1.12, .98, q)); camera(c, (lerp(.10, .04, q), 0, .95), 34); W.tick(t, c, -2.6)
    return fr
def s_ad():
    """tanıtım: iri gümüş alabalık yavaşça döner"""
    W = dere(2.6, .05, 1.2, 1100, (6, 5), (.06, .2), iri=7, akn=80); k = Ala('k', 1.1, gum=1.); sp = spot((-1.6, -2.4, 2.4), (0, 0, 1.2), 110, .6, (1, .96, .88))
    def fr(t, u): q = sm(u); k.pose(t, .8, 1.5, pec=.6); k.at((.04, 0, 1.22 + .03 * math.sin(t * 2)), PI + lerp(.95, .12, q), .03); c = (0, lerp(-2.35, -2.10, q), lerp(1.05, 1.28, q)); camera(c, (.10, 0, 1.22), 35); W.tick(t, c, 1.6)
    return fr
def s_rize():
    """sınır çizgileri net Türkiye; Rize ili yanar, kamera iner"""
    W = harita2(); x, y = W.xy(40.99, 41.15); a, b = W.xy(35.5, 39.6); ar, g_ = new_mat('arka'); finish(g_, pbr(g_, (.075, .085, .092, 1), .9, None, .1)); mesh('arka', np.array([[-30, -30, -.02], [30, -30, -.02], [30, 30, -.02], [-30, 30, -.02]], float), np.array([[0, 1, 2, 3]]), ar); o = yazi('Rize', (x - .02, y - .45), .17, .16); o2 = yazi('KARADENİZ', (x - .62, y + .40), .11, .16)
    def fr(t, u):
        q = sm((u - .16) / .62); d = math.exp(lerp(math.log(18.2), math.log(3.3), q)); w = (d - 3.3) / 14.9; tx, ty = lerp(x - .06, a, w), lerp(y - .02, b, w); k = d / 1000; W.ic(k * .62, .004); W.dk(k * 1.9, .006); W.ds(k * 1.0, .009); yan = sm((u - .30) / .22); W.par.outputs[0].default_value = yan * (.80 + .14 * math.sin(t * 6)); W.rz(k * 1.5 * yan + 1e-6, .012); s = max(1e-3, sm((q - .62) / .3)); o.scale = o2.scale = (s,) * 3; camera((tx, ty - d * .16, d * .97), (tx, ty, 0), 36)
    return fr
def s_vadi():
    """kamera köprünün altından ormanlı vadiye süzülür"""
    W = dvadi(6.5)
    def fr(t, u): W.tick(t, .9); q = sm(u) * .5 + u * .5; y = lerp(-9.5, -3.0, q); c = (float(W.cx(y)) + lerp(-.9, .1, q), y, lerp(3.1, 1.75, q)); camera(c, (float(W.cx(9)) , 14, lerp(3.6, 3.3, q)), 27)
    return fr
def s_dogum():
    """çakılların arasından, alçaktan yukarı bakış: kehribar yavrular ışığa doğru çıkar"""
    W = dere(3.4, .055, 1.55, 420, (4, 3.4), (.22, .55), iri=0, amp=.2, akn=70, bos=((0, .1, .80), (0, -1.2, .75)), rays=14); ym = cam_mat('ym', (1., .42, .12), .50, 1., .8); q = np.random.default_rng(4); Zg = lambda x, y: float(W.Z(np.array([x]), np.array([y]))[0]); mt = dict(b=cam_mat('ab', (.98, .74, .42), .34, .95, .75), f=cam_mat('af', (.95, .80, .52), .12, .5, .7), y=doku('ay', (1., .36, .06)), e=simple_mat('ag', (.004, .005, .008), .08, caus=False), i=doku('ai', (.50, .26, .10)), h=isik('ah', (.9, .6, .2), 0.)); L = [Larva('h', .74, False, mt)] + [Larva(f'l{i}', .60, False, mt) for i in range(5)]
    kayalar(((-1.02, -.25, .12, .62), (1.05, -.10, .10, .66), (-.55, 1.0, .05, .55), (.72, 1.25, .05, .60)))
    for x, y in ((-.30, -.42), (-.10, -.50), (.12, -.40), (.32, -.46), (.02, -.22), (-.22, -.18), (.26, -.16)): o = kure(.095, ym, 28); o.location = (x, y, Zg(x, y) + .10)
    P = [(.02, .10, 1.10, .0, .2), (.42, .45, 1.50, .35, 2.6), (-.42, .55, 1.35, .6, .6), (.12, 1.0, 1.95, .1, 3.3), (-.30, .95, .95, 1.0, 2.9), (.55, .20, .85, 1.3, .1)]
    def fr(t, u):
        for i, (l, p) in enumerate(zip(L, P)): k = sm((t + .75 - p[3]) / 2.4); l.pose(t + i * .3, 1.1, 3.4); l.at((p[0] * (.35 + .65 * k) + .05 * math.sin(t * 2.2 + i), p[1] - .25 * (1 - k), lerp(.12, p[2], k)), p[4] + .35 * math.sin(t * 1.3 + i), lerp(1.25, .55, k))
        c = (lerp(-.18, .16, u), lerp(-1.75, -1.55, u), lerp(.36, .42, u)); camera(c, (.02, .25, lerp(.78, 1.02, sm(u))), 29); W.tick(t, c, .8)
    return fr
def s_benek():
    """kamera benekli yanında baştan kuyruğa süzülür"""
    W = dere(2.0, .05, 1.5, 900, (5, 4), (.04, .14), iri=6, akn=60); k = Ala('k', 1., genc=True, parr=.5); sp = spot((-.8, -1.6, 2.0), (0, 0, .9), 38, .7, (1, .95, .85))
    def fr(t, u): q = sm(u); k.pose(t, .55, 1.8, pec=.7); k.at((0, 0, .92), PI + .06, 0); c = (lerp(-1.15, .10, q), lerp(-1.42, -2.0, q), lerp(1.08, .98, q)); camera(c, (lerp(-.02, .06, q), 0, .92), 34); W.tick(t, c, 1.8)
    return fr
def s_yavru():
    """üstten bakış: kayanın ardında akıntıdan korunan yavrular, geçen yapraklar ve mevsimler; balıklar büyür"""
    W = dere(4.2, .030, 1.35, 800, (4.5, 4), (.05, .15), c=(0, .3), iri=0, akn=260, rays=3); kayalar(((-1.02, .10, .12, .78), (1.25, 1.15, .08, .52), (1.15, -1.25, .05, .42), (-1.3, 1.9, .1, .6))); k = Ala('k', 1., genc=True, parr=.45); K2 = [Ala(f'k{i}', 1., genc=True, parr=.45, mats=k.mats) for i in range(4)]; P = [(.42, .55, .80, .62), (.10, -.52, .85, .55), (.50, 1.05, .70, .50), (-.45, 1.05, .75, .56)]; q = np.random.default_rng(6); G = [doku(f'yp{i}', c, .6, .25) for i, c in enumerate(((.85, .30, .04), (.90, .55, .06), (.40, .50, .08)))]; a = np.linspace(0, PI, 9); Y = []
    e = np.stack([np.linspace(-1, 1, 9), .42 * np.sin(a) ** .8, .10 * np.cos(a * 2)], -1); V = np.vstack([e, e * [1, -1, 1]]); F = np.array([[i, i + 1, i + 10, i + 9] for i in range(8)])
    for i in range(26): o = mesh('yp', V * q.uniform(.045, .085), F, G[0 if i % 5 < 2 else (1 if i % 5 < 4 else 2)]); Y.append((o, q.uniform(-2.6, 2.6), q.uniform(-1.3, 1.6), q.uniform(1.0, 2.1), q.uniform(.55, .95), q.uniform(0, 6.28, 3)))
    sp = spot((.6, -1.2, 4.0), (0, 0, .8), 420, .7, (1, .9, .75))
    def fr(t, u):
        g = lerp(.50, 1.02, sm(u)); w = sm((u - .25) / .5); sp.data.color = (1, lerp(.72, .97, w), lerp(.42, .90, w)); k.root.scale = (g,) * 3; k.pose(t, 1., 2.3, pec=.9); k.at((.02 + .04 * math.sin(t * 1.7), .02 + .05 * math.sin(t * 1.1), .95), PI + .10 * math.sin(t * 1.4), .04)
        for i, (o, p) in enumerate(zip(K2, P)): o.root.scale = (g * p[3],) * 3; o.pose(t + i * .37, 1., 2.4, pec=.7); o.at((p[0] + .06 * math.sin(t * 1.5 + i * 2), p[1] + .06 * math.sin(t * 1.2 + i), p[2]), PI + .16 * math.sin(t * 1.3 + i * 1.7), .03)
        for o, x, y, z, v, r in Y: o.location = ((x + v * t + 2.6) % 5.2 - 2.6, y + .10 * math.sin(t * 1.5 + r[0]), z + .05 * math.sin(t * 2 + r[1])); o.rotation_euler = (.5 * math.sin(t * 1.6 + r[0]), .5 * math.sin(t * 1.9 + r[1]), r[2] + .6 * t)
        c = (lerp(-.10, .12, u), lerp(-1.42, -1.10, u), lerp(2.35, 2.75, u)); camera(c, (.05, .12, .85), 33); W.tick(t, c, -2.4)
    return fr
def s_acaba():
    """küçük balık, önünde açılan derin maviye bakar"""
    W = deniz(k=.075, bright=1.0, rays=14, surf=3.4); Zb = lambda x, y: .15 - 2.6 * smooth(y, .8, 5.) + .25 * fbm2(x + 60, y + 60, .5, 5); a = np.linspace(-9, 9, 200); X, Y = np.meshgrid(a, a, indexing='ij'); m, g = new_mat('yatak'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; finish(g, pbr(g, g.ramp(g.noise(p, 6., 6, .7), [(.3, (.06, .055, .04)), (.6, (.24, .20, .13)), (.75, (.40, .34, .24))]), .9, g.bump(g.noise(p, 30., 4), .7, .03), .2)); mesh('yatak', np.stack([X, Y, Zb(X, Y)], -1).reshape(-1, 3), grid_faces(200, 200), m); cakil(Zb, 900, (3.4, 2.6), (.05, .17), (0, .4)); k = Ala('k', .60, genc=True, parr=.45); B = Ala('b', 1.5, hi=False, gum=1.)
    def fr(t, u): q = sm(u); k.pose(t, .9, 2.4, pec=.8); k.at((lerp(-.20, .06, q), lerp(-.75, -.15, q), 1.02 + .03 * math.sin(t * 2.2)), PI / 2 - 1.02 + .12 * math.sin(t * 1.5), .02); B.pose(t, .9, 1.3); B.at((lerp(2.3, -1.2, u), 6.2, 1.9), PI - .1, 0); c = (lerp(-.42, -.30, u), lerp(-2.05, -1.60, q), 1.22); camera(c, (.06, .9, 1.12), 32); W.tick(t, c)
    return fr
def s_hazir():
    """kamera balığın burnundan yanına döner; gövde solmaya başlar"""
    W = dere(2.6, .055, 1.35, 1200, (6, 5), (.05, .16), iri=8, akn=120, rays=4); k = Ala('k', 1., genc=True); sp = spot((-1.2, -2.4, 2.6), (0, 0, 1.1), 34, .7, (1, .96, .88))
    def fr(t, u): q = sm(u); k.pose(t, .7, 1.7, pec=.9); k.at((0, 0, 1.08 + .02 * math.sin(t * 2)), PI, .03); k.gum(lerp(0, .34, sm((u - .3) / .7))); a = lerp(math.radians(196), math.radians(262), q); R = lerp(1.55, 2.0, q); c = (R * math.cos(a) + .05, R * math.sin(a), lerp(1.34, 1.16, q)); camera(c, (lerp(-.05, .08, q), 0, 1.07), 33); W.tick(t, c, 2.)
    return fr
def s_gumus():
    """dönüşüm: benekler solar, gövde gümüşe döner"""
    W = dere(2.6, .055, 1.25, 1100, (6, 5), (.05, .18), iri=7, akn=80); k = Ala('k', 1., genc=True); sp = spot((-1.6, -2.2, 2.4), (0, 0, 1.2), 90, .6, (1, .97, .92))
    def fr(t, u): q = sm((u - .08) / .78); k.gum(q * 1.02); k.pose(t, .75, 1.7, pec=.6); k.at((.02, 0, 1.18 + .02 * math.sin(t * 2)), PI + lerp(.38, -.30, sm(u)), .02); sp.location = (lerp(-1.8, 1.6, u), -2.0, 2.2); sp.rotation_euler = (Vector((0, 0, 1.2)) - sp.location).to_track_quat('-Z', 'Y').to_euler(); c = (.10, lerp(-2.25, -2.05, sm(u)), 1.24); camera(c, (.11, 0, 1.18), 35); W.tick(t, c, 1.6)
    return fr
def s_iner():
    """gümüş gençler kayaların arasından akıntıyla kameraya iner"""
    W = dere(2.0, .06, 1.25, 1700, (6, 5), (.05, .17), c=(-1, 0), iri=0, akn=460); kayalar(((-3.2, 1.7, .1, .9), (-1.6, -1.5, .05, .7), (-5.5, -1.6, .1, 1.1), (-6.8, 1.9, .1, 1.2), (-.6, 1.8, .0, .6))); S = ASuru(26, 1.1, 2.6, gum=.92, genc=True); q = np.random.default_rng(8); P = q.uniform(-1, 1, (26, 3)) * [2.6, .62, .42]; ph = q.uniform(0, 6.28, 26)
    def fr(t, u):
        for i in range(26): x = -2.6 + P[i, 0] + 1.25 * t; S.set(i, t, (x, P[i, 1] + .18 * math.sin(x * 1.1 + ph[i] * .3), .95 + P[i, 2] + .06 * math.sin(t * 2 + ph[i])), .18 * math.cos(x * 1.1 + ph[i] * .3), .05 * math.sin(t * 2 + ph[i]), .60)
        c = (lerp(1.55, 1.25, u), lerp(-.75, -.45, u), 1.22); camera(c, (-2.0, .1, .92), 28); W.tick(t, c, 5.)
    return fr
def top(n, seed=3, R0=(.35, 1.35)): q = np.random.default_rng(seed); return q.uniform(0, 6.28, n), np.sqrt(q.uniform(R0[0] ** 2, R0[1] ** 2, n)), q.normal(0, .5, n)
def s_deniz():
    """Karadeniz: hamsi sürüsünün içinden geçen gümüş alabalıklar"""
    W = deniz(k=.05, bright=1.05, rays=16, surf=5.); n = 230; S = hamsi(n); a0, R, z = top(n); k = Ala('k', 1.05, gum=1.); k2 = Ala('k2', .92, gum=1., mats=k.mats)
    def fr(t, u):
        x = lerp(-1.7, 1.15, u); k.pose(t, 1.25, 3.0); k.at((x, -.35 + .25 * math.sin(x * 1.4), .05 + .12 * x), .10 + .30 * math.cos(x * 1.4), .10); k2.pose(t + .3, 1.2, 2.8); k2.at((x - .75, .55, -.45 + .1 * x), .12, .06)
        for i in range(n): a = a0[i] + .75 * t / max(.5, R[i]); p = np.array([R[i] * math.cos(a) * 1.05, .7 + R[i] * math.sin(a), z[i] * (1.25 - .3 * R[i])]); d = p - np.array([x + .25, -.1, .1 * x]); l = np.linalg.norm(d) + 1e-3; p = p + d / l * .85 * math.exp(-(l / .75) ** 2); S.set(i, t, p, a + PI / 2, .1 * math.sin(i + t), .235, -.1, 1.)
        c = (lerp(-.35, .25, u), -2.75, lerp(-.35, .05, u)); camera(c, (.05, .4, .05), 32); W.tick(t, c)
    return fr
def s_buyu():
    """yolda giderek irileşen balık, yanında hamsiler"""
    W = deniz(k=.05, bright=1.05, rays=14, surf=4.6); S = hamsi(90, 7); q = np.random.default_rng(5); P = q.uniform(-1, 1, (90, 3)) * [2.4, 1.2, 1.3]; ph = q.uniform(0, 6.28, 90); k = Ala('k', 1., gum=1.)
    def fr(t, u):
        g = lerp(.42, 1.30, sm(u * 1.1)); k.root.scale = (g,) * 3; k.pose(t, 1., 2.2, pec=.4); k.at((.02, 0, .04 * math.sin(t * 2)), lerp(-.12, .16, u), .04)
        for i in range(90): x = (P[i, 0] - 1.1 * t * (1 + .2 * math.sin(ph[i])) + 2.4) % 4.8 - 2.4; S.set(i, t, (x, 1.75 + P[i, 1], P[i, 2] + .05 * math.sin(t * 2 + ph[i])), .08 * math.sin(t * 2 + ph[i]), 0, .235)
        c = (lerp(.35, -.1, u), -2.35, lerp(-.25, .12, u)); camera(c, (0, 0, 0), 35); W.tick(t, c)
    return fr
def s_neden():
    """iri balık güneşe karşı yön değiştirir"""
    W = deniz(k=.045, bright=1.15, rays=20, surf=3.6); k = Ala('k', 1.25, gum=1.); k2 = Ala('k2', 1.05, hi=False, gum=1.)
    def fr(t, u): q = sm(u); a = lerp(-.2, PI - .55, q); k.pose(t, .9, 1.7, turn=lerp(.0, .55, math.sin(PI * clamp01(u))), pec=.7); k.at((lerp(-.35, .02, math.sin(PI * u * .8)), .1, lerp(.55, .85, q)), a, .10); k2.pose(t, .9, 1.5); k2.at((lerp(1.9, .4, u), 3.4, 1.5), PI - .2, .05); c = (lerp(.45, -.25, u), -2.55, -.35); camera(c, (.02, .1, .72), 33); W.tick(t, c)
    return fr
def s_cunku():
    """denizden dere ağzına ve ormanlı vadiye uçuş"""
    m, tv = kiyi()
    def fr(t, u): m.time = 3 + t * .8; tv.outputs[0].default_value = t; q = sm(u); c = (lerp(-38, -6, q), lerp(-105, -66, q), lerp(16, 25, q)); camera(c, (lerp(6, 3, q), 95, lerp(26, 18, q)), 28)
    return fr
def s_agiz():
    """yarı su altı: mavi deniz suyu ile yeşil dere suyu karışırken balık bekler"""
    W = dere(2.3, .085, 1.05, 1000, (5, 4), (.05, .16), iri=5, akn=420); k = Ala('k', 1., gum=1.); S = ASuru(6, .8, 1.6, gum=1., mats=k.mats); n = 420; q = np.random.default_rng(12); P = q.uniform(-1, 1, (n, 3)) * [2.6, 1.1, .75]; pt = isik('tat', (.55, 1., .60), 1.7); tet = np.array([[1, 0, -.7], [-1, 0, -.7], [0, 1, .7], [0, -1, .7]]) * .0055; po = mesh('pt', np.zeros((n * 4, 3)), (np.array([[0, 1, 2], [0, 3, 1], [0, 2, 3], [1, 3, 2]])[None] + np.arange(n)[:, None, None] * 4).reshape(-1, 3), pt)
    def fr(t, u): k.pose(t, .8, 1.8, pec=.9); k.at((.06 + .04 * math.sin(t * 1.5), 0, 1.10 + .03 * math.sin(t * 2.1)), PI + lerp(.42, .12, sm(u)), .06); suru_yol(S, t * .25, (.7, 1.5, 1.05), PI + .1, .1, (1.2, .5, .45), L=(.8, .95)); x = (P[:, 0] + 1.3 * t + 2.6) % 5.2 - 2.6; r = np.hypot(P[:, 1] * 1.0, P[:, 2]) + 1e-3; b = np.exp(-(x / .55) ** 2) * .22 * np.exp(-r * 2.); Q = np.stack([x, P[:, 1] + P[:, 1] / r * b, 1.1 + P[:, 2] + P[:, 2] / r * b], -1); setco(po, (Q[:, None] + tet[None]).reshape(-1, 3)); c = (lerp(-.70, -.30, u), lerp(-1.95, -1.80, u), 1.18); camera(c, (.12, 0, 1.10), 33); W.tick(t, c, 4.)
    return fr
def s_tirman():
    """kamera arkadan izler: balıklar kayaların arasından yukarı çıkar"""
    W = dere(1.9, .06, 1.3, 1900, (7, 4), (.05, .17), c=(-2, 0), iri=0, akn=520); kayalar(((-2.4, 1.35, .15, .8), (-3.4, -1.5, .1, .95), (-5.2, 1.0, .1, 1.0), (-6.6, -1.2, .1, 1.1), (-.9, -1.55, .0, .55))); k = Ala('k', 1., gum=1.); S = ASuru(7, 1.2, 3., gum=1., mats=k.mats); P = [(-1.6, .5, .95), (-2.4, -.35, .75), (-.7, .75, 1.2), (-3.2, .3, 1.15), (-3.8, -.6, .85), (-4.6, .1, 1.1), (-1.5, -.7, 1.3)]
    def fr(t, u):
        d = .55 * t; k.pose(t, 1.45, 3.2, pec=.3); k.at((lerp(.25, -.25, u) + .04 * math.sin(t * 5), -.12 + .10 * math.sin(t * 1.6), .92 + .03 * math.sin(t * 5)), PI + .14 * math.sin(t * 1.6 + 1.2), .06, .06 * math.sin(t * 5))
        for i, p in enumerate(P): S.set(i, t, (p[0] - d * .5 + .06 * math.sin(t * 4 + i), p[1] + .08 * math.sin(t * 1.7 + i), p[2]), PI + .12 * math.sin(t * 1.7 + i), .04, .85)
        c = (lerp(1.55, 1.10, u), lerp(-1.25, -1.05, u), 1.32); camera(c, (-.75, .02, .92), 30); W.tick(t, c, 7.)
    return fr
def s_engel():
    """köpüklü taşlık: balık iki kaya arasındaki eşiği aşar, arkasından ikincisi gelir"""
    ye = 14.6; es = lambda y: .42 * smooth(y, ye - .10, ye + .55); W = dvadi(70, elev=44, rot=25, gr=(-.45, .35, 0), gunes=5.0, ince=(11.5, 18.5)); Xw, Yw = W.g; cxe = float(W.cx(ye)); rm = tas_mat('esik', .8, .55); q = np.random.default_rng(8); ST = W.so.data.attributes['st']
    for o in list(bpy.data.objects):
        if o.name.startswith('ky') and 11 < o.location.y < 20 and abs(o.location.x - float(W.cx(o.location.y))) < 2.4: o.hide_render = True
    for i, (dx, dy, r, dz) in enumerate(((-1.10, .15, .72, .25), (1.18, .30, .78, .28), (-2.3, .5, .9, .3), (2.4, .1, .85, .2), (-.52, .50, .30, .12), (.62, .62, .30, .14), (-1.5, -2.2, .40, .0), (1.7, -1.7, .45, .0), (.3, 2.6, .55, .55), (-1.6, 2.4, .6, .5))): me = ico(5, i + 60, (1, .9, .75), .5); me.materials.append(rm); o = bpy.data.objects.new('es', me); bpy.context.scene.collection.objects.link(o); o.scale = (r,) * 3; o.location = (cxe + dx, ye + dy, float(W.eg(ye)) + dz); o.rotation_euler = (0, 0, i * 1.3)
    n = 640; tet, tf = damla_ag(); nt = len(tet); dm = simple_mat('damla', (.85, .93, .95), .1, emis=((.8, .9, .95, 1), .25)); sp = mesh('sp', np.zeros((n * nt, 3)), (tf[None] + np.arange(n)[:, None, None] * nt).reshape(-1, 3), dm); dv = np.stack([q.normal(0, .55, n), q.normal(-.55, .4, n), q.uniform(.4, 1.9, n)], -1); lf = q.uniform(.4, .8, n); ph = q.random(n); bx = q.uniform(-.75, .75, n); rr = q.uniform(.004, .012, n); taban = es(Yw); kop = np.exp(-((Yw - ye + .25) / .55) ** 2) * (np.abs(Xw - cxe) < 2.6)
    A = Ala('a', 1.25, gum=1.); B = Ala('b', 1.05, gum=1., mats=A.mats); isk = spot((cxe + 1.6, ye + 2.4, 3.2), (cxe, ye, 1.1), 150, .9, (1, .97, .92))
    def yol(t, t0, x0):
        y = ye - 1.75 + 1.25 * (t - t0); w = clamp01((y - (ye - .75)) / 1.7); z = float(W.eg(y)) + float(es(y)) + .10 + .62 * 4 * w * (1 - w) * (1 if 0 < w < 1 else 0); return np.array([cxe + x0 + .05 * math.sin(t * 3), y, z + .02 * math.sin(t * 6)])
    def fr(t, u):
        W.ek = lambda a, b: taban + .05 * kop * np.sin(a * 9 + t * 11) + .05 * kop * np.sin(b * 12 + t * 9); W.tick(t, 1.); st = W.stb.copy(); st[..., 2] = np.clip(st[..., 2] + .95 * kop, -.1, 1.1); ST.data.foreach_set('vector', st.astype(np.float32).ravel())
        for k, t0, x0 in ((A, .0, -.05), (B, 1.45, .22)): p = yol(t, t0, x0); v = yol(t + .03, t0, x0) - yol(t - .03, t0, x0); k.pose(t + x0, 1.5, 3.1, turn=.35 * math.sin(t * 4), pec=.5); k.at(p, PI / 2 + .08 * math.sin(t * 5), math.atan2(v[2], v[1]) * .85 + .05, .10 * math.sin(t * 5))
        a = (t / lf + ph) % 1 * lf; p = np.stack([cxe + bx, ye - .28 + .12 * np.sin(bx * 9), np.full(n, float(W.eg(ye)) + .12)], -1) + dv * a[:, None]; p[:, 2] -= 3.4 * a ** 2; setco(sp, (p[:, None] + tet[None] * (rr * (1 - .4 * a / lf))[:, None, None]).reshape(-1, 3)); e = sm(u); z0 = float(W.eg(ye)); c = (cxe + lerp(2.45, 2.15, e), ye - lerp(1.75, 1.10, e), z0 + lerp(.66, .95, e)); camera(c, (cxe - .02, ye + lerp(-.62, .30, e), z0 + lerp(.62, .84, e)), 25)
    return fr
def s_kazi():
    """dişi yan dönüp kuyruğuyla çakılı savurur"""
    W = dere(1.7, .06, 1.35, 1900, (4.5, 3.6), (.04, .14), iri=5, akn=200, bos=((.25, 0, .45),)); k = Ala('k', 1.05, gum=.9); e = Ala('e', .9, gum=.8, mats=None); n = 230; q = np.random.default_rng(3); M = [ico(2, i, (1, .85, .6), .3) for i in range(4)]; mt = tas_mat('sv', 1.2, .05); [m.materials.append(mt) for m in M]; T = []
    for i in range(n): o = bpy.data.objects.new('sv', M[i % 4]); bpy.context.scene.collection.objects.link(o); s = q.uniform(.014, .052); o.scale = (s,) * 3; T.append((o, q.uniform(-.2, 2.2), np.array([q.uniform(.30, .62), q.normal(0, .10), .30]), np.array([q.uniform(.3, 1.5), q.normal(0, .35), q.uniform(.5, 1.35)]), q.uniform(0, 6.28, 3)))
    def fr(t, u):
        v = .5 + .5 * math.sin(t * 5.2 - .8); k.pose(t, 1.7 * (.45 + .75 * v), 4.6, pec=.2); k.at((.02, 0, .50 + .03 * v), PI + .10, -.10, lerp(.45, .90, v)); e.pose(t, .8, 1.8, pec=.6); e.at((-.35, .95, .70), PI + .12, 0)
        for o, t0, p, w, r in T: a = max(0., t - t0); z = p[2] + w[2] * a - 1.6 * a * a; g = float(W.Z(np.array([0.]), np.array([0.]))[0]) + .06; f = min(a, (w[2] + math.sqrt(w[2] ** 2 + 6.4 * (p[2] - g))) / 3.2); o.location = (p[0] + w[0] * f, p[1] + w[1] * f, max(g, z)) if a > 0 else (0, 0, -9); o.rotation_euler = tuple(r + f * 5)
        c = (lerp(-.15, .55, u), lerp(-2.35, -2.10, u), lerp(1.05, .90, u)); camera(c, (.10, 0, .50), 34); W.tick(t, c, 2.6)
    return fr
def s_ort():
    """çukurdaki turuncu yumurtaların üstü çakılla örtülür"""
    W = dere(1.9, .06, 1.4, 1000, (4, 3.4), (.07, .20), iri=0, amp=.22, akn=120, bos=((0, 0, .62),)); ym = cam_mat('ym', (1., .46, .13), .55, 1., .85); q = np.random.default_rng(7); Zg = lambda x, y: float(W.Z(np.array([x]), np.array([y]))[0]); b = ico(3, 1, (1, 1, 1), 0.); b.materials.append(ym); nk = doku('nk', (.75, .16, .04), .3, .3); b2 = ico(2, 1, (1, 1, 1), 0.); b2.materials.append(nk)
    for i in range(70):
        r = .40 * math.sqrt(q.random()); a = q.uniform(0, 6.28); x, y = r * math.cos(a), r * math.sin(a) * .8; z = Zg(x, y) + .075 + (.075 if i % 3 == 0 and r < .25 else 0)
        for me, s, d in ((b, .052, 0), (b2, .015, -.012)): o = bpy.data.objects.new('y', me); bpy.context.scene.collection.objects.link(o); o.scale = (s,) * 3; o.location = (x, y + d, z - d * .5); o.visible_shadow = me is b2
    M = [ico(3, i + 5, (1, .85, .6), .3) for i in range(5)]; mt = tas_mat('ot2', 1.1, .05); [m.materials.append(mt) for m in M]; T = []
    for i in range(120): o = bpy.data.objects.new('ta', M[i % 5]); bpy.context.scene.collection.objects.link(o); s = q.uniform(.05, .11); o.scale = (s,) * 3; r = .50 * math.sqrt(q.random()); a = q.uniform(0, 6.28); x, y = r * math.cos(a), r * math.sin(a) * .8; T.append((o, q.uniform(.15, .92), x, y, Zg(x, y) + .11 + .035 * (i % 3), q.uniform(0, 6.28, 3)))
    k = Ala('k', 1.15, gum=.9)
    def fr(t, u):
        D = DUR[0]
        for o, t0, x, y, z, r in T: a = clamp01((t - t0 * D * .82) / .55); w = 1 - (1 - a) ** 2; o.location = (x - .75 * (1 - w), y, z + .42 * (1 - a * a)) if a > 0 else (0, 0, -9); o.rotation_euler = tuple(r + (1 - w) * 4)
        k.pose(t, 1.1, 2.6); k.at((lerp(-.05, -.35, u), .62, lerp(.78, .90, u)), PI + .08, .03, .25); c = (lerp(-.22, .16, u), lerp(-1.30, -1.55, u), lerp(1.22, 1.10, u)); camera(c, (0, .10, .30), 34); W.tick(t, c, 1.8)
    return fr
def s_don():
    """tepeden: iri balık taş köprünün gölgesinden denize doğru süzülür"""
    W = dvadi(3.2, agac=700, kaya=70, gr=(.40, .35, 0), puslu=.004); K = [Ala('k', 1.5, gum=1.)]; K.append(Ala('k2', 1.25, gum=1., mats=K[0].mats)); P = [(0., 0.), (.75, 1.5)]
    W.tv.outputs[0].default_value = 0
    def fr(t, u):
        W.tick(t, .8)
        for k, (dx, dy) in zip(K, P): y = lerp(2.2, -3.6, u) + dy; k.pose(t, 1., 2.); k.at((float(W.cx(y)) + dx - .3 + .12 * math.sin(t * 1.6), y, .045 * y - .02), -PI / 2 + .10 * math.cos(t * 1.6), 0)
        y = lerp(.9, -4.3, sm(u) * .5 + u * .5); c = (float(W.cx(y)) + .5, y - 2.0, 7.2); camera(c, (float(W.cx(y)) - .05, y + .35, 0), 33)
    return fr
def s_hepsi():
    """önde küçük benekli kalır, arkada gümüşler gider"""
    W = dere(2.2, .06, 1.3, 1500, (6, 4), (.05, .16), iri=7, akn=320); k = Ala('k', .50); S = ASuru(6, 1., 2.2, gum=1.); P = [(-1.6, 1.0, 1.25), (-2.5, 1.5, .95), (-3.3, .9, 1.5), (-4.2, 1.4, 1.2), (-5.0, 1.0, .95), (-.6, 1.6, 1.55)]
    def fr(t, u):
        k.pose(t, .9, 2.2, pec=.8); k.at((-.02 + .03 * math.sin(t * 1.7), -.62, .86 + .02 * math.sin(t * 2.4)), PI + .15 + .10 * math.sin(t * 1.1), .03)
        for i, p in enumerate(P): S.set(i, t, (p[0] + 1.15 * t, p[1], p[2] + .04 * math.sin(t * 2 + i)), .06 * math.sin(t + i), 0, .92)
        c = (lerp(-.28, .05, u), -1.95, 1.02); camera(c, (0, .1, .98), 34); W.tick(t, c, 3.6)
    return fr
def s_kalan():
    """benekli dere balığı kayanın ardında bekler, yeme atılır"""
    W = dere(1.5, .05, 1.5, 1700, (5, 4), (.05, .15), iri=5, akn=200); kayalar(((.95, .35, .25, .62), (-1.1, 1.2, .1, .5))); k = Ala('k', .74); b = kure(.017, simple_mat('bck', (.05, .035, .02), .5), 12)
    def fr(t, u): q = sm((u - .30) / .30) - .75 * sm((u - .66) / .3); p = np.array([lerp(.16, -.18, q), -.12, lerp(.62, .98, q)]); k.pose(t, .8 + .8 * math.sin(PI * clamp01((u - .25) / .5)), 2.6, pec=.7); k.at(p, PI + .22, lerp(.02, .42, math.sin(PI * clamp01((u - .28) / .42)))); w = clamp01(u / .56); b.location = (lerp(-1.1, -.50, w), -.18, lerp(1.24, 1.12, w)); b.hide_render = u > .56; c = (lerp(-.35, -.05, u), lerp(-1.75, -1.60, u), .90); camera(c, (0, 0, .78), 34); W.tick(t, c, 3.)
    return fr
def s_omur():
    """benekli balık kayaların arasındaki sakin suda; kamera çevresinde döner"""
    W = dere(2.3, .05, 1.5, 1500, (5, 4), (.04, .14), iri=3, akn=120, rays=8); kayalar(((-1.5, .95, .15, .75), (1.55, 1.2, .1, .8))); k = Ala('k', .92); k2 = Ala('k2', .62, mats=k.mats); sp = spot((1.4, -2.2, 2.2), (0, 0, .95), 40, .7, (1, .90, .70))
    def fr(t, u): e = sm(u); k.pose(t, .8, 1.8, pec=.8); k.at((.04, 0, .98 + .02 * math.sin(t * 2)), PI + .10 * math.sin(t * 1.1), .02); k2.pose(t, .8, 2.1, pec=.7); k2.at((lerp(.95, .55, e), .62, .72), PI + .2 * math.sin(t * .9), .02); a = lerp(math.radians(308), math.radians(248), e); c = (1.85 * math.cos(a), 1.85 * math.sin(a), lerp(1.25, .98, e)); camera(c, (.08, 0, .98), 33); W.tick(t, c, 1.)
    return fr
def s_ikisi():
    """aynı karede: küçük benekli ve kocaman gümüş"""
    W = dere(2.6, .05, 1.35, 1300, (6, 5), (.05, .18), iri=7, akn=160); k = Ala('k', .46); B = Ala('b', 1.32, gum=1.); sp = spot((-1.4, -2.4, 2.6), (0, 0, 1.2), 120, .7, (1, .96, .9))
    def fr(t, u): q = sm(u / .7); B.pose(t, .85, 1.5, pec=.5); B.at((lerp(1.9, .05, q), .22, 1.50 + .02 * math.sin(t * 1.8)), PI + lerp(.0, .10, q), .02); k.pose(t, .95, 2.4, pec=.8); k.at((lerp(-.10, -.02, u) + .02 * math.sin(t * 2), -.12, .98 + .02 * math.sin(t * 2.5)), PI + .10, .03); c = (lerp(-.20, .16, u), -2.65, 1.30); camera(c, (.17, 0, 1.24), 36); W.tick(t, c, 2.2)
    return fr
def s_ayni():
    """ikisi yan yana, akıntıya karşı aynı yöne; kamera arkalarından yükselir"""
    W = dere(2.1, .05, 1.45, 1900, (7, 4.5), (.05, .17), c=(-2, 0), iri=0, akn=260, rays=5); kayalar(((-2.8, 1.7, .1, .8), (-4.2, -1.7, .1, .95), (-6.4, 1.5, .1, 1.1))); B = Ala('b', 1.25, gum=1.); k = Ala('k', .48); Y = ASuru(14, 1., 2.4, genc=True, parr=.5); q = np.random.default_rng(5); P = q.uniform(-1, 1, (14, 3)) * [1.5, 1.2, .16]
    def fr(t, u):
        B.pose(t, 1., 1.9); B.at((-.35 - .12 * t, .38, .98), PI + .05 * math.sin(t * 1.4), .02); k.pose(t, 1., 2.6, pec=.5); k.at((-.10 - .12 * t, -.34, .92 + .02 * math.sin(t * 2.4)), PI + .08 * math.sin(t * 1.8), .02)
        for i in range(14): S_ = P[i]; Y.set(i, t, (-2.2 + S_[0] - .10 * t, S_[1], .46 + S_[2]), PI + .2 * math.sin(t + i), 0, .20)
        c = (lerp(1.05, .75, u), lerp(-2.15, -1.55, sm(u)), lerp(1.20, 1.50, sm(u))); camera(c, (-.36, .08, .94), 30); W.tick(t, c, 3.)
    return fr
def s_soru():
    """köprü ve vadi, su seviyesinden; balık yüzeyden sıçrar"""
    W = dvadi(9.0, elev=30, rot=190, gr=(.95, -.5, 0), gcol=(1, .90, .72)); k = Ala('k', 1.5, gum=1.)
    def fr(t, u): W.tick(t, .8); w = (t - 1.0) / 1.15; p = np.array([lerp(1.7, -1.5, w), 1.2, -.35 + 5.2 * w * (1 - w)]); k.pose(t, 1.3, 2.8, turn=.4 * math.sin(clamp01(w) * 6)); k.o.hide_render = not -.05 < w < 1.05; k.at(p, PI, math.atan2(5.2 * (1 - 2 * w), 3.2)); c = (lerp(-.5, .2, u), lerp(-6.8, -5.6, u), lerp(1.15, 1.6, u)); camera(c, (0.4, 9, lerp(2.7, 3.0, u)), 28)
    return fr
def s_cta():
    """gümüş alabalıklar ve hamsi halkası"""
    W = deniz(k=.045, bright=1.1, rays=16, surf=4.8); n = 200; S = hamsi(n, 9); a0, R, z = top(n, 6, (.9, 2.1)); B = ASuru(7, 1., 1.8, gum=1.)
    def fr(t, u):
        for i in range(n): a = a0[i] + .6 * t / R[i] ** .5; S.set(i, t, (R[i] * math.cos(a), 1.5 + R[i] * math.sin(a), z[i] * 1.9 + .06 * math.sin(t * 1.2 + i)), a + PI / 2, .04, .235)
        for i in range(7): a = i * .898 + .42 * t; r = .95 + .25 * math.sin(i * 2.); B.set(i, t, (r * math.cos(a), 1.3 + r * math.sin(a), -.8 + .28 * i), a + PI / 2, .03, .85, -.2)
        c = (lerp(-.5, .4, u), -3.0, lerp(-.5, .1, u)); camera(c, (0, 1.3, .1), 28); W.tick(t, c)
    return fr
def s_logo():
    """gün batımında köprü ve vadi, kamera yükselir"""
    W = dvadi(8., elev=8, rot=250, st=.13, gunes=4.5, gcol=(1, .66, .38), gr=(.95, .35, 0), puslu=.0045, renk=((.62, .50, .50), (.86, .60, .42), (.40, .32, .28)))
    def fr(t, u): W.tick(t, .8); q = sm(u); c = (lerp(1.0, .2, q), lerp(-7.5, -11.5, q), lerp(2.2, 6.4, q)); camera(c, (.2, 12, lerp(3.4, 4.2, q)), 27)
    return fr
if __name__ == '__main__':
    who = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'orta'; W_ = int(sys.argv[3]) if len(sys.argv) > 3 else 540; th = int(os.environ.get('TH', 0)); names = [c[0] for c in CUT] if who == 'hepsi' else who.split(','); os.makedirs('out', exist_ok=True); D0 = dict(FOG); p, P = int(os.environ.get('P', 0)), int(os.environ.get('NP', 1)); st = int(os.environ.get('STEP', 1))
    if mode != 'tam': names = names[p::P]
    for nm in names:
        a, b = next((c[1], c[2]) for c in CUT if c[0] == nm); F = range(math.ceil(a * FPS - 1e-6), math.ceil(b * FPS - 1e-6)); L = [F[min(len(F) - 1, int(len(F) * (.5 if mode == 'orta' else float(mode))))]] if mode != 'tam' else [n for n in F if n % st == 0 and (n // 2) % P == p and not os.path.exists(f'out/g_{n:05d}.jpg')]
        if not L: continue
        DUR[0] = b - a; CAUS.clear(); CIMG.clear(); FOG.update(D0); S = reset(W_, W_ * 16 // 9, int(os.environ.get('SPP', 3)))
        if th: S.render.threads_mode = 'FIXED'; S.render.threads = th
        import ortak; lib.rng = ortak.rng = rng = np.random.default_rng(7); t0 = time.time()
        try: fr = globals()['s_' + nm]()
        except Exception as e:
            if mode == 'tam': raise
            import traceback; print('HATA', nm, traceback.format_exc()[-500:], flush=True); continue
        tb = time.time() - t0; S.cycles.denoising_prefilter = 'ACCURATE'; S.cycles.denoising_quality = 'BALANCED'; S.cycles.transparent_max_bounces = 8; S.cycles.max_bounces = 3; S.cycles.diffuse_bounces = 1; S.cycles.glossy_bounces = 1; S.cycles.transmission_bounces = 1
        for n in L:
            fp = os.path.join(HERE, 'out', f'g_{n:05d}.jpg' if mode == 'tam' else f'k_{nm}_{mode}.jpg'); t = n / FPS - a; t1 = time.time()
            try: fr(t, t / (b - a)); S.render.filepath = fp + '.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(fp + '.tmp.jpg', fp)
            except Exception as e:
                if mode == 'tam': raise
                import traceback; print('HATA', nm, traceback.format_exc()[-500:], flush=True); continue
            if mode != 'tam': print('KARE', nm, n, round(time.time() - t1, 1), 'kurulum', round(tb, 1), flush=True)
        if mode == 'tam': print('SAHNE TAMAM', nm, round(time.time() - t0), flush=True)
