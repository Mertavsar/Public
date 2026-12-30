# kullanım: sahneler.py <sahne,sahne|hepsi> [orta | 0..1 | tam] [genişlik] ; tam: out/g_%05d.jpg (24 fps, küresel kare no)
from midye import *
FPS = 24; CUT = json.load(open(os.environ.get('CUTF', 'cut.json')))
class Set: pass
def halka(c, n, r0=.34, r1=.46, seed=3, bas=2.3):
    r = np.random.default_rng(seed); return [(c[0] - .06 + r.uniform(r0, r1) * math.cos(math.pi + a) * 1.05, c[1] + r.uniform(r0, r1) * math.sin(math.pi + a)) for a in np.linspace(-bas, bas, n)]
def alt(W, c, h=.16):
    """kamera zemine girmesin"""
    return (c[0], c[1], max(c[2], W.z(c[0], c[1]) + h))
def kur(n=22, seed=0., koloni=34, rays=9, k=.05, bright=1., pts=None, bos=None, fish=0, soft=True, par=.8, mat=None, **kw):
    """kaya + midye + akıntı"""
    FOG.update(up=(.10, .47, .52), mid=(.010, .165, .215), dn=(.002, .035, .055)); W = Set(); W.E = underwater(None, 7., rays=rays, k=k, bright=bright, fish=fish); W.Z = duz(zemin(seed), (0, 0)); W.K = kayalik(W.Z, koloni, bos=bos or ((0, 0, 1.15), (.3, -2.2, 1.9)), **kw); W.z0 = float(W.Z(np.array([0.]), np.array([0.]))[0]); W.z = lambda x, y: float(W.Z(np.array([x]), np.array([y]))[0]); W.M = Midye(W.Z, threads=pts if pts is not None else halka((0, 0), n), soft=soft, mat=mat); W.ak = akinti(par=par)
    def tk(t, cam, guc=.9, v=5., hiz=1.): yosun(W.K, t, guc, hiz); W.ak(t, v, cam); uw_tick(W.E, t, cam, (1.5, 3.5, 1.4), math.pi)
    W.tick = tk; return W
def cek(W, t, g=1., yaw=.06, pitch=.22, h=.17, x=0., y=0.):
    """akıntının midyeyi çekmesi: g şiddet"""
    a = math.sin(t * 7.1) * .5 + math.sin(t * 11.3 + 1) * .3 + math.sin(t * 17.7) * .2; b = math.sin(t * 5.3 + 2) * .6 + math.sin(t * 13.1) * .4; W.M.at((x + .035 * g * (1 + a), y + .012 * g * b, W.z(x, y) + h + .012 * g * a), yaw + .05 * g * b, pitch + .05 * g * a, .05 * g * b)
# ---------------- YAVRU (veliger) ----------------
def cam_mat(name, col, a0=.10, a1=.95, em=1.):
    m, g = new_mat(name); lw = g.add('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .32; e = g.add('ShaderNodeEmission'); g.set(e, 0, (*col, 1)); g.set(e, 1, em); tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY_ADD', g.math('POWER', lw.outputs['Facing'], 1.6), a1 - a0, a0)); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); gl = g.add('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .12; m2 = g.add('ShaderNodeMixShader'); m2.inputs[0].default_value = .10; g.l.new(mx.outputs[0], m2.inputs[1]); g.l.new(gl.outputs[0], m2.inputs[2]); o = g.add('ShaderNodeOutputMaterial'); g.l.new(m2.outputs[0], o.inputs[0]); return m
class Yavru:
    M = {}
    def __init__(s, L=1., name='yv', hero=True):
        s.root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(s.root); s.root.scale = (L,) * 3
        if hero or not Yavru.M:
            sm_ = cam_mat('yvkabuk', (.95, .86, .62)); vm = cam_mat('yvvelum', (.62, .95, 1.), .22, .9, 1.1); im = simple_mat('yvic', (.42, .20, .055), .5, caus=False); n, m = 40, 64; q = np.linspace(0, 1, n); th = np.linspace(0, 2 * np.pi, m, endpoint=False); Q, T = np.meshgrid(q, th, indexing='ij'); X = Q * np.cos(T); Zz = np.minimum(Q * np.sin(T), .62 + .02 * np.cos(T)); L_ = []
            for sg in (-1, 1): rg = .010 * np.sin(Q * 60); Y = sg * (.40 * np.clip(1 - Q ** 2.2, 0, 1) ** .62 + rg * (1 - Q)); L_.append((np.stack([X, Y, Zz], -1).reshape(-1, 3), grid_faces(n, m, True)[:, ::sg], sm_, sg))
            r = np.random.default_rng(2); B = []
            for c, rr in (((-.25, 0, .12), .26), ((.22, .05, .05), .22), ((.02, -.06, .34), .15), ((.35, 0, -.32), .12)): u, v = np.meshgrid(np.linspace(0, np.pi, 14), np.linspace(0, 2 * np.pi, 20, endpoint=False), indexing='ij'); B.append(np.stack([c[0] + rr * np.sin(u) * np.cos(v), c[1] + rr * .8 * np.sin(u) * np.sin(v), c[2] + rr * np.cos(u)], -1).reshape(-1, 3))
            u = np.linspace(0, 1, 16); v = np.linspace(0, 2 * np.pi, 64, endpoint=False); U, Vv = np.meshgrid(u, v, indexing='ij'); rr = np.interp(U, [0, .4, .75, .9, 1], [.22, .45, .88, .95, .90]); zz = np.interp(U, [0, .4, .75, .9, 1], [-.55, -.95, -1.18, -1.26, -1.34]); VP = np.stack([rr * np.cos(Vv) * 1.05, rr * np.sin(Vv) * .72, zz + .05 * np.cos(2 * Vv)], -1).reshape(-1, 3); Yavru.M = dict(sh=L_, ic=(np.vstack(B), np.vstack([grid_faces(14, 20, True) + i * 280 for i in range(4)]), im), ve=(VP, grid_faces(16, 64, True), vm))
            Yavru.M['me'] = [mesh('yk', P, F, m_).data for P, F, m_, _ in L_] + [mesh('yi', *Yavru.M['ic']).data, mesh('yv', *Yavru.M['ve']).data]
            for o in [o for o in bpy.data.objects if o.name.split('.')[0] in ('yk', 'yi', 'yv') and o != s.root and o.data]: bpy.data.objects.remove(o)
        for me in Yavru.M['me']: o = bpy.data.objects.new('y', me); bpy.context.scene.collection.objects.link(o); o.parent = s.root; o.visible_shadow = False
        s.cil = None
        if hero: s.nc = 72; k = s.nc; F = (np.array([[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(6)])[None] + np.arange(k)[:, None, None] * 14).reshape(-1, 4); s.cil = mesh('cil', np.zeros((k * 14, 3)), F, cam_mat('kirpik', (.8, 1., 1.), .75, .95, 1.4), parent=s.root); s.cil.visible_shadow = False
    def tick(s, t):
        if not s.cil: return
        a = np.linspace(0, 2 * np.pi, s.nc, endpoint=False)[:, None]; u = np.linspace(0, 1, 7)[None]; w = np.sin(t * 16 - a * 5); r = .92 + u * (.40 + .10 * w); z = -1.27 + .05 * np.cos(2 * a) - .30 * u ** 1.4 * (w * .8 + .1); da = .16 * u ** 2 * np.cos(t * 16 - a * 5); d = .012 * (1 - .8 * u); V = np.stack([np.stack([r * np.cos(a + da + q * d) * 1.05, r * np.sin(a + da + q * d) * .72, z], -1) for q in (-1, 1)], 2).reshape(-1, 3); setco(s.cil, V)
def plankton(n=70, box=(5, 4, 5), seed=4, c=(0, 0, 0)):
    r = np.random.default_rng(seed); ms = [cam_mat('pl0', (.45, .85, .30), .25, .9, .8), cam_mat('pl1', (.95, .75, .35), .2, .9, .8), cam_mat('pl2', (.55, .9, 1.), .12, .85, .9)]; me = []
    for i, m in enumerate(ms):
        if i == 0: V, F = [], []; [(V.append(tube(np.array([[-.05 + .13 * j, 0, 0], [.0 + .13 * j, 0, 0], [.06 + .13 * j, 0, 0]]), [.05, .058, .05], 10)), F.append(grid_faces(3, 10, True) + j * 30)) for j in range(7)]; o = mesh('p', np.vstack(V), np.vstack(F), m)
        elif i == 1: o = mesh('p', tube(np.stack([np.linspace(-.35, .35, 20), .05 * np.sin(np.linspace(0, 6, 20)), np.zeros(20)], -1), .035 * np.sin(np.linspace(.08, 3.06, 20)), 10), grid_faces(20, 10, True), m)
        else: bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=.13); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth()
        me.append(o.data); bpy.data.objects.remove(o)
    P = r.uniform(-1, 1, (n, 3)) * box; L = []
    for i in range(n): o = bpy.data.objects.new('p', me[i % 3]); bpy.context.scene.collection.objects.link(o); q = r.uniform(.5, 1.5); o.scale = (q,) * 3; o.visible_shadow = False; L.append((o, P[i], r.uniform(0, 6.28, 3), r.uniform(-.5, .5)))
    def upd(t, v=(0, 0, 0)):
        for o, p, a, w in L: q = (p + np.array(v) * t + box) % (2 * np.array(box)) - box; o.location = q + c; o.rotation_euler = (a[0] + w * t, a[1], a[2] + w * t)
    return upd
def deniz_ici(rays=8, bright=.9, k=.06): FOG.update(up=(.12, .52, .58), mid=(.008, .14, .21), dn=(.001, .022, .050)); return underwater(None, 7., rays=rays, k=k, bright=bright)
# ---------------- SAHNELER ----------------
def s_h1():
    """akıntı midyeyi savuruyor"""
    W = kur(24, par=1.); 
    def fr(t, u): W.M.gape(0); cek(W, t, 1.5); W.M.threads(1., t=t, tw=.004); c = (lerp(-.35, .15, sm(u)), lerp(-2.75, -2.35, sm(u)), W.z0 + lerp(.75, .55, u)); camera(c, (.30, 0, W.z0 + .30), 36); W.tick(t, c, 1.15, 8., 1.4)
    return fr
def s_h2():
    """gergin ipler yakın plan"""
    W = kur(24, par=1.)
    def fr(t, u): cek(W, t, 1.3); W.M.threads(1., t=t, tw=.005); c = alt(W, (lerp(-.75, -.60, u), lerp(-1.75, -1.6, u), W.z0 + .26)); camera(c, (.17, 0, W.z0 + .20), 37); W.tick(t, c, 1.15, 8., 1.4)
    return fr
def s_eliyok():
    """kapalı, dümdüz kabuk: etrafında dönüş"""
    W = kur(24, 4.)
    def fr(t, u): cek(W, t, .35, pitch=.26); W.M.threads(1.); a = lerp(-2.45, -1.35, sm(u)); c = (.35 + 2.15 * math.cos(a), 2.15 * math.sin(a), W.z0 + .95); camera(c, (.34, 0, W.z0 + .30), 36); W.tick(t, c, .7, 3.5)
    return fr
def s_nasil():
    """kamera kabuğun altına iner"""
    W = kur(24, 4.)
    def fr(t, u): cek(W, t, .5, pitch=.30, h=.21); W.M.threads(1.); q = sm(u); c = (lerp(-.7, -.62, q), lerp(-2.5, -1.35, q), W.z0 + lerp(.85, .20, q)); camera(c, (lerp(.3, .14, q), 0, W.z0 + lerp(.30, .14, q)), 36); W.tick(t, c, .8, 4.)
    return fr
def s_yavru():
    """çeyrek milimetrelik yavru: saydam kabuk, çırpan kirpikler"""
    E = deniz_ici(); Y = Yavru(1.); pl = plankton(60, (6, 5, 6), c=(0, 2.5, 0)); sunlight(2., (.6, -.5, 0), .1, (1, .95, .8))
    def fr(t, u): Y.root.location = (.12 * math.sin(t * .8), 0, .28 + .10 * math.sin(t * 1.3)); Y.root.rotation_euler = (.12 * math.sin(t * .9), .10 * math.sin(t * 1.1), -.5 + .35 * t); Y.tick(t); pl(t, (.12, 0, .03)); c = (0, lerp(-7.6, -5.4, sm(u)), .25); camera(c, (0, 0, .05), 34); uw_tick(E, t, c)
    return fr
def s_yersiz():
    """uçsuz suda tek başına"""
    E = deniz_ici(12); Y = Yavru(1.); pl = plankton(90, (11, 9, 12), 8, (0, 8, 0))
    def fr(t, u): Y.root.location = (lerp(-.5, .5, u), 0, lerp(1.0, .1, u)); Y.root.rotation_euler = (.2 * math.sin(t), .3 + .3 * t, .6 + .5 * t); Y.tick(t); pl(t, (.3, 0, -.05)); c = (0, lerp(-9.5, -13.5, sm(u)), -1.2); camera(c, (0, 0, .6), 30); uw_tick(E, t, c)
    return fr
def s_surukle():
    """yavrular akıntıyla sürüklenir"""
    E = deniz_ici(9); H = Yavru(1.); r = np.random.default_rng(6); L = [(Yavru(r.uniform(.6, .95), 'y', False), r.uniform(-1, 1, 3) * [12, 5, 5] + [0, 5.5, .8], r.uniform(0, 6, 3)) for _ in range(30)]; pl = plankton(70, (10, 5, 6), 9, (0, 4, 0)); ak = akinti(260, (14, 6, 7), (0, 4, 0), .9, .012, .7)
    def fr(t, u):
        s = 3.6 * t + .5 * math.sin(2 * t); H.root.location = (-1.0 + 2.0 * u, .2 * math.sin(2.1 * t), .35 + .55 * math.sin(2.3 * t)); H.root.rotation_euler = (.7 * math.sin(1.7 * t), 1.6 * t, .8 * t); H.tick(t)
        for i, (y, p, a) in enumerate(L): y.root.location = ((p[0] + s * (.8 + .02 * i) + 12) % 24 - 12, p[1], p[2] + .6 * math.sin(1.6 * t + a[0])); y.root.rotation_euler = (a[0] + t, a[1] + 1.4 * t, a[2])
        pl(t, (3.2, 0, .1)); c = (0, -9.2, .1); ak(t, 11., c); camera(c, (.2 * math.sin(t), 0, .35), 33); uw_tick(E, t, c)
    return fr
def s_ilkip():
    """minik yavru kayaya konar, ayağını uzatır, ilk ipini atar"""
    W = kur(1, 9., koloni=0, pts=[(-.36, -.20)], bos=((0, 0, 1.0), (.3, -2.2, 1.9)), cay=260, bar=40, mat=None); m = [n for n in bpy.data.materials['midyek'].node_tree.nodes if n.type == 'VALTORGB'][0]; [setattr(e, 'color', c) for e, c in zip(m.color_ramp.elements, ((.20, .11, .03, 1), (.36, .22, .07, 1), (.55, .38, .15, 1), (.75, .60, .32, 1)))]; dev = Midye(W.Z, 'dev', 6., soft=False, threads=()); dev.at((1.4, 7.5, W.z(1.4, 7.5) - .3), .4, .5)
    def fr(t, u):
        q = sm(u / .34); p = np.array([lerp(-.38, 0, q), lerp(.3, 0, q), W.z0 + .16 + .85 * (1 - q) ** 1.5]); W.M.at(p, .1 + 1.2 * (1 - q), .22 + .9 * (1 - q), .7 * (1 - q)); W.M.gape(.13 * sm((u - .30) / .12)); T = W.M.th[0]; e = sm((u - .36) / .18) * (1 - sm((u - .72) / .16)); W.M.ayak(e, np.array(T) + [0, 0, .015], t, sm((u - .5) / .06)); W.M.threads([sm((u - .60) / .06)], r=.008); c = (lerp(-.75, -.45, u), lerp(-2.9, -2.35, sm(u)), W.z0 + lerp(.75, .48, sm(u))); camera(c, (lerp(.0, .20, u), 0, W.z0 + lerp(.55, .22, sm(u / .5))), 35); W.tick(t, c, .45, 2.)
    return fr
def bogaz_set(elev=8, rot=250, st=.15, sun=3., col=(1, .72, .45), ev=1700):
    """Boğaz: iki yaka, köprü, evler"""
    sky(elev, rot, st); sunlight(sun, (math.radians(90 - elev), 0, math.radians(180 - rot + 40)), .02, col); o, m, tv = ocean(90, .55, 6., 13, (8, 12), (-360, -120, 0), (.003, .030, .042)); r = np.random.default_rng(3)
    def zt(x, y): d = np.abs(x + 26 * np.sin(y / 260.)) - 210; return np.where(d > 0, 3 * smooth(d, 0, 5) + 125 * (1 - np.exp(-np.clip(d, 0, None) / 170.)) * (1 + .85 * fbm2(x + 3000, y + 3000, .0065, 4, 2.)), -6)
    X, Y = np.meshgrid(np.linspace(-900, 900, 420), np.linspace(-200, 2400, 520), indexing='ij'); mt, g = new_mat('yaka'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; finish(g, pbr(g, g.ramp(g.noise(p, .05, 6, .7), [(.35, (.012, .028, .010)), (.55, (.045, .070, .024)), (.75, (.12, .12, .055))]), .95, g.bump(g.noise(p, .16, 4), .9, 6.), .1)); mesh('yaka', np.stack([X, Y, zt(X, Y)], -1).reshape(-1, 3), grid_faces(420, 520), mt)
    # evler
    mt, g = new_mat('ev'); rn = g.add('ShaderNodeObjectInfo').outputs['Random']; tc = g.add('ShaderNodeTexCoord').outputs['Object']; br = g.add('ShaderNodeTexBrick'); g.set(br, 'Vector', g.add('ShaderNodeMapping', i_Vector=tc, i_Rotation=(math.pi / 2, 0, 0)).outputs[0]); g.set(br, 'Scale', 4.); g.set(br, 'Mortar Size', .06); br.inputs['Color1'].default_value = (.05, .05, .06, 1); br.inputs['Color2'].default_value = (.12, .10, .08, 1); wall = g.ramp(rn, [(.0, (.62, .52, .40)), (.3, (.70, .64, .56)), (.55, (.55, .28, .17)), (.8, (.66, .57, .36)), (1., (.72, .70, .66))]); g.set(br, 'Mortar', wall); up = g.add('ShaderNodeSeparateXYZ', i_0=g.add('ShaderNodeNewGeometry').outputs['Normal']).outputs[2]; finish(g, pbr(g, g.mix(g.math('GREATER_THAN', up, .3), g.mix(.55, wall, br.outputs[0]), (.38, .13, .065, 1)), .85)); V = np.array([[-.5, -.5, 0], [.5, -.5, 0], [.5, .5, 0], [-.5, .5, 0], [-.5, -.5, 1], [.5, -.5, 1], [.5, .5, 1], [-.5, .5, 1], [0, -.5, 1.32], [0, .5, 1.32]]); F = [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 8, 8], [6, 7, 9, 9], [5, 6, 9, 8], [7, 4, 8, 9]]; me = bpy.data.meshes.new('ev'); me.from_pydata([tuple(v) for v in V], [], [tuple(dict.fromkeys(f)) for f in F]); me.materials.append(mt)
    for i in range(ev): sd = r.choice((-1, 1)); y = r.uniform(-20, 1700); d = r.exponential(95) + 9; x = sd * (212 + d) - 26 * math.sin(y / 260.); z = float(zt(np.array([x]), np.array([y]))[0]); o = bpy.data.objects.new('ev', me); bpy.context.scene.collection.objects.link(o); s = r.uniform(9, 17); o.scale = (s, s * r.uniform(.8, 1.5), s * r.uniform(.6, 1.15)); o.location = (x, y, z - 2); o.rotation_euler = (0, 0, r.choice((0, 1.57)) + r.normal(0, .15))
    # köprü
    cm = simple_mat('celik', (.42, .44, .46), .5); yk = 620.; V, F, b = [], [], 0
    def boru(C, rr, mm=8):
        nonlocal b; C = np.asarray(C, float); V.append(tube(C, rr, mm, up=(1, 0, 0) if abs(C[-1][2] - C[0][2]) > abs(C[-1][0] - C[0][0]) else (0, 0, 1))); F.append(grid_faces(len(C), mm, True) + b); b += len(V[-1])
    for sd in (-1, 1):
        for dy in (-15, 15): boru([[sd * 235, yk + dy, 0], [sd * 235, yk + dy, 85], [sd * 235, yk + dy, 168]], 4.2)
        for h in (62, 112, 163): boru([[sd * 235, yk - 15, h], [sd * 235, yk + 15.1, h + .1]], 3.)
    for dy in (-15, 15):
        x = np.linspace(-235, 235, 60); z = 72 + 92 * (x / 235) ** 2; boru(np.stack([x, np.full(60, yk + dy), z], -1), 1.2)
        for sd in (-1, 1): boru([[sd * 235, yk + dy, 164], [sd * 330, yk + dy, 115], [sd * 430, yk + dy, 64]], 1.2)
        for q in np.linspace(-222, 222, 38): boru([[q, yk + dy, 64], [q + .1, yk + dy, 72 + 92 * (q / 235) ** 2]], .35, 5)
    mesh('kopru', np.vstack(V), np.vstack(F), cm); bpy.ops.mesh.primitive_cube_add(size=1, location=(0, yk, 62)); o2 = bpy.context.object; o2.scale = (900, 33, 4); o2.data.materials.append(cm); return m, tv
def s_bogaz():
    """su üstünden Boğaz, kamera suya doğru alçalır"""
    m, tv = bogaz_set()
    def fr(t, u): m.time = 1 + t * .9; q = sm(u); c = (lerp(-20, -45, q), lerp(150, 235, q), lerp(52, 12, q)); camera(c, (lerp(-120, -140, q), 640, lerp(58, 70, q)), 27)
    return fr
def s_kolay():
    """koloni dalgayla sallanan yosunların arasında"""
    W = kur(24, 2., koloni=95, yakin=2.6, bos=((0, 0, .85), (-.4, -2.6, 1.7)), cay=1500)
    def fr(t, u): cek(W, t, 1.2, yaw=.25); W.M.threads(1.); c = (lerp(-1.2, -.2, u), lerp(-2.9, -2.7, u), W.z0 + lerp(1.3, 1.0, u)); camera(c, (.35, .3, W.z0 + .30), 33); W.tick(t, c, 1. + .35 * math.sin(t * 2.6), 6.5, 1.3)
    return fr
def s_hiz():
    """akıntının tam içinde: yosunlar yatar, balıklar karşı yüzer"""
    W = kur(24, 6., koloni=40, bos=((0, 0, 1.0), (-1.6, -1.8, 1.4)), cay=1700, fish=16, par=1.3)
    def fr(t, u): cek(W, t, 1.8); W.M.threads(1., t=t, tw=.006); c = (lerp(-1.75, -1.35, sm(u)), lerp(-1.95, -1.75, u), W.z0 + .62 + .010 * math.sin(t * 19)); camera(c, (.32, .1, W.z0 + .40), 29); W.tick(t, c, 1.4, 13., 2.)
    return fr
def s_tekip():
    """tek ipte savrulan midye"""
    W = kur(1, 4., pts=[(-.30, 0.)], par=1.)
    def fr(t, u): a = math.sin(t * 5.2) * .6 + math.sin(t * 8.7) * .4; b = math.sin(t * 6.3 + 1); p = (.24 + .05 * a, .10 * b, W.z0 + .36 + .09 * a); W.M.at(p, .25 * b, .45 + .30 * a, .5 * b); W.M.threads(1., r=.009, t=t, tw=.004); c = (lerp(-.5, -.3, u), -2.35, W.z0 + .62); camera(c, (.38, 0, W.z0 + .42), 35); W.tick(t, c, 1.2, 8.5, 1.5)
    return fr
def s_ayak():
    """kabuk aralanır, ayak uzanır, kayaya basar, geri çekilince ip kalır"""
    pts = [(-.30, .02), (-.40, -.34)]; W = kur(2, 4., pts=pts)
    def fr(t, u):
        cek(W, t, .45, pitch=.32, h=.24, yaw=.12); g = .24 * sm((u - .10) / .16); W.M.gape(g); T = W.M.th[1] + [0, 0, .015]; e = sm((u - .27) / .24) * (1 - sm((u - .78) / .16)); W.M.ayak(e, T, t, sm((u - .48) / .06) * (1 - sm((u - .76) / .05))); W.M.threads([1., sm((u - .62) / .08)], r=.0085); q = sm((u - .15) / .5); c = (lerp(-1.05, -1.0, q), lerp(-2.45, -1.95, q), W.z0 + lerp(.62, .40, q)); camera(c, (lerp(.26, .14, q), 0, W.z0 + lerp(.30, .17, q)), 35); W.tick(t, c, .7, 3.)
    return fr
def s_dakika():
    """ayak kayaya basılı bekler; ışık huzmeleri hızla kayar (hızlandırılmış zaman)"""
    pts = halka((0, 0), 6, bas=1.7) + [(-.10, -.44)]; W = kur(7, 7., pts=pts, rays=12)
    def fr(t, u): cek(W, t, .4, pitch=.34, h=.24, yaw=.05); W.M.gape(.22); T = W.M.th[-1] + [0, 0, .015]; W.M.ayak(1 - .9 * sm((u - .82) / .18), T, t, 1.); W.M.threads([1.] * 6 + [sm((u - .15) / .55)], r=.0065); c = (lerp(.05, -.25, u), lerp(-2.25, -2.0, u), W.z0 + .36); camera(c, (.20, -.05, W.z0 + .24), 36); W.tick(t, c, .8, 6.); [setattr(o, 'location', (o.location.x + .012, o.location.y, o.location.z)) for o, _ in W.E['rays']]
    return fr
def s_cogal():
    """ip ip çoğalır"""
    pts = halka((0, 0), 26, .28, .52, 11, 2.5); W = kur(26, 7., pts=pts); od = np.random.default_rng(5).permutation(26)
    def fr(t, u):
        k = lerp(6, 26.5, u); G = np.clip(k - od, 0, 1); i = min(25, int(k)); f = k - int(k); j = int(np.where(od == i)[0][0]); cek(W, t, .5, pitch=.30, h=.22); W.M.gape(.20); W.M.ayak(math.sin(math.pi * f) ** .6, W.M.th[j] + [0, 0, .015], t, 1.); W.M.threads(G); a = lerp(-2.25, -1.75, u); c = (.15 + 2.15 * math.cos(a), 2.15 * math.sin(a), W.z0 + .62); camera(c, (.20, 0, W.z0 + .22), 34); W.tick(t, c, .9, 5.)
    return fr
def s_taban():
    """yapışkan taban, çok yakın: ip çekilir, taban bırakmaz"""
    W = kur(1, 5., koloni=0, bos=((0, 0, 1.6), (0, -2, 1.9)), bar=60, cay=160, soft=False); W.M.at((40, 0, 0)); W.M.threads(0.); [setattr(o, 'hide_render', True) for o, _ in W.M.v]; m = doku_mat('tabanm', (.62, .37, .11), (.38, .20, .06), .22, 6.); n, k = 60, 96; F = grid_faces(n, k, True); o = mesh('tabanb', np.random.default_rng(0).random((n * k, 3)), F, m, dict(rest=np.zeros((n * k, 3)), e=np.repeat(np.linspace(0, 1, n), k))); L = [((0, 0), 1.), ((.95, .75), .8), ((-1.05, .9), .75), ((-.35, 1.9), .8)]; ob = [o] + [mesh('tabanb', np.random.default_rng(0).random((n * k, 3)), F, m, dict(rest=np.zeros((n * k, 3)), e=np.repeat(np.linspace(0, 1, n), k))) for _ in L[1:]]; th = np.linspace(0, 2 * np.pi, k, endpoint=False)
    for q in ob: R0 = np.stack([np.repeat(np.linspace(0, 1, n), k) * 2, np.tile(np.cos(th), n), np.tile(np.sin(th), n)], -1); q.data.attributes['rest'].data.foreach_set('vector', R0.astype(np.float32).ravel())
    def fr(t, u):
        for i, (q, ((x, y), s)) in enumerate(zip(ob, L)):
            p = .5 + .5 * math.sin(t * 4.2 + i); r = np.concatenate([np.linspace(.40, .36, 6), np.interp(np.linspace(0, 1, 26), [0, .3, .6, .85, 1], [.36, .29, .17, .085, .062]), np.full(28, .055)]) * s; h = np.concatenate([np.linspace(-.05, .02, 6), np.interp(np.linspace(0, 1, 26), [0, .3, .6, .85, 1], [.02, .060, .115, .20, .30 + .05 * p]), .30 + .05 * p + np.linspace(.03, 2.6, 28)]) * s; lean = np.clip(h / s - .16, 0, None); R = r[:, None] * (1 + .045 * np.sin(th * 9 + i) * smooth(r, .12 * s, .36 * s)[:, None]); X = x + R * np.cos(th) * 1.25 + (lean * (.55 + .05 * p))[:, None]; Y = y + R * np.sin(th) + .25 * lean[:, None]; z = W.Z(X, Y); base = W.z(x, y); k_ = smooth(h / s, .02, .15)[:, None]; setco(q, np.stack([X, Y, (z * (1 - k_) + base * k_) + h[:, None]], -1).reshape(-1, 3))
        c = (lerp(-.95, -.55, sm(u)), lerp(-2.3, -1.65, sm(u)), W.z0 + lerp(.75, .50, sm(u))); camera(c, (.18, .1, W.z0 + .24), 36); W.tick(t, c, .8, 5.)
    return fr
def s_ameliyat():
    """temsili: steril örtü üstünde yumuşak doku maketi, malzeme kırmızı sızıntıyı durdurur"""
    FOG['on'] = False; world_flat((.55, .68, .72), .55); sunlight(2.2, (.5, .35, 0), .25, (1, .98, .94)); m, g = new_mat('ortu'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; finish(g, pbr(g, (.025, .20, .24, 1), .9, g.bump(g.noise(p, 1.6, 5), .8, .25), .1)); X, Y = np.meshgrid(np.linspace(-9, 9, 200), np.linspace(-6, 14, 200), indexing='ij'); mesh('ortu', np.stack([X, Y, -.10 + .16 * fbm2(X + 20, Y + 20, .5, 4)], -1).reshape(-1, 3), grid_faces(200, 200), m); st = simple_mat('celik', (.62, .64, .66), .22, 1.); n, k = 60, 96; th = np.linspace(0, 2 * np.pi, k, endpoint=False); q = np.linspace(0, 1, 9); pr = [(.0, .05), (1.55, .05), (1.75, .12), (1.86, .42), (1.98, .46), (2.02, .42), (1.92, .36), (1.82, .02), (0, .0)]; mesh('kap', np.array([[a * math.cos(b), a * math.sin(b), h] for a, h in pr for b in th]), grid_faces(9, k, True), st)
    m, g = new_mat('doku'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; d = g.attr('d').outputs['Fac']; yv = g.add('ShaderNodeValue'); a = g.math('SUBTRACT', yv.outputs[0], g.math('ADD', d, g.math('MULTIPLY', g.noise(p, 2.6, 4), .5))); kr = g.ramp(g.math('MULTIPLY_ADD', a, 4., .5), [(.35, (0, 0, 0)), (.6, (1, 1, 1))]); c = g.mix(g.noise(p, 1.8, 5), (.74, .36, .33, 1), (.86, .55, .50, 1)); c = g.mix(kr, c, (.42, .010, .012, 1)); b = pbr(g, c, g.mix(kr, (.38,) * 3 + (1,), (.08,) * 3 + (1,)), g.bump(g.noise(p, 5., 4), .25, .06), .5); finish(g, b); Q, T = np.meshgrid(np.linspace(0, 1, n), th, indexing='ij'); R = 1.62 * Q; X, Y = R * np.cos(T), R * np.sin(T); Zz = .10 + .42 * np.sqrt(np.clip(1 - Q ** 3, 0, 1)) + .05 * fbm2(X + 9, Y + 9, 1.1, 3); mesh('doku', np.stack([X, Y, Zz], -1).reshape(-1, 3), grid_faces(n, k, True), m, dict(d=np.hypot(X, Y).ravel()))
    m, g = new_mat('ped'); p = g.attr('rest').outputs['Vector']; finish(g, pbr(g, g.mix(g.noise(p, 9., 5), (.86, .74, .50, 1), (.95, .88, .70, 1)), .85, g.bump(g.voro(p, 16., 'F1').outputs[0], .7, .05), .2)); N_ = 40; U = np.linspace(-1, 1, N_); PX, PY = np.meshgrid(U, U, indexing='ij'); f = np.maximum(np.abs(PX), np.abs(PY)); e = np.clip(1 - f ** 14, 0, 1) ** .5; P1 = np.stack([PX * .72, PY * .60, .055 * e], -1).reshape(-1, 3); P2_ = P1 * [1, 1, -1]; ped = mesh('ped', np.vstack([P1, P2_]), np.vstack([grid_faces(N_, N_), grid_faces(N_, N_)[:, ::-1] + N_ * N_]), m, dict(rest=np.vstack([P1, P2_]))); P0 = np.vstack([P1, P2_]); pens = []
    for sd in (-1, 1): C = np.array([[0, sd * .03, 0], [.18, sd * .05, .22], [.8, sd * .15, 1.0], [2.0, sd * .20, 2.5], [3.4, sd * .03, 4.2]]); q_ = np.linspace(0, 1, 40); C = PC(np.linspace(0, 1, 5), C)(q_); pens.append(mesh('pens', tube(C, np.interp(q_, [0, .2, 1], [.030, .055, .10]), 10, .45), grid_faces(40, 10, True), st))
    def fr(t, u):
        q = sm(u / .42); z = lerp(1.7, .585, q); yv.outputs[0].default_value = .42 + .36 * min(u, .40) / .40 + .0 * u; w = sm((u - .36) / .12); X, Y = P0[:, 0], P0[:, 1]; R = np.hypot(X, Y) / 1.62; dz = (np.sqrt(np.clip(1 - R ** 3, 0, 1)) - 1) * .42 * w; setco(ped, np.stack([X, Y + lerp(-.1, 0, q), z + P0[:, 2] + dz + .03 * (1 - w) * np.sin(X * 3 + 2 * t)], -1)); up = sm((u - .56) / .25)
        for o in pens: o.location = (.62 + .5 * up, lerp(-.1, 0, q), z + .02 - .06 * w + 2.4 * up)
        c = (lerp(-.9, -.5, u), lerp(-5.2, -4.6, sm(u)), lerp(6.2, 5.6, sm(u))); camera(c, (.05, .1, .3), 33)
    return fr
def s_hepkaya():
    """akşam ışığında tek kaya, tek midye; geri çekiliş"""
    W = kur(24, 4., bright=.62, k=.075, rays=7, koloni=26)
    def fr(t, u): cek(W, t, .4); W.M.threads(1.); q = sm(u); c = (lerp(.9, 1.5, q), lerp(-2.0, -4.0, q), W.z0 + lerp(.6, 1.5, q)); camera(c, (.35, 0, W.z0 + lerp(.30, .45, q)), 33); W.tick(t, c, .6, 3.)
    return fr
def s_birak():
    """ipler kökten bırakılır, midye kalkar"""
    W = kur(24, 4.)
    def fr(t, u): q = sm((u - .34) / .45); cek(W, t, .4, pitch=.26 + .22 * q, h=.18 + .26 * q, x=.0); S0 = np.array([.0, .0, W.z0 + .17]); k = q ** 1.2; S = S0 + [.22 * k, -.12 * k, -.13 * k]; W.M.gape(.16 * sm((u - .15) / .2)); W.M.threads(1., slack=.55 * k, S=S if q > 0 else None); W.M.ayak(sm((u - .55) / .4) * .8, (-.45, -.45, W.z(-.45, -.45) + .02), t, 0.); c = (lerp(-.7, -.6, u), lerp(-2.45, -2.3, u), W.z0 + .50); camera(c, (.24, 0, W.z0 + .30), 35); W.tick(t, c, .55, 2.5)
    return fr
def s_ilerle():
    """ayağıyla kendini çeker"""
    W = kur(0, 4., pts=[(5., 5.)], bos=((0, 0, 1.2), (-1.4, 0, 1.0), (-.4, -2.2, 1.9), (-2, -1.2, 1.2)))
    def fr(t, u):
        n = 2.; q = u * n; i = int(min(q, n - 1e-4)); f = q - i; e = sm(f / .38) * (1 - .55 * sm((f - .5) / .45)); x = .25 - .62 * (i + sm((f - .5) / .48)); X0 = .25 - .62 * i; T = (X0 - .85, -.12, W.z(X0 - .85, -.12) + .02); z = W.z(x, 0); W.M.at((x, 0, z + .13), .05 + .05 * math.sin(3 * t), .20 - .06 * sm((f - .5) / .3) + .03 * math.sin(4 * t), .05 * math.sin(2.2 * t)); W.M.gape(.17); W.M.threads(0.); W.M.ayak(e if f < .5 else 1. - .5 * sm((f - .5) / .48), T, t, sm((f - .3) / .1), B=(.22, 0, -.03)); c = alt(W, (lerp(.0, -.95, u), -3.05, W.z0 + .72)); camera(c, (lerp(.42, -.48, u), 0, W.z0 + .24), 35); W.tick(t, c, .45, 2.)
    return fr
def s_yeniden():
    """yeni yerinde ip örer"""
    pts = halka((0, 0), 16, .30, .50, 21, 2.4); W = kur(16, 13., pts=pts); od = np.random.default_rng(8).permutation(16)
    def fr(t, u): k = lerp(0, 16.8, sm(u * 1.02)); G = np.clip(k - od, 0, 1); i = min(15, int(k)); f = k - int(k); j = int(np.where(od == i)[0][0]); cek(W, t, .4, yaw=-.15, pitch=.28, h=.20); W.M.gape(.20 * (1 - sm((u - .88) / .12))); W.M.ayak(math.sin(math.pi * f) ** .6 if k < 16 else 0, W.M.th[j] + [0, 0, .015], t, 1.); W.M.threads(G); c = alt(W, (lerp(.35, .0, u), lerp(-2.35, -2.6, u), W.z0 + lerp(.42, .6, u))); camera(c, (.27, 0, W.z0 + .26), 35); W.tick(t, c, .8, 4.)
    return fr
def s_eskiden():
    """geçmiş: yavru derin mavide uzağa sürüklenir"""
    FOG.update(up=(.10, .40, .55), mid=(.004, .07, .15), dn=(.001, .012, .035)); E = underwater(None, 7., rays=7, k=.055, bright=.75); Y = Yavru(1.); pl = plankton(60, (9, 6, 8), 12, (0, 5, 0)); ak = akinti(200, (14, 6, 7), (0, 4, 0), .8, .010, .6)
    def fr(t, u): Y.root.location = (lerp(-.35, .75, u), lerp(.6, 4.5, u), lerp(.1, 1.3, u) + .2 * math.sin(3 * t)); Y.root.rotation_euler = (.6 * math.sin(2 * t), 1.5 * t, t); Y.tick(t); pl(t, (3., 0, .2)); c = (0, -6.2, .0); ak(t, 9., c); camera(c, (.1, 0, .45), 32); uw_tick(E, t, c)
    return fr
def s_seciyor():
    """yeni kayanın tepesinde, alttan ışıkla"""
    W = kur(26, 13., rays=16, bright=1.15, koloni=20)
    def fr(t, u): cek(W, t, .5, pitch=.36, yaw=-.1, h=.20); W.M.threads(1.); W.M.gape(.07); q = sm(u); c = alt(W, (lerp(-.9, -.45, q), lerp(-2.2, -2.5, q), W.z0 + lerp(.12, .20, q))); camera(c, (.32, 0, W.z0 + lerp(.42, .55, q)), 32); W.tick(t, c, .8, 4.)
    return fr
def s_soru():
    """midye izleyiciye döner, hafif aralanıp kapanır"""
    W = kur(24, 7., koloni=30, bos=((0, 0, 1.1), (-1.8, -1.8, 1.7), (-1, -.8, 1.)))
    def fr(t, u): cek(W, t, .45, yaw=lerp(.62, .35, u), pitch=.30, h=.20); W.M.threads(1.); W.M.gape(.10 + .09 * math.sin(t * 2.2)); c = alt(W, (lerp(-.95, -.75, u), lerp(-1.95, -1.75, u), W.z0 + .62)); camera(c, (.22, .15, W.z0 + .42), 33); W.tick(t, c, .8, 4.)
    return fr
def s_cta():
    """midye kolonisi geniş plan"""
    W = kur(24, 2., koloni=170, yakin=2.9, bos=((0, 0, .75), (.2, -4., 2.)), cay=1300, rays=12)
    def fr(t, u): cek(W, t, .6); W.M.threads(1.); c = (lerp(-1.0, .8, u), -3.7, W.z0 + 1.7); camera(c, (.3, .3, W.z0 + .55), 32); W.tick(t, c, .85 + .2 * math.sin(2 * t), 4.5)
    return fr
def s_logo():
    """gün batımında Boğaz, kamera yükselir"""
    m, tv = bogaz_set(4, 262, .13, 2.6, (1, .55, .28))
    def fr(t, u): m.time = 5 + t * .9; q = sm(u); c = (lerp(20, 35, q), lerp(-60, -100, q), lerp(20, 44, q)); camera(c, (0, 620, 70), 27)
    return fr
if __name__ == '__main__':
    who = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'orta'; W_ = int(sys.argv[3]) if len(sys.argv) > 3 else 540; th = int(os.environ.get('TH', 0)); names = [c[0] for c in CUT] if who == 'hepsi' else who.split(','); os.makedirs('out', exist_ok=True); D0 = dict(FOG); p, P = int(os.environ.get('P', 0)), int(os.environ.get('NP', 1)); st = int(os.environ.get('STEP', 1))
    if mode != 'tam': names = names[p::P]
    for nm in names:
        a, b = next((c[1], c[2]) for c in CUT if c[0] == nm); F = range(math.ceil(a * FPS - 1e-6), math.ceil(b * FPS - 1e-6)); L = [F[min(len(F) - 1, int(len(F) * (.5 if mode == 'orta' else float(mode))))]] if mode != 'tam' else [n for n in F if n % st == 0 and (n // 2) % P == p and not os.path.exists(f'out/g_{n:05d}.jpg')]
        if not L: continue
        DUR[0] = b - a; CAUS.clear(); CIMG.clear(); FOG.update(D0); Yavru.M = {}; S = reset(W_, W_ * 16 // 9, int(os.environ.get('SPP', 3)))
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
