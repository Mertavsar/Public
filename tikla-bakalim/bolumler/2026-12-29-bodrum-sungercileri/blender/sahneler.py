# kullanım: sahneler.py <sahne,sahne|hepsi> [orta | 0..1 | tam] [genişlik] ; tam: out/g_%05d.jpg (24 fps, küresel kare no)
from esya import *
from el import El, EK as EK_
from mathutils import Matrix
FPS = 24; CUT = json.load(open(os.environ.get('CUTF', 'cut.json')))
A3 = np.array
def derin(surf=9., k=.055, bright=1., grass=False, rays=14, fish=0, zemin=0., n_s=0, tas_=0, up=(.085, .43, .56), mid=(.008, .135, .235), dn=(.001, .022, .055), seed=2, bos=1.2):
    """Ege dibi: açık kum + kaya + koyu canlı süngerler"""
    FOG.update(up=up, mid=mid, dn=dn); E = underwater(zemin, surf, fish=fish, grass=grass, rays=rays, k=k, bright=bright); z = lambda x, y: float(E['Z'](A3([float(x)]), A3([float(y)]))[0]); E['z'] = z; E['mat'], E['k'] = sunger_mat(0.); q = np.random.default_rng(seed); src = [sunger(s, E['mat'], .15, (0, 0, -90), sub=5)[0] for s in (3, 8, 21)]; E['src'] = src
    for i in range(n_s):
        a = q.uniform(0, 6.28); r = bos + 5.5 * q.random() ** .8; x, y = r * math.cos(a), r * math.sin(a); s = q.uniform(.7, 1.7); kopya(src[i % 3], (x, y, z(x, y) + .06 * s), (q.normal(0, .15), q.normal(0, .15), a * 3), s)
    return E
def adim(D, yaw, O, z, v_on=1., egim=.16, sal=0.):
    """yürüyüş: D kat edilen yol; dönen P, R, ayak hedefleri"""
    d = V3(math.cos(yaw), math.sin(yaw), 0); n = V3(-d[1], d[0], 0); S_ = .95; ay = []; ft = []
    for i, k in ((0, 1), (1, -1)):
        p = D / S_ + .5 * i; n_ = math.floor(p); f = p - n_; g = sm((f - .60) / .40); L = S_ * (n_ + .30 - .5 * i + g); lift = math.sin(PI * min(1, max(0, (f - .6) / .4))); q = O + d * L + n * k * .13; q[2] = z(q[0], q[1]) + .118 + .17 * lift; ay.append((q, rotm(yaw, .55 * lift * (1 if f < .8 else -.3)))); ft.append((q, f))
    P = O + d * (D + .02); P[2] = z(P[0], P[1]) + .93 + .025 * math.cos(4 * PI * D / S_); return P, rotm(yaw + .05 * math.sin(2 * PI * D / S_), egim, .05 * math.sin(2 * PI * D / S_)), ay, ft
def kol_yuru(P, R, D, S_=.95):
    a = math.sin(2 * PI * D / S_); return P + R @ V3(.24 - .14 * a, .40, .08), P + R @ V3(.24 + .14 * a, -.40, .10)
class Toz:
    """ayak basınca kalkan kum"""
    def __init__(s, n=110, seed=1, r=(.015, .05)):
        q = s.q = np.random.default_rng(seed); s.V0, F0 = top((0, 0, 0), (1, 1, .7), None, 6, 8); s.n = n; s.d = q.normal(0, 1, (n, 3)) * [1, 1, .35]; s.r = q.uniform(*r, n); m, g = new_mat('toz'); e = g.add('ShaderNodeEmission'); g.set(e, 0, (.40, .47, .40, 1)); mx = g.add('ShaderNodeMixShader'); s.al = g.add('ShaderNodeValue'); g.set(mx, 0, g.math('MULTIPLY', g.math('POWER', g.math('SUBTRACT', 1., g.add('ShaderNodeLayerWeight', i_0=.5).outputs['Facing']), 1.5), s.al.outputs[0])); g.l.new(g.add('ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); finish(g, mx.outputs[0]); s.o = mesh('toz', np.zeros((n * len(s.V0), 3)), (F0[None] + np.arange(n)[:, None, None] * len(s.V0)).reshape(-1, 4), m); s.o.visible_shadow = False
    def set(s, w, c):
        s.o.hide_render = True; return  # kapalı: saydam küreler kum gibi durmadı
        if w <= 0: setco(s.o, np.zeros((s.n * len(s.V0), 3)) - 90); return
        y = 1 - math.exp(-w * 2.6); P = np.asarray(c) + s.d * [.42 * y + .06, .42 * y + .06, .35 * y] + [0, 0, .05 + .06 * w]; setco(s.o, (P[:, None] + s.V0[None] * (s.r * (1 + 2.2 * y))[:, None, None]).reshape(-1, 3)); s.al.outputs[0].default_value = .15 * math.exp(-w * .9)
class Ag:
    """ip örgü torba + içinde süngerler"""
    def __init__(s, src, R=.17, n=5, mat=None):
        s.r = bpy.data.objects.new('ag', None); bpy.context.scene.collection.objects.link(s.r); m = simple_mat('agip', (.52, .44, .28), .9, caus=False); P = []; N = 14; H = np.linspace(0, 1, 26); w = lambda h: R * (.12 + 1.02 * np.sin(PI * np.clip(h, 0, 1) ** .72) ** .75)
        for sg in (1, -1):
            for i in range(N): a = i / N * 2 * PI + sg * H * 2.0; P.append(tup(np.stack([w(H) * np.cos(a), w(H) * np.sin(a), -H * R * 2.6], -1), [.0032] * 26, None, (.3, .9, .1), 40, 5))
        P.append(simit(R * .30, .007, (0, 0, 0), (0, 0, 1), 24, 8)); mesh('ag', *toplu(P), m, parent=s.r); q = np.random.default_rng(3)
        for i in range(n): a = i * 2.4; kopya(src[i % len(src)], (R * .42 * math.cos(a), R * .42 * math.sin(a), -R * (1.15 + .25 * (i % 3))), tuple(q.uniform(0, 6, 3)), R / .15 * .50, s.r)
    def at(s, p, rot=(0, 0, 0)): s.r.location = tuple(p); s.r.rotation_euler = rot
def hortum(ip, a, b, sark=.6, yan=(0, 0, 0)): a, b = np.asarray(a, float), np.asarray(b, float); m = np.linspace(0, 1, 9)[:, None]; P = a + (b - a) * m; P[:, 2] -= 0; P += np.asarray(yan) * np.sin(PI * m) ; P[1:4, 2] += sark * np.array([.25, .3, .15]); ip.set(P)
def el_yer(e, bil, f, p, S, par=None):
    """bilek konumu, parmak yönü f, avuç yönü p, ölçek S (1 = gerçek el, metre)"""
    a = V3(0, 0, -1); n = np.array(e.palm()); n = n - a * n.dot(a); n /= np.linalg.norm(n); L = np.stack([a, n, np.cross(a, n)], 1); f = np.asarray(f, float); f = f / np.linalg.norm(f); p = np.asarray(p, float); p = p - f * p.dot(f); p /= np.linalg.norm(p); M = np.stack([f, p, np.cross(f, p)], 1) @ L.T
    e.root.matrix_basis = Matrix(np.r_[np.c_[M * EK_ * .08 * S, np.asarray(bil, float)], [[0, 0, 0, 1]]].tolist())
def cimen_ac(E, r=2.0):
    xy, H, *_ = E['gr']; H[(np.hypot(xy[:, 0], xy[:, 1]) < r) | ((xy[:, 1] < .4) & (np.abs(xy[:, 0]) < 3))] = 0
KOYU = dict(boya=(.055, .085, .10), serit=(.03, .05, .07))
def s_h1():
    """dalgıç yukarıdan iniyor, dibe basıyor, süngere uzanıyor"""
    E = derin(9., .060, 1., n_s=22, fish=9, bos=2.0, tas_=1); z = E['z']; s = Skaf(); ip = Ip(.017); K = Kabar(150, (.010, .042), .95, .06, omur=2.6); K2 = Kabar(90, (.012, .05), .8, .30, seed=9, patla=True); tz = Toz(55); g0 = z(0, 0); kopya(E['src'][0], (.66, -.36, z(.66, -.36) + .09), (0, 0, 1), 1.35); kopya(E['src'][1], (1.55, .30, z(1.55, .3) + .08), (0, 0, 2), 1.5); yaw = -.50; R0 = lambda e: rotm(yaw, e)
    def fr(t, u):
        w = min(1, t / 1.05); h = 1.55 * (1 - w) ** 1.25; c_ = sm((t - .95) / .5) * (1 - sm((t - 1.35) / .6)); uz = sm((t - 1.7) / 1.0); P = V3(0, 0, g0 + .93 + h - .22 * c_ - .36 * uz); R = R0(.10 + .28 * c_ + .72 * uz); a = 1 - w; f = R[:, 0]; y = R[:, 1]
        ay = [(V3(0, 0, 0) + rotm(yaw) @ V3(.10 * k + .06 * a * math.sin(t * 5 + k), .15 * k, 0) + V3(0, 0, g0 + .12 + h * (1 if True else 0)), rotm(yaw, .30 * a)) for k in (1, -1)]; eL = P + R @ V3(.22, .52 + .10 * a, .35 + .30 * a + .05 * math.sin(t * 4)); eR = lerp(P + R @ V3(.25, -.52, .30 + .32 * a), V3(.60, -.52, z(.66, -.36) + .22), uz); eL = lerp(eL, V3(.72, -.16, z(.66, -.36) + .24), uz); s.poz(P, R, eL, eR, ay[0], ay[1], bas=.25 * uz - .1 * a, dR=(.6, .5, -.5) if uz > .5 else None, dL=(-.1, -.8, -.5) if uz > .5 else None); hortum(ip, s.hort, (-.9, 1.2, 8.8), .5, (-.4, .3, 0)); vf = lambda x: A3(s.vana) + [0, 0, 1.55 * max(0, (1 - min(1, max(0, x) / 1.05))) ** 1.25 - h]; K.set(t, vf); K2.set(t + .35, lambda x: V3(0, 0, g0 + 2.6)); tz.set(t - .98, (0, 0, g0))
        c = (lerp(2.35, 1.95, sm(u)), lerp(-1.75, -1.50, sm(u)), g0 + lerp(.75, 1.0, sm(u))); camera(c, (.20, -.08, g0 + lerp(1.95, .66, sm(t / 1.5))), 31); uw_tick(E, t, c, (1., 3.5, 2.2), .4)
    return fr
def s_h2():
    """başlıktan ayakkabıya inen yakın plan, yürürken"""
    E = derin(9., .055, 1.1, n_s=18, bos=2.4); z = E['z']; s = Skaf(); ip = Ip(.017); K = Kabar(90, (.008, .03), .9, .05, omur=2.); tz = Toz(45, r=(.015, .05)); O = V3(-.6, 0, 0); yaw = -.15; v = .42
    def fr(t, u):
        D = v * t; P, R, ay, ft = adim(D, yaw, O, z); eL, eR = kol_yuru(P, R, D); s.poz(P, R, eL, eR, ay[0], ay[1]); hortum(ip, s.hort, P + V3(-1.2, .8, 8), .4, (-.3, .2, 0)); K.set(t, lambda x: A3(s.vana) - V3(math.cos(yaw), math.sin(yaw), 0) * v * (t - x)); q, f = max(ft, key=lambda e: (e[1] < .6) * (1 - e[1])); tz.set(f * .95 / v, q - [0, 0, .1]); e = sm((u - .30) / .38); hz = lerp(P[2] + .66, z(P[0], P[1]) + .26, e); c = (P[0] + lerp(1.05, 1.15, e), P[1] - lerp(1.00, 1.25, e), hz + lerp(.05, .22, e)); camera(c, (P[0] + .04, P[1], hz), 34); uw_tick(E, t, c)
    return fr
def mermer():
    m, g = new_mat('mermer'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; n = g.noise(p, 1.4, 7, .62, 1.6); c = g.ramp(n, [(.42, (.80, .78, .74)), (.50, (.46, .46, .46)), (.54, (.82, .80, .76))]); finish(g, pbr(g, c, .16, None, .5, caus=False)); return m
def s_hayvan():
    """mermer üstünde ıslak, sabunlu doğal sünger ve sıkan el"""
    sky(35, 150, .10); FOG['on'] = False; bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value *= .8; sunlight(3.2, (.75, -.35, 0), .06, (1, .90, .76)); bpy.ops.mesh.primitive_plane_add(size=14); bpy.context.object.data.materials.append(mermer()); w = kutu(0, 2.6, 12, .4, 0, 5); mesh('duvar', *w, mermer(), smooth_=False); m, k = sunger_mat(1.); o, D = sunger(21, m, .30, (0, 0, .165), 2.2); o2, _ = sunger(8, m, .17, (.62, .55, .09), 1., 5); e = El('right'); e.root.rotation_mode = 'ZYX'; q = np.random.default_rng(4); V0, F0 = top((0, 0, 0), (1, 1, .85), None, 8, 12); n = 420; a = q.uniform(0, 6.28, n); r = .27 + .22 * q.random(n) ** 1.6; Pk = np.c_[r * np.cos(a), r * np.sin(a) * .95, np.zeros(n)]; rk = q.uniform(.008, .040, n) * (1.25 - r); mk, g = new_mat('kopuk'); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', (.93, .95, .97, 1)); g.set(b, 'Roughness', .12); g.set(b, 'Subsurface Weight', .3); g.set(b, 'Subsurface Radius', (.02, .02, .02)); finish(g, b.outputs[0]); ko = mesh('kopuk', np.zeros((n * len(V0), 3)), (F0[None] + np.arange(n)[:, None, None] * len(V0)).reshape(-1, 4), mk); dg = q.uniform(.1, 1.6, n); SC = 1.55 * .125 / .125
    def fr(t, u):
        s_ = .5 - .5 * math.cos(max(0, t - .35) * 3.3); s_ *= sm((t - .3) / .3); o.scale = (1 + .10 * s_, 1 + .10 * s_, 1 - .30 * s_); o.location[2] = .165 - .045 * s_; h = .165 + .30 * .84 * (1 - .30 * s_); gir = 1 - sm(t / .45); e.pose(t, .42 + .22 * s_, .8, .03); e.at((.16, .30 + .8 * gir, h + .10 + .5 * gir), (0, 0, 0)); el_yer(e, (.33 + .3 * gir, .16 + .5 * gir, h + .10 + .5 * gir), (-.86, -.46, -.20), (0, 0, -1), 2.5); x = np.clip((t - dg * .8) * 2.2, 0, 1); setco(ko, (Pk[:, None] + V0[None] * (rk * x * (1 + .06 * np.sin(t * 5 + a)))[:, None, None] + (rk * x * .7)[:, None, None] * [0, 0, 1]).reshape(-1, 3)); c = (lerp(-.55, -.25, u), lerp(-1.42, -1.22, u), lerp(.88, .74, u)); camera(c, (.05, .03, .20), 33)
    return fr
def canli_set(R=.34, seed=3, sub=6, **kw):
    E = derin(6., .06, 1.12, grass=True, n_s=9, bos=1.6, **kw); z0 = E['z'](0, 0); m, kk = sunger_mat(0.); o, D = sunger(seed, m, R, (0, 0, z0 + R * .42), 0., sub); E['o'] = o; E['D'] = D; E['c'] = V3(0, 0, z0 + R * .42); cimen_ac(E); return E
def s_bitki():
    """canlı sünger: koyu, yumru; kamera etrafında döner"""
    E = canli_set(fish=12); c0 = E['c']
    def fr(t, u): a = lerp(-2.05, -1.15, sm(u)); r = lerp(1.75, 1.25, u); c = (r * math.cos(a), r * math.sin(a), c0[2] + lerp(.55, .38, u)); E['o'].scale = (1 + .012 * math.sin(t * 2.4),) * 3; camera(c, tuple(c0 + [0, 0, .04]), 33); uw_tick(E, t, c, (.2, 1.8, c0[2] + .75), .2)
    return fr
def s_suz():
    """yandan giren besin tanecikleri, tepedeki ağızdan çıkan su"""
    E = canli_set(R=.40); c0 = E['c']; q = np.random.default_rng(6); n = 520; V0, F0 = top((0, 0, 0), (1, 1, 1), None, 5, 7); d = q.normal(0, 1, (n, 3)); d[:, 2] = np.abs(d[:, 2]) * .45; d /= np.linalg.norm(d, axis=1)[:, None]; f = q.random(n); r = q.uniform(.0045, .0105, n); D = E['D']; up = D[np.argsort(-D[:, 2])[:5]]; j = q.integers(0, 5, n); jt = q.normal(0, 1, (n, 3)); m, g = new_mat('besin'); e = g.add('ShaderNodeEmission'); g.set(e, 0, g.mix(g.attr('c').outputs['Fac'], (1., .72, .20, 1), (.55, 1., .45, 1))); g.set(e, 1, 1.5); finish(g, e.outputs[0]); m2 = kabarcik_mat(); o = mesh('besin', np.zeros((n * len(V0), 3)), (F0[None] + np.arange(n)[:, None, None] * len(V0)).reshape(-1, 4), m, dict(c=np.repeat(q.random(n), len(V0)))); o.visible_shadow = False; o2 = mesh('cikan', np.zeros((n * len(V0), 3)), (F0[None] + np.arange(n)[:, None, None] * len(V0)).reshape(-1, 4), m2); o2.visible_shadow = False
    def fr(t, u):
        x = (t * .55 + f) % 1; R = .40 * (2.3 - 1.42 * x ** 1.3); P = c0 + d * R[:, None] * [1, 1, .85] + .02 * np.sin(t * 3 + jt * 3); rr = r * np.minimum(1, x * 6) * np.clip((1 - x) * 9, 0, 1); setco(o, (P[:, None] + V0[None] * rr[:, None, None]).reshape(-1, 3)); y = (t * .8 + f) % 1; Q = c0 + up[j] * .40 * .86 * [1, 1, .82] + up[j] * (y * .55)[:, None] + V3(0, 0, .35) * (y ** 1.5)[:, None] + jt * (.012 + .05 * y)[:, None]; r2 = r * .8 * np.minimum(1, y * 5) * (1 - y); setco(o2, (Q[:, None] + V0[None] * r2[:, None, None]).reshape(-1, 3)); a = lerp(-1.25, -1.75, u); c = (1.45 * math.cos(a), 1.45 * math.sin(a), c0[2] + lerp(.40, .72, sm(u))); camera(c, tuple(c0 + [0, 0, .14]), 33); uw_tick(E, t, c)
    return fr
def deniz(scale=.35, loc=(-900, -900, 0), rep=(9, 9), size=200, wind=6, deep=(.003, .040, .062)): return ocean(size, scale, wind, 11, rep, loc, deep)
def tayfa(T, yer_, yaw, el=None, kep=(.05, .05, .06), gom=(.72, .70, .64), pan=(.10, .12, .16), otur=0.):
    """güvertede duran adam; döndürdüğü fonksiyon her karede çağrılır"""
    i = Insan(True, kep=kep, gomlek=gom, pan=pan); y0 = V3(*yer_)
    def f(t, PR, eller=None, egim=.05, bas=(0., 0.)):
        P0, R0 = PR; R = R0 @ rotm(yaw, egim); P = P0 + R0 @ (y0 + V3(0, 0, .90 + .008 * math.sin(t * 2) - otur)); q = R0 @ rotm(yaw); ay = [(P0 + R0 @ y0 + q @ V3(.10 * k, .13 * k, .075), q[:, 0]) for k in (1, -1)]; e = eller or [P + R @ V3(.18, .30 * k, .02) for k in (1, -1)]; i.poz(P, R, e[0], e[1], ay[0], ay[1], bas); return i
    return f
def s_soru1():
    """Bodrum önünde süngerci teknesi, arkada kale"""
    sky(26, 235, .13); sunlight(3.6, (.95, 0, .75), .012, (1, .88, .70)); kale(); m, tv = deniz()[1:] if True else 0; T = Tirhandil(); O = (-95, -178); Pompa(T.r, (-1.6, 0, T.dz)); A = tayfa(T, (2.4, .2, T.dz), .2); B = tayfa(T, (-3.1, 0, T.dz), 0., gom=(.30, .36, .42)); yw = .28
    def fr(t, u): m.time = 3 + t * 1.1; x = t * 1.5; PR = T.yuz(t, 1.2, yw, (O[0] + x * math.cos(yw), O[1] + x * math.sin(yw))); PR[0][2] += .05; P, R = PR; A(t, PR, [P + R @ V3(2.6, .55, T.dz + .95), P + R @ V3(2.95, -.05, T.dz + 1.75)]); B(t, PR); c = (O[0] + lerp(-7, -3, u), O[1] - lerp(15.5, 13.0, sm(u)), lerp(3.2, 4.0, u)); camera(c, (O[0] + x * .8 + 1.2, O[1] + 2, 3.3), 31)
    return fr
def tas_yap():
    V, F = ikure(4); V = np.sign(V) * np.abs(V) ** .62 * [.19, .14, .055]; V = V * (1 + .10 * vn3(V * 20, 1., 3, 2))[:, None]; m = kumas_mat('mtas', (.30, .28, .25), .8, .6); return mesh('tas', V, F, m)
def dalan(E, D_, st, ip, P, pit, t, yaw=0., tut=1.):
    """baş aşağı, taşla inen dalgıç"""
    R = rotm(yaw, pit); up = R[:, 2]; T_ = P + R @ V3(.10, 0, 1.13); eL, eR = T_ + R @ V3(-.02, .17, -.06), T_ + R @ V3(-.02, -.17, -.06); a = .07 * math.sin(t * 5); D_.poz(P, R, eL, eR, (P + R @ V3(-.10 + a, .11, -.89), -up), (P + R @ V3(-.10 - a, -.11, -.88), -up), (-.45, 0.), dL=up, dR=up); yer(st, T_, R @ rotm(0, PI / 2)); return T_
def s_tas():
    E = derin(8.5, .055, 1.12, n_s=16, fish=14, bos=.8, rays=20); z0 = E['z'](0, 0); D_ = Insan(False); st = tas_yap(); ip = Ip(.009, (.50, .40, .24)); K = Kabar(130, (.008, .034), .8, .14, omur=1.8); K2 = Kabar(130, (.012, .06), .7, .38, seed=8, patla=True); z = lambda t: z0 + 7.0 - 4.9 * (1 - math.exp(-t * .52)) / (1 - math.exp(-4.6 * .52))
    def fr(t, u): P = V3(.10 * math.sin(t), 0, z(t)); dalan(E, D_, st, ip, P, PI - .22 + .05 * math.sin(t * 1.4), t, -.5); f_ = P + D_.R @ V3(-.06, -.1, -.86); hortum(ip, f_, (-.6, .8, 8.4), 0., (.16 * math.sin(t * 2), .1, 0)); K.set(t, lambda x: V3(0, 0, z(max(0, x)) - .55)); K2.set(t + .15, lambda x: V3(0, 0, z0 + 7.2)); c = (lerp(1.9, 1.5, u), lerp(-3.2, -2.5, u), P[2] + lerp(-1.35, .55, sm(u))); camera(c, (0, 0, P[2] - lerp(.10, .55, sm(u))), 30); uw_tick(E, t, c, (.5, 2.5, P[2] - .3), .5)
    return fr
def s_ip():
    """ipi çeker; teknedekiler yukarı alır, torba dolu"""
    E = derin(8.5, .055, 1.15, n_s=14, fish=10, rays=22); z0 = E['z'](0, 0); D_ = Insan(False); ip = Ip(.010, (.50, .40, .24)); ag = Ag(E['src'], .19, 9); K = Kabar(120, (.008, .034), .8, .12, omur=1.8); FOG['on'] = True; T = Tirhandil(direk=False, **KOYU); T.r.location = (0, 1.0, 8.55); T.r.rotation_euler = (0, 0, .5)
    def zf(t): w = max(0, t - 1.35); return z0 + 1.35 + 1.35 * w * w / (w + .45) if w else z0 + 1.35 + .03 * math.sin(t * 3)
    def fr(t, u): T.r.location[2] = 8.55 + .05 * math.sin(t * 1.5); g = sm((t - 1.2) / .6); cek = math.sin(min(1, max(0, (t - .35) / .8)) * PI * 3) * (1 - g); P = V3(0, 0, zf(t)); R = rotm(-.75, .12 - .15 * g); e = P + R @ V3(.20, .05, .98 + .10 * cek); e2 = P + R @ V3(.21, -.04, .80 + .14 * cek); a = .10 * math.sin(t * 4.5); D_.poz(P, R, e, e2, (P + R @ V3(-.12 + a, .11, -.84), V3(.2, 0, -1.)), (P + R @ V3(-.16 - a, -.11, -.82), V3(.2, 0, -1.)), (-.55, 0), dL=(0, 0, 1), dR=(0, 0, 1)); q = e + V3(0, 0, .09); ip.set(np.array([P + R @ V3(-.05, .16, .02), P + R @ V3(.12, .20, .35), e2 + [0, 0, .09], q, q + [0, .02, 1.], lerp(q, V3(.1, -.62, 9.1), .5), V3(.1, -.62, 9.1)])); ag.at(P + R @ V3(.03, -.21, .04), (.10 * math.sin(t * 2), .12 * g, 0)); K.set(t, lambda x: V3(.12, -.1, zf(max(0, x)) + .72)); c = (lerp(1.5, 1.2, u), lerp(-2.9, -2.6, u), P[2] + lerp(.45, -1.15, sm((u - .2) / .7))); camera(c, (.02, 0, P[2] + lerp(.12, .55, sm(u))), 29); uw_tick(E, t, c, (.5, 2.5, P[2] + .3), .5)
    return fr
def guverte(elev=38, rot=120, gun=(.6, .35, .6), arma=False, direk=True):
    sky(elev, rot, .12); sunlight(3.5, gun, .012, (1, .93, .82)); o, m, tv = deniz(.35); T = Tirhandil(arma=arma, direk=direk); return T, m
def s_skaf():
    """güvertede başlık takılıyor"""
    T, m = guverte(); s = Skaf(); kf = kafa_(); A = tayfa(T, (1.55, .66, T.dz), -2.0, gom=(.30, .36, .42)); B = tayfa(T, (.9, -.78, T.dz), 1.75); PM = Pompa(T.r, (-1.5, .1, T.dz)); ip = Ip(.018); y0 = V3(1.25, -.05, T.dz)
    def fr(t, u):
        m.time = 2 + t; PR = T.yuz(t, .8); P0, R0 = PR; R = R0 @ rotm(-.95); P = P0 + R0 @ (y0 + V3(0, 0, .93)); q = R0 @ rotm(-.95); ay = [(P0 + R0 @ y0 + q @ V3(.06 * k, .15 * k, .12), q) for k in (1, -1)]; s.poz(P, R, P + R @ V3(.12, .38, -.10), P + R @ V3(.12, -.38, -.10), ay[0], ay[1]); b = P + R @ V3(.01, 0, .53); ind = 1 - sm((t - .15) / 1.0); don = .9 * (1 - sm((t - 1.1) / .7)); yer(s.b, b + V3(0, 0, .42 * ind), R @ rotm(don)); yer(kf, b, R); h = b + V3(0, 0, .42 * ind + .10); A(t, PR, [h + R @ rotm(don * .4) @ V3(.05, .235, -.02), h + R @ V3(.19, .16, .02)], .16, (.1, 0)); B(t, PR, [h + R @ V3(.17, -.16, .0), h + R @ rotm(don * .4) @ V3(-.02, -.235, -.02)], .16, (.1, 0)); hortum(ip, b + V3(0, 0, .42 * ind) + R @ rotm(don) @ V3(-.19, -.11, .235), P0 + R0 @ V3(-1.05, .1, T.dz + .22), .1, (0, .25, -.35)); c = P0 + R0 @ V3(lerp(3.05, 2.55, sm(u)), lerp(-2.1, -1.75, sm(u)), T.dz + lerp(1.75, 1.70, u)); camera(tuple(c), tuple(P + V3(0, 0, .55)), 30)
    return fr
def s_pompa():
    """iki tayfa pompayı çeviriyor, hortum denize iniyor"""
    T, m = guverte(36, 160, (.65, -.30, .4)); PM = Pompa(T.r, (-.3, 0, T.dz), PI / 2); A = tayfa(T, (.72, .05, T.dz), PI, gom=(.72, .70, .64)); B = tayfa(T, (-1.32, .05, T.dz), 0., gom=(.42, .22, .16), pan=(.17, .14, .10)); ip = Ip(.018)
    def fr(t, u): m.time = 5 + t; PR = T.yuz(t, .9); P0, R0 = PR; K = PM.cevir(-t * 5.2); k = lambda j, y: K[j] + R0 @ V3(0, y, 0); o1 = 1 if (K[1] - P0) @ R0[:, 0] > (K[-1] - P0) @ R0[:, 0] else -1; A(t, PR, [K[o1] + R0 @ V3(.02, -.07, 0), K[o1] + R0 @ V3(.02, .07, 0)], .22 + .10 * math.sin(t * 5.2)); B(t, PR, [K[-o1] + R0 @ V3(-.02, .07, 0), K[-o1] + R0 @ V3(-.02, -.07, 0)], .22 - .10 * math.sin(t * 5.2)); w = lambda *a: P0 + R0 @ V3(*a); tit = .012 * math.sin(t * 10.4); ip.set(np.array([w(-.3, .42, T.dz + .22), w(-.3, .30, T.dz + .10), w(-.9, -.45, T.dz + .05), w(-.35, -.98, T.dz + .20), w(-.15, -1.30, .80 + tit), w(-.10, -1.62, .60 + tit), w(-.05, -1.80, -.2), w(0, -1.95, -1.4)])); c = w(lerp(1.9, 1.1, sm(u)), lerp(-3.6, -3.2, sm(u)), lerp(2.35, 2.05, u)); camera(tuple(c), tuple(w(-.28, -.1, T.dz + .85)), 30)
    return fr
def s_yuru():
    """dipte yürüyüş, geniş plan; hortum yüzeydeki tekneye çıkar"""
    E = derin(8.5, .050, 1.1, n_s=26, fish=16, rays=20, bos=1.5, grass=True); cimen_ac(E, .5); z = E['z']; s = Skaf(); ip = Ip(.018); K = Kabar(150, (.012, .045), .95, .06, omur=3.2); tz = Toz(45, r=(.02, .06)); T = Tirhandil(direk=False, **KOYU); T.r.rotation_euler = (0, 0, .2); ag = Ag(E['src'], .16, 3); O = V3(-1.3, 0, 0); yaw = -.12; v = .55
    def fr(t, u):
        T.r.location = (-.2, 2.6, 8.55 + .04 * math.sin(t)); D = v * t; P, R, ay, ft = adim(D, yaw, O, z); eL, eR = kol_yuru(P, R, D); s.poz(P, R, eL, eR, ay[0], ay[1]); hortum(ip, s.hort, (-.4, 1.6, 8.3), .4, (-.7, 0, 0)); K.set(t, lambda x: A3(s.vana) - V3(math.cos(yaw), math.sin(yaw), 0) * v * (t - x)); q, f = max(ft, key=lambda e: (e[1] < .6) * (1 - e[1])); tz.set(f * .95 / v, q - [0, 0, .1]); ag.at(P + R @ V3(.05, .27, .02), (0, .1 * math.sin(t * 3), 0)); c = (P[0] + lerp(2.2, 1.5, u), P[1] - lerp(3.5, 3.1, u), z(P[0], P[1]) + lerp(.55, .75, u)); camera(c, (P[0] - .1, P[1], P[2] + lerp(.75, .45, u)), 28); uw_tick(E, t, c, (P[0] - 1, 3., 3.), .4)
    return fr
def s_topla():
    """eğilip süngeri yerinden alır, torbaya koyar"""
    E = derin(8.5, .055, 1.1, n_s=20, fish=8, bos=1.7); z = E['z']; s = Skaf(); ip = Ip(.018); K = Kabar(120, (.010, .036), .95, .06, omur=2.6); ag = Ag(E['src'], .20, 8); g0 = z(0, 0); S0 = V3(.72, -.16, z(.72, -.16) + .08); sn = kopya(E['src'][1], tuple(S0), (0, 0, 1), 1.25); yaw = -.35; [kopya(E['src'][i % 3], (x, y, z(x, y) + .07), (0, 0, i), sc) for i, (x, y, sc) in enumerate(((1.15, .45, 1.5), (1.25, -.75, 1.2), (.35, -.95, 1.0)))]
    def fr(t, u):
        al = sm((t - .75) / 1.0); g = 1 - .55 * al; P = V3(0, 0, g0 + .93 - .36 * g); R = rotm(yaw, .20 + .62 * g); q = rotm(yaw); ay = [(q @ V3(.20 * k + .02, .16 * k, 0) + V3(0, 0, g0 + .12), q) for k in (1, -1)]; W = P + R @ V3(.36, .24, .02); sp = lerp(S0, W + V3(0, 0, .16), al) + V3(0, 0, .22) * math.sin(PI * al); sn.location = tuple(sp); sn.rotation_euler = (.6 * al, .3 * al, 1); eR = sp + V3(-.02, -.20, .10) - R[:, 0] * .05; eL = lerp(sp + V3(-.12, .19, .10), W + V3(-.05, .10, .06), .3 + .6 * al); s.poz(P, R, eL, eR, ay[0], ay[1], bas=.25 * g, dR=sp - eR + V3(0, 0, -.02), dL=(sp - eL) + V3(0, 0, -.05)); ag.at(W, (.0, .15 * math.sin(t * 2), 0)); hortum(ip, s.hort, (-1., 1.4, 8.3), .5, (-.5, .1, 0)); K.set(t, lambda x: A3(s.vana)); c = (lerp(2.35, 2.05, u), lerp(-1.95, -1.75, u), g0 + lerp(.80, 1.05, u)); camera(c, (.22, -.02, g0 + lerp(.72, .86, u)), 31); uw_tick(E, t, c, (0, 3, 2.), .4)
    return fr
def kova(loc, par=None):
    V, F = don_yuz(egri([(.004, .015), (.115, .015), (.13, .03), (.165, .30), (.172, .31), (.160, .30), (.125, .035), (.004, .03)], 40), 40); o = mesh('kova', V, F, metal_mat('cinko', (.42, .44, .46), .42, 0., .8), parent=par); o.location = loc; return o
def s_siyah():
    """güvertede siyah, ıslak sünger yığını; el birini kaldırır"""
    T, m = guverte(40, 150, (.55, -.45, .3), direk=False); mt, k = sunger_mat(0.); src = [sunger(s, mt, .15, (0, 0, -90), sub=6)[0] for s in (3, 8, 21, 5)]; q = np.random.default_rng(6)
    for i in range(46): a = q.uniform(0, 6.28); r = .72 * q.random() ** .55; h = T.dz + .07 + .30 * max(0, 1 - r / .62) * q.uniform(.4, 1); kopya(src[i % 4], (.3 + r * math.cos(a) * 1.2, r * math.sin(a) * .85, h), tuple(q.uniform(-.5, .5, 2)) + (a * 2,), q.uniform(.75, 1.25), T.r)
    e = El('right'); e.root.rotation_mode = 'ZYX'; e.root.parent = T.r; sn = kopya(src[0], (0, 0, 0), (0, 0, .5), 1.15, T.r)
    def fr(t, u): m.time = 7 + t; T.yuz(t, .7); y = sm((t - .25) / 1.5); p = V3(lerp(.30, .22, y), lerp(-.10, -.35, y), T.dz + lerp(.42, .92, y)); sn.location = tuple(p); sn.rotation_euler = (0, .25 * y, .5 + .7 * y); e.pose(t, .55, .9, .02); el_yer(e, p + V3(.21, .10, .12), (-.80, -.42, -.38), (-.25, 0, -1), 1.15); c = (lerp(.75, .60, u), lerp(-1.95, -1.80, u), T.dz + lerp(1.15, 1.25, u)); camera(c, (.27, -.12, T.dz + lerp(.36, .62, sm(u))), 31)
    return fr
def s_yika():
    """su altında ovulan sünger: siyahtan bal rengine"""
    T, m = guverte(42, 150, (.50, -.45, .3)); mt, k = sunger_mat(0.); o, D = sunger(3, mt, .24, (0, 0, 0), .5, 6, T.r); kova((.62, .55, T.dz), T.r); temiz, _ = sunger_mat(1.); [kopya(sunger(s, temiz, .15, (0, 0, -90), sub=5)[0], (x, y, T.dz + .08), (0, 0, s), 1.1, T.r) for s, x, y in ((3, -.60, .50), (21, -.30, .72))]; e = El('right'); e.root.rotation_mode = 'ZYX'; e.root.parent = T.r; q = np.random.default_rng(3); n = 520; V0, F0 = top((0, 0, 0), (1, 1, 1.9), None, 6, 8); f = q.random(n); a = q.uniform(0, 6.28, n); v = q.uniform(.3, 1.5, n); vz = q.uniform(.3, 1.6, n); r = q.uniform(.004, .013, n); ms, g = new_mat('damla'); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', (.75, .88, .93, 1)); g.set(b, 'Roughness', .04); g.set(b, 'Transmission Weight', .55); g.set(b, 'IOR', 1.33); finish(g, b.outputs[0]); da = mesh('damla', np.zeros((n * len(V0), 3)), (F0[None] + np.arange(n)[:, None, None] * len(V0)).reshape(-1, 4), ms, parent=T.r); c0 = V3(0, 0, T.dz + .14)
    def fr(t, u):
        m.time = 9 + t; T.yuz(t, .7); k.default_value = min(1, max(0, (t - .55) / 2.0)); s_ = math.sin(t * 7); o.location = tuple(c0 + V3(.01 * s_, 0, 0)); o.scale = (1 + .03 * s_, 1 - .02 * s_, 1 - .05 * abs(s_)); o.rotation_euler = (0, 0, 2.4 + .5 * u); ce = 1 - sm((t - 2.6) / .5); e.pose(t, .40 + .1 * s_, .9, .02); el_yer(e, c0 + V3(.31 + .05 * s_ + .5 * (1 - ce), .24 + .5 * (1 - ce), .25 + .4 * (1 - ce)), (-.80, -.55, -.22), (0, 0, -1), 1.7); x = (t * 1.5 + f) % 1; z_ = c0[2] + .16 + vz * x - 2.6 * x * x; P = np.c_[c0[0] + (.12 + v * x * .8) * np.cos(a), c0[1] + (.12 + v * x * .8) * np.sin(a), z_]; rr = r * (z_ > T.dz + .01) * (1 if t > .3 else 0) * ce; setco(da, (P[:, None] + V0[None] * rr[:, None, None]).reshape(-1, 3)); c = (lerp(-.55, -.30, u), lerp(-1.55, -1.30, u), T.dz + lerp(1.0, .82, u)); camera(c, (.02, .05, T.dz + .20), 33)
    return fr
def s_iskele():
    """Bodrum iskelesinde kurutulan süngerler; arkada kale"""
    sky(34, 235, .13); sunlight(3.7, (.80, .10, .75), .012, (1, .90, .74)); kale(yer=(60, 210), evler=200); m = deniz()[1]; w = ahsap('iskele', (.40, .31, .21), None, 5.); mesh('iskele', *kutu(-1., 1., 8.5, 26, .35, .95, 0.), w, smooth_=False); mt, k = sunger_mat(1.); src = [sunger(s, mt, .17, (0, 0, -90), sub=5)[0] for s in (3, 8, 21, 5)]; q = np.random.default_rng(2); O = (0, -6)
    for ix in range(-8, 8):
        for iy in range(0, 34):
            x = ix * .43 + q.normal(0, .06); y = -9 + iy * .44 + q.normal(0, .06)
            if abs(x - 1.35) < .42: continue
            kopya(src[(ix * 7 + iy * 3) % 4], (x, y, 1.03), (q.normal(0, .1), q.normal(0, .1), q.uniform(0, 6.28)), q.uniform(.70, 1.25))
    A = Insan(True, kep=(.05, .05, .06)); B = Insan(True, kep=(.22, .19, .15), gomlek=(.33, .40, .46)); e1 = kopya(src[0], (0, 0, 0), (0, 0, 0), 1.5)
    def fr(t, u):
        m.time = 4 + t; b = .5 + .5 * math.sin(t * 1.6 - .6)
        for i, x, y, yaw, eg in ((A, 1.35, -4.3, 2.75, .30 + .55 * b), (B, 1.40, -.6, -2.6, .15)):
            R = rotm(yaw, eg); q_ = rotm(yaw); P = V3(x, y, .95 + .92 - .10 * eg) - q_[:, 0] * .15 * eg; ay = [(V3(x, y, .95 + .075) + q_ @ V3(.10 * k, .14 * k, 0), q_[:, 0]) for k in (1, -1)]; s_ = P + R @ V3(.46, 0, .20); i.poz(P, R, s_ + R @ V3(-.02, .20, 0), s_ + R @ V3(-.02, -.20, 0), ay[0], ay[1], (.25, 0))
            if i is A: e1.location = tuple(s_ + R @ V3(.09, 0, 0))
        c = (lerp(-.9, -.2, sm(u)), lerp(-10.4, -9.3, u), lerp(2.75, 3.15, sm(u))); camera(c, (.55, -2.5, 1.75), 29)
    return fr
def batik_set(**kw): E = derin(9.5, .062, .88, fish=kw.pop('fish', 10), rays=16, bos=2.6, up=(.060, .34, .50), mid=(.006, .105, .205), dn=(.001, .016, .045), **kw); z0 = E['z'](0, 0); E['O'] = kulce_yigin(z0 - .01); E['z0'] = z0; m = ahsap('tahta', (.10, .065, .035), None, 5.); [mesh('kal', *kutu(x, y, 2.2, .20, z0 - .02, z0 + .045, a), m) for x, y, a in ((-.4, -.62, .15), (.6, -.85, -.10), (-1.5, .9, .7))]; return E
def s_batik():
    """dalgıç külçe yığınına rastlar"""
    E = batik_set(n_s=10); z = E['z']; s = Skaf(); ip = Ip(.018); K = Kabar(130, (.010, .04), .95, .06, omur=3.); tz = Toz(45, r=(.02, .055)); yaw = -.95; O = V3(-1.75, 2.75, 0); v = .30
    def fr(t, u): D = v * min(t, 3.6) + .0; P, R, ay, ft = adim(D, yaw, O, z, egim=.16 + .22 * sm((t - 3) / 1.5)); eL, eR = kol_yuru(P, R, D); w = sm((t - 3.2) / 1.2); eR = lerp(eR, P + R @ V3(.50, -.18, .30), w); s.poz(P, R, eL, eR, ay[0], ay[1], bas=.25 * w); hortum(ip, s.hort, (-2.6, 4.2, 9.3), .5, (-.5, .3, 0)); K.set(t, lambda x: A3(s.vana) - V3(math.cos(yaw), math.sin(yaw), 0) * v * (min(t, 3.6) - min(x, 3.6))); q, f = max(ft, key=lambda e: (e[1] < .6) * (1 - e[1])); tz.set(f * .95 / v if t < 3.6 else 9, q - [0, 0, .1]); c = (lerp(1.55, .95, sm(u)), lerp(-3.7, -2.75, sm(u)), E['z0'] + lerp(1.15, 1.55, u)); camera(c, (-.35, .85, E['z0'] + lerp(.95, .62, u)), 30); uw_tick(E, t, c, (.5, 4, 3), .4)
    return fr
def s_kulce():
    """yakın: 60 cm'lik dört saplı bakır külçeler"""
    E = batik_set(n_s=4, fish=0); z0 = E['z0']
    def fr(t, u): a = lerp(-1.95, -1.35, u); q = lerp(1.70, 1.35, u); c = (q * math.cos(a), .15 + q * math.sin(a), z0 + lerp(1.05, .74, u)); camera(c, (0, .12, z0 + .16), 33); uw_tick(E, t, c)
    return fr
def s_gemi():
    """Geç Tunç Çağı yük gemisi (temsili), akşam ışığı"""
    sky(9, 262, .15); sunlight(2.8, (1.33, 0, 1.0), .02, (1, .62, .36)); o, m, tv = deniz(.75, wind=8, deep=(.004, .026, .042)); T = Tirhandil(boya=(.22, .115, .05), serit=(.10, .045, .02), L=11., direk=False); km = ahsap('dir', (.17, .09, .04), None); mesh('dir', *toplu([tup([(0, 0, 0), (0, 0, 6.6)], [.12, .07], None, (0, 1, 0), 10, 12), cubuk((.12, -3.1, 6.0), (.12, 3.1, 6.0), .07), cubuk((.12, -3.0, 1.9), (.12, 3.0, 1.9), .06)]), km, parent=T.r); hl = simple_mat('hal', (.20, .14, .08), .9, caus=False); mesh('hal', *toplu([cubuk((0, 0, 6.5), (5.5, 0, 1.5), .016), cubuk((0, 0, 6.5), (-5.5, 0, 1.5), .016)] + [cubuk((.12, y, 6.0), (0, 0, 6.55), .012) for y in (-3, -1.5, 1.5, 3)]), hl, parent=T.r); y = np.linspace(-3, 3, 40); zz = np.linspace(1.95, 5.95, 30); Y, Z = np.meshgrid(y, zz, indexing='ij'); yb = lambda t: np.stack([.18 + (.75 + .10 * math.sin(t * 2)) * np.cos(Y / 3 * PI / 2 * .96) * np.sin((Z - 1.95) / 4 * PI) ** .8 + .03 * np.sin(Y * 5 + t * 5), Y, Z], -1).reshape(-1, 3); yl = mesh('yel', yb(0), grid_faces(40, 30), kumas_mat('yel', (.70, .56, .38), .9, .3), parent=T.r); km2 = kulce_mat(.9); V, F = kulce_ag(); o0 = mesh('k0', V, F, km2); o0.location = (0, 0, -90); q = np.random.default_rng(2); [kopya(o0, (1.4 + .42 * (i % 5), -.5 + .5 * (i % 3), T.dz + .06 + .055 * (i // 15) + .02 * (i % 2)), (0, 0, q.normal(0, .2)), 1.1, T.r) for i in range(120)]; A, B = [Insan(False, pan=(.50, .40, .27)) for _ in 'ab']
    def fr(t, u):
        m.time = 3 + t * 1.0; P0, R0 = T.yuz(t, 3.0, 1.02, (t * 1.0, t * .5)); setco(yl, yb(t))
        for i, x, yw, el in ((A, -4.0, .1, ((.42, .25, .10), (.42, -.10, .12))), (B, 3.95, .3, ((.30, .30, .05), (.22, -.24, .62)))): R = R0 @ rotm(yw, .06); P = P0 + R0 @ V3(x, 0, T.dz + .97); q_ = R0 @ rotm(yw); ay = [(P0 + R0 @ V3(x, 0, T.dz + .10) + q_ @ V3(.09 * k, .13 * k, 0), q_[:, 0]) for k in (1, -1)]; i.poz(P, R, P + R @ V3(*el[0]), P + R @ V3(*el[1]), ay[0], ay[1])
        c = (lerp(9.5, 7.6, sm(u)) + t * .8, lerp(-13.0, -10.8, sm(u)), lerp(4.6, 5.6, u)); camera(c, (t * 1.0 + .4, t * .5, 2.5), 28)
    return fr
def s_muze():
    """taş salonda camekân içinde külçe"""
    FOG['on'] = False; world_flat((.16, .13, .10), .9); tm = tas_duvar(2.4); P = [kutu(0, 3.2, 9, .6, 0, 5), kutu(-3.4, 0, .6, 9, 0, 5), kutu(3.4, 0, .6, 9, 0, 5)]; mesh('salon', *toplu(P), tm, smooth_=False); bpy.ops.mesh.primitive_plane_add(size=14); bpy.context.object.data.materials.append(ahsap('zem', (.20, .12, .07), None, 2.5)); ka = simple_mat('kaide', (.045, .05, .055), .5, caus=False); mesh('kaide', *kutu(0, 0, 1.5, 1.0, 0, .85), ka, smooth_=False); mk = kulce_mat(.05); V, F = kulce_ag(); o0 = mesh('k0', V, F, mk); o0.location = (0, 0, -90); [kopya(o0, p, r, sc) for p, r, sc in (((0, .16, 1.24), (1.22, 0, 0), 1.45), ((-.40, -.22, .92), (.20, .05, .5), .72), ((.40, -.24, .92), (.18, -.05, -.4), .72))]; mesh('ayaklik', *toplu([kutu(x, .27, .05, .05, .85, 1.12) for x in (-.18, .18)]), ka, smooth_=False); m, g = new_mat('vitrin'); b = g.add('ShaderNodeBsdfGlossy'); g.set(b, 'Roughness', .02); g.set(b, 'Color', (.8, .9, .95, 1)); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY_ADD', g.math('POWER', g.add('ShaderNodeLayerWeight', i_0=.3).outputs['Facing'], 3.), .5, .035)); g.l.new(g.add('ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1]); g.l.new(b.outputs[0], mx.inputs[2]); finish(g, mx.outputs[0]); vt = mesh('vitrin', *kutu(0, 0, 1.44, .94, .86, 1.75), m, smooth_=False); vt.visible_shadow = False; pr = simple_mat('cer', (.35, .28, .16), .35, caus=False); mesh('cer', *toplu([cubuk((x, y, .86), (x, y, 1.75), .010) for x in (-.72, .72) for y in (-.47, .47)] + [cubuk((x, -.47, 1.75), (x, .47, 1.75), .010) for x in (-.72, .72)] + [cubuk((-.72, y, 1.75), (.72, y, 1.75), .010) for y in (-.47, .47)]), pr); spot((0, -.9, 3.6), (0, .1, 1.0), 420, .75, (1, .90, .76)); spot((-1.8, 1.2, 4.2), (-1.9, 3.0, .5), 520, 1.2, (1, .74, .48)); spot((1.8, 1.2, 4.2), (1.9, 3.0, .5), 520, 1.2, (1, .74, .48))
    V, F = don_yuz(egri([(.004, -.20), (.07, -.19), (.15, -.08), (.165, .03), (.12, .13), (.058, .175), (.052, .21), (.075, .235)], 40), 40); [setattr(mesh('com', V * 1.5, F, kumas_mat('cm', (.40, .20, .10), .8, .5)), 'location', (x, 2.2, .32)) for x in (-1.9, 1.9)]
    def fr(t, u): a = lerp(-1.95, -1.50, sm(u)); r = lerp(3.3, 2.55, sm(u)); camera((r * math.cos(a), r * math.sin(a), lerp(1.75, 1.45, u)), (0, .05, 1.10), 32)
    return fr
def s_kale():
    """akşamüstü Bodrum Kalesi, denizden"""
    sky(16, 238, .14); sunlight(3.5, (1.12, 0, .85), .012, (1, .74, .48)); kale(evler=300); m = deniz(.5)[1]
    def fr(t, u): m.time = 6 + t; a = lerp(-2.10, -1.82, u); r = lerp(262, 205, sm(u)); camera((5 + r * math.cos(a), 10 + r * math.sin(a), lerp(13, 34, sm(u))), (5, 10, 23), 32)
    return fr
def s_soru():
    """izleyiciye uzatılan temiz sünger"""
    T, m = guverte(38, 170, (.50, -.45, .3), direk=False); mt, k = sunger_mat(1.); o, D = sunger(21, mt, .19, (0, 0, 0), .3, 6, T.r); e = El('left'); e.root.rotation_mode = 'ZYX'; e.root.parent = T.r; src = [sunger(s, mt, .15, (0, 0, -90), sub=5)[0] for s in (3, 8)]; q = np.random.default_rng(5); [kopya(src[i % 2], (.1 + q.normal(0, .5), 1.0 + q.normal(0, .22), T.dz + .08 + .1 * (i % 3)), (0, 0, i), q.uniform(.8, 1.2), T.r) for i in range(22)]
    def fr(t, u): m.time = 2 + t; T.yuz(t, .7); y = 1 - sm(t / .7); s_ = .5 - .5 * math.cos(max(0, t - 1.) * 2.6); p = V3(0, -.05 + .8 * y, T.dz + .95 - .5 * y + .015 * math.sin(t * 2)); o.location = tuple(p); o.scale = (1 + .03 * s_, 1 + .03 * s_, 1 - .06 * s_); o.rotation_euler = (.15, 0, .3 + .25 * math.sin(t * .8)); e.pose(t, .38 + .06 * s_, .9, .03); el_yer(e, p + V3(.29, .06, -.15), (-1., -.22, .10), (0, 0, 1), 1.6); c = (lerp(.35, .20, u), lerp(-1.50, -1.32, u), T.dz + lerp(1.42, 1.34, u)); camera(c, (.0, .1, T.dz + .90), 32)
    return fr
def s_cta():
    """dipten yukarı: tekneye yükselen dalgıç, ışık halkası"""
    E = derin(8., .060, .72, rays=24, fish=22, zemin=-1.5); s = Skaf(); T = Tirhandil(direk=False, **KOYU); T.r.rotation_euler = (0, 0, .9); ip = Ip(.018); K = Kabar(170, (.012, .05), .75, .16, omur=2.6); zf = lambda t: 2.3 + .42 * t
    def fr(t, u): T.r.location = (.5, .9, 8.05 + .04 * math.sin(t)); P = V3(.0, .25, zf(t)); R = rotm(-1.2 + .15 * t, .10); a = .07 * math.sin(t * 2.2); q = R @ rotm(0, .55); s.poz(P, R, P + R @ V3(.12, .24, 1.0), P + R @ V3(.28, -.42, .22 + a), (P + R @ V3(.03 + a, .13, -.82), q), (P + R @ V3(-.05 - a, -.13, -.80), q), bas=-.2, dL=(0, 0, 1)); ip.set(np.array([s.hort, s.hort + [0, .05, .4], P + [0, .2, 2.2], V3(.3, .7, 7.8)])); K.set(t, lambda x: V3(-.1, .2, zf(x) + .75)); c = (lerp(1.35, .85, u), lerp(-2.0, -1.7, u), lerp(.55, 1.0, u)); camera(c, (.08, .30, P[2] + .75), 25); uw_tick(E, t, c, (.3, 1.6, 5.), .5)
    return fr
def s_logo():
    """gün batımında dönen tekne, arkada kale"""
    sky(7, 250, .16); sunlight(2.6, (1.36, 0, .9), .02, (1, .55, .28)); kale(evler=260); m = deniz(.4, deep=(.004, .024, .042))[1]; T = Tirhandil(); O = (-70, -170); A = tayfa(T, (-3.0, 0, T.dz), 0.); yw = .75
    def fr(t, u): m.time = 5 + t; x = t * 1.4; PR = T.yuz(t, 1.1, yw, (O[0] + x * math.cos(yw), O[1] + x * math.sin(yw))); A(t, PR); q = sm(u); c = (O[0] - lerp(9, 14, q), O[1] - lerp(15, 24, q), lerp(3.4, 8.5, q)); camera(c, (O[0] + 6, O[1] + 14, 6.2), 29)
    return fr
def kur(nm, a, b, D0, W_, th):
    DUR[0] = b - a; CAUS.clear(); CIMG.clear(); FOG.clear(); FOG.update(D0); S = reset(W_, W_ * 16 // 9, int(os.environ.get('SPP', 3)))
    if th: S.render.threads_mode = 'FIXED'; S.render.threads = th
    import ortak; lib.rng = ortak.rng = globals()['rng'] = np.random.default_rng(7); fr = globals()['s_' + nm](); S.cycles.denoising_prefilter = 'ACCURATE'; S.cycles.denoising_quality = 'BALANCED'; S.cycles.transparent_max_bounces = 32; S.cycles.max_bounces = 3; S.cycles.diffuse_bounces = 1; S.cycles.glossy_bounces = 1; S.cycles.transmission_bounces = 1; return S, fr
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
