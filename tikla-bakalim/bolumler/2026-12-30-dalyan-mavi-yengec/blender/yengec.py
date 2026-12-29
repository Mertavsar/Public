# mavi yengeç (Callinectes sapidus): oranlar ve renkler üstten çekilmiş gerçek fotoğraftan ölçüldü. Birim: kabuk genişliği (diken ucundan uca) = 1. x ileri, y sol, z yukarı
from insan import *
def _cok(P, n): P = np.asarray(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; q = np.linspace(0, d[-1], n); return np.stack([np.interp(q, d, P[:, i]) for i in range(P.shape[1])], 1)
def kabuk_yarim():
    """ön ortadan arka ortaya: alın dişleri, göz oyuğu, 8 kenar dişi, büyük yan diken, arka kenar"""
    P = [(.212, 0), (.222, .018), (.210, .034), (.226, .050), (.206, .070), (.186, .098), (.192, .118), (.214, .140)]; a = np.array([(.212, .150), (.196, .205), (.165, .258), (.128, .302), (.088, .336), (.044, .362)]); a = _cok(a, 9)
    for i in range(8): p, q = a[i], a[i + 1]; n = np.array([q[1] - p[1], -(q[0] - p[0])]); n /= np.linalg.norm(n); P += [tuple(p), tuple(p + (q - p) * .52 + n * .030)]
    return np.array(P + [(.040, .366), (.018, .400), (-.004, .452), (-.018, .500), (-.034, .452), (-.052, .398), (-.070, .352), (-.110, .296), (-.158, .232), (-.196, .180), (-.212, .150), (-.220, .10), (-.222, 0)])
def _halka(n):
    H = _cok(kabuk_yarim(), n); return np.r_[H, (H * [1, -1])[-2:0:-1]]
def govde_ag():
    n = 520; O = _halka(n); m = len(O); c = np.array([-.02, 0]); s = np.r_[np.linspace(0.002, .80, 34), np.linspace(.82, 1., 16)]; S, I = np.meshgrid(s, np.arange(m), indexing='ij'); P = c + (O[I] - c) * S[..., None]; x, y = P[..., 0], P[..., 1]; b = np.where(x > -.02, .235, .200); el = (np.abs((x + .02) / b) ** 2.3 + np.abs(y / .385) ** 2.3) ** (1 / 2.3); d = np.clip(1 - el ** 2.6, 0, 1); inc = .010 * np.clip((1 - S) / .12, 0, 1) ** .5 + .002
    zu = .112 * d ** .62 * (1 + .25 * x) + inc; g = lambda x0, y0, sx, sy, a: a * np.exp(-((x - x0) / sx) ** 2 - ((np.abs(y) - y0) / sy) ** 2)
    zu = zu + g(.03, .10, .055, .045, .011) + g(-.09, .11, .07, .05, .012) + g(-.10, 0, .08, .045, .008) + g(.10, .05, .05, .035, .007) + g(-.015, .245, .045, .06, .010) - g(-.028, .075, .012, .055, .010) - g(-.035, .165, .10, .010, .009) - g(.055, 0, .008, .10, .006) - g(-.10, .058, .06, .007, .005)
    al = np.clip(1 - el ** 3.2, 0, 1); zd = -.125 * al ** .55 * (1 - .6 * np.clip(-x - .08, 0, .2) / .2) - .004; F = grid_faces(len(s), m, True); T = np.stack([x, y, zu], -1).reshape(-1, 3); A = np.stack([x, y, np.minimum(zd, zu - .003)], -1).reshape(-1, 3); k = len(T); Fb = F[:, ::-1] + k
    last = (len(s) - 1) * m; q = np.arange(m); q2 = (q + 1) % m; Fr = np.stack([last + q, last + q2, k + last + q2, k + last + q], -1); Fr = Fr[:, ::-1]; e = S.ravel(); return np.r_[T, A], np.r_[F, Fb, Fr], np.r_[e, e], np.r_[np.zeros(k), np.ones(k)]
MAV, YES, KIR, KRM, KOY = (.050, .185, .42), (.075, .105, .070), (.46, .125, .060), (.62, .60, .52), (.040, .047, .026)
def _r(a, b, w): w = np.clip(w, 0, 1)[:, None]; return a * (1 - w) + b * w
def lofty(sec, m=20, n=30, ex=2.2): P, F, q, sn = loft(sec, m, n, ex); return P, F, q, sn
def koni(p, d, L, r): d = np.asarray(d, float); d /= np.linalg.norm(d); return tup([p, np.asarray(p) + d * L * .55, np.asarray(p) + d * L], [r, r * .55, r * .08], None, (.3, .9, .2) if abs(d[1]) < .8 else (1, 0, .2), 7, 8)
class Parca:
    """eklem kemiğine bağlı sert parça: ağ + köşe rengi, kemik ekseni +x"""
    def __init__(s): s.V = []; s.F = []; s.C = []; s.n = 0
    def ek(s, V, F, C): C = np.broadcast_to(np.asarray(C, float), (len(V), 3)); s.V.append(V); s.F.append(F + s.n); s.C.append(C); s.n += len(V); return s
    def al(s): return np.concatenate(s.V), np.concatenate(s.F), np.concatenate(s.C)
def renk(P, q, sn, a, b, uc=None, u0=.8, u1=.95):
    """üst a (zeytin), alt/yan b (mavi), uca doğru uc"""
    C = _r(np.tile(np.array(a, float), (len(P), 1)), np.array(b, float)[None], smooth(-sn, -.55, .35)); return C if uc is None else _r(C, np.array(uc, float)[None], smooth(q, u0, u1))
class Yengec:
    def __init__(s, disi=True, pismis=False, yumurta=False, olcek=1., parlak=.34, yavru=False, isik=0.):
        s.isik = isik
        s.r = bpy.data.objects.new('yengec', None); bpy.context.scene.collection.objects.link(s.r); s.olc = olcek; s.r.scale = (olcek,) * 3; pal = dict(mav=MAV, yes=YES, uc=KIR if disi else (.16, .22, .42)); s.pal = pal; yes, mav, uc = pal['yes'], pal['mav'], pal['uc']
        V, F, e, alt = govde_ag(); x, y, z = V.T; ya = np.abs(y); C = np.tile(np.array(KOY), (len(V), 1)); C = _r(C, np.array([(.085, .105, .055)]), smooth(np.hypot((x + .13) / .10, (ya - .20) / .10), 1.1, .2) * .8); C = _r(C, np.array([(.035, .075, .11)]), smooth(np.hypot((x + .15) / .05, (ya - .16) / .05), 1., .1) * .8); C = _r(C, np.array([(.10, .13, .10)]), smooth(e, .86, .97) * .55); C = _r(C, np.array([KIR]), smooth(ya, .385, .45) * .95); C = _r(C, np.array([(.36, .16, .09)]), smooth(e, .955, .995) * (x > .03) * .8); k = np.array([KRM]); Ca = _r(np.tile(k, (len(V), 1)), np.array([(.20, .34, .46)]), smooth(e, .72, .95) * .75); Ca = _r(Ca, np.array([KIR]), smooth(ya, .41, .46)); C = np.where(alt[:, None] > .5, Ca, C)
        s.mat = s.kabuk_mat(pismis, parlak); s.govde = mesh('kabuk', V, F, s.mat, dict(rst=V, renk=C, pur=np.where(alt > .5, .25, 1.)), parent=s.r)
        # alt ağız parçaları, gözler, duyargalar, göbek kapağı
        q = Parca()
        for k in (1, -1):
            V, F = top((.175, k * .043, -.045), (.030, .036, .055), rotm(0, .35), 10, 14); q.ek(V, F, (.42, .47, .45)); V, F = top((.150, k * .098, -.048), (.030, .030, .035), None, 10, 14); q.ek(V, F, (.30, .42, .48)); V, F = tup([(.200, k * .060, .010), (.225, k * .070, .016), (.262, k * .095, .020)], [.007, .004, .0015], None, (0, 0, 1), 10, 7); q.ek(V, F, (.30, .22, .13)); V, F = tup([(.215, k * .030, .012), (.245, k * .032, .034), (.258, k * .036, .024)], [.006, .003, .002], None, (0, 1, .1), 10, 7); q.ek(V, F, (.24, .24, .20))
        for i in range(5):
            w = (.105 if disi else .045) * (1 - .10 * i - .035 * i * i * .6); V, F = top((-.150 + .048 * i, 0, -.092 - .010 * i), (.030, w, .014), None, 9, 22); q.ek(V, F, (.58, .57, .50))
        V, F, C = q.al(); mesh('alt', V, F, s.mat, dict(rst=V, renk=C, pur=np.zeros(len(V))), parent=s.r); sap = Parca()
        for k in (1, -1): V, F = tup([(.165, k * .100, .012), (.186, k * .118, .034), (.196, k * .128, .046)], [.012, .011, .013], None, (0, 1, .1), 10, 10); sap.ek(V, F, (.22, .20, .15))
        V, F, C = sap.al(); mesh('sap', V, F, s.mat, dict(rst=V, renk=C, pur=np.zeros(len(V))), parent=s.r); gm, g = new_mat('goz'); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', (.012, .010, .010, 1)); g.set(b, 'Roughness', .07); g.set(b, 'Coat Weight', 1.); finish(g, b.outputs[0]); mesh('goz', *toplu([top((.202, k * .133, .056), (.0165, .0175, .0205), rotm(k * .5, -.3), 14, 18) for k in (1, -1)]), gm, parent=s.r); s.goz = V3(.20, 0, .055)
        s.P = {}; s._kur(yes, mav, uc); L = []; b = 0; Fs = []; Cs = []; Rs = []; s.sira = []
        for nm in s.bag: V, F, C = s.P[nm[0]]; s.sira.append((nm[1], nm[2], V, b)); Fs.append(F + b); Cs.append(C); Rs.append(V + np.array([b * .0011, 0, 0])); b += len(V)
        s.N = b; s.uz = mesh('uzuv', np.concatenate(Rs), np.concatenate(Fs), s.mat, dict(rst=np.concatenate(Rs), renk=np.concatenate(Cs), pur=np.full(b, .35)), parent=s.r)
        if yumurta:
            Vn, Fn = ikure_(2); q_ = np.random.default_rng(2); n = 2600; d = q_.normal(0, 1, (n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; c = d * [.135, .185, .100] * (1 + q_.normal(0, .025, (n, 1))) + [-.055, 0, -.155]; c = c[c[:, 2] < -.085]; n = len(c); r = q_.uniform(.0075, .0100, n); m, g = new_mat('yumurta'); g_ = g.attr('t').outputs['Fac']; cc = g.mix(g_, (.72, .23, .022, 1), (.95, .46, .07, 1)); bb = g.add('ShaderNodeBsdfPrincipled'); g.set(bb, 'Base Color', cc); g.set(bb, 'Roughness', .22); g.set(bb, 'Subsurface Weight', .3); g.set(bb, 'Subsurface Radius', (.02, .01, .004))
            if FOG['on']: g.set(bb, 'Emission Color', cc); g.set(bb, 'Emission Strength', g.math('MULTIPLY_ADD', caustic(g), .5, .10))
            finish(g, bb.outputs[0]); s.yum = mesh('yumurta', (c[:, None] + Vn[None] * r[:, None, None]).reshape(-1, 3), (Fn[None] + np.arange(n)[:, None, None] * len(Vn)).reshape(-1, 3), m, dict(t=np.repeat(q_.random(n), len(Vn))), parent=s.r); mesh('yumic', *top((-.055, 0, -.150), (.130, .180, .095)), simple_mat('yi', (.42, .12, .015), .6), parent=s.r)
        s.yuru(0)
    def kabuk_mat(s, pis, parlak):
        m, g = new_mat('yengec'); R = g.attr('rst').outputs['Vector']; c = g.attr('renk').outputs['Vector']; pu = g.attr('pur').outputs['Fac']; n = g.noise(R, 11., 5, .6); n2 = g.noise(R, 60., 3); c = g.mix(1., c, g.ramp(n, [(.30, (.62, .62, .62)), (.55, (1., 1., 1.)), (.75, (1.45, 1.38, 1.15))]), 'MULTIPLY'); c = g.mix(g.math('MULTIPLY', g.ramp(n2, [(.50, (0, 0, 0)), (.70, (1, 1, 1))]), .22), c, (.20, .20, .13, 1))
        if pis: c = g.mix(.93, c, g.ramp(n, [(.3, (.52, .055, .012)), (.55, (.78, .13, .025)), (.75, (.90, .28, .07))]))
        v = g.voro(R, 150., 'F1').outputs['Distance']; h = g.math('ADD', g.math('MULTIPLY', g.ramp(v, [(.0, (1, 1, 1)), (.45, (0, 0, 0))]), g.math('MULTIPLY', pu, .55)), g.math('MULTIPLY', g.noise(R, 38., 4), .5)); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', c); g.set(b, 'Roughness', g.math('MULTIPLY_ADD', n2, .22, parlak - .05)); g.set(b, 'Normal', g.bump(h, .5, .008)); g.set(b, 'Specular IOR Level', .6); g.set(b, 'Coat Weight', .18); g.set(b, 'Coat Roughness', .2)
        if FOG['on']: g.set(b, 'Emission Color', c); g.set(b, 'Emission Strength', g.math('MULTIPLY_ADD', caustic(g), .8, .16))
        elif s.isik: g.set(b, 'Emission Color', g.mix(.18, c, (.35, .5, .6, 1))); g.set(b, 'Emission Strength', s.isik)
        finish(g, b.outputs[0]); return m
    def _kur(s, yes, mav, uc):
        ac = (.30, .43, .50); s.bag = []
        for k in (1, -1):
            # kıskaç: üst kol, dirsek, avuç + sabit parmak, oynar parmak
            p = Parca(); V, F, q, sn = lofty([(0, 0, .022, .020, .020), (.04, 0, .040, .032, .034), (.16, .004, .048, .040, .040), (.25, .004, .042, .036, .036), (.275, 0, .024, .022, .022), (.285, 0, .004, .004, .004)], 24, 34); p.ek(V, F, renk(V, q, sn, yes, (.045, .21, .52))); [p.ek(*koni((x, -k * .040, .008), (.35, -k * 1., .1), .040, .011), (.32, .14, .09)) for x in (.11, .165, .225)]; s.P['ust', k] = p.al()
            p = Parca(); V, F = top((.040, 0, 0), (.052, .046, .042), None, 14, 20); sn = V[:, 2] / .042; p.ek(V, F, renk(V, V[:, 0] * 0, sn, yes, (.06, .22, .48))); p.ek(*koni((.045, k * .035, .018), (.5, k * 1., .3), .038, .012), (.32, .14, .09)); p.ek(*koni((.050, -k * .035, .012), (.5, -k * 1., .2), .030, .010), (.32, .14, .09)); s.P['dir', k] = p.al()
            p = Parca(); V, F, q, sn = lofty([(0, 0, .020, .020, .020), (.03, 0, .046, .046, .042), (.12, .002, .056, .062, .056), (.20, -.004, .050, .056, .050), (.245, -.020, .036, .030, .034), (.31, -.030, .024, .020, .022), (.38, -.026, .014, .013, .013), (.425, -.012, .005, .005, .005), (.430, -.010, .001, .001, .001)], 28, 60); C = _r(np.tile(np.array(yes), (len(V), 1)), np.array([(.050, .23, .56)]), smooth(-sn, -.35, .45)); C = _r(C, np.array([(.50, .56, .60)]), smooth(np.abs(V[:, 1]) * 0 + (V[:, 0]), .17, .24) * smooth(-sn, -.5, .5) * .6); C = _r(C, np.array([uc]), smooth(V[:, 0], .27, .33)); p.ek(V, F, C)
            for i, x in enumerate(np.linspace(.245, .400, 9)): V, F = top((x, 0, float(np.interp(x, [.245, .31, .38, .425], [.010, -.010, -.014, -.008]))), (.0095 - .0005 * i, .0065 - .0003 * i, .0065 - .0004 * i), None, 7, 9); p.ek(V, F, (.50, .40, .36))
            p.ek(*koni((.04, 0, .038), (.8, 0, .8), .034, .011), (.32, .14, .09)); s.P['avc', k] = p.al()
            p = Parca(); V, F, q, sn = lofty([(-.012, 0, .008, .010, .010), (0, 0, .026, .024, .022), (.06, .014, .022, .019, .019), (.13, .012, .016, .013, .013), (.185, -.006, .007, .006, .006), (.198, -.014, .001, .001, .001)], 20, 34); p.ek(V, F, _r(renk(V, q, sn, yes, (.06, .20, .42)), np.array([uc]), smooth(V[:, 0], .01, .07))); [p.ek(*top((x, 0, float(np.interp(x, [0, .06, .13, .185], [-.021, -.004, -.001, -.012]))), (.0085, .006, .0060), None, 6, 8), (.50, .38, .33)) for x in np.linspace(.03, .165, 7)]; s.P['prm', k] = p.al()
            for i in range(3):
                o = 1 - .06 * i; p = Parca(); V, F, q, sn = lofty([(0, 0, .016, .016, .016), (.03, 0, .024, .022, .022), (.13, 0, .026, .021, .021), (.215, 0, .020, .018, .018), (.24, 0, .006, .006, .006)], 16, 26); p.ek(V * [o, 1, 1], F, renk(V, q, sn, (.12, .19, .19), ac)); s.P['bac', k, i] = p.al()
                p = Parca(); V, F, q, sn = lofty([(-.010, 0, .006, .006, .006), (.0, 0, .019, .018, .018), (.055, .004, .021, .017, .017), (.075, .004, .015, .014, .014), (.09, .004, .020, .015, .015), (.17, .008, .019, .012, .012), (.215, .006, .012, .010, .010), (.23, .005, .014, .010, .010), (.32, -.012, .009, .007, .007), (.40, -.044, .001, .001, .001)], 16, 56); p.ek(V * [o, 1, 1], F, _r(renk(V, q, sn, (.10, .20, .23), ac), np.array([(.40, .22, .13)]), smooth(V[:, 0], .30, .37))); s.P['alt', k, i] = p.al()
            p = Parca(); V, F, q, sn = lofty([(0, 0, .020, .020, .020), (.03, 0, .034, .028, .028), (.085, 0, .034, .026, .026), (.105, 0, .022, .020, .020), (.12, 0, .036, .026, .026), (.165, 0, .034, .024, .024), (.18, 0, .006, .006, .006)], 18, 40); p.ek(V, F, renk(V, q, sn, (.16, .21, .17), (.42, .48, .44))); s.P['kr1', k] = p.al()
            p = Parca(); V, F, q, sn = lofty([(-.006, 0, .010, .008, .008), (.005, 0, .030, .015, .015), (.045, 0, .053, .012, .012), (.085, 0, .040, .010, .010), (.095, 0, .016, .007, .007)], 26, 26, 2.); p.ek(V, F, renk(V, q, sn, (.12, .19, .18), (.40, .46, .42))); s.P['kr2', k] = p.al()
            p = Parca(); V, F, q, sn = lofty([(-.004, 0, .010, .006, .006), (.012, 0, .034, .0075, .0075), (.06, 0, .053, .0065, .0065), (.105, 0, .047, .005, .005), (.135, 0, .028, .004, .004), (.147, 0, .004, .002, .002)], 30, 34, 2.); kn = np.abs(np.cos(np.arctan2(V[:, 2] / .006, V[:, 1] / (np.abs(V[:, 1]).max() + 1e-6)))); p.ek(V, F, _r(np.tile(np.array([(.20, .27, .36)]), (len(V), 1)), np.array([(.40, .30, .17)]), smooth(q, .84, .97) * .8)); s.P['kr3', k] = p.al()
            s.bag += [(('ust', k), 'ust', k), (('dir', k), 'dir', k), (('avc', k), 'avc', k), (('prm', k), 'prm', k)] + [((a, k, i), a + str(i), k) for i in range(3) for a in ('bac', 'alt')] + [(('kr1', k), 'kr1', k), (('kr2', k), 'kr2', k), (('kr3', k), 'kr3', k)]
    def kur(s, kis, ayak, kurek):
        """kis[k]=(az1,el1,az2,el2,rol,acik); ayak[k][i]=yerel uç noktası; kurek[k]=(az,el,rol,kiv)"""
        M = {}
        for k in (1, -1):
            a1, e1, a2, e2, ro, ac = kis[k]; p = V3(.135, k * .150, -.035); R = rotm(k * a1, -e1, 0); M['ust', k] = (p, R); p = p + R @ V3(.275, 0, 0); Rm = rotm(k * (a1 + a2) / 2, -(e1 + e2) / 2, k * ro * .5); M['dir', k] = (p, Rm); p = p + Rm @ V3(.082, 0, 0); R = rotm(k * a2, -e2, k * ro); M['avc', k] = (p, R); M['prm', k] = (p + R @ V3(.232, 0, .034), R @ rotm(0, -ac, 0))
            for i in range(3):
                h = V3(.085 - .085 * i, k * (.200 - .012 * i), -.055); o = 1 - .06 * i; u = np.asarray(ayak[k][i], float); kn, uc_ = ik(h, u, .235 * o, .392 * o, V3(0, k * .25, 1.)); yon = lambda d, up: _yon(d, up); M['bac' + str(i), k] = (h, _yon(kn - h, V3(0, 0, 1))); M['alt' + str(i), k] = (kn, _yon(uc_ - kn, V3(0, k * .5, 1.)))
            a, e, ro, kv = kurek[k]; p = V3(-.165, k * .135, -.030); R = rotm(k * a, -e, 0); M['kr1', k] = (p, R); p = p + R @ V3(.172, 0, 0); R = rotm(k * (a + kv), -e * .8, k * ro); M['kr2', k] = (p, R); p = p + R @ V3(.090, 0, 0); R = rotm(k * (a + kv * 1.5), -e * .6, k * ro * 1.15); M['kr3', k] = (p, R)
        out = np.empty((s.N, 3))
        for nm, k, V, b in s.sira: p, R = M[nm, k]; out[b:b + len(V)] = V @ R.T + p
        s.M = M; setco(s.uz, out)
    def uc(s, k): p, R = s.M['avc', k]; return np.array(s.r.matrix_world @ Vector(p + R @ V3(.41, 0, 0)))
    def yuru(s, t, hiz=0., yon=1., yuk=.0, z=-.20, kis=None, dalga=.05, f=1.6):
        """dipte: hiz kabuk/sn, yana yürüyüş (yon ±1 = y yönü); z yer yüksekliği (yerel)"""
        A = {1: [], -1: []}; ad = min(.17, abs(hiz) / f * .5) if hiz else 0
        for k in (1, -1):
            for i in range(3):
                az = (.98, 1.52, 2.05)[i]; h = V3(.085 - .085 * i, k * .195, 0); r = (.44, .47, .43)[i]; p = (t * f + (.5 if (i + (k > 0)) % 2 else 0) + .08 * i) % 1; g = sm((p - .60) / .40); y = ad * (1 - 2 * p / .60) if p < .60 else ad * (-1 + 2 * g); L = .085 * math.sin(PI * g) if p >= .60 else 0.; A[k].append(h + V3(r * math.cos(az), k * r * math.sin(az) + yon * y * (1 if ad else 0), z + L * (1 if ad else 0)))
        w = .5 + .5 * math.sin(t * 1.3); kk = kis or {k: (.72 + dalga * math.sin(t * 1.7 + k), .10 + .05 * math.sin(t * 1.3 + k * 2), -.62 + dalga * math.sin(t * 1.4 + k * 1.3), .12, .55, .12 + .16 * max(0, math.sin(t * 2.1 + k))) for k in (1, -1)}
        s.kur(kk, A, {k: (2.45 + .05 * math.sin(t * 2 + k), .10 + .04 * math.sin(t * 1.6 + k), .25, .35) for k in (1, -1)})
    def yuz(s, t, f=1.15, kis=None, a=1.):
        """yüzüş: arka kürekler döner, yürüyen bacaklar yana uzanır"""
        A = {1: [], -1: []}
        for k in (1, -1):
            for i in range(3): az = (1.00, 1.62, 2.10)[i]; h = V3(.085 - .085 * i, k * .195, -.05); r = (.52, .55, .50)[i]; A[k].append(h + V3(r * math.cos(az), k * r * math.sin(az), -.06 + .035 * math.sin(t * 6 + i * 1.1 + k)))
        w = 2 * PI * f * t; kk = kis or {k: (1.05 + .05 * math.sin(w * .5 + k), -.04, -.28 + .06 * math.sin(w * .5 + k), .0, .35, .08) for k in (1, -1)}
        s.kur(kk, A, {k: (2.30 + a * .42 * math.sin(w), .30 + a * .42 * math.cos(w), .35 + a * 1.0 * math.sin(w + .9), .25 + a * .30 * math.sin(w - .7)) for k in (1, -1)})
    def at(s, p, yaw=0., pitch=0., roll=0.): M = np.eye(4); M[:3, :3] = rotm(yaw, pitch, roll) * s.olc; M[:3, 3] = p; s.r.matrix_basis = Matrix(M.tolist()); bpy.context.view_layer.update()
def _yon(d, up):
    x = d / (np.linalg.norm(d) + 1e-9); y = np.cross(up, x); y /= np.linalg.norm(y) + 1e-9; return np.stack([x, y, np.cross(x, y)], 1)
def ikure_(sub):
    from esya import ikure; return ikure(sub)
