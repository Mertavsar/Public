# Kangal balığı (Garra rufa): silindirik, küt burun, altta hilal ağız + yapışkan disk. Beni balığı (Cyprinion macrostomus): yüksek gövde, altta enine geniş ağız
from el import *
GS_ = np.array([(0, .004, .003, .003, .003), (.004, .004, .020, .014, .016), (.018, .004, .038, .029, .027), (.045, .005, .053, .043, .036), (.08, .005, .062, .053, .042), (.13, .004, .068, .061, .049), (.19, .002, .070, .067, .056), (.28, .001, .069, .071, .061), (.38, 0, .066, .071, .062), (.48, 0, .060, .066, .057), (.58, .001, .050, .058, .048), (.67, .002, .039, .050, .041), (.75, .003, .028, .044, .037), (.81, .003, .017, .041, .036), (.845, .003, .008, .040, .036), (.862, .003, .001, .036, .032)])
CS_ = np.array([(0, .006, .002, .002, .002), (.004, .006, .015, .012, .012), (.02, .006, .029, .030, .024), (.05, .006, .042, .056, .042), (.09, .004, .051, .078, .061), (.14, .002, .058, .099, .080), (.20, 0, .062, .118, .094), (.29, 0, .063, .131, .105), (.38, 0, .061, .128, .106), (.48, 0, .054, .111, .096), (.58, .001, .043, .087, .076), (.67, .003, .031, .064, .055), (.75, .004, .021, .048, .043), (.81, .004, .013, .043, .039), (.845, .004, .006, .042, .038), (.862, .004, .001, .036, .033)])
def kgovde(SC, n, m):
    q = np.linspace(0, 1, n) ** 1.25 * SC[-1, 0]; C = PchipInterpolator(SC[:, 0], SC[:, 1:])(q); th = np.linspace(0, 2 * np.pi, m, endpoint=False); c, sn = np.cos(th), np.sin(th)
    S = np.repeat(q[:, None], m, 1); Y = C[:, 1:2] * np.sign(c) * np.abs(c) ** .90; Z = C[:, :1] + np.where(sn > 0, C[:, 2:3] * sn, C[:, 3:4] * np.sign(sn) * np.abs(sn) ** .72); return S.ravel(), Y.ravel(), Z.ravel(), grid_faces(n, m, True), np.tile(sn, n)
def kmat(name, tur):
    m, g = new_mat(name); R = g.attr('rest').outputs['Vector']; sp = g.add('ShaderNodeSeparateXYZ', i_0=R); x, y, z = sp.outputs[:3]; sn = g.attr('sn').outputs['Fac']; dk = g.attr('dark').outputs['Fac']; rn = g.add('ShaderNodeObjectInfo').outputs['Random']; mu = lambda *k: k[0] if len(k) == 1 else g.math('MULTIPLY', k[0], mu(*k[1:]))
    a = g.math('MULTIPLY', x, 46. if tur == 'g' else 50.); b = g.math('MULTIPLY', g.attr('ac').outputs['Fac'], 4.6 if tur == 'g' else 6.); cv = g.add('ShaderNodeCombineXYZ'); g.set(cv, 0, g.math('ADD', a, b)); g.set(cv, 1, g.math('SUBTRACT', a, b)); sc = g.voro(cv.outputs[0], 1., 'F1', 0.); ds = sc.outputs['Distance']; cid = g.add('ShaderNodeSeparateColor', i_0=sc.outputs['Color']).outputs[0]; pul = g.ramp(x, [(.175, (0, 0, 0)), (.215, (1, 1, 1))])
    h = g.math('ADD', sn, g.math('MULTIPLY', g.math('SUBTRACT', g.noise(R, 20., 4), .5), .26))
    if tur == 'g': c = g.ramp(h, [(.0, (.74, .64, .46)), (.16, (.62, .47, .27)), (.30, (.30, .215, .105)), (.50, (.155, .118, .062)), (.75, (.088, .072, .042)), (1., (.048, .042, .028))]); L = .80; met = .16
    else: c = g.ramp(h, [(.0, (.92, .90, .82)), (.20, (.86, .82, .64)), (.42, (.68, .63, .42)), (.60, (.40, .40, .24)), (.78, (.16, .185, .11)), (1., (.075, .095, .06))]); L = .6; met = .55
    c = g.mix(g.math('MULTIPLY', rn, .35), c, g.mix(1., c, (.80, .88, .80, 1), 'MULTIPLY')); kn = g.ramp(ds, [(.38, (0, 0, 0)), (.66, (1, 1, 1))]); c = g.mix(mu(kn, pul, g.ramp(sn, [(.12, (.1, .1, .1)), (.35, (1, 1, 1))]), .45), c, (.10, .08, .045, 1))
    lk = g.ramp(g.noise(R, 38., 3, .7), [(.60, (0, 0, 0)), (.68, (1, 1, 1))]); c = g.mix(mu(lk, g.ramp(sn, [(.30, (0, 0, 0)), (.48, (1, 1, 1))]), L), c, (.055, .042, .025, 1))
    if tur == 'g': bn_ = g.ramp(g.noise(R, 17., 4, .72), [(.47, (0, 0, 0)), (.57, (1, 1, 1))]); c = g.mix(mu(bn_, pul, g.ramp(sn, [(.22, (0, 0, 0)), (.42, (1, 1, 1))]), .72), c, (.026, .021, .014, 1))
    ku = g.math('EXPONENT', g.math('MULTIPLY', g.math('ADD', g.math('POWER', g.math('MULTIPLY', g.math('SUBTRACT', x, .815), 32.), 2.), g.math('POWER', g.math('MULTIPLY', g.math('SUBTRACT', z, .004), 42.), 2.)), -1.)); c = g.mix(mu(ku, .85 if tur == 'g' else .35), c, (.035, .028, .018, 1))
    # ağız ve dudak pembesi
    al = mu(g.ramp(sn, [(.10, (1, 1, 1)), (.26, (0, 0, 0))]), g.ramp(x, [(.02, (1, 1, 1)), (.13, (0, 0, 0))])); c = g.mix(mu(al, .6), c, (.80, .50, .38, 1)); c = g.mix(dk, c, (.022, .014, .010, 1))
    hh = g.math('SUBTRACT', mu(g.math('SUBTRACT', 1., ds), pul), g.math('MULTIPLY', dk, 1.5)); b_ = g.add('ShaderNodeBsdfPrincipled'); g.set(b_, 'Base Color', c); g.set(b_, 'Metallic', mu(g.math('SUBTRACT', 1., dk), pul, met)); g.set(b_, 'Roughness', g.math('MULTIPLY_ADD', cid, .10, .27)); g.set(b_, 'Normal', g.bump(hh, .28, .004)); g.set(b_, 'Specular IOR Level', .6); g.set(b_, 'Coat Weight', .25); g.set(b_, 'Emission Color', c); g.set(b_, 'Emission Strength', g.math('MULTIPLY_ADD', caustic(g), .30, .12) if FOG['on'] else .06); finish(g, b_.outputs[0]); return m
def kyuz(name, tur):
    m, g = new_mat(name); u = g.attr('u').outputs['Fac']; v = g.attr('v').outputs['Fac']; w = g.math('MULTIPLY_ADD', g.math('SINE', g.math('MULTIPLY', u, 85.)), .5, .5); A, B = ((.42, .30, .13, 1), (.17, .115, .05, 1)) if tur == 'g' else ((.72, .62, .38, 1), (.38, .32, .17, 1)); c = g.mix(w, A, B); b = pbr(g, c, .4, spec=.5, caus=False); tl = g.add('ShaderNodeBsdfTranslucent'); g.set(tl, 0, (.85, .64, .34, 1)); a = g.add('ShaderNodeMixShader'); g.set(a, 0, .45); g.l.new(b, a.inputs[1]); g.l.new(tl.outputs[0], a.inputs[2]); tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY_ADD', w, .24, g.math('MULTIPLY_ADD', v, -.20, .66))); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(a.outputs[0], mx.inputs[2]); finish(g, mx.outputs[0]); return m
def kgoz():
    m, g = new_mat('kgoz'); r = g.attr('rr').outputs['Fac']; c = g.ramp(r, [(.48, (.003, .003, .004)), (.55, (.86, .58, .20)), (.75, (.60, .42, .18)), (.96, (.12, .09, .05))]); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', c); g.set(b, 'Roughness', .06); g.set(b, 'Coat Weight', 1.); g.set(b, 'Emission Color', c); g.set(b, 'Emission Strength', .20); finish(g, b.outputs[0]); return m
def dudak(name='dud'):
    m, g = new_mat(name); R = g.attr('rest').outputs['Vector']; c = g.mix(g.noise(R, 160., 3), (.88, .56, .44, 1), (.68, .36, .28, 1)); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', c); g.set(b, 'Roughness', .32); g.set(b, 'Normal', g.bump(g.voro(R, 260., 'F1').outputs['Distance'], .6, .003)); g.set(b, 'Emission Color', c); g.set(b, 'Emission Strength', .22); finish(g, b.outputs[0]); return m
def boru(P, r, k=8):
    """P: (n,3) eğri, r: yarıçap (n)"""
    T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; A = np.cross(T, [0, 0, 1.]); A /= np.linalg.norm(A, axis=1)[:, None] + 1e-9; B_ = np.cross(T, A); th = np.linspace(0, 2 * np.pi, k, endpoint=False); return (P[:, None] + (A[:, None] * np.cos(th)[None, :, None] + B_[:, None] * np.sin(th)[None, :, None]) * np.asarray(r)[:, None, None]).reshape(-1, 3), grid_faces(len(P), k, True)
class Kb(Kefal):
    """tur 'g': Kangal balığı, 'c': beni balığı"""
    def __init__(s, name='kb', L=1., tur='g', hi=True, mats=None):
        s.L = L; s.root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(s.root); s.mats = mats or (kmat(name, tur), kyuz(name + 'y', tur), kgoz(), dudak(name + 'd')); V = []; F = []; A = {k: [] for k in ('sn', 'dark', 'u', 'v', 'pv', 'rr', 'ac')}; mi = []; s.n = 0; n, m = (240, 96) if hi else (60, 26); fn, fm = (30, 20) if hi else (9, 8); SC = GS_ if tur == 'g' else CS_
        def ek(P, Fc, mt, **k):
            c = len(P); V.append(P); F.append(Fc + s.n); mi.append(np.full(len(Fc), mt)); s.n += c
            for a in A: A[a].append(np.broadcast_to(np.asarray(k.get(a, 0.), float), c))
        S, Y, Z, Fc, sn = kgovde(SC, n, m); W_ = PchipInterpolator(SC[:, 0], SC[:, 1:]); gz = tur == 'g'; zt = lambda x: W_(x)[..., 0] - W_(x)[..., 3]
        sol = .178 + .018 * np.cos((Z + .005) / .075 * 1.5); kp = np.exp(-((S - sol) / .0026) ** 2) * smooth(.085 - np.abs(Z + .01), 0, .03); on = np.exp(-((S - .128 - .010 * np.cos((Z + .01) / .06 * 1.5)) / .0022) ** 2) * smooth(.05 - np.abs(Z + .012), 0, .02) * .4; bn = np.exp(-(((S - .036) / .0045) ** 2 + ((Z - .034) / .0035) ** 2)) * .85; bb = np.exp(-(((S - .204) / .008) ** 2 + ((Z - .030) / .013) ** 2)) * (.8 if gz else 0)
        x0 = .030 if gz else .020; hw = .036 if gz else .024; mk = x0 + .42 * Y ** 2 / hw * (1 if gz else .35); ag = np.exp(-((S - mk) / .0030) ** 2) * (np.abs(Y) < hw) * (sn < -.3); dark = np.clip(kp * .75 + on + bn + bb + ag * .95, 0, 1) if hi else np.clip(kp * .5 + bb, 0, 1); Y2 = Y * (1 + .05 * np.exp(-((S - sol + .013) / .014) ** 2) - .05 * kp); ek(np.stack([S, Y2, Z], -1), Fc, 0, sn=sn * .5 + .5, dark=dark, ac=np.arcsin(np.clip(sn, -1, 1)))
        if hi:   # dudaklar, bıyıklar, disk
            q = np.linspace(-1, 1, 40); yy = q * hw * .92; xx = x0 - .005 + .42 * yy ** 2 / hw * (1 if gz else .35); P, f = boru(np.stack([xx, yy, zt(xx) + .0015 - .004 * 0 + np.abs(q) ** 4 * .010], -1), .0042 * (1 - q ** 6) + .0006, 12); ek(P, f, 3 if gz else 0, sn=.12)
            xx = xx + .0105; P, f = boru(np.stack([xx, yy * .86, zt(xx) + .002 + np.abs(q) ** 4 * .010], -1), .0032 * (1 - q ** 6) + .0006, 12); ek(P, f, 3, sn=.12)
            for sd in (-1, 1):
                for x_, y_, l in (((.016, .026, .030), (.046, .041, .026)) if gz else ((.030, .030, .022),)): u = np.linspace(0, 1, 14); ek(*(lambda r: (r[0], r[1]))(boru(np.stack([x_ + l * u * .75, sd * (y_ + l * .45 * u), float(zt(x_)) + .013 - l * .75 * u ** 1.4], -1), .0030 * (1 - u) + .0007, 8)), 0, sn=.35)
            if gz:
                a = np.linspace(0, 2 * np.pi, 48, endpoint=False); rr = np.array([0, .35, .62, .72, .82, .92, 1., 1.04]); hz = np.array([.0035, .0040, .0030, .0005, .0035, .0055, .0030, -.004]); X = .073 + rr[:, None] * .0205 * np.cos(a); Yy = rr[:, None] * .0300 * np.sin(a); Zz = zt(X) - hz[:, None]; ek(np.stack([X, Yy, Zz], -1).reshape(-1, 3), grid_faces(8, 48, True)[:, ::-1], 3, dark=0)
        def yz(LE, TE, th, z0, sg=1): a, h, y, f, v, u = fin(LE, TE, th, fn, fm); ek(np.stack([a, y, z0 + sg * h], -1), f if sg > 0 else f[:, ::-1], 1, u=u, v=v)
        if gz:
            yz([(.355, -.010), (.372, .035), (.408, .078), (.422, .084)], [(.468, -.012), (.470, .014), (.460, .044), (.4295, .0835)], .006, .064); yz([(.640, -.010), (.655, .024), (.684, .050), (.694, .054)], [(.700, -.010), (.708, .012), (.712, .034), (.7015, .0535)], .005, -.040, -1); kq, dq, w = (.830, .030, .012), 1.1, .046
        else:
            yz([(.330, -.012), (.350, .055), (.392, .112), (.402, .118)], [(.520, -.014), (.512, .016), (.478, .040), (.410, .1175)], .008, .118); yz([(.625, -.012), (.645, .030), (.680, .062), (.690, .066)], [(.715, -.012), (.718, .010), (.718, .036), (.698, .0655)], .005, -.062, -1); kq, dq, w = (.822, .030, .014), .95, .040
        for sg in (1, -1): yz([(.828, .030), (.870, .056), (.930, .090), (.972, .110), (.984, .113)], [(.830, -.004), (.905, -.002), (.936, .030), (.965, .076), (.987, .1125)], .008, .003, sg)
        zp = -.040 if gz else -.055
        for sd in (-1, 1):
            a, h, y, f, v, u = fin([(.188, -.012), (.214, .026), (.272, .066), (.300, .072)], [(.196, -.026), (.230, -.012), (.288, .016), (.305, .070)], .005, fn, fm); ek(np.stack([a, sd * (w + (h + .010) * np.cos(.45 if gz else .9) + .10 * (a - .2)) + y, zp - (h + .010) * np.sin(.45 if gz else .9) * .8], -1), f if sd < 0 else f[:, ::-1], 1, u=u, v=v, pv=sd * v)
            a, h, y, f, v, u = fin([(.425, -.012), (.442, .022), (.482, .052), (.496, .055)], [(.446, -.014), (.470, .004), (.496, .024), (.4995, .0545)], .005, fn, fm); ek(np.stack([a, sd * (.026 + h * (.85 if gz else .55)) + y, (-.055 if gz else -.092) - h * (.3 if gz else .55)], -1), f if sd < 0 else f[:, ::-1], 1, u=u, v=v)
            r = .0150 if gz else .0185; k, q = (26, 16) if hi else (12, 7); th = np.linspace(0, 2 * np.pi, k, endpoint=False); ph = np.linspace(0, np.pi * .5, q); T, H = np.meshgrid(th, ph, indexing='xy'); ex = .082 if gz else .070; ez = .028 if gz else .026; c_ = W_(ex); w_ = float(c_[1]) * max(0., 1 - ((ez - c_[0]) / c_[2]) ** 2) ** .45; ek(np.stack([ex + r * np.sin(H) * np.cos(T), sd * (w_ - .0060 + r * .60 * np.cos(H)), ez + r * np.sin(H) * np.sin(T)], -1).reshape(-1, 3), grid_faces(q, k, True)[:, ::-sd], 2, rr=np.sin(H).ravel())
        s.R = np.vstack(V); A = {k: np.concatenate(v) for k, v in A.items()}; s.pv = A['pv']; s.o = mesh(name, s.R, np.vstack(F), None, dict(rest=s.R, **{k: v for k, v in A.items() if k != 'pv'}), parent=s.root); [s.o.data.materials.append(x) for x in s.mats]; s.o.data.polygons.foreach_set('material_index', np.concatenate(mi).astype(np.int32)); s.pose(0)
class KSuru(Suru):
    def __init__(s, n, tur='g', amp=1., f=2.6, K=12, seed=1, mats=None, hi=False):
        k = Kb('ksr', tur=tur, hi=hi, mats=mats); s.mats = k.mats; s.f = f; s.K = K; s.me = []
        for i in range(K): k.pose(i / K / f, amp, f); s.me.append(k.o.data.copy())
        bpy.data.objects.remove(k.o); s.r = np.random.default_rng(seed); s.o = []; s.ph = s.r.random(n)
        for i in range(n): o = bpy.data.objects.new('ksr', s.me[0]); bpy.context.scene.collection.objects.link(o); s.o.append(o)
    def yon(s, i, t, bas, d, L=1., roll=0., hiz=1.):
        """burun ucu 'bas' noktasında, bakış yönü d"""
        d = np.asarray(d, float); d = d / (np.linalg.norm(d) + 1e-9); p = np.asarray(bas) - d * .40 * L; s.set(i, t, p, math.atan2(d[1], d[0]), math.asin(max(-1, min(1, d[2]))), L, roll, hiz)
