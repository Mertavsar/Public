# İnci kefali (Alburnus tarichi) ve yavrusu. boy = 1 birim (~20 cm), burun +x yönüne bakar
from ortak import *
from scipy.interpolate import PchipInterpolator
def _curve(P, n):
    P = np.array(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.linspace(0, d[-1], n); return np.stack([PchipInterpolator(d, P[:, i])(q) for i in (0, 1)], -1)
def fin(LE, TE, th, n=30, m=20):
    a, b = _curve(LE, n), _curve(TE, n); v = np.linspace(0, 1, n); ang = np.linspace(0, 2 * np.pi, m, endpoint=False); u = (1 - np.cos(ang)) / 2; prof = np.sign(np.sin(ang) + 1e-9) * (.35 + (1 - u)) * np.sin(np.pi * np.clip(u, .02, .98)) ** .5 * .5
    c = a[:, None] + (b - a)[:, None] * u[None, :, None]; y = th * (1 - v ** 1.2 * .85)[:, None] * prof[None]; return c[..., 0].ravel(), c[..., 1].ravel(), y.ravel(), grid_faces(n, m, True), np.repeat(v, m), np.tile(u, n)
SEC = np.array([(0, .006, .001, .001, .001), (.004, .006, .010, .008, .010), (.02, .006, .020, .017, .022), (.05, .005, .030, .032, .038), (.09, .003, .040, .049, .055), (.14, .001, .048, .064, .071), (.20, 0, .054, .076, .084), (.29, 0, .058, .087, .098), (.38, 0, .057, .089, .103), (.48, 0, .052, .083, .096), (.58, .001, .043, .070, .077), (.67, .003, .032, .054, .055), (.75, .004, .021, .041, .040), (.81, .004, .013, .036, .035), (.845, .004, .006, .035, .034), (.862, .004, .001, .030, .029)])
def body(n, m):
    q = np.linspace(0, 1, n) ** 1.25 * SEC[-1, 0]; C = PchipInterpolator(SEC[:, 0], SEC[:, 1:])(q); th = np.linspace(0, 2 * np.pi, m, endpoint=False); c, sn = np.cos(th), np.sin(th)
    S = np.repeat(q[:, None], m, 1); Y = C[:, 1:2] * np.sign(c) * np.abs(c) ** .92; Z = C[:, :1] + np.where(sn > 0, C[:, 2:3], C[:, 3:4]) * sn; return S.ravel(), Y.ravel(), Z.ravel(), grid_faces(n, m, True), np.tile(sn, n)
def cam_mat(name, col, a0=.10, a1=.95, em=1.):
    m, g = new_mat(name); lw = g.add('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .32; e = g.add('ShaderNodeEmission'); g.set(e, 0, (*col, 1)); g.set(e, 1, em); tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY_ADD', g.math('POWER', lw.outputs['Facing'], 1.6), a1 - a0, a0)); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); gl = g.add('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .12; m2 = g.add('ShaderNodeMixShader'); m2.inputs[0].default_value = .08; g.l.new(mx.outputs[0], m2.inputs[1]); g.l.new(gl.outputs[0], m2.inputs[2]); o = g.add('ShaderNodeOutputMaterial'); g.l.new(m2.outputs[0], o.inputs[0]); return m
def govde_mat(name='kefal', ghost=False):
    m, g = new_mat(name); R = g.attr('rest').outputs['Vector']; sp = g.add('ShaderNodeSeparateXYZ', i_0=R); x, y, z = sp.outputs; sn = g.attr('sn').outputs['Fac']; dk = g.attr('dark').outputs['Fac']; rn = g.add('ShaderNodeObjectInfo').outputs['Random']
    a = g.math('MULTIPLY', x, 52.); b = g.math('MULTIPLY', g.attr('ac').outputs['Fac'], 5.6); cv = g.add('ShaderNodeCombineXYZ'); g.set(cv, 0, g.math('ADD', a, b)); g.set(cv, 1, g.math('SUBTRACT', a, b)); sc = g.voro(cv.outputs[0], 1., 'F1', 0.); ds = sc.outputs['Distance']; cid = g.add('ShaderNodeSeparateColor', i_0=sc.outputs['Color']).outputs[0]
    bas = g.ramp(x, [(.175, (0, 0, 0)), (.205, (1, 1, 1))]); pul = g.math('MULTIPLY', bas, g.ramp(sn, [(-.0, (.35, .35, .35)), (.25, (1, 1, 1))]))
    h = g.math('ADD', sn, g.math('MULTIPLY', g.math('SUBTRACT', g.noise(R, 22., 4), .5), .30)); c = g.ramp(h, [(.0, (.86, .87, .84)), (.12, (.74, .78, .80)), (.42, (.50, .58, .62)), (.56, (.17, .24, .22)), (.72, (.050, .075, .058)), (1., (.022, .034, .026))])
    lw = g.add('ShaderNodeLayerWeight', i_0=.5).outputs['Facing']; sed = g.ramp(g.math('ADD', lw, g.math('MULTIPLY', cid, .25)), [(.1, (1., .93, .90)), (.45, (.86, 1., 1.)), (.8, (1., .86, 1.))]); c = g.mix(g.math('MULTIPLY', pul, .45), c, g.mix(1., c, sed, 'MULTIPLY')); kn = g.ramp(ds, [(.40, (0, 0, 0)), (.68, (1, 1, 1))]); c = g.mix(g.math('MULTIPLY', g.math('MULTIPLY', kn, pul), .55), c, (.10, .13, .13, 1)); c = g.mix(g.math('MULTIPLY', g.math('MULTIPLY', cid, g.math('MULTIPLY', pul, g.ramp(h, [(.42, (1, 1, 1)), (.60, (.12, .12, .12))]))), .20), c, (.95, 1., 1., 1)); c = g.mix(dk, c, (.018, .022, .020, 1))
    met = g.math('MULTIPLY', g.ramp(h, [(.0, (.25, .25, .25)), (.25, (.72, .72, .72)), (.52, (.45, .45, .45)), (.72, (.05, .05, .05))]), g.math('SUBTRACT', 1., dk)); hh = g.math('SUBTRACT', g.math('MULTIPLY', g.math('SUBTRACT', 1., ds), pul), g.math('MULTIPLY', dk, 1.5))
    b_ = g.add('ShaderNodeBsdfPrincipled'); g.set(b_, 'Base Color', c); g.set(b_, 'Metallic', met); g.set(b_, 'Roughness', g.math('MULTIPLY_ADD', cid, .12, .27)); g.set(b_, 'Normal', g.bump(hh, .32, .004)); g.set(b_, 'Specular IOR Level', .6); g.set(b_, 'Emission Color', g.mix(1., c, (.55, .85, .9, 1), 'MULTIPLY'))
    es = g.math('MULTIPLY_ADD', caustic(g), .28, .13) if FOG['on'] else .05; g.set(b_, 'Emission Strength', es)
    if ghost:
        e = g.add('ShaderNodeEmission'); g.set(e, 0, (.30, .80, 1., 1)); g.set(e, 1, 1.1); tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); l2 = g.add('ShaderNodeLayerWeight', i_0=.35).outputs['Facing']; g.set(mx, 0, g.math('MULTIPLY_ADD', g.math('POWER', l2, 1.8), .85, .06)); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); q = g.add('ShaderNodeValue'); q.name = 'GV'; q.outputs[0].default_value = 0.; mask = g.ramp(g.math('ADD', x, g.math('MULTIPLY', g.noise(R, 9., 3), .10)), [(.40, (1, 1, 1)), (.56, (0, 0, 0))]); m2 = g.add('ShaderNodeMixShader'); g.set(m2, 0, g.math('MULTIPLY', q.outputs[0], mask)); g.l.new(b_.outputs[0], m2.inputs[1]); g.l.new(mx.outputs[0], m2.inputs[2]); finish(g, m2.outputs[0])
    else: finish(g, b_.outputs[0])
    return m
def yuzgec_mat(name='yuzgec'):
    m, g = new_mat(name); u = g.attr('u').outputs['Fac']; v = g.attr('v').outputs['Fac']; w = g.math('SINE', g.math('MULTIPLY', u, 95.)); w = g.math('MULTIPLY_ADD', w, .5, .5); c = g.mix(w, (.30, .34, .29, 1), (.11, .13, .11, 1)); b = pbr(g, c, .4, spec=.5, caus=False); tl = g.add('ShaderNodeBsdfTranslucent'); g.set(tl, 0, (.45, .52, .42, 1)); a = g.add('ShaderNodeMixShader'); g.set(a, 0, .45); g.l.new(b, a.inputs[1]); g.l.new(tl.outputs[0], a.inputs[2]); tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY_ADD', w, .32, g.math('MULTIPLY_ADD', v, -.22, .62))); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(a.outputs[0], mx.inputs[2]); finish(g, mx.outputs[0]); return m
def goz_mat():
    m, g = new_mat('goz'); r = g.attr('rr').outputs['Fac']; c = g.ramp(r, [(.40, (.003, .003, .004)), (.48, (.70, .62, .36)), (.75, (.78, .80, .74)), (.97, (.30, .33, .30))]); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', c); g.set(b, 'Roughness', .06); g.set(b, 'Coat Weight', 1.); g.set(b, 'Emission Color', c); g.set(b, 'Emission Strength', .22); finish(g, b.outputs[0]); return m
def omur(S, t, amp, f, turn):
    """yanal dalga: baş az, kuyruk çok"""
    S = np.maximum(S, 0.); return amp * (.006 + .010 * S + .085 * S ** 2.3) * np.sin(2 * np.pi * (S * .92 - f * t)) + turn * (S - .3) ** 2 * np.sign(S - .3 + 1e-9)
class Kefal:
    def __init__(s, name='kf', L=1., hi=True, ghost=False, genc=False, mats=None):
        s.L = L; s.root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(s.root); s.mats = mats or (govde_mat(name, ghost), yuzgec_mat(name + 'y'), goz_mat()); V = []; F = []; A = {k: [] for k in ('sn', 'dark', 'u', 'v', 'pv', 'rr', 'ac')}; mi = []; s.n = 0; n, m = (230, 88) if hi else (64, 28); fn, fm = (30, 20) if hi else (9, 8)
        def ek(P, Fc, mt, **k):
            c = len(P); V.append(P); F.append(Fc + s.n); mi.append(np.full(len(Fc), mt)); s.n += c
            for a in A: A[a].append(np.broadcast_to(np.asarray(k.get(a, 0.), float), c))
        S, Y, Z, Fc, sn = body(n, m); az = .006 - .42 * S; ag = np.exp(-((Z - az) / .0022) ** 2) * smooth(.036 - S, 0, .006) * (sn < .8); sol = .176 + .022 * np.cos((Z + .01) / .075 * 1.5); kp = np.exp(-((S - sol) / .0024) ** 2) * smooth(.075 - np.abs(Z + .01), 0, .02); on = np.exp(-((S - .115 - .010 * np.cos((Z + .01) / .06 * 1.5)) / .0020) ** 2) * smooth(.05 - np.abs(Z + .012), 0, .02) * .45; bn = np.exp(-(((S - .026) / .0035) ** 2 + ((Z - .017) / .003) ** 2)) * .8; yc = np.exp(-((Z + .012 + .05 * np.exp(-((S - .45) / .25) ** 2)) / .0016) ** 2) * smooth(S, .20, .24) * (np.sin(S * 520) > .1) * .42; dark = np.clip(ag * .9 + kp * .8 + on + bn + yc, 0, 1) if hi else kp * .5; Y = Y * (1 + .055 * np.exp(-((S - sol + .013) / .014) ** 2) - .05 * kp); ek(np.stack([S, Y, Z], -1), Fc, 0, sn=sn * .5 + .5, dark=dark, ac=np.arcsin(np.clip(sn, -1, 1)))
        def yz(LE, TE, th, z0, sg=1):
            a, h, y, f, v, u = fin(LE, TE, th, fn, fm); ek(np.stack([a, y, z0 + sg * h], -1), f if sg > 0 else f[:, ::-1], 1, u=u, v=v)
        yz([(.500, -.012), (.515, .035), (.545, .080), (.556, .088)], [(.590, -.012), (.594, .012), (.588, .040), (.563, .0875)], .006, .076)
        yz([(.640, -.010), (.655, .025), (.680, .050), (.688, .054)], [(.755, -.010), (.752, .010), (.732, .026), (.695, .0535)], .005, -.054, -1)
        for sg in (1, -1): yz([(.822, .024), (.862, .048), (.930, .094), (.985, .128), (.996, .133)], [(.822, -.004), (.900, -.002), (.925, .030), (.962, .082), (.998, .1325)], .008, .004, sg)
        for sd in (-1, 1):
            a, h, y, f, v, u = fin([(.200, -.012), (.226, .020), (.285, .052), (.312, .058)], [(.206, -.022), (.236, -.006), (.285, .012), (.316, .056)], .004, fn, fm); dr = .95; ek(np.stack([a, sd * (.044 + (h + .010) * np.cos(dr) + .10 * (a - .2)) + y, -.046 - (h + .010) * np.sin(dr) * .8], -1), f if sd < 0 else f[:, ::-1], 1, u=u, v=v, pv=sd * v)
            a, h, y, f, v, u = fin([(.430, -.012), (.446, .020), (.482, .044), (.494, .047)], [(.448, -.014), (.470, .004), (.492, .020), (.4965, .0465)], .004, fn, fm); ek(np.stack([a, sd * (.020 + h * .55) + y, -.092 - h * .55], -1), f if sd < 0 else f[:, ::-1], 1, u=u, v=v)
            r = .0215 * (1.35 if genc else 1.); k, q = (26, 16) if hi else (12, 7); th = np.linspace(0, 2 * np.pi, k, endpoint=False); ph = np.linspace(0, np.pi * .5, q); T, H = np.meshgrid(th, ph, indexing='xy'); ex = .066; w = float(np.interp(ex, SEC[:, 0], SEC[:, 2])); ek(np.stack([ex + r * np.sin(H) * np.cos(T), sd * (w - .0095 + r * .62 * np.cos(H)), .014 + r * np.sin(H) * np.sin(T)], -1).reshape(-1, 3), grid_faces(q, k, True)[:, ::-sd], 2, rr=np.sin(H).ravel())
        s.R = np.vstack(V); A = {k: np.concatenate(v) for k, v in A.items()}; s.pv = A['pv']; s.o = mesh(name, s.R, np.vstack(F), None, dict(rest=s.R, **{k: v for k, v in A.items() if k != 'pv'}), parent=s.root); [s.o.data.materials.append(x) for x in s.mats]; s.o.data.polygons.foreach_set('material_index', np.concatenate(mi).astype(np.int32)); s.pose(0)
    def pose(s, t, amp=1., f=2.2, turn=0., pec=0.):
        S, Y, Z = s.R.T; e = .002; y = omur(S, t, amp, f, turn); dy = (omur(S + e, t, amp, f, turn) - omur(S - e, t, amp, f, turn)) / (2 * e); c = 1 / np.sqrt(1 + dy * dy); q = np.abs(s.pv) ** 1.3; Y = Y + np.sign(s.pv) * q * (.012 + .022 * pec); Z = Z + q * .012 * np.sin(2 * np.pi * 1.1 * t + np.sign(s.pv)); s.P = np.stack([.40 - (S - Y * dy * c), y + Y * c, Z], -1) * s.L; setco(s.o, s.P)
    def at(s, pos, yaw=0., pitch=0., roll=0.): s.root.location = pos; s.root.rotation_euler = (roll, -pitch, yaw)
class Suru:
    """aynı modelin fazlarını paylaşan sürü"""
    def __init__(s, n, amp=1., f=2.2, K=14, genc=False, seed=1):
        k = Kefal('sr', hi=False, genc=genc); s.f = f; s.K = K; s.me = []
        for i in range(K): k.pose(i / K / f, amp, f); me = k.o.data.copy(); s.me.append(me)
        bpy.data.objects.remove(k.o); s.r = np.random.default_rng(seed); s.o = []; s.ph = s.r.random(n)
        for i in range(n): o = bpy.data.objects.new('sr', s.me[0]); bpy.context.scene.collection.objects.link(o); s.o.append(o)
    def set(s, i, t, pos, yaw=0., pitch=0., L=1., roll=0., hiz=1.):
        o = s.o[i]; o.data = s.me[int(((t * s.f * hiz + s.ph[i]) % 1) * s.K) % s.K]; o.location = pos; o.rotation_euler = (roll, -pitch, yaw); o.scale = (L,) * 3
# ---------------- LARVA ----------------
class Larva:
    """yumurtadan yeni çıkmış yavru: saydam gövde, iri göz, besin kesesi"""
    def __init__(s, name='lv', L=1., hero=True, mats=None):
        s.L = L; s.root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(s.root); s.p = []; k = 1 if hero else .45; N_ = int(90 * k); M_ = int(32 * k) // 2 * 2; mt = mats or dict(b=cam_mat(name + 'b', (.80, .92, .86), .13, .85, .85), f=cam_mat(name + 'f', (.62, .86, .92), .07, .5, .8), y=doku(name + 'ys', (.95, .58, .16)), e=simple_mat(name + 'g', (.004, .005, .008), .08, caus=False), i=doku(name + 'i', (.62, .42, .22)), h=isik(name + 'h', (.25, .9, 1.))); s.m = mt
        sec = [(0, .004, .004, .004, .004), (.03, .006, .022, .024, .022), (.09, .008, .036, .042, .032), (.17, .006, .034, .040, .034), (.27, .004, .028, .034, .032), (.45, .004, .022, .029, .027), (.65, .004, .016, .023, .021), (.85, .004, .008, .013, .012), (1., .004, .001, .002, .002)]; P, F, q, sn = loft(sec, M_, N_, 2.); s.ek(P, F, mt['b'])
        fs = [(.22, .004, .0015, .030, .030), (.34, .004, .002, .050, .046), (.6, .004, .002, .056, .052), (.85, .004, .002, .058, .056), (.95, .004, .0015, .060, .058), (1.03, .004, .001, .040, .038), (1.05, .004, .001, .006, .006)]; P, F, q, sn = loft(fs, 12, N_, 2.); s.ek(P, F, mt['f'])
        P, F, q, sn = loft([(.10, -.030, .002, .002, .002), (.13, -.040, .034, .028, .030), (.21, -.046, .043, .034, .040), (.30, -.038, .026, .022, .024), (.40, -.026, .010, .009, .009), (.46, -.022, .001, .001, .001)], M_, 40, 2.); s.ek(P, F, mt['y']); P, F, q, sn = loft([(.10, .010, .002, .002, .002), (.2, .010, .008, .008, .008), (.6, .006, .006, .006, .006), (.97, .004, .001, .001, .001)], 10, N_, 2.); s.ek(P, F, mt['i'])
        for sd in (-1, 1): u, v = np.meshgrid(np.linspace(0, np.pi, 14), np.linspace(0, 2 * np.pi, 20, endpoint=False), indexing='ij'); r = .0215; s.ek(np.stack([.062 + r * np.sin(u) * np.cos(v), sd * .029 + r * .7 * np.sin(u) * np.sin(v), .016 + r * np.cos(u)], -1).reshape(-1, 3), grid_faces(14, 20, True), mt['e'])
        s.hc = None
        if hero:   # derideki su dengesi hücreleri
            r = np.random.default_rng(3); n = 150; ic = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0], [-1, 0, 0], [0, -1, 0], [0, 0, -1]]) * .0034; fc = np.array([[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 1], [5, 2, 1], [5, 3, 2], [5, 4, 3], [5, 1, 4]]); C = PchipInterpolator(np.array(sec)[:, 0], np.array(sec)[:, 1:]); x = np.concatenate([r.uniform(.12, .42, 90), r.uniform(.05, .8, 60)]); a = np.concatenate([r.uniform(3.4, 6.0, 90), r.uniform(0, 6.28, 60)]); q = C(x); yk = np.where((np.arange(n) < 90), np.interp(x, [.10, .13, .21, .30, .40, .46], [0, .035, .044, .027, .010, 0]), 0); cy = np.maximum(q[:, 1], yk) * np.cos(a); cz = q[:, 0] + np.where(np.sin(a) > 0, q[:, 2], q[:, 3] + yk * .95) * np.sin(a); P = (np.stack([x, cy * 1.02, cz * 1.02], -1)[:, None] + ic[None]).reshape(-1, 3); s.ek(P, (fc[None] + np.arange(n)[:, None, None] * 6).reshape(-1, 3), mt['h'], False)
        s.pose(0)
    def ek(s, P, F, m, sh=True): o = mesh('lv', P, F, m, dict(rest=P), smooth_=sh, parent=s.root); o.visible_shadow = False; s.p.append((o, P))
    def pose(s, t, amp=1., f=5., turn=0.):
        for o, R in s.p:
            S, Y, Z = R.T; g = lambda S: amp * (.004 + .075 * np.maximum(S, 0) ** 1.7) * np.sin(2 * np.pi * (S * .9 - f * t)) + turn * (S - .3) * np.abs(S - .3); dy = (g(S + .003) - g(S - .003)) / .006; c = 1 / np.sqrt(1 + dy * dy); setco(o, np.stack([.4 - (S - Y * dy * c), g(S) + Y * c, Z], -1) * s.L)
    def at(s, pos, yaw=0., pitch=0., roll=0.): s.root.location = pos; s.root.rotation_euler = (roll, -pitch, yaw)
def doku(name, col, rough=.35, em=.35):
    m, g = new_mat(name); tc = g.attr('rest').outputs['Vector']; c = g.mix(g.noise(tc, 30., 4), (*col, 1), (*[v * .55 for v in col], 1)); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', c); g.set(b, 'Roughness', rough); g.set(b, 'Emission Color', c); g.set(b, 'Emission Strength', em); finish(g, b.outputs[0]); return m
def isik(name, col, st=2.):
    m, g = new_mat(name); e = g.add('ShaderNodeEmission'); g.set(e, 0, (*col, 1)); g.set(e, 1, st); e.name = 'EM'; o = g.add('ShaderNodeOutputMaterial'); g.l.new(e.outputs[0], o.inputs[0]); return m
