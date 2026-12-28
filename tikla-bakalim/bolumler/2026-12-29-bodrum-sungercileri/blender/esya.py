# sünger, tirhandil, hava pompası, bakır külçe, Bodrum Kalesi, iskele
from insan import *
def vn3(P, sc, oc=4, seed=0):
    G = np.random.default_rng(seed).random((64, 64, 64)); out = 0; a = 1.
    for o in range(oc):
        q = P * sc + 11.3 * o + 7; i = np.floor(q).astype(int); f = q - i; f = f * f * (3 - 2 * f); g = lambda x, y, z: G[(i[:, 0] + x) % 64, (i[:, 1] + y) % 64, (i[:, 2] + z) % 64]; l = lambda a_, b_, u: a_ + (b_ - a_) * u
        out = out + a * (l(l(l(g(0, 0, 0), g(1, 0, 0), f[:, 0]), l(g(0, 1, 0), g(1, 1, 0), f[:, 0]), f[:, 1]), l(l(g(0, 0, 1), g(1, 0, 1), f[:, 0]), l(g(0, 1, 1), g(1, 1, 1), f[:, 0]), f[:, 1]), f[:, 2]) - .5); a *= .5; sc *= 2.05
    return out
_IK = {}
def ikure(sub):
    if sub not in _IK:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=1); o = bpy.context.object; v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); f = np.empty(len(o.data.polygons) * 3, np.int32); o.data.polygons.foreach_get('vertices', f); bpy.data.objects.remove(o); _IK[sub] = (v.reshape(-1, 3).astype(float), f.reshape(-1, 3))
    return _IK[sub]
def sunger_mat(temiz=0.):
    """temiz=0 canlı, koyu derili; 1 yıkanmış iskelet. dönen düğüm ile kare kare değişir"""
    m, g = new_mat('sunger'); p = g.attr('rst').outputs['Vector']; dl = g.attr('del').outputs['Fac']; k = g.add('ShaderNodeValue'); k.outputs[0].default_value = temiz; n = g.noise(p, 3.2, 5, .6); v = g.voro(p, 15., 'F1').outputs['Distance']; v2 = g.voro(p, 34., 'F1').outputs['Distance']
    kc = g.ramp(n, [(.30, (.016, .011, .009)), (.55, (.045, .030, .021)), (.75, (.105, .070, .045))]); kc = g.mix(g.math('MULTIPLY', dl, .85), kc, (.055, .030, .012, 1)); tc = g.ramp(n, [(.30, (.56, .30, .070)), (.55, (.76, .47, .135)), (.75, (.88, .62, .24))]); por = g.math('MULTIPLY', g.ramp(v2, [(.10, (1, 1, 1)), (.34, (0, 0, 0))]), .75); tc = g.mix(por, tc, (.24, .105, .020, 1)); tc = g.mix(g.math('MULTIPLY', dl, .85), tc, (.13, .050, .010, 1))
    gec = g.math('MULTIPLY_ADD', g.math('SUBTRACT', g.noise(p, 1.7, 4), .5), g.math('MULTIPLY', g.math('MULTIPLY', k.outputs[0], g.math('SUBTRACT', 1., k.outputs[0])), 6.), k.outputs[0], clamp=True); c = g.mix(gec, kc, tc); h = g.math('ADD', g.math('MULTIPLY', g.ramp(v2, [(.05, (0, 0, 0)), (.36, (1, 1, 1))]), g.math('MULTIPLY_ADD', gec, .9, .10)), g.math('MULTIPLY', g.ramp(v, [(.0, (1, 1, 1)), (.45, (0, 0, 0))]), g.math('MULTIPLY', g.math('SUBTRACT', 1., gec), .7)))
    b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', c); g.set(b, 'Roughness', g.math('MULTIPLY_ADD', gec, .38, .52)); g.set(b, 'Specular IOR Level', g.math('MULTIPLY_ADD', gec, -.35, .5)); g.set(b, 'Normal', g.bump(h, .75, .035))
    if FOG['on']: g.set(b, 'Emission Color', c); g.set(b, 'Emission Strength', g.math('MULTIPLY_ADD', caustic(g), 1., .12))
    finish(g, b.outputs[0]); m['k'] = 0; return m, k.outputs[0]
def sunger_ag(seed=0, sub=6, delik=34, yas=.82):
    """yuvarlak gövde + büyük ağızlar (osculum); taban düz"""
    V, F = ikure(sub); q = np.random.default_rng(seed); N_ = V / np.linalg.norm(V, axis=1)[:, None]; r = 1 + .30 * vn3(N_, 1.25, 2, seed) + .13 * vn3(N_, 5.5, 3, seed + 1); D = q.normal(0, 1, (delik, 3)); D[:, 2] = np.abs(D[:, 2]) * .9 + .02; D /= np.linalg.norm(D, axis=1)[:, None]; w = q.uniform(.045, .105, delik); d = np.arccos(np.clip(N_ @ D.T, -1, 1)) / w[None]; cuk = np.exp(-(d / .85) ** 4); kenar = np.exp(-((d - 1.35) / .45) ** 2); dl = cuk.max(1); r = r - .30 * dl * (w[None] * cuk).sum(1) / .08 * .9 + .035 * kenar.max(1); P = N_ * r[:, None] * [1, 1, yas]; P[:, 2] = np.where(P[:, 2] < -.42, -.42 + (P[:, 2] + .42) * .35, P[:, 2]); return P, F, dl, D
def sunger(seed, mat, R=.15, loc=(0, 0, 0), rz=0., sub=6, par=None):
    P, F, dl, D = sunger_ag(seed, sub); o = mesh('sng', P * R, F, mat, dict(rst=P, **{'del': dl}), parent=par); o.location = loc; o.rotation_euler = (0, 0, rz); o['r'] = R; return o, D
def kopya(o, loc, rot=(0, 0, 0), s=1., par=None): c = bpy.data.objects.new('kop', o.data); bpy.context.scene.collection.objects.link(c); c.location = loc; c.rotation_euler = rot; c.scale = (s,) * 3; c.parent = par; return c
def ahsap(name, c, boya=None, sik=9., asin=.35):
    """boyalı ya da çıplak tahta; kaplama çizgileri z (gövde) ya da y (güverte)"""
    m, g = new_mat(name); p = g.add('ShaderNodeTexCoord').outputs['Object']; mp = g.add('ShaderNodeMapping'); g.set(mp, 'Vector', p); mp.inputs['Scale'].default_value = (.5, 6, 6); n = g.noise(mp.outputs[0], 2.6, 6, .65, .4); s = g.add('ShaderNodeSeparateXYZ', i_0=p).outputs[2 if boya else 1]; pl = g.math('ABSOLUTE', g.math('SUBTRACT', g.math('FRACT', g.math('MULTIPLY', s, sik)), .5)); cz = g.ramp(pl, [(.44, (0, 0, 0)), (.49, (1, 1, 1))]); k = g.mix(n, (*[v * .55 for v in c], 1), (*[min(1, v * 1.25) for v in c], 1))
    if boya: a = g.math('MULTIPLY', g.ramp(g.noise(p, 3.1, 6, .7), [(.56, (0, 0, 0)), (.66, (1, 1, 1))]), asin); k = g.mix(a, (*boya, 1), k)
    k = g.mix(g.math('MULTIPLY', cz, .7), k, (.02, .014, .010, 1)); finish(g, pbr(g, k, .62 if not boya else .45, g.bump(g.math('ADD', g.math('MULTIPLY', n, .3), g.math('MULTIPLY', cz, -1.)), .4, .012), .35)); return m
class Tirhandil:
    """iki ucu sivri ahşap süngerci teknesi. boy 9 m, x ileri, su hattı z=0"""
    def __init__(s, boya=(.80, .80, .76), serit=(.03, .16, .34), L=9., direk=True, arma=True):
        s.r = bpy.data.objects.new('tekne', None); bpy.context.scene.collection.objects.link(s.r); n, m = 90, 40; u = np.linspace(-1, 1, n); v = np.linspace(0, 1, m); s.gen = lambda x: 1.45 * np.clip(1 - np.abs(x) ** 2.3, 0, 1) ** .72; s.kup = lambda x: .72 + .58 * np.abs(x) ** 2.4; U, W = np.meshgrid(u, v, indexing='ij'); B = s.gen(U); H = s.kup(U); Z0 = -.72 + .42 * np.abs(U) ** 3; Zz = Z0 + (H - Z0) * W; Yy = B * np.sin(np.clip(W * 1.08, 0, 1) * PI / 2) ** .62; X = U * L / 2 * (1 + .035 * W * np.abs(U))
        def yuz(k, d=0.): return np.stack([X, k * np.maximum(Yy - d, .012), Zz], -1).reshape(-1, 3)
        gm = ahsap('govde', (.20, .10, .045), boya, 5.5); F = grid_faces(n, m); ic = ahsap('ic', (.30, .17, .08), None)
        for k in (1, -1): mesh('gov', yuz(k), F if k > 0 else F[:, ::-1], gm, parent=s.r); mesh('icy', yuz(k, .06), F if k < 0 else F[:, ::-1], ic, parent=s.r)
        for z_, r_, c in ((0., .055, (.16, .075, .030)), (-.24, .030, serit)): P = []; [P.append(tup(np.stack([u * L / 2 * (1 + .035 * np.abs(u)), k * (s.gen(u) * 1.0 + .015), s.kup(u) + z_ * .8], -1), np.full(n, r_), np.full(n, r_ * (1. if z_ == 0 else 2.2)), (0, 0, 1) if z_ else (0, 1, 0), 80, 10)) for k in (1, -1)]; mesh('kup', *toplu(P), ahsap('kup' + str(z_), c, None) if z_ == 0 else simple_mat('ser', c, .5, caus=False), parent=s.r)
        dz = .30; s.dz = dz; q = np.linspace(-.93, .93, 60); w = np.linspace(-1, 1, 12); Q, Wv = np.meshgrid(q, w, indexing='ij'); mesh('guv', np.stack([Q * L / 2, Wv * (s.gen(Q) * .955), np.full_like(Q, dz) + .10 * np.abs(Q) ** 3], -1).reshape(-1, 3), grid_faces(60, 12)[:, ::-1], ahsap('guv', (.42, .27, .14), None, 7.), parent=s.r); km = ahsap('kemik', (.17, .08, .035), None)
        for k in (1, -1): V, F = tup([(k * L * .478, 0, -.45), (k * L * .512, 0, .5), (k * L * .530, 0, 1.62)], [.055, .06, .05], [.10, .09, .07], (0, 1, 0), 20, 12); mesh('bodos', V, F, km, parent=s.r)
        if direk:
            P = [tup([(.7, 0, 0), (.7, 0, 3), (.72, 0, 6.2)], [.085, .075, .045], None, (0, 1, 0), 20, 12)]; mesh('direk', *toplu(P), km, parent=s.r); a, b = V3(-2.6, .10, 2.5), V3(3.0, .10, 5.0); mesh('seren', *tup([a, (a + b) / 2, b], [.045, .06, .03], None, (0, 1, 0), 16, 10), km, parent=s.r); mesh('yelken', *tup([lerp(a, b, t_) + V3(0, 0, -.09) for t_ in np.linspace(.03, .95, 14)], [.07 + .05 * math.sin(i * 1.7) ** 2 for i in range(14)], None, (0, 1, 0), 60, 14, .10, 12), kumas_mat('yelken', (.72, .66, .54)), parent=s.r)
            hl = simple_mat('halat', (.22, .16, .09), .9, caus=False); arma and mesh('arma', *toplu([cubuk((.72, 0, 6.1), (k * 4.55, 0, 1.45), .012) for k in (1, -1)] + [cubuk((.72, 0, 5.9), (.2, k * 1.40, .72), .012) for k in (1, -1)]), hl, parent=s.r)
    def yuz(s, t, a=1., yaw=0., loc=(0, 0)): s.r.location = (loc[0], loc[1], .05 * a * math.sin(t * 1.4)); s.r.rotation_euler = (.045 * a * math.sin(t * 1.1 + .5), .022 * a * math.sin(t * 1.5), yaw); bpy.context.view_layer.update(); M = np.array(s.r.matrix_world); return M[:3, 3], M[:3, :3]
class Pompa:
    """iki volanlı, elle çevrilen hava pompası: ahşap sandık + dökme çarklar + krank kolu"""
    def __init__(s, par=None, loc=(0, 0, 0), rz=0.):
        s.r = bpy.data.objects.new('pompa', None); bpy.context.scene.collection.objects.link(s.r); s.r.parent = par; s.r.location = loc; s.r.rotation_euler = (0, 0, rz); w = ahsap('sandik', (.30, .13, .05), None, 4.); pir = metal_mat('ppir', (.78, .50, .17), .28, .1); dem = metal_mat('dem', (.030, .055, .050), .45, 0., .5)
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = (.62, .50, .78); o.location = (0, 0, .39); o.parent = s.r; md = o.modifiers.new('b', 'BEVEL'); md.width = .02; o.data.materials.append(w); V, F = toplu([cubuk((-.32, k * .255, z), (.32, k * .255, z), .018) for k in (1, -1) for z in (.10, .70)] + [cubuk((k * .315, -.26, z), (k * .315, .26, z), .018) for k in (1, -1) for z in (.10, .70)] + [cubuk((.32, 0, .22), (.42, 0, .22), .03, 6, 14), simit(.075, .012, (.325, 0, .50), (1, 0, 0))]); mesh('prc', V, F, pir, parent=s.r)
        s.c = bpy.data.objects.new('cark', None); bpy.context.scene.collection.objects.link(s.c); s.c.parent = s.r; s.c.location = (0, 0, .92); P = [cubuk((0, -.46, 0), (0, .46, 0), .022, 6, 12)]
        for k in (1, -1): P.append(simit(.36, .026, (0, k * .33, 0), (0, 1, 0), 48)); P += [cubuk((0, k * .33, 0), (.36 * math.cos(a), k * .33, .36 * math.sin(a)), .016) for a in np.linspace(0, 2 * PI, 6, endpoint=False)]
        mesh('volan', *toplu(P), dem, parent=s.c); P = []; s.kol = {}
        for k in (1, -1): P += [cubuk((0, k * .46, 0), (k * .24, k * .46, 0), .018), cubuk((k * .24, k * .46, 0), (k * .24, k * .72, 0), .020, 5, 10)]; s.kol[k] = V3(k * .24, k * .61, 0)
        mesh('krank', *toplu(P), pir, parent=s.c); mesh('ayak', *toplu([cubuk((.0, k * .22, .75), (0, k * .22, .93), .035, 5, 10) for k in (1, -1)]), dem, parent=s.r)
    def cevir(s, a): s.c.rotation_euler = (0, a, 0); bpy.context.view_layer.update(); M = np.array(s.c.matrix_world); return {k: M[:3, :3] @ v + M[:3, 3] for k, v in s.kol.items()}
def kulce_ag(sub=5):
    """öküz derisi biçimli bakır külçe: 60 x 45 cm, 4 sap (kazı raporu ölçüsü)"""
    n = 90; th = np.linspace(0, 2 * PI, 160, endpoint=False); c, s_ = np.cos(th), np.sin(th); e = .32; X = np.sign(c) * np.abs(c) ** e; Y = np.sign(s_) * np.abs(s_) ** e; k = np.abs(X * Y) ** 3.0; px = .235 * X * (1 - .13 * (1 - np.abs(X) ** 2 * 0) * (1 - np.abs(Y) ** 3) * 1.) + .075 * X * k; py = .160 * Y * (1 - .20 * (1 - np.abs(X) ** 2.2)) + .070 * Y * k; R = np.stack([px, py], -1); K = [(.02, .018), (.55, .019), (.88, .021), (.965, .025), (.99, .021), (1., .010), (1., -.012), (.985, -.021), (.95, -.023), (.55, -.022), (.02, -.022)]; V = np.concatenate([np.c_[R * a, np.full(160, z)] for a, z in K]); F = grid_faces(len(K), 160, True)[:, ::-1]; V += .007 * np.stack([vn3(V * 16, 1., 3, 2 + j) for j in range(3)], -1); return V, F
def kulce_mat(temiz=0.):
    m, g = new_mat('kulce'); p = g.add('ShaderNodeTexCoord').outputs['Object']; r = g.add('ShaderNodeObjectInfo').outputs['Random']; n = g.noise(p, 9., 6, .7); c = g.ramp(n, [(.30, (.040, .115, .085)), (.48, (.085, .27, .20)), (.60, (.22, .40, .29)), (.74, (.42, .40, .30))]); bk = g.ramp(g.noise(p, 5., 5, .7), [(.56 - .3 * temiz, (0, 0, 0)), (.66 - .2 * temiz, (1, 1, 1))]); c = g.mix(g.math('MULTIPLY', bk, .85), c, (.42, .13, .045, 1)); c = g.mix(g.math('MULTIPLY', r, .35), c, (.16, .15, .10, 1)); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', c); g.set(b, 'Metallic', g.math('MULTIPLY', bk, .55)); g.set(b, 'Roughness', g.math('MULTIPLY_ADD', bk, -.35, .85)); g.set(b, 'Normal', g.bump(g.math('ADD', g.math('MULTIPLY', n, 1.4), g.math('ADD', g.math('MULTIPLY', g.noise(p, 45., 4), .7), g.math('MULTIPLY', g.voro(p, 38., 'F1').outputs['Distance'], .8))), .9, .016))
    if FOG['on']: g.set(b, 'Emission Color', c); g.set(b, 'Emission Strength', g.math('MULTIPLY_ADD', caustic(g), 1., .16))
    finish(g, b.outputs[0]); return m
def kulce_yigin(z=0., c=(0, 0), n=26, seed=4, mat=None):
    """üst üste kaymış külçeler + yuvarlak küçük külçeler + çömlek"""
    q = np.random.default_rng(seed); mt = mat or kulce_mat(); V, F = kulce_ag(); o0 = mesh('kul', V, F, mt); o0.location = (0, 0, -90); O = []
    for i in range(n):
        s_ = i % 4; k = i // 4; x = c[0] + (-.72 + .48 * s_) + q.normal(0, .05); y = c[1] + (.40 if k % 2 else -.02) + q.normal(0, .06) + .06 * k; O.append(kopya(o0, (x, y, z + .035 + .052 * k + q.uniform(0, .01)), (q.normal(0, .09) + .10, q.normal(0, .09), q.normal(0, .25) + (PI / 2 if s_ % 2 else 0)), q.uniform(.94, 1.05)))
    V, F = top((0, 0, 0), (.10, .10, .028), None, 14, 28); b0 = mesh('bun', V, F, mt); b0.location = (0, 0, -90)
    for i in range(12): a = q.uniform(0, 6.28); r = q.uniform(1.05, 1.55); kopya(b0, (c[0] + r * math.cos(a) * 1.1, c[1] + .2 + r * math.sin(a) * .8, z + .03), (q.normal(0, .2), q.normal(0, .2), a), q.uniform(.85, 1.1))
    m = kumas_mat('comlek', (.36, .17, .085), .85, .6); pr = egri([(.004, -.20), (.07, -.19), (.15, -.08), (.165, .03), (.12, .13), (.058, .175), (.052, .21), (.075, .235)], 40)
    for x, y, a, b in ((1.05, .95, 1.35, .4), (-1.35, .15, 1.2, 2.2), (.2, 1.35, .3, 1.)): V, F = don_yuz(pr, 36); o = mesh('com', V, F, m); o.location = (c[0] + x, c[1] + y, z + .13); o.rotation_euler = (a, .2, b)
    return O
# ---- Bodrum Kalesi: OSM planından sadeleştirilmiş çevre (metre, x doğu, y kuzey), kule yerleri plandan, yükseklikler temsili (Fransız Kulesi en yüksek)
SUR = [(-62, 28), (-50, 62), (-8, 78), (42, 70), (62, 46), (50, 8), (44, -44), (28, -56), (-14, -44), (-60, -34)]
KULE = [(6, 6, 12, 12, 47, 'fransiz'), (22, 26, 10, 10, 41, 'italyan'), (34, 46, 11, 12, 31, 'alman'), (34, -46, 17, 13, 30, 'ingiliz'), (-14, 48, 12, 11, 30, 'yilanli')]
def tas_duvar(sc=.75):
    m, g = new_mat('kale'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; nr = g.add('ShaderNodeNewGeometry').outputs['Normal']; mp = g.add('ShaderNodeMapping'); g.set(mp, 'Vector', p); mp.inputs['Scale'].default_value = (1, 1, 1.9); v = g.voro(mp.outputs[0], sc, 'F1'); e = g.voro(mp.outputs[0], sc); n = g.noise(p, .10, 5, .6); c = g.mix(g.add('ShaderNodeSeparateColor', i_0=v.outputs['Color']).outputs[0], (.44, .345, .225, 1), (.62, .52, .37, 1)); c = g.mix(g.ramp(n, [(.35, (0, 0, 0)), (.7, (.55, .55, .55))]), c, (.30, .25, .18, 1)); c = g.mix(g.ramp(e.outputs[0], [(.02, (.7, .7, .7)), (.09, (0, 0, 0))]), c, (.23, .19, .14, 1)); finish(g, pbr(g, c, .92, g.bump(e.outputs[0], .5, .12), .15)); return m
def kutu(x, y, w, d, z0, z1, a=0.):
    q = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]]) * [w / 2, d / 2]; ca, sa = math.cos(a), math.sin(a); q = np.c_[q[:, 0] * ca - q[:, 1] * sa + x, q[:, 0] * sa + q[:, 1] * ca + y]; V = np.r_[np.c_[q, np.full(4, z0)], np.c_[q, np.full(4, z1)]]; return V, np.array([[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7], [3, 2, 1, 0]])
def dendan(a, b, z, w=1.6, h=1.7, ka=1.1):
    a, b = np.asarray(a, float), np.asarray(b, float); L = np.linalg.norm(b - a); n = max(1, int(L / 3.2)); an = math.atan2(*(b - a)[::-1]); return [kutu(*(a + (b - a) * ((i + .5) / n)), w, ka, z, z + h, an) for i in range(n)]
def kale(evler=240, yer=(0, 0), seed=5):
    """yarımada + sur + kuleler + arkada beyaz evli yamaç"""
    P = []; S = np.array(SUR, float); n = len(S)
    for i in range(n):
        a, b = S[i], S[(i + 1) % n]; L = np.linalg.norm(b - a); an = math.atan2(*(b - a)[::-1]); m_ = (a + b) / 2; zt = 17 + 3 * math.sin(i * 2.1); P.append(kutu(*m_, L + 2.4, 3., -2, zt, an)); P += dendan(a, b, zt)
        if i % 2 == 0: P.append(kutu(*a, 9, 9, -2, zt + 4, an)); [P.extend(dendan(a + np.array(p) * 4.2, a + np.array(q) * 4.2, zt + 4)) for p, q in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1)))]
    for x, y, w, d, z, ad in KULE: P.append(kutu(x, y, w, d, 0, z)); P.append(kutu(x, y, w + 1.0, d + 1.0, z - 1.2, z)); [P.extend(dendan((x + p[0] * w / 2, y + p[1] * d / 2), (x + q[0] * w / 2, y + q[1] * d / 2), z)) for p, q in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1)))]
    P.append(kutu(8, 4, 66, 74, 0, 14)); r = bpy.data.objects.new('kale', None); bpy.context.scene.collection.objects.link(r); r.location = (*yer, 0); mt = tas_duvar(); mesh('sur', *toplu(P), mt, smooth_=False, parent=r); kr = tas_duvar(); kr.name = 'delik'; dm = simple_mat('delik', (.02, .016, .012), .9, caus=False); D = []
    for x, y, w, d, z, ad in KULE:
        for k in (.45, .72): D += [kutu(x - w * .18, y - d / 2 - .02, .9, .12, z * k, z * k + 2.0), kutu(x + w * .20, y - d / 2 - .02, .9, .12, z * k, z * k + 2.0), kutu(x - w / 2 - .02, y, .12, .9, z * k, z * k + 2.0)]
    mesh('mazgal', *toplu(D), dm, smooth_=False, parent=r)
    # kayalık etek + yamaç
    g_ = 170; xs = np.linspace(-620, 620, 230); ys = np.linspace(-90, 760, g_); X, Y = np.meshgrid(xs, ys, indexing='ij'); an = np.arctan2(Y - 8, X); Rk = 84 + 9 * np.sin(an * 3 + 1) + 14 * fbm2(X, Y, .03, 3); d = np.hypot(X * 1.05, Y - 8); ada = np.clip((Rk - d) / 14, -1, 1) * 7; kiy = 118 - .00045 * X ** 2 * 0 + 26 * np.cos(X / 105.) * np.exp(-(np.abs(X) - 0) ** 2 / 9e4) * -1 + 20; kara = np.clip((Y - kiy) / 30, -1, 40); tepe = 6 * np.clip(kara, -1, 1) + 75 * smooth(Y, 250, 760) * (1 + .7 * fbm2(X, Y, .004, 4)) ; bag = np.where((np.abs(X - 5) < 48) & (Y > 0) & (Y < 200), 5., -9.); Z = np.maximum.reduce([ada, tepe, bag]) + 1.6 * fbm2(X, Y, .05, 4); m, g = new_mat('yamac'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; c = g.ramp(g.noise(p, .035, 6, .65), [(.36, (.10, .115, .050)), (.50, (.21, .185, .100)), (.66, (.36, .30, .19))]); finish(g, pbr(g, c, .95, g.bump(g.noise(p, .3, 5), .6, .8), .1)); mesh('yamac', np.stack([X, Y, Z], -1).reshape(-1, 3), grid_faces(230, g_)[:, ::-1] if False else grid_faces(230, g_), m, parent=r)
    q = np.random.default_rng(seed); E = []; T = []; zi = lambda x, y: Z[min(229, max(0, int((x + 620) / 1240 * 229)))][min(g_ - 1, max(0, int((y + 90) / 850 * (g_ - 1))))]
    for _ in range(evler): x = q.uniform(-560, 560); y = 165 + 330 * q.random() ** 1.4; z = zi(x, y); w, d_ = q.uniform(9, 16), q.uniform(8, 13); hh = q.choice([5., 6., 7.]); a = q.normal(0, .15); E.append(kutu(x, y, w, d_, z - 4, z + hh, a)); T += [kutu(x + s_ * w * .24, y - d_ / 2 - .05, 1.5, .15, z + hh * .45, z + hh * .45 + 1.9, 0) for s_ in (-1, 1)] if abs(a) < .1 else []
    if evler: mesh('evler', *toplu(E), simple_mat('badana', (.86, .85, .81), .85, caus=False), smooth_=False, parent=r); mesh('pencere', *toplu(T), simple_mat('mavi', (.04, .12, .24), .5, caus=False), smooth_=False, parent=r)
    return r
