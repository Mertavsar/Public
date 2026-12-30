# kullanım: sahneler.py <sahne,sahne|hepsi> [orta | 0..1 | tam] [genişlik] ; tam: out/g_%05d.jpg (24 fps, küresel kare no)
from balik import *
FPS = 24; CUT = json.load(open(os.environ.get('CUTF', 'cut.json')))
class Set: pass
PI = math.pi
def ico(sub, seed, sq=(1, .8, .6), k=.35, sc=1.1):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=1); o = bpy.context.object; v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v *= (1 + k * fbm2(v[:, 0] + seed * 3.1, v[:, 1] + v[:, 2] * 1.7 + seed, sc, 4))[:, None]; setco(o, v * sq); bpy.ops.object.shade_smooth(); me = o.data; bpy.data.objects.remove(o); return me
def tas_mat(name='tas', ton=1., yos=.35):
    m, g = new_mat(name); r = g.add('ShaderNodeObjectInfo').outputs['Random']; p = g.add('ShaderNodeTexCoord').outputs['Object']; n = g.noise(p, 3., 5); c = g.ramp(r, [(0, (.30, .26, .20)), (.2, (.16, .15, .14)), (.4, (.42, .36, .27)), (.55, (.25, .19, .14)), (.7, (.52, .50, .45)), (.85, (.12, .13, .13)), (1, (.36, .24, .16))]); c = g.mix(g.math('MULTIPLY', n, .7), c, tuple(v * ton for v in (.10, .09, .07)) + (1,)); nz = g.add('ShaderNodeSeparateXYZ', i_0=g.add('ShaderNodeNewGeometry').outputs['Normal']).outputs[2]; c = g.mix(g.math('MULTIPLY', g.ramp(g.math('MULTIPLY', nz, n), [(.25, (0, 0, 0)), (.5, (1, 1, 1))]), yos), c, (.10, .14, .035, 1)); finish(g, pbr(g, c, .55, g.bump(g.noise(p, 14., 4), .35, .02), .4)); return m
def cakil(Z, n=1500, box=(5, 4), r=(.05, .16), c=(0, 0), seed=3, mat=None, bos=None):
    """çakıl yatağı"""
    q = np.random.default_rng(seed); M = [ico(3, i, (1, q.uniform(.7, .95), q.uniform(.45, .7)), .30) for i in range(6)]; mt = mat or tas_mat(); [m.materials.append(mt) for m in M]
    for i in range(n):
        x, y = c[0] + q.uniform(-1, 1) * box[0], c[1] + q.uniform(-1, 1) * box[1]; s = r[0] + (r[1] - r[0]) * q.random() ** 2.2
        if bos and any(math.hypot(x - a, y - b) < R for a, b, R in bos): s = r[0]
        o = bpy.data.objects.new('c', M[i % 6]); bpy.context.scene.collection.objects.link(o); o.scale = (s,) * 3; o.location = (x, y, float(Z(np.array([x]), np.array([y]))[0]) + s * .22); o.rotation_euler = (q.normal(0, .25), q.normal(0, .25), q.uniform(0, 6.28))
def cayir(Z, n=6000, box=(8, 5), c=(0, 0), H=(.2, .5), seed=6, test=None, col=((.020, .055, .010), (.16, .30, .05)), cicek=0, w0=.012):
    q = np.random.default_rng(seed); xy = q.uniform(-1, 1, (n * 3, 2)) * box + np.array(c); xy = xy[test(xy[:, 0], xy[:, 1])][:n] if test else xy[:n]; n = len(xy); m, g = new_mat('ot'); h = g.attr('h').outputs['Fac']; c_ = g.mix(h, (*col[0], 1), (*col[1], 1)); c_ = g.mix(g.math('MULTIPLY', g.attr('r').outputs['Fac'], .5), c_, (.22, .24, .05, 1)); finish(g, pbr(g, c_, .5, caus=False)); S = np.linspace(0, 1, 4)[None]; h_ = q.uniform(*H, n)[:, None]; a = q.uniform(0, 6.28, n)[:, None]; z = Z(xy[:, 0], xy[:, 1])[:, None]; bx = xy[:, :1] + np.cos(a) * S ** 2 * h_ * .4; by = xy[:, 1:] + np.sin(a) * S ** 2 * h_ * .4; bz = z + S * h_; w = w0 * (1 - S ** 2 * .9); ca, sa = -np.sin(a) * w, np.cos(a) * w; F = (np.array([[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(3)])[None] + np.arange(n)[:, None, None] * 8).reshape(-1, 4); mesh('ot', np.stack([np.stack([bx - ca, by - sa, bz], -1), np.stack([bx + ca, by + sa, bz], -1)], 2).reshape(-1, 3), F, m, dict(h=np.tile(np.repeat(S[0], 2), n), r=np.repeat(q.random(n), 8)))
    if cicek:
        k = q.choice(n, min(cicek, n), False); th = np.linspace(0, 2 * PI, 6, endpoint=False)
        for j, cl in enumerate(((.95, .80, .10), (.90, .90, .92), (.80, .15, .10))):
            i = k[j::3]; R = w0 * 3.2; P = np.stack([bx[i, -1:] + R * np.cos(th), by[i, -1:] + R * np.sin(th), bz[i, -1:] + .01 + 0 * th], -1).reshape(-1, 3); b = np.arange(len(i))[:, None] * 6; mesh('ci', P, np.concatenate([b + [[0, 1, 2, 3]], b + [[0, 3, 4, 5]]]), simple_mat(f'ci{j}', cl, .6, caus=False))
def akis(n=420, box=(9, 5, 4), c=(0, 0, 1.2), uz=.35, kal=.006, par=.8, seed=5, col=(.65, 1., .95)):
    """akıntı çizgileri (+x yönü)"""
    m, g = new_mat('akis'); e = g.add('ShaderNodeEmission'); g.set(e, 0, (*col, 1)); g.set(e, 1, par); tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY', g.attr('h').outputs['Fac'], .5)); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); o_ = g.add('ShaderNodeOutputMaterial'); g.l.new(mx.outputs[0], o_.inputs[0]); r = np.random.default_rng(seed); P = r.uniform(-1, 1, (n, 3)) * box; k = r.uniform(.4, 1.5, n); F = (np.array([[0, 1, 4, 3], [1, 2, 5, 4]])[None] + np.arange(n)[:, None, None] * 6).reshape(-1, 4); o = mesh('akis', np.zeros((n * 6, 3)), F, m, dict(h=np.tile([0, 1, 0, 0, 1, 0], n))); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
    def upd(t, v, cam):
        x = (P[:, 0] + v * t * (.75 + .5 * k / 1.5) + box[0]) % (2 * box[0]) - box[0]; Q = np.stack([x, P[:, 1] + .12 * np.sin(x * 1.1 + P[:, 2] * 3), P[:, 2] + .10 * np.sin(x * 1.4 + P[:, 1] * 2)], -1) + c; d = np.array(cam) - Q; a = np.cross(np.array([1., 0, 0]), d); a /= np.linalg.norm(a, axis=1)[:, None] + 1e-6; L = (uz * k * abs(v) / 5 + .02)[:, None] * [[1., 0, 0]]; dc = np.linalg.norm(d, axis=1); w = a * (kal * (.6 + k) * smooth(dc, 1.0, 2.2) * np.clip(dc / 3.2, 0, 1.6))[:, None]; setco(o, np.stack([Q - L - w, Q - w, Q + L - w, Q - L + w, Q + w, Q + L + w], 1).reshape(-1, 3))
    return upd
def kopuk(n=260, box=(4, 2.5, .8), c=(0, 0, 1.8), r=(.006, .03), seed=8):
    """suya karışan hava kabarcıkları"""
    q = np.random.default_rng(seed); P = q.uniform(-1, 1, (n, 3)) * box; s = r[0] + (r[1] - r[0]) * q.random(n) ** 3; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1); o = bpy.context.object; v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); f = np.array([p.vertices[:] for p in o.data.polygons]); bpy.data.objects.remove(o); ob = mesh('kbr', np.tile(v, (n, 1)), (f[None] + np.arange(n)[:, None, None] * len(v)).reshape(-1, 3), cam_mat('kbr', (.85, 1., 1.), .10, 1., 1.3)); ob.visible_shadow = False; S = np.repeat(s, len(v))[:, None] * np.tile(v, (n, 1))
    def upd(t, v_=4., up=.3): x = np.stack([(P[:, 0] + v_ * t * (.8 + 8 * s) + box[0]) % (2 * box[0]) - box[0], P[:, 1] + .08 * np.sin(t * 5 + P[:, 0] * 3), (P[:, 2] + up * t + box[2]) % (2 * box[2]) - box[2]], -1) + c; setco(ob, np.repeat(x, len(v), 0) + S)
    return upd
# ---------------- GÖL (su altı) ----------------
def kule(x, y, z, h, r, seed, m):
    """mikrobiyalit: Van Gölü tabanından yükselen kireçli kule"""
    n, k = 150, 110; u = np.linspace(0, 1, n); th = np.linspace(0, 2 * PI, k, endpoint=False); U, T = np.meshgrid(u, th, indexing='ij'); R = r * (1.25 - .75 * U ** 1.4) * np.sqrt(np.clip(1.02 - U ** 9, 0, 1)); X = np.cos(T); Y = np.sin(T); f = fbm2(X * 1.3 + seed * 7, Y * 1.3 + U * h * 1.1 + seed * 3, 1.3, 6, 2.); f2 = np.abs(fbm2(T * 1.6 + seed, U * h * 2.6, 1.7, 5, 4.)); R = R * (1 + .42 * f + .30 * f2); P = np.stack([x + R * X + .15 * r * np.sin(U * 5 + seed), y + R * Y, z + U * h * (1 + .05 * f)], -1).reshape(-1, 3); mesh('kule', P, grid_faces(n, k, True), m)
def gol(k=.05, bright=1., kuleler=1, rays=10, floor=-2.4, surf=4.2, up=None, center=(0, 0)):
    FOG.update(up=(.10, .50, .58), mid=(.004, .115, .195), dn=(.001, .030, .065)); W = Set(); W.E = underwater(floor, surf, rays=rays, k=k, bright=bright, center=center); W.Z = W.E['Z']
    if kuleler:
        m, g = new_mat('kule'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; n1 = g.noise(p, 1.6, 6, .65); n2 = g.noise(p, 8., 5, .7); c = g.ramp(g.math('MULTIPLY_ADD', n2, .45, g.math('MULTIPLY', n1, .55)), [(.34, (.075, .080, .055)), (.5, (.30, .29, .20)), (.66, (.58, .55, .42))]); c = g.mix(g.ramp(g.noise(p, .9, 5), [(.5, (0, 0, 0)), (.64, (.8, .8, .8))]), c, (.085, .13, .05, 1)); finish(g, pbr(g, c, .95, g.bump(g.math('ADD', n2, g.math('MULTIPLY', g.noise(p, 30., 3), .3)), .9, .08), .1))
        for i, (x, y, h, r) in enumerate(((-2.9, 4.6, 4.0, .75), (-1.5, 6.6, 5.2, .85), (2.7, 5.2, 4.6, .80), (1.0, 9.0, 5.4, 1.0), (4.6, 8.4, 4.2, .9), (-5.2, 8.8, 4.8, 1.), (3.6, 3.1, 1.5, .5), (-3.4, 2.4, 1.2, .45))): kule(center[0] + x, center[1] + y, float(W.Z(np.array([center[0] + x]), np.array([center[1] + y]))[0]) - .3, h, r, i, m)
    W.tick = lambda t, cam: uw_tick(W.E, t, cam); return W
def suru_yol(S, t, c, yaw, v, box, seed=2, L=(.75, 1.), hz=1., pitch=0.):
    """gevşek sürü: hepsi aynı yöne"""
    q = np.random.default_rng(seed); n = len(S.o); P = q.uniform(-1, 1, (n, 3)) * box; l = q.uniform(*L, n); ph = q.uniform(0, 6.28, n); d = np.array([math.cos(yaw), math.sin(yaw)]); e = np.array([-d[1], d[0]])
    for i in range(n): a = v * t * (1 + .06 * math.sin(ph[i])) + P[i, 0] + .10 * math.sin(t * .9 + ph[i]); b = P[i, 1] + .06 * math.sin(t * 1.3 + ph[i] * 2); S.set(i, t, (c[0] + d[0] * a + e[0] * b, c[1] + d[1] * a + e[1] * b, c[2] + P[i, 2] + .05 * math.sin(t * 1.1 + ph[i])), yaw + .10 * math.sin(t * 1.2 + ph[i]), pitch + .05 * math.sin(t + ph[i] * 3), l[i], 0, hz)
# ---------------- DERE (su altı) ----------------
def dere(surf=1.9, k=.06, bright=1.15, n=1700, box=(5, 4.5), r=(.05, .17), c=(0, 1.2), rays=9, mats=None, amp=.35, iri=9, up=None, akn=360, bos=None):
    FOG.update(up=(.30, .68, .56), mid=(.022, .175, .165), dn=(.008, .070, .062)); W = Set(); W.E = underwater(None, surf, rays=rays, k=k, bright=bright); W.Z = lambda x, y: amp * fbm2(np.asarray(x, float) + 60, np.asarray(y, float) + 60, .35, 5, 3.); m, g = new_mat('yatak'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; finish(g, pbr(g, g.ramp(g.noise(p, 6., 6, .7), [(.3, (.06, .055, .04)), (.6, (.24, .20, .13)), (.75, (.40, .34, .24))]), .9, g.bump(g.noise(p, 30., 4), .7, .03), .2)); q = np.linspace(-1, 1, 200); a = 16 * np.sign(q) * np.abs(q) ** 1.7; X, Y = np.meshgrid(a, a, indexing='ij'); mesh('yatak', np.stack([X, Y, W.Z(X, Y)], -1).reshape(-1, 3), grid_faces(200, 200), m); mt = tas_mat(); cakil(W.Z, n, box, r, c, mat=mt, bos=bos); q = np.random.default_rng(11)
    for i in range(iri):
        me = ico(5, i + 20, (1, .85, .65), .55); me.materials.append(mt); o = bpy.data.objects.new('kaya', me); bpy.context.scene.collection.objects.link(o); s = q.uniform(.45, 1.0); x, y = q.uniform(-5, 5), q.uniform(2.3, 7); o.scale = (s,) * 3; o.location = (x, y, float(W.Z(np.array([x]), np.array([y]))[0]) + .1); o.rotation_euler = (0, 0, q.uniform(0, 6))
    W.ak = akis(akn, (6, 4, surf / 2), (0, 1, surf / 2 + .1), par=.55, kal=.0038, uz=.28, col=(.85, 1., .85)); W.kb = kopuk(c=(0, .8, surf - .35), box=(5, 3, .45), r=(.004, .018))
    def tk(t, cam, v=4.): W.ak(t, v, cam); W.kb(t, v); uw_tick(W.E, t, cam)
    W.tick = tk; return W
# ---------------- DERE (su üstü) ----------------
def su_mat(koy=(.030, .11, .10), sig=(.16, .30, .22), kop=1., bmp=.5, tint=(.80, .95, .90), sc=1.):
    """st: akış koordinatı (s, y, köpük), dep: derinlik"""
    m, g = new_mat('su'); st = g.attr('st').outputs['Vector']; sp = g.add('ShaderNodeSeparateXYZ', i_0=st); dep = g.attr('dep').outputs['Fac']; tv = g.add('ShaderNodeValue')
    def nv(sx, sy, v, sc_, det=4): cv = g.add('ShaderNodeCombineXYZ'); g.set(cv, 0, g.math('SUBTRACT', g.math('MULTIPLY', sp.outputs[0], sx), g.math('MULTIPLY', tv.outputs[0], v * sx))); g.set(cv, 1, g.math('MULTIPLY', sp.outputs[1], sy)); g.set(cv, 2, g.math('MULTIPLY', tv.outputs[0], .35)); return g.noise(cv.outputs[0], sc_ * sc, det, .62, .3)
    n1 = nv(.30, 2.6, 3.2, 3.); n2 = nv(.8, 2.2, 2.4, 5.); kp = sp.outputs[2]; f = g.math('ADD', g.math('MULTIPLY_ADD', n1, .55, g.math('MULTIPLY', n2, .45)), g.math('MULTIPLY_ADD', kp, .52, -.46)); fm = g.math('MULTIPLY', g.ramp(f, [(.24, (0, 0, 0)), (.50, (1, 1, 1))]), kop); a = g.math('SUBTRACT', 1., g.math('EXPONENT', g.math('MULTIPLY', dep, -1.1))); c = g.mix(a, (*sig, 1), (*koy, 1)); bn = g.bump(g.math('ADD', n2, g.math('MULTIPLY', n1, .6)), bmp, .10); d = g.add('ShaderNodeBsdfDiffuse', i_0=c); tr = g.add('ShaderNodeBsdfTransparent', i_0=(*tint, 1)); mx = g.add('ShaderNodeMixShader', i_0=g.math('MULTIPLY', a, .92)); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(d.outputs[0], mx.inputs[2]); gl = g.add('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .08; g.set(gl, 'Normal', bn); fr = g.add('ShaderNodeFresnel', i_0=1.33); g.set(fr, 'Normal', bn); m2 = g.add('ShaderNodeMixShader', i_0=g.math('MULTIPLY_ADD', fr.outputs[0], .95, .02)); g.l.new(mx.outputs[0], m2.inputs[1]); g.l.new(gl.outputs[0], m2.inputs[2]); fo = g.add('ShaderNodeBsdfDiffuse', i_0=(.90, .95, .96, 1)); m3 = g.add('ShaderNodeMixShader', i_0=fm); g.l.new(m2.outputs[0], m3.inputs[1]); g.l.new(fo.outputs[0], m3.inputs[2]); finish(g, m3.outputs[0]); return m, tv
def arazi_mat(kar=None, ot=(.10, .17, .035), top=(.24, .17, .10)):
    m, g = new_mat('arazi'); geo = g.add('ShaderNodeNewGeometry'); p = geo.outputs['Position']; z = g.add('ShaderNodeSeparateXYZ', i_0=p).outputs[2]; nz = g.add('ShaderNodeSeparateXYZ', i_0=geo.outputs['Normal']).outputs[2]; s = kar[2] if kar else 1.; n = g.noise(p, .9 * s, 7, .65); n2 = g.noise(p, 9. * s, 5, .7); c = g.mix(g.ramp(g.math('ADD', n, g.math('MULTIPLY', g.math('SUBTRACT', nz, .8), 1.2)), [(.40, (0, 0, 0)), (.58, (1, 1, 1))]), (*top, 1), (*ot, 1)); c = g.mix(g.math('MULTIPLY', n2, .6), c, tuple(v * .45 for v in ot) + (1,))
    if kar: h = g.math('ADD', z, g.math('MULTIPLY', g.math('SUBTRACT', n, .5), kar[1] * 2.2)); h = g.math('ADD', h, g.math('MULTIPLY', g.math('SUBTRACT', nz, .75), kar[1] * 1.6)); c = g.mix(g.ramp(g.math('MULTIPLY_ADD', h, .5 / kar[1], .5 - .5 * kar[0] / kar[1]), [(.45, (0, 0, 0)), (.55, (1, 1, 1))]), c, (.88, .91, .95, 1))
    finish(g, pbr(g, c, .9, g.bump(n2, .5, .05 / s), .15)); return m
def damla_ag():
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1); o = bpy.context.object; v = np.array([p.co[:] for p in o.data.vertices]); f = np.array([p.vertices[:] for p in o.data.polygons]); bpy.data.objects.remove(o); return v, f
def selale(H=1.7, W_=2.5, cay=1, elev=42, rot=215, st=.10, gunes=4., gcol=(1, .95, .86), gr=(.7, .35, 0)):
    """küçük kaya basamağı: su +x yönüne akar, balık -x yönüne atlar"""
    W = Set(); sky(elev, rot, st); sunlight(gunes, gr, .03, gcol); xw = lambda x: H * (1 - smooth(x, -.32, .42)); bank = lambda x, y: smooth(np.abs(y + .25 * np.sin(x * .7)), W_ - .4, W_ + 1.5); W.xw = xw
    Zb = lambda x, y: xw(x) - .55 - .35 * smooth(x, .3, 1.4) + .22 * fbm2(x + 40, y + 40, .8, 5) + bank(x, y) * (1.25 + .75 * fbm2(x + 9, y + 9, .3, 4)) + .5 * np.clip(np.abs(y) - 4, 0, None) ** 1.05 * .55 + .10 * np.clip(-x - 4, 0, None); W.Zb = Zb
    qx = np.linspace(-1, 1, 320); ax = 30 * np.sign(qx) * np.abs(qx) ** 2.1 + 1.2 * qx; X, Y = np.meshgrid(ax, ax, indexing='ij'); mesh('arazi', np.stack([X, Y, Zb(X, Y)], -1).reshape(-1, 3), grid_faces(320, 320), arazi_mat())
    x = np.concatenate([np.linspace(-14, -.7, 90), np.linspace(-.66, .8, 90), np.linspace(.86, 12, 120)]); z = xw(x); s = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(z)))]; y = np.linspace(-W_ - 1.2, W_ + 1.2, 80); X, Y = np.meshgrid(x, y, indexing='ij'); Zw = np.repeat(z[:, None], 80, 1); SS = np.repeat(s[:, None], 80, 1); fall = np.exp(-((X - .10) / .42) ** 2); kp = np.clip(.78 * fall + .95 * smooth(X, .25, .5) * np.exp(-np.clip(X - .5, 0, None) / 1.0) + .10, 0, 1.15); dep = np.clip(Zw - Zb(X, Y), 0, 2); mt, W.tv = su_mat(); so = mesh('su', np.stack([X, Y, Zw], -1).reshape(-1, 3), grid_faces(len(x), 80), mt, dict(st=np.stack([SS, Y, kp], -1).reshape(-1, 3), dep=dep.ravel()))
    rm = tas_mat('kaya', .8, .6); q = np.random.default_rng(5); K = [(-.15, -2.35, .95, 1.5), (-.1, 2.25, 1.05, 1.5), (.05, .95, .42, 1.25), (.55, -1.45, .50, .1), (1.4, 1.9, .60, 0.), (2.6, -2.2, .55, .0), (-1.8, 2.5, .6, 1.8), (3.6, 1.6, .42, -.1), (-2.4, -2.3, .5, 1.75), (.35, 1.75, .55, .45)]
    for i, (a, b, r, zz) in enumerate(K): me = ico(5, i + 3, (1, .9, .75), .5); me.materials.append(rm); o = bpy.data.objects.new('ky', me); bpy.context.scene.collection.objects.link(o); o.scale = (r,) * 3; o.location = (a, b, zz); o.rotation_euler = (0, 0, i * 1.3)
    cakil(Zb, 420, (6, 3.2), (.04, .16), (1, 0), mat=rm); cayir(Zb, 9000, (9, 8), (0, 1), (.10, .34), test=lambda a, b: (Zb(a, b) > xw(a) + .12) & ((b > -1.5) | (a < -1.)), cicek=240, w0=.010); n = 620; q = np.random.default_rng(9); d0 = np.stack([q.uniform(.30, 1.0, n), q.uniform(-1.9, 1.9, n), np.zeros(n)], -1); dv = np.stack([q.normal(.6, .5, n), q.normal(0, .35, n), q.uniform(.8, 2.6, n)], -1); lf = 2 * dv[:, 2] / 5.; ph = q.random(n); ds = q.uniform(.006, .016, n); tet, tf = damla_ag(); nt = len(tet); dm = simple_mat('damla', (.85, .93, .95), .1, emis=((.8, .9, .95, 1), .25)); W.dr = mesh('dm', np.zeros((n * nt, 3)), (tf[None] + np.arange(n)[:, None, None] * nt).reshape(-1, 3), dm); ne = 90; W.sp = []
    def sicra(p, t0):
        """balığın sudan çıktığı ya da girdiği yerde sıçrama"""
        v = np.stack([q.normal(-.4, .8, ne), q.normal(0, .7, ne), q.uniform(.8, 3.2, ne)], -1); o = mesh('sc', np.zeros((ne * nt, 3)), (tf[None] + np.arange(ne)[:, None, None] * nt).reshape(-1, 3), dm); W.sp.append((o, np.array(p, float), v, t0, q.uniform(.006, .020, ne)))
    W.sicra = sicra; Z0 = np.stack([X, Y, Zw], -1)
    def tk(t, v=1.):
        W.tv.outputs[0].default_value = t * v; P = Z0.copy(); P[..., 2] += (.022 * np.sin(SS * 5 - t * v * 9 + Y * 2) + .018 * np.sin(SS * 8.3 - t * v * 13 - Y * 5) + .03 * np.sin(Y * 7 + SS * 1.7 - t * v * 6) * kp) * (1 + 1.2 * kp); setco(so, P.reshape(-1, 3)); q_ = ((t * v / lf + ph) % 1) * lf; p = d0 + dv * q_[:, None]; p[:, 2] += -2.5 * q_ ** 2; setco(W.dr, (p[:, None] + tet[None] * ds[:, None, None]).reshape(-1, 3))
        for o, p0, vv, t0, r in W.sp: k = max(0., (t - t0) * v); p = p0 + vv * k; p[:, 2] += -2.5 * k * k; g_ = r * (1. if 0 < k < 1.4 else 0.) * (p[:, 2] > p0[2] - .05) + 1e-7; setco(o, (p[:, None] + tet[None] * g_[:, None, None]).reshape(-1, 3))
    W.tick = tk; return W
def atlayis(k, t, t0, d, a, b, h, idle=2.4, turn=.0):
    """a noktasından b noktasına parabol; h: tepe yüksekliği"""
    u = (t - t0) / d; a, b = np.array(a, float), np.array(b, float); w = lambda u: np.array([lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + 4 * h * u * (1 - u)])
    p = w(u); v = w(u + .01) - w(u - .01); k.at(p, math.atan2(v[1], v[0]), math.atan2(v[2], math.hypot(v[0], v[1]))); return u
# ---------------- KUŞ BAKIŞI / GÖL MANZARASI ----------------
def dag(X, Y, c, h, r, seed=0., krater=.06):
    d = np.hypot(X - c[0], Y - c[1]) / r; a = np.arctan2(Y - c[1], X - c[0]); s = np.abs(fbm2(a * 2.2 + 20 + seed, d * 1.5, 1.6, 5, seed)); return h * (np.clip(1 - d, 0, None) ** 1.55 * (1 - .55 * s) - krater * np.exp(-(d / .07) ** 2)) * (d < 1)
def manzara(elev, rot, st, gunes, gcol, gr, deep=(.004, .085, .105), wind=4., olc=.35):
    """Van Gölü ve kuzey kıyısındaki Süphan Dağı (temsili biçim)"""
    sky(elev, rot, st); sunlight(gunes, gr, .02, gcol); o, m, tv = ocean(50, olc, wind, 13, (22, 14), (-550, -200, 0), deep, rough=.10); X, Y = np.meshgrid(np.linspace(-420, 420, 560), np.linspace(230, 640, 300), indexing='ij'); f = fbm2(X + 900, Y + 900, .011, 7, 2.); kiy = smooth(Y + 18 * fbm2(X + 500, Y, .02, 5), 262, 330); Z = -4 + kiy * (6 + 16 * np.abs(f) + 10 * f) + dag(X, Y, (30, 455), 118, 205, 1.) + dag(X, Y, (-265, 520), 46, 150, 3., 0) + dag(X, Y, (300, 530), 52, 160, 5., 0); Z += 2.5 * fbm2(X, Y, .06, 6, 5.) * kiy; mesh('kiyi', np.stack([X, Y, Z], -1).reshape(-1, 3), grid_faces(560, 300), arazi_mat((62, 20, .035), (.13, .17, .055), (.26, .20, .13))); return m
def agiz_set(n=0):
    """derenin göle karıştığı yer, tepeden"""
    W = Set(); sky(58, 200, .09); sunlight(3.6, (.45, .25, 0), .03, (1, .97, .9)); kan = lambda x: .55 * np.sin(x * .45 + 1) ; W.kan = kan; ac = lambda x: 1.0 + 5.0 * smooth(x, -1.6, 1.8) ** 2 * 1.2 + 9 * smooth(x, .5, 6); Zb = lambda x, y: -.55 - .30 * np.clip(x, 0, 9) + (1.15 + .5 * fbm2(x + 7, y + 7, .35, 5)) * smooth(np.abs(y - kan(x)) - ac(x) + .5 * fbm2(x + 30, y + 30, .5, 4), -.25, .75) + .10 * fbm2(x, y, 1.6, 4); q = np.linspace(-1, 1, 380); a = 26 * np.sign(q) * np.abs(q) ** 1.7; X, Y = np.meshgrid(a, a, indexing='ij'); Z = Zb(X, Y); m, g = new_mat('zemin'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; z = g.add('ShaderNodeSeparateXYZ', i_0=p).outputs[2]; nn = g.noise(p, 1.2, 6, .65); c = g.ramp(g.math('ADD', z, g.math('MULTIPLY', g.math('SUBTRACT', nn, .5), .35)), [(.0, (.46, .39, .26)), (.12, (.34, .27, .16)), (.30, (.10, .16, .035)), (1., (.16, .22, .05))]); finish(g, pbr(g, g.mix(g.math('MULTIPLY', g.noise(p, 9., 5), .5), c, (.08, .075, .035, 1)), .9, g.bump(g.noise(p, 12., 5), .6, .05), .1)); mesh('zemin', np.stack([X, Y, Z], -1).reshape(-1, 3), grid_faces(380, 380), m); W.Zb = Zb
    cakil(Zb, 700, (7, 6), (.03, .12), (0, 0), mat=tas_mat('ts', 1., .1)); cayir(Zb, 9000, (8, 9), (-3, 0), (.08, .24), test=lambda x, y: Zb(x, y) > .16, cicek=300, w0=.014); mt, W.tv = su_mat((.010, .17, .20), (.20, .33, .24), .7, .14, sc=.6); D = np.clip(-Z, 0, 3); kp = np.clip(.16 - .22 * smooth(X, -.5, 2.5), -.3, 1); mesh('su', np.stack([X, Y, np.zeros_like(X)], -1).reshape(-1, 3), grid_faces(380, 380), mt, dict(st=np.stack([X, Y, kp], -1).reshape(-1, 3), dep=D.ravel() * .62)); return W
def harita_set(ad):
    """gerçek kıyı çizgili kabartma harita; en 10 birim"""
    from PIL import Image; world_flat((.55, .70, .85), .75); sunlight(2.6, (.55, -.45, 0), .02, (1, .97, .9)); H = np.load(f'tex/h_{ad}.npy'); h, w = H.shape; L0, L1, B0, B1 = dict(tr=(25., 47., 17.25506, 67.00998), van=(41.9, 44.5, 40.88422, 43.45080))[ad]; W = Set(); W.w = 10.; W.h = 10. * (B1 - B0) / (L1 - L0); X, Y = np.meshgrid(np.linspace(-5, 5, w), np.linspace(W.h / 2, -W.h / 2, h)); W.xy = lambda lo, la: ((lo - L0) / (L1 - L0) * 10 - 5, (math.degrees(math.log(math.tan(PI / 4 + math.radians(la) / 2))) - B0) / (B1 - B0) * W.h - W.h / 2)
    m, g = new_mat('harita'); t = g.add('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(HERE, f'tex/h_{ad}.jpg')); g.set(t, 0, g.attr('uvw').outputs['Vector']); mk = g.add('ShaderNodeTexImage'); mk.image = bpy.data.images.load(os.path.join(HERE, f'tex/v_{ad}.png')); mk.image.colorspace_settings.name = 'Non-Color'; g.set(mk, 0, g.attr('uvw').outputs['Vector']); W.par = g.add('ShaderNodeValue'); c = g.mix(g.math('MULTIPLY', mk.outputs[0], W.par.outputs[0]), t.outputs[0], (.10, .85, .95, 1)); W.kis = g.add('ShaderNodeValue'); c = g.mix(g.math('MULTIPLY', W.kis.outputs[0], g.math('SUBTRACT', 1., mk.outputs[0])), c, (.03, .05, .07, 1)); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', c); g.set(b, 'Roughness', .6); g.set(b, 'Emission Color', c); g.set(b, 'Emission Strength', .30); finish(g, b.outputs[0]); mesh('harita', np.stack([X, Y, H * (.10 if ad == 'tr' else .30)], -1).reshape(-1, 3), grid_faces(h, w)[:, ::-1], m, dict(uvw=np.stack([(X + 5) / 10, (Y + W.h / 2) / W.h, 0 * X], -1).reshape(-1, 3))); return W
def yazi(txt, p, s, z=.4):
    c = bpy.data.curves.new('yz', 'FONT'); c.body = txt; c.font = bpy.data.fonts.load('/home/user/Public/tikla-bakalim/bolumler/2026-11-26-ciftlik-istakozu/render/fonts/Poppins-SemiBold.ttf'); c.size = s; c.align_x = 'CENTER'; c.align_y = 'CENTER'; o = bpy.data.objects.new('yz', c); bpy.context.scene.collection.objects.link(o); o.location = (*p, z); m, g = new_mat('yz'); e = g.add('ShaderNodeEmission'); g.set(e, 0, (1, 1, 1, 1)); g.set(e, 1, 3.); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(e.outputs[0], ou.inputs[0]); c.materials.append(m); o.visible_shadow = False; return o
# ---------------- YUMURTA ----------------
def yumurta_mat(): return cam_mat('yk', (1., .86, .50), .16, .95, .95)
def kapali_larva(L, m): l = Larva('em', L, False, m or dict(b=cam_mat('eb', (.95, .92, .80), .42, .95, .85), f=cam_mat('ef', (.8, .85, .8), .10, .4, .6), y=doku('ey', (.95, .58, .16)), e=simple_mat('eg', (.004, .005, .008), .08, caus=False), i=doku('ei', (.55, .30, .14)), h=isik('eh', (.25, .9, 1.)))); [setco(o, np.stack([.36 * np.cos((R[:, 0] - .1) * 5.2) * (1 + .0 * R[:, 0]) + R[:, 2] * np.cos((R[:, 0] - .1) * 5.2), R[:, 1], .36 * np.sin((R[:, 0] - .1) * 5.2) + R[:, 2] * np.sin((R[:, 0] - .1) * 5.2)], -1) * L) for o, R in l.p]; return l
def kure(r, m, seg=40): bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); o.visible_shadow = False; return o
# ================= SAHNELER =================
def s_h1():
    """inci kefali kameraya yaklaşır, arkada sürü ve mikrobiyalit kuleleri"""
    W = gol(rays=12); k = Kefal(); S = Suru(16); spot((-1.2, -2.6, 1.8), (0, -.6, 0), 120, .6, (1, .96, .9))
    def fr(t, u): q = sm(u); k.pose(t, 1.1, 2.0, pec=.3); k.at((lerp(-.04, .05, q), lerp(.10, -.58, q), .02 + .02 * math.sin(t * 2)), lerp(-.55, -.45, u), .03, .05); suru_yol(S, t, (.4, 3.0, .3), -.35, .5, (2.8, 1.4, 1.1)); c = (.05 + .1 * u, -2.35, .16); camera(c, (.03, 0, .04), 35); W.tick(t, c)
    return fr
def s_h2():
    """haritada Van Gölü, kamera göle iner"""
    W = harita_set('van'); x, y = W.xy(42.95, 38.66); yazi('Van Gölü', (x - .15, y - .12), .46, .25)
    def fr(t, u): W.par.outputs[0].default_value = .30 + .18 * math.sin(t * 5); q = sm(u); c = (x + .15, y - lerp(3.4, 3.2, q), lerp(9.4, 7.2, q)); camera(c, (x + .1, y + .05, 0), 44)
    return fr
def s_gol():
    """göl içinde geniş plan: kuleler, tepede parlayan yüzey, geçen sürü"""
    W = gol(rays=14, k=.045); S = Suru(44); k = Kefal()
    def fr(t, u): suru_yol(S, t, (-1.2, 3.2, .7), .25, .9, (2.8, 1.5, .9), pitch=.05); k.pose(t, 1., 2.); k.at((lerp(-.75, .35, u), .3, -.25), .12, .04); c = (lerp(-.5, -.1, u), -3.2, -.85); camera(c, (.05, 1.6, .55), 27); W.tick(t, c)
    return fr
def s_nerede():
    """boş göl tabanı: kamera kuleler arasında arar"""
    W = gol(rays=8, k=.07, bright=.85); k = Kefal()
    def fr(t, u): a = lerp(-.55, .55, sm(u)); c = (lerp(-.9, .9, sm(u)), -1.4, -1.55); camera(c, (c[0] + 5 * math.sin(a) * .8, c[1] + 5 * math.cos(a), -1.15), 27); k.pose(t, 1., 2.); k.at((lerp(1.9, .6, u), 1.9, -1.0 + .1 * u), 2.7, .05); W.tick(t, c)
    return fr
def s_ad():
    """tam yandan tanıtım: sedef parıltısı"""
    W = gol(rays=8, k=.06, bright=1.1); sp = spot((-1.6, -2.4, 1.6), (0, 0, 0), 160, .5, (1, .95, .88))
    k = Kefal()
    def fr(t, u): k.pose(t, .8, 1.6, pec=.5); k.at((-.02 + .05 * u, 0, .03 * math.sin(t * 2)), .20 - .30 * u, .03); sp.location = (lerp(-2.4, 1.8, u), -2.2, 1.3); sp.rotation_euler = (Vector((0, 0, 0)) - sp.location).to_track_quat('-Z', 'Y').to_euler(); c = (0, lerp(-2.42, -2.12, sm(u)), .10); camera(c, (.0, 0, .02), 36); W.tick(t, c)
    return fr
def s_dunya():
    """Türkiye haritasından Van Gölü'ne iniş"""
    W = harita_set('tr'); x, y = W.xy(42.95, 38.66); a, b = W.xy(35.3, 39.0); o = yazi('Van Gölü', (x + .02, y + .30), .17, .3); yt = yazi('Türkiye', (a, b), .62, .3)
    def fr(t, u): q = sm(min(1, u * 1.15)); W.par.outputs[0].default_value = lerp(0, .75, q) + .15 * math.sin(t * 5) * q; W.kis.outputs[0].default_value = .35 * q; o.scale = (max(1e-3, sm((q - .45) / .3)),) * 3; yt.scale = (max(1e-3, 1 - sm((q - .15) / .25)),) * 3; d = math.exp(lerp(math.log(15.5), math.log(3.3), q)); w = (d - 3.3) / 12.2; tx, ty = lerp(x, a, w), lerp(y, b, w); camera((tx, ty - d * .22, d * .95), (tx, ty, 0), 36)
    return fr
def s_sodali():
    """gölün üstünden alçak uçuş, karşıda karlı Süphan"""
    m = manzara(38, 215, .10, 4.2, (1, .95, .88), (.85, .35, 0))
    def fr(t, u): m.time = 3 + t * .8; c = (lerp(-34, 6, u), lerp(-40, 0, u), lerp(24, 13, sm(u))); camera(c, (lerp(5, 22, u), 440, 40), 25)
    return fr
def s_alis():
    """yetişkin sürü kuleler arasında sakin sakin yüzer"""
    W = gol(rays=12, k=.05); S = Suru(34, f=1.7); k = Kefal(); k2 = Kefal('k2', .92)
    def fr(t, u): suru_yol(S, t, (.8, 2.6, .1), 2.75, .55, (2.8, 1.2, 1.2)); k.pose(t, .85, 1.7, pec=.4); k.at((.42 - .32 * t * .35, .1, .28), 2.95, .02); k2.pose(t + .2, .85, 1.7); k2.at((.10 - .32 * t * .35, .7, -.32), 2.8, -.02); c = (-.35 + .1 * u, -2.5, lerp(-.15, .25, u)); camera(c, (.0, .4, 0), 30); W.tick(t, c)
    return fr
def s_yumurta():
    """tatlı su çakılları arasında yumurtalar, içinde kıpırdayan yavru"""
    W = dere(2.4, .10, 1.2, 420, (4, 3.6), (.35, .95), iri=0, amp=.2, akn=120, bos=((0, .1, 1.3),)); ym = yumurta_mat(); q = np.random.default_rng(4); L = []; mm = None
    for i, (x, y, r) in enumerate(((0, -.15, .30), (.56, .10, .27), (-.50, .12, .28), (.16, .52, .27), (-.95, .55, .26), (.98, .60, .27), (.55, .95, .26), (-.35, .95, .26))): z = float(W.Z(np.array([x]), np.array([y]))[0]) + r + .20; o = kure(r, ym); o.location = (x, y, z); l = kapali_larva(r * 1.85, mm); mm = l.m; l.at((x, y, z), q.uniform(0, 6.28), 0, q.normal(0, .3)); L.append((l, l.root.rotation_euler.copy(), q.uniform(0, 6))); lm = kure(r * .30, mm['y'], 20); lm.location = (x + .02, y, z - r * .2)
    def fr(t, u):
        for l, r, p in L: l.root.rotation_euler = (r[0], r[1] + .22 * math.sin(t * 5 + p) * max(0, math.sin(t * 1.7 + p)), r[2] + .1 * math.sin(t * .8 + p))
        c = (lerp(-.35, .25, u), lerp(-2.3, -1.95, u), 1.15); camera(c, (.02, .15, .42), 36, 5.6 if False else None); W.tick(t, c, 1.2)
    return fr
def s_bahar():
    """karlı dağların altında çiçekli kıyısıyla ısınan dere"""
    W = selale(.45, 1.7, elev=40, rot=200, gunes=4.2, gr=(.8, -.3, 0)); X, Y = np.meshgrid(np.linspace(-210, -28, 220), np.linspace(-120, 120, 240), indexing='ij'); f = fbm2(X + 300, Y + 300, .03, 7, 2.); Z = -3 + 12 * smooth(-X, 28, 120) + 10 * np.abs(f) + dag(X, Y, (-130, 6), 62, 85, 2.) + dag(X, Y, (-150, -70), 48, 70, 4., 0) + dag(X, Y, (-150, 80), 50, 74, 6., 0); mesh('sira', np.stack([X, Y, Z], -1).reshape(-1, 3), grid_faces(220, 240), arazi_mat((34, 10, .08), (.11, .17, .045)))
    def fr(t, u): W.tick(t, .8); c = (lerp(6.6, 5.0, u), lerp(-.5, -.1, u), lerp(1.1, 1.5, u)); camera(c, (-6, .15, lerp(1.7, 2.2, u)), 27)
    return fr
def s_yola():
    """büyük sürü kameranın üstünden geçer"""
    W = gol(rays=16, k=.045, kuleler=0); S = Suru(120, f=2.4)
    def fr(t, u): suru_yol(S, t, (0, 3.2 - 1.0 * t, 1.15), -PI / 2 + .05, .6, (4.6, 2.0, 1.1), L=(.7, .95)); c = (.1, -2.6, -.55); camera(c, (.0, 2.4, 1.15), 25); W.tick(t, c)
    return fr
def s_hemen():
    """dere suyu göle girerken karşısında duran balık"""
    W = dere(2.3, .07, 1.1, 1300, (5, 4), (.05, .15), iri=6, akn=420); k = Kefal(); S = Suru(9, f=1.8)
    def fr(t, u): k.pose(t, 1., 2.2, pec=.7); k.at((.10 + .05 * math.sin(t * 1.4), -.35, 1.02 + .03 * math.sin(t * 2.2)), PI + .30 + .06 * math.sin(t * 1.1), .04); suru_yol(S, t * .4, (1.0, 1.3, 1.05), PI - .1, .0, (1.2, .6, .5)); c = (lerp(-.75, -.45, u), lerp(-2.15, -1.95, u), 1.18); camera(c, (.02, 0, 1.0), 35); W.tick(t, c, 4.2)
    return fr
def s_agiz():
    """tepeden: dere ağzında bekleyen sürü"""
    W = agiz_set(); S = Suru(70, f=1.5); q = np.random.default_rng(3); P = np.stack([q.normal(1.2, .85, 70), q.normal(.3, .95, 70), q.uniform(-.32, -.12, 70)], -1); ph = q.uniform(0, 6.28, 70)
    def fr(t, u):
        W.tv.outputs[0].default_value = t * .5
        for i in range(70): S.set(i, t, (P[i, 0] + .08 * math.sin(t * .9 + ph[i]), P[i, 1] + .06 * math.cos(t * .8 + ph[i]), P[i, 2] + .10), PI + .25 * math.sin(ph[i]) + .10 * math.sin(t + ph[i]), 0, .62)
        c = (lerp(1.2, .6, sm(u)), lerp(-1.9, -1.4, u), lerp(9.6, 6.6, sm(u))); camera(c, (lerp(-.1, .45, sm(u)), .25, 0), 36)
    return fr
def s_hazir():
    """yarı saydam baş: solungaçtan geçen su"""
    W = dere(2.4, .075, 1., 900, (5, 4), (.05, .15), iri=5, akn=160); k = Kefal('kg', ghost=True); gv = k.mats[0].node_tree.nodes['GV'].outputs[0]; gm = isik('solungac', (1., .16, .10), 1.5); G = []
    for sd in (-1, 1):
        for i in range(5):
            a = np.linspace(-1.25, 1.25, 24); C = np.stack([.4 - (.122 + .011 * i + .030 * np.cos(a)), sd * (.020 + .012 * np.cos(a)), -.012 + .040 * np.sin(a)], -1); T = np.gradient(C, axis=0); d = np.stack([-np.ones(24) * .0062, sd * np.ones(24) * .006, 0 * a], -1); V = np.concatenate([C, C + d]); F = np.array([[j, j + 1, j + 25, j + 24] for j in range(23)]); o = mesh('sol', V, F, gm, parent=k.root); o.visible_shadow = False; G.append(o)
    n = 150; q = np.random.default_rng(2); ph = q.random(n); sg = q.choice([-1, 1], n); zz = q.normal(0, .014, n); pt = isik('tatli', (.35, .95, 1.), 3.); r = .0030; tet = np.array([[1, 0, -.7], [-1, 0, -.7], [0, 1, .7], [0, -1, .7]]) * r; po = mesh('pt', np.zeros((n * 4, 3)), (np.array([[0, 1, 2], [0, 3, 1], [0, 2, 3], [1, 3, 2]])[None] + np.arange(n)[:, None, None] * 4).reshape(-1, 3), pt, parent=k.root); X = PchipInterpolator([0, .3, .5, .75, 1], [.56, .39, .31, .23, .06]); Y = PchipInterpolator([0, .3, .5, .75, 1], [0, .002, .018, .055, .085])
    def fr(t, u):
        k.pose(t, .5, 1.8, pec=.6); k.at((-.10, 0, 1.05), PI + .22, .02); gv.default_value = .92 * sm((t - .12) / .4); w = sm((t - .2) / .4)
        for o in G: o.scale = (1, 1 + .16 * math.sin(t * 8), 1); o.hide_render = w < .05
        gm.node_tree.nodes['EM'].inputs[1].default_value = 1.6 * w * (1 + .25 * math.sin(t * 8)); p = (t * .75 + ph) % 1; Q = np.stack([X(p), sg * Y(p), -.010 + zz * (1 + 1.6 * p)], -1); setco(po, (Q[:, None] + tet[None] * w).reshape(-1, 3) + 0); c = (lerp(-.60, -.50, u), lerp(-1.22, -1.02, u), 1.12); camera(c, (-.36, 0, 1.035), 36); W.tick(t, c, 2.2)
    return fr
def s_akinti():
    """güçlü akıntıya karşı yüzen balıklar, kamera yanlarında"""
    W = dere(2.0, .06, 1.2, 1700, (6, 4), (.05, .17), iri=9, akn=620); k = Kefal(); S = Suru(16, 1.25, 3.4)
    def fr(t, u): k.pose(t, 1.5, 3.4); k.at((lerp(.24, -.14, sm(u)) + .04 * math.sin(t * 5), -.35, .92 + .03 * math.sin(t * 6)), PI + .06 * math.sin(t * 4), .05, .06 * math.sin(t * 5)); suru_yol(S, t, (.5, 1.5, .92), PI, .28, (2.2, 1.0, .5), hz=1.); c = (lerp(.25, -.35, u), -2.25, lerp(.72, .95, u)); camera(c, (.0, .25, .95), 30); W.tick(t, c, 7.5)
    return fr
def s_kaya():
    """balığın gözünden: önünde köpüren kaya basamağı"""
    W = selale(1.7); S = Suru(12, 1.2, 3.); q = np.random.default_rng(6); P = np.stack([q.uniform(1.2, 3.4, 12), q.uniform(-1.1, 1.1, 12)], -1)
    def fr(t, u):
        W.tick(t, .75)
        for i in range(12): S.set(i, t, (P[i, 0] - .30 * t, P[i, 1] + .05 * math.sin(t * 3 + i), -.14), PI + .15 * math.sin(i * 2.) + .05 * math.sin(t * 3 + i), .04, .8)
        c = (lerp(5.6, 4.3, sm(u)), lerp(-.7, -.35, u), lerp(.95, 1.05, u)); camera(c, (.0, .0, .95), 31)
    return fr
def atla_set(ts, **kw):
    W = selale(1.7, 3.0, **kw); K = []; q = np.random.default_rng(12)
    for i, (t0, d, y, h, L) in enumerate(ts): a = (1.75 + .1 * i % .3, y, -.25); b = (-1.05, y * .85 + .05, 1.62); K.append((Kefal(f'a{i}', L, mats=K[0][0].mats if K else None), t0, d, a, b, h)); f = lambda u, a=a, b=b, h=h: np.array([lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + 4 * h * u * (1 - u)]); uu = np.linspace(0, .5, 200); u1 = uu[np.argmax([f(x)[2] > 0. for x in uu])]; W.sicra((*f(u1)[:2], .02), t0 + d * u1 - .02); W.sicra((b[0], b[1], 1.72), t0 + d * .97)
    def fr(t, v=.62):
        W.tick(t, v)
        for k, t0, d, a, b, h in K:
            u = (t - t0) / d
            if -.6 < u < 1.10: k.o.hide_render = False; k.pose(t, 1.5, 3.2, turn=.55 * math.sin(clamp01(u) * 7)); atlayis(k, t, t0, d, a, b, h)
            else: k.o.hide_render = True
    return fr
clamp01 = lambda x: max(0., min(1., x))
def s_atla():
    """balıklar basamağın üstünden atlar"""
    A = atla_set(((-.15, 1.35, -.35, .95, 1.), (.55, 1.35, .55, .85, .92), (1.05, 1.35, -.75, 1.0, .96), (.25, 1.35, 1.35, .75, .85)))
    def fr(t, u): A(t); c = (lerp(3.5, 3.0, u), lerp(-3.6, -3.4, u), lerp(.75, 1.0, u)); camera(c, (.30, .05, 1.22), 33)
    return fr
def s_cakil():
    """yukarıda sığ, berrak su: balıklar çakılların üstünde"""
    W = dere(1.3, .05, 1.35, 2100, (5, 4), (.05, .16), iri=7, akn=160); S = Suru(12, .9, 2.0); k = Kefal(); k2 = Kefal('k2', .9, mats=k.mats)
    def fr(t, u): suru_yol(S, t, (.7, 1.5, .55), PI + .1, .30, (2.0, .9, .15)); k.pose(t, .9, 2.); k.at((lerp(.30, -.05, u), -.45, .60), PI - .12, 0); k2.pose(t + .3, .9, 2.); k2.at((lerp(.62, .30, u), .35, .52), PI + .06, 0); c = (lerp(-.55, -.25, u), -2.2, 1.0); camera(c, (.0, .0, .56), 34); W.tick(t, c, 2.2)
    return fr
def s_yumurtla():
    """dişi titreyerek çakılların arasına yumurta bırakır"""
    W = dere(1.6, .06, 1.3, 2200, (4, 3.4), (.05, .15), iri=5, akn=140); k = Kefal(); e = Kefal('er', .86, mats=k.mats); n = 520; q = np.random.default_rng(7); t0 = q.uniform(.05, 1., n); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=.0125); o = bpy.context.object; v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); f = np.array([p.vertices[:] for p in o.data.polygons]); bpy.data.objects.remove(o); ym = doku('ytane', (1., .66, .20), .15, .55); eo = mesh('yt', np.tile(v, (n, 1)), (f[None] + np.arange(n)[:, None, None] * len(v)).reshape(-1, 3), ym, dict(rest=np.tile(v, (n, 1)))); xe = q.normal(.40, .30, n); ye = q.normal(-.06, .20, n); ze = W.Z(xe, ye) + q.uniform(.03, .10, n)
    def fr(t, u): k.pose(t, .75 + .25 * math.sin(t * 9), 5.5); p0 = np.array([.02, 0, .43]); k.at(p0 + [.01 * math.sin(t * 30), 0, .008 * math.sin(t * 23)], PI + .10, -.05); e.pose(t + .3, .8, 4.5); e.at((.18, .42, .46), PI + .02, -.04); w = np.clip((t - t0 * DUR[0] * .85) / .7, 0, 1); a = np.stack([np.full(n, p0[0] + .23), np.full(n, -.02), np.full(n, .33)], -1); b = np.stack([xe, ye, ze], -1); P = a + (b - a) * (w ** .9)[:, None]; P[:, 2] += .05 * np.sin(w * PI); P[w <= 0] = (0, 0, -5); setco(eo, (P[:, None] + v[None]).reshape(-1, 3)); c = (lerp(-.35, .25, u), lerp(-1.75, -1.45, u), .62); camera(c, (.10, 0, .34), 34); W.tick(t, c, 1.8)
    return fr
def s_don():
    """yetişkin akıntıyla aşağı, maviye doğru gider"""
    W = dere(2.1, .07, 1.1, 1500, (6, 4), (.05, .17), iri=0, akn=360, rays=2); k = Kefal(); S = Suru(12, .9, 2.)
    def fr(t, u): q = sm(u) * .6 + u * .4; k.pose(t, .9, 2.); k.at((lerp(-.60, .62, q), lerp(-.75, .55, q), lerp(.90, 1.10, q)), .62, .05); suru_yol(S, t, (.0, 1.7, 1.05), .75, .9, (1.6, .8, .45)); c = (-.95, -2.35, 1.12); camera(c, (lerp(-.42, .42, q), lerp(.0, .9, q), 1.00), 33); W.tick(t, c, 4.5)
    return fr
def s_arka():
    """çakılların arasında yeni çıkmış yavrular; arkada büyükler uzaklaşır"""
    W = dere(4.2, .055, 1.2, 420, (5, 4.5), (.30, .95), iri=4, amp=.25, akn=130); H = Larva('h', .95); L = [Larva(f'l{i}', .8, False, H.m) for i in range(6)]; P = [(-.62, .55, .95), (.60, .45, .72), (-.30, 1.25, 1.35), (.75, 1.35, 1.25), (-1.1, 1.6, .9), (.15, 2.1, .8)]; S = Suru(7, 1., 1.6)
    def fr(t, u):
        H.pose(t, .7 + .5 * max(0, math.sin(t * 3)), 3.); H.at((.05 + .02 * math.sin(t * 2), -.25, 1.12 + .03 * math.sin(t * 1.7)), PI + .25, .10)
        for i, (l, p) in enumerate(zip(L, P)): l.pose(t + i * .3, .6 + .6 * max(0, math.sin(t * 2.6 + i)), 3.2); l.at((p[0], p[1], p[2] + .04 * math.sin(t * 1.6 + i)), PI + .5 * math.sin(i * 2.1), .12)
        for i in range(7): S.set(i, t, (-2.2 + i * .75 + 1.1 * t, 6.5 + 1.6 * t + (i % 3) * 1.1, 2.9 + .25 * math.sin(i * 2.)), .85, .02, 2.6)
        c = (lerp(-.15, .12, u), -2.75, 1.45); camera(c, (.0, .3, 1.22), 33); W.tick(t, c, 1.0)
    return fr
def lab():
    """sade laboratuvar tezgâhı: göl suyu dolu cam kap"""
    FOG['on'] = False; W = Set(); world_flat((.42, .56, .66), .42); sunlight(1.3, (.7, .5, 0), .3, (1, .97, .92)); m = simple_mat('tezgah', (.30, .36, .40), .25); mesh('tz', np.array([[-14, -8, 0], [14, -8, 0], [14, 14, 0], [-14, 14, 0]]), [[0, 1, 2, 3]], m); mesh('dv', np.array([[-14, 9, -1], [14, 9, -1], [14, 9, 14], [-14, 9, 14]]), [[0, 1, 2, 3]], simple_mat('duvar', (.16, .30, .36), .9))
    for x, y, z, w, col in ((-2.7, 6, 1.5, .55, (.10, .32, .40)), (-1.6, 6.4, 1.1, .5, (.50, .30, .12)), (2.5, 6, 1.7, .55, (.12, .38, .30)), (3.6, 6.6, 1.2, .6, (.45, .47, .50)), (1.5, 7, 1.0, .5, (.30, .15, .12))): bpy.ops.mesh.primitive_cylinder_add(radius=w, depth=z, location=(x, y, z / 2), vertices=48); bpy.context.object.data.materials.append(simple_mat('sise', col, .15)); bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object, 'shade_auto_smooth') else bpy.ops.object.shade_smooth()
    l = bpy.data.lights.new('a', 'AREA'); l.energy = 300; l.size = 3.; o = bpy.data.objects.new('a', l); bpy.context.scene.collection.objects.link(o); o.location = (-2.5, -2.5, 5.5); o.rotation_euler = (Vector((0, 0, 1)) - o.location).to_track_quat('-Z', 'Y').to_euler(); return W
def kap(c, R=1., H=2.3, su=1.75, col=(.10, .55, .62)):
    n = 96; th = np.linspace(0, 2 * PI, n, endpoint=False); pr = [(R, .06), (R, H), (R + .07, H + .05), (R + .04, H + .09), (R - .04, H + .02), (R - .05, .10), (R - .05, .10)]; V = np.array([[c[0] + r * math.cos(a), c[1] + r * math.sin(a), h] for r, h in pr for a in th]); o = mesh('cam', V, grid_faces(len(pr), n, True), cam_mat('cam', (.85, 1., 1.), .01, .55, .9)); o.visible_shadow = False
    r = np.r_[np.linspace(0, 1, 8)[1:] * (R - .06)]; dk = lambda z: np.array([[c[0] + q * math.cos(a), c[1] + q * math.sin(a), z] for q in np.r_[1e-3, r] for a in th]); m, g = new_mat('gsu'); d = g.add('ShaderNodeEmission'); g.set(d, 0, (*col, 1)); g.set(d, 1, .42); tr = g.add('ShaderNodeBsdfTransparent', i_0=(.52, .90, .94, 1)); mx = g.add('ShaderNodeMixShader', i_0=.13); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(d.outputs[0], mx.inputs[2]); finish(g, mx.outputs[0]); pr = [(R - .06, .11), (R - .06, su)]; V = np.array([[c[0] + r_ * math.cos(a), c[1] + r_ * math.sin(a), h] for r_, h in pr for a in th]); w = mesh('gsu', V, grid_faces(2, n, True), m); w.visible_shadow = False; y = mesh('gy', dk(su), grid_faces(8, n, True), cam_mat('gyz', (.75, 1., 1.), .30, .9, .9)); y.visible_shadow = False; mesh('gt', dk(.10), grid_faces(8, n, True), simple_mat('gt', (.22, .52, .55), .3))
def koyu(H):
    H.m['b'] = m = cam_mat('kb', (.95, .92, .78), .55, 1., 1.0); [setattr(o.data.materials, '__x', 0) if 0 else o.data.materials.__setitem__(0, m) for o, _ in H.p[:1]]
def s_deney():
    """yavrular küçük kaşıkla göl suyu dolu kaba bırakılır"""
    W = lab(); kap((0, 0)); H = Larva('h', .78); koyu(H); H.m['h'].node_tree.nodes['EM'].inputs[1].default_value = .8; L = [H] + [Larva(f'l{i}', .70, False, H.m) for i in range(5)]; q = np.random.default_rng(5); P = np.array([(0, -.42, .06), (-.38, .1, .48), (.40, .15, .30), (-.30, .2, -.38), (.36, 0, -.52), (.02, .4, .72)]); ts = np.array([.5, .75, .95, 1.15, 1.35, 1.6, 1.85]); n = 60; th = np.linspace(0, 2 * PI, n, endpoint=False); gm = cam_mat('kasik', (.95, 1, 1.), .12, .95, 1.); prf = [(.02, -.34), (.10, -.33), (.11, .0), (.13, .9), (.26, 1.5), (.26, 3.2)]; V = np.array([[r * math.cos(a), r * math.sin(a), h] for r, h in prf for a in th]); pip = mesh('pip', V, grid_faces(len(prf), n, True), gm); pip.visible_shadow = False; iv = np.array([[r * .8 * math.cos(a), r * .8 * math.sin(a), h] for r, h in prf[:5] for a in th]); isu = mesh('isu', iv, grid_faces(5, n, True), cam_mat('isu', (.70, .95, .80), .30, .6, .9)); isu.visible_shadow = False
    def fr(t, u):
        zz = lerp(2.9, 2.15, sm(t / .55)); ps = (.12, -.10, zz); pip.location = isu.location = ps; pip.rotation_euler = isu.rotation_euler = (0, .22, 0)
        for i, l in enumerate(L):
            w = (t - ts[i]); a = np.array([.18, -.10, zz - .2 + .9 * (1 - 0)]) if w < 0 else None
            if w < 0: l.pose(t + i, .5, 4.); l.at((ps[0] + .10 + .03 * math.sin(i), ps[1], ps[2] + .35 + .15 * i), 0, -PI / 2 + .22); l.root.scale = (.62,) * 3
            else: k = 1 - math.exp(-w * 1.9); p = np.array([.05, -.10, 1.80]) * (1 - k) + (np.array([0, 0, .92]) + P[i]) * k; l.pose(t + i * .3, 1., 4.); l.at(p, lerp(0, (0, PI) [i % 2] + .35 * math.sin(i * 2.), k), lerp(-1.3, .1, k)); l.root.scale = (lerp(.62, 1, min(1, k * 1.5)),) * 3
        c = (lerp(-.5, .15, u), lerp(-5.6, -4.7, sm(u)), lerp(2.1, 1.75, u)); camera(c, (.0, 0, lerp(1.55, 1.2, sm(u))), 36)
    return fr
def s_yasa():
    """aynı kap: yavruların hareketi yavaşlayıp durur, ışık azalır"""
    W = lab(); kap((0, 0)); H = Larva('h', .78); koyu(H); L = [H] + [Larva(f'l{i}', .70, False, H.m) for i in range(5)]; q = np.random.default_rng(5); P = np.array([(0, -.42, .06), (-.38, .1, .48), (.40, .15, .30), (-.30, .2, -.38), (.36, 0, -.52), (.02, .4, .72)]) * [1, 1, .9]; r_ = q.uniform(-1, 1, 7); em = H.m['h'].node_tree.nodes['EM'].inputs[1]; lm = [l for l in bpy.data.lights]; e0 = [l.energy for l in lm]
    def fr(t, u):
        a = max(0., 1 - t / .75); em.default_value = .6 * a; [setattr(l, 'energy', e * lerp(1, .55, sm(u))) for l, e in zip(lm, e0)]
        for i, l in enumerate(L): l.pose(min(t, .7) + i * .3, .25 + .7 * a, 3.); z = .85 + P[i, 2]; l.at((P[i, 0], P[i, 1], lerp(z, .20 + .03 * i, sm(u * .85))), (0, PI)[i % 2] + .35 * math.sin(i * 2.), .1 * a, .9 * r_[i] * sm(u))
        c = (.12, lerp(-3.9, -3.6, u), 1.15); camera(c, (.0, 0, .85), 36)
    return fr
def s_minik():
    """yavrunun derisinde henüz gelişen hücreler"""
    W = dere(4., .06, 1., 300, (5, 4.5), (.3, .9), iri=0, amp=.2, akn=120); H = Larva('h', 1.0); em = H.m['h'].node_tree.nodes['EM'].inputs[1]
    def fr(t, u): em.default_value = 1.6 + 1.5 * math.sin(t * 4.5); H.pose(t, .55, 2.2); H.at((.05, 0, 1.55 + .03 * math.sin(t * 1.5)), PI + lerp(.45, -.05, sm(u)), .05); q = sm(u); c = (lerp(.1, .02, q), lerp(-2.8, -2.3, q), 1.64); camera(c, (.09, 0, 1.53), 36); W.tick(t, c, .9)
    return fr
def s_buyu():
    """yavrular derede büyür: küçük boy sürü irileşir"""
    W = dere(1.8, .055, 1.4, 1800, (5, 4), (.05, .16), iri=7, akn=160); S = Suru(46, 1., 2.8, genc=True); q = np.random.default_rng(4); P = q.uniform(-1, 1, (46, 3)) * [1.15, .95, .48]; ph = q.uniform(0, 6.28, 46); cayir(W.Z, 700, (4, 1.6), (0, 2.6), (.4, 1.0), col=((.02, .07, .015), (.12, .32, .06)), w0=.02)
    def fr(t, u):
        k = lerp(.16, .46, sm(u))
        for i in range(46): S.set(i, t, (P[i, 0] + .08 * math.sin(t * 1.4 + ph[i]), .35 + P[i, 1], .85 + P[i, 2] + .05 * math.sin(t * 1.9 + ph[i])), PI + .35 * math.sin(t * .9 + ph[i]), .08 * math.sin(t + ph[i]), k * (.85 + .3 * math.sin(ph[i]) ** 2))
        c = (lerp(-.3, .25, u), -2.25, .98); camera(c, (0, .3, .84), 32); W.tick(t, c, 1.6)
    return fr
def s_guclen():
    """genç balıklar akıntıyla kameraya doğru iner"""
    W = dere(2.0, .06, 1.25, 1700, (6, 5), (.05, .17), c=(-1, 0), iri=0, akn=520); S = Suru(60, 1.1, 2.8, genc=True); q = np.random.default_rng(8); P = q.uniform(-1, 1, (60, 3)) * [3.2, .85, .55]; ph = q.uniform(0, 6.28, 60); mt = tas_mat('ky2')
    for i, (x, y, s) in enumerate(((-3.5, 2.2, .9), (-1.4, -2.0, .8), (-6, -2.2, 1.1), (-.2, 2.1, .7), (-7.5, 2., 1.2))): me = ico(5, i + 40, (1, .85, .7), .5); me.materials.append(mt); o = bpy.data.objects.new('ky', me); bpy.context.scene.collection.objects.link(o); o.scale = (s,) * 3; o.location = (x, y, .1)
    def fr(t, u):
        for i in range(60): x = -1.7 + P[i, 0] * .8 + 1.0 * t; S.set(i, t, (x, P[i, 1] + .35 + .1 * math.sin(x * 1.2 + ph[i]), .92 + P[i, 2] + .06 * math.sin(t * 2 + ph[i])), .14 * math.cos(x * 1.2 + ph[i]), .05 * math.sin(t * 2 + ph[i]), .62)
        c = (lerp(.9, .5, u), -2.35, 1.10); camera(c, (lerp(-.35, .1, u), .4, .92), 31); W.tick(t, c, 5.)
    return fr
def s_anne():
    """ters ışıkta tek büyük atlayış, yakın plan"""
    A = atla_set(((-.25, 2.9, -.3, 1.05, 1.),), elev=16, rot=60, st=.10, gunes=5., gcol=(1, .74, .46), gr=(-.95, .55, 0))
    def fr(t, u): A(t, .42); c = (lerp(2.9, 2.5, u), lerp(-3.3, -3.1, u), lerp(.55, .85, u)); camera(c, (lerp(.95, -.15, sm(u)), -.2, lerp(1.05, 1.70, sm(u))), 34)
    return fr
def s_ayni():
    """genç balıklar dereden gölün mavisine açılır"""
    W = gol(rays=14, k=.045, center=(0, 2)); S = Suru(80, 1.1, 2.6, genc=True); cakil(lambda x, y: W.Z(x, y), 500, (4, 1.6), (.05, .15), (0, -.6)); q = np.random.default_rng(8); P = q.uniform(-1, 1, (80, 3)) * [1.0, 1.6, .75]; ph = q.uniform(0, 6.28, 80)
    def fr(t, u):
        for i in range(80): S.set(i, t, (P[i, 0] * (1 + .35 * u) + .08 * math.sin(t * 1.6 + ph[i]), -.7 + P[i, 1] + .75 * t, -.35 + P[i, 2] + .16 * t), PI / 2 - .55 + .20 * math.sin(t * 1.3 + ph[i]), .10, .56)
        c = (lerp(-.2, .15, u), -3.4, lerp(-.75, -.15, u)); camera(c, (.05, 3, lerp(.0, .55, u)), 27); W.tick(t, c)
    return fr
def s_soru():
    """tepeden berrak dere: göç eden onlarca balık"""
    W = Set(); sky(55, 200, .09); sunlight(3.8, (.4, .3, 0), .03, (1, .96, .88)); Zb = lambda x, y: -.42 + .10 * fbm2(x + 5, y + 5, .9, 5) + 1.3 * smooth(np.abs(x - .25 * np.sin(y * .5)) + .35 * fbm2(x + 30, y + 30, .6, 4), 1.25, 1.95); a = np.linspace(-11, 11, 330); X, Y = np.meshgrid(a, a, indexing='ij'); Z = Zb(X, Y); mesh('zm', np.stack([X, Y, Z], -1).reshape(-1, 3), grid_faces(330, 330), arazi_mat(None, (.36, .31, .20), (.50, .43, .30))); cakil(Zb, 1700, (2.1, 7), (.04, .13), (0, 1), mat=tas_mat('ts', 1.6, .05)); cayir(Zb, 12000, (4, 8), (0, 1), (.10, .30), test=lambda x, y: Zb(x, y) > .14, cicek=350, w0=.012); mt, W.tv = su_mat((.05, .20, .17), (.30, .42, .32), .7, .10, (.90, .97, .92), .7); mesh('su', np.stack([X, Y, 0 * X], -1).reshape(-1, 3), grid_faces(330, 330), mt, dict(st=np.stack([-Y, X, .12 + 0 * X], -1).reshape(-1, 3), dep=np.clip(-Z, 0, 2).ravel() * .55)); S = Suru(64, 1.1, 2.6); q = np.random.default_rng(3); P = np.stack([q.uniform(-.92, .92, 64), q.uniform(-6, 5, 64), q.uniform(-.16, -.09, 64)], -1); ph = q.uniform(0, 6.28, 64)
    def fr(t, u):
        W.tv.outputs[0].default_value = t * .55
        for i in range(64): y = P[i, 1] + .38 * t; S.set(i, t, (P[i, 0] + .25 * math.sin(y * .5) + .05 * math.sin(t * 1.6 + ph[i]), y, P[i, 2]), PI / 2 + .10 * math.sin(t * 1.4 + ph[i]) - .12 * math.cos(y * .5), 0, .72)
        c = (.35, lerp(-1.5, -1.0, u), lerp(6.4, 7.4, u)); camera(c, (.05, lerp(-.1, .1, u), 0), 36)
    return fr
def s_cta():
    """göl içinde dönen büyük sürü"""
    W = gol(rays=14, k=.045, kuleler=1, center=(0, 1)); S = Suru(110, 1., 2.2); q = np.random.default_rng(3); a0 = q.uniform(0, 6.28, 110); R = q.uniform(.9, 2.1, 110); z = q.uniform(-1.3, 1.6, 110)
    def fr(t, u):
        for i in range(110): a = a0[i] + .55 * t / R[i] ** .5; r = R[i] * (1 + .06 * math.sin(t + i)); S.set(i, t, (r * math.cos(a), 1.6 + r * math.sin(a), z[i] + .07 * math.sin(t * 1.2 + i)), a + PI / 2, .04, .72, -.15)
        c = (lerp(-.5, .5, u), -3.3, lerp(-.5, .1, u)); camera(c, (0, 1.6, .15), 27); W.tick(t, c)
    return fr
def s_logo():
    """gün batımında Van Gölü ve Süphan, kamera yükselir"""
    m = manzara(5, 262, .13, 2.6, (1, .55, .28), (1.35, 0, 1.2), (.004, .035, .055), 4., .30)
    def fr(t, u): m.time = 5 + t * .8; q = sm(u); c = (lerp(20, 8, q), lerp(-20, -50, q), lerp(12, 28, q)); camera(c, (22, 440, 58), 27)
    return fr
def s_kanca():
    """açılış: kamera kayayı aşan balıkla birlikte havada gider"""
    A = atla_set(((-.42, 2.75, -.30, 1.05, 1.05), (.35, 2.5, .75, .85, .92), (-.9, 2.5, 1.35, .8, .85)), gr=(.35, .8, 0))
    for o in bpy.data.objects:
        if o.name.startswith('ky') and o.location.y < -1.2: o.hide_render = True
    def fr(t, u):
        A(t, .42); uu = (t + .42) / 2.75; f = np.array([lerp(1.75, -1.05, uu), lerp(-.30, -.205, uu), lerp(-.25, 1.62, uu) + 4.2 * uu * (1 - uu)]); q = sm(u); c = f + np.array([lerp(1.25, 1.75, q), lerp(-2.40, -1.95, q), lerp(-.10, .22, q)]); camera(tuple(c), tuple(f + np.array([.10, 0, -.04])), 34)
    return fr
def s_kanca2():
    """açılış: yumurtanın içine doğru hızlı yaklaşma"""
    F = s_yumurta()
    def fr(t, u): F(t + 1.2, .5); q = sm(u); camera((lerp(.95, .12, q), lerp(-2.0, -1.02, q), lerp(1.25, .72, q)), (0, -.12, .47), 36)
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
