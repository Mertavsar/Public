# Kum köpekbalığı (Carcharhinus plumbeus): boy=1 birim, burun s=0, kuyruk ucu s=1; dünya +x yönüne bakar
from lib import *
from scipy.interpolate import PchipInterpolator
def _curve(P, n):
    P = np.array(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.linspace(0, d[-1], n); return np.stack([PchipInterpolator(d, P[:, i])(q) for i in (0, 1)], -1)
def fin(LE, TE, th, n=44, m=26):
    """LE/TE: kökten uca (s, h) eğrileri; dönen: s, h (açıklık), y (kalınlık)"""
    a, b = _curve(LE, n), _curve(TE, n); v = np.linspace(0, 1, n); ang = np.linspace(0, 2 * np.pi, m, endpoint=False); u = (1 - np.cos(ang)) / 2
    prof = 2.6 * np.sqrt(np.clip(u, 0, 1)) * (1 - u) * np.sign(np.sin(ang) + 1e-9) * .5; c = a[:, None] + (b - a)[:, None] * u[None, :, None]
    y = th * (1 - v ** 1.5 * .93)[:, None] * prof[None] + .0022 * np.sign(prof)[None] * (4 * u * (1 - u)) ** .5; return c[..., 0].ravel(), c[..., 1].ravel(), y.ravel(), grid_faces(n, m, True), np.repeat(v, m), np.tile(u, n)
SEC = np.array([  # s, merkez z, yarı genişlik, üst, alt
 (.000, .000, .0004, .0003, .0003), (.0015, .000, .0105, .0052, .0046), (.006, .000, .0205, .0098, .0086), (.020, .001, .036, .017, .014), (.045, .003, .049, .027, .020), (.080, .005, .059, .038, .028), (.120, .006, .066, .048, .038), (.170, .006, .072, .058, .050), (.230, .006, .076, .068, .062), (.300, .006, .077, .074, .070), (.380, .005, .073, .073, .070), (.460, .004, .063, .064, .061), (.540, .004, .049, .051, .046), (.620, .005, .035, .038, .032), (.690, .007, .024, .027, .022), (.745, .009, .018, .020, .017), (.790, .014, .013, .017, .015), (.840, .046, .009, .014, .014), (.900, .096, .006, .010, .010), (.945, .138, .003, .006, .006), (.970, .164, .001, .002, .002)])
def body(n=300, m=112):
    q = np.linspace(0, 1, n) ** 1.6 * SEC[-1, 0]; C = PchipInterpolator(SEC[:, 0], SEC[:, 1:])(q); th = np.linspace(0, 2 * np.pi, m, endpoint=False); c, sn = np.cos(th), np.sin(th); e = 2 / 2.12
    c = np.sign(c) * np.abs(c) ** e; s2 = np.sign(sn) * np.abs(sn) ** e
    S = np.repeat(q[:, None], m, 1); Y = C[:, 1:2] * c; Z = C[:, :1] + np.where(s2 > 0, C[:, 2:3], C[:, 3:4]) * s2
    return S.ravel(), Y.ravel(), Z.ravel(), grid_faces(n, m, True), np.tile(sn, n)
def shark_mat(pre='', ghost=False, tint=1.):
    m, g = new_mat('kopek' + pre); tc = g.attr('rest').outputs['Vector']; bl = g.attr('belly').outputs['Fac']; dk = g.attr('dark').outputs['Fac']; ed = g.attr('uc').outputs['Fac']
    n1 = g.noise(tc, 7., 5, .6); n2 = g.noise(tc, 60., 4, .65); n3 = g.noise(tc, 420., 2, .6)
    top = g.ramp(g.math('ADD', g.math('MULTIPLY', n1, .75), g.math('MULTIPLY', n2, .25)), [(.32, (.085 * tint, .080 * tint, .072 * tint)), (.52, (.150 * tint, .138 * tint, .120 * tint)), (.70, (.215 * tint, .195 * tint, .165 * tint))])
    b2 = g.math('ADD', bl, g.math('MULTIPLY', g.math('SUBTRACT', g.noise(tc, 14., 5, .65), .5), .55)); c = g.mix(g.ramp(b2, [(.36, (0, 0, 0)), (.62, (1, 1, 1))]), top, (.60, .58, .53, 1))
    c = g.mix(g.math('MULTIPLY', ed, .45), c, (.055, .052, .050, 1)); c = g.mix(dk, c, (.022, .017, .016, 1))
    h = g.math('ADD', g.math('MULTIPLY', n3, .25), g.math('MULTIPLY', n2, .25)); h = g.math('SUBTRACT', h, g.math('MULTIPLY', dk, 1.2))
    vd = g.add('ShaderNodeCameraData').outputs['View Distance']; b = pbr(g, c, g.math('MULTIPLY_ADD', n2, .25, .40), g.bump(h, g.math('MULTIPLY', .38, g.math('MINIMUM', 1., g.math('POWER', g.math('DIVIDE', 1.3, g.math('MAXIMUM', vd, .1)), 2.5))), .004), .35)
    if ghost:
        lw = g.add('ShaderNodeLayerWeight', i_0=.35).outputs[1]; tr = g.add('ShaderNodeBsdfTransparent'); em = g.add('ShaderNodeEmission'); g.set(em, 0, (.25, .75, 1., 1)); g.set(em, 1, g.math('MULTIPLY', g.math('POWER', lw, 1.6), 1.5)); ad = g.add('ShaderNodeAddShader'); g.l.new(tr.outputs[0], ad.inputs[0]); g.l.new(em.outputs[0], ad.inputs[1])
        gv = g.add('ShaderNodeValue'); gv.outputs[0].default_value = 0.; mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, gv.outputs[0]); g.l.new(b, mx.inputs[1]); g.l.new(ad.outputs[0], mx.inputs[2]); finish(g, mx.outputs[0]); m['gv'] = gv.name; return m
    finish(g, b); return m
class Shark:
    MAT = {}
    def __init__(s, name='kb', length=2., notch=0., mat=None, hi=True, pup=False):
        s.L = length; s.root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(s.root); mat = mat or shark_mat(name); s.mat = mat; s.parts = []
        S, Y, Z, F, sn = body(300 if hi else 130, 112 if hi else 48)
        # ağız: altta geniş yay; solungaç: beş yarık; burun delikleri
        dark = np.zeros(len(S)); d = 0
        mouth = (S - (.058 + .046 * np.clip(np.abs(Y) / .046, 0, 1.3) ** 2)); inm = (sn < -.15) & (np.abs(Y) < .052); k = np.exp(-(mouth / .0026) ** 2) * inm; dark = np.maximum(dark, k); Z = Z + .006 * k
        for i, gs in enumerate((.182, .198, .213, .227, .240)):
            zc = .002 + .002 * i; hh = .033 - .003 * abs(i - 1.5); w = smooth(hh - np.abs(Z - zc), 0, .008); x0 = gs + .10 * (Z - zc) ** 2 / .03 + .10 * (Z - zc); k = np.exp(-((S - x0) / .0019) ** 2) * w * (np.abs(Y) > .03); dark = np.maximum(dark, k * .9); bul = np.exp(-((S - x0 + .006) / .005) ** 2) * w * (np.abs(Y) > .03); Y = Y * (1 - .05 * k + .022 * bul)
        nos = np.exp(-(((S - .034) / .004) ** 2 + ((np.abs(Y) - .030) / .006) ** 2)) * (sn < -.2); dark = np.maximum(dark, nos)
        ridge = np.exp(-(Y / .0035) ** 2) * (sn > .6) * smooth(S, .40, .44) * smooth(.61 - S, 0, .03); Z = Z + .004 * ridge
        belly = np.clip(smooth(-sn + .34 * smooth(S, .0, .10) - .28, -.42, .30), 0, 1) * (1 - .55 * smooth(S, .74, .86)); s._add(name + '_g', S, Y, Z, F, belly, dark, np.zeros(len(S)))
        nn = 44 if hi else 20; mm = 26 if hi else 14
        def V_(LE, TE, th, z0=0., sgn=1, uc=.6, cut=0.):
            a, h, y, f, v, u = fin(LE, TE, th, nn if not cut else 90, mm if not cut else 60)
            if cut: kk = np.exp(-((v - .56) / .075) ** 2) * smooth(u, .52, 1.); a = a - cut * kk
            s._add(name + '_f', a, y, z0 + sgn * h, f if sgn > 0 else f[:, ::-1], np.full(len(a), .0 if sgn > 0 else .35), np.zeros(len(a)), smooth(v, .55, 1) * uc)
        # 1. sırt yüzgeci: türün ayırt edici özelliği, çok yüksek ve öne yakın
        V_([(.262, -.02), (.285, .012), (.318, .065), (.352, .115), (.382, .146), (.398, .153)], [(.405, -.02), (.412, .010), (.396, .030), (.392, .070), (.400, .120), (.4005, .1525)], .017, .062, cut=notch)
        V_([(.610, -.01), (.628, .012), (.646, .030), (.655, .034)], [(.665, -.01), (.688, .004), (.668, .014), (.6565, .0335)], .008, .034)
        V_([(.618, -.01), (.634, .014), (.652, .034), (.660, .037)], [(.664, -.01), (.685, .006), (.668, .018), (.6615, .0365)], .008, -.024, -1)
        V_([(.755, -.012), (.800, .030), (.870, .090), (.940, .146), (.985, .176)], [(.835, -.004), (.862, .022), (.905, .066), (.965, .118), (.9865, .1755)], .010, .016, uc=.5)
        V_([(.748, -.006), (.778, .030), (.812, .072), (.836, .100), (.842, .104)], [(.850, -.03), (.838, .004), (.836, .040), (.844, .085), (.8435, .1035)], .009, .006, -1, .5)
        for sd in (-1, 1):   # göğüs ve karın yüzgeçleri
            a, h, y, f, v, u = fin([(.222, -.03), (.246, .030), (.290, .098), (.338, .160), (.366, .186), (.376, .190)], [(.305, -.03), (.318, .012), (.318, .060), (.340, .120), (.372, .170), (.3775, .1895)], .017, nn, mm); dr = .34 + .16 * v
            s._add(name + '_p', a, sd * (.050 + h * np.cos(dr)) - y * np.sin(dr) * sd, -.030 - h * np.sin(dr) + y * np.cos(dr), f if sd < 0 else f[:, ::-1], np.where(y > 0, .38, .60), np.zeros(len(a)), smooth(v, .7, 1) * .5, pec=sd * v)
            a, h, y, f, v, u = fin([(.500, -.02), (.518, .016), (.540, .044), (.550, .050)], [(.552, -.02), (.572, .006), (.560, .026), (.5515, .0495)], .009, nn // 2, mm); s._add(name + '_k', a, sd * (.026 + h * .8), -.036 - h * .55 + y, f if sd < 0 else f[:, ::-1], np.where(y > 0, .1, .95), np.zeros(len(a)), np.zeros(len(a)))
        # göz
        em, g = new_mat('kbgoz'); o = g.add('ShaderNodeTexCoord').outputs['Object']; sp = g.add('ShaderNodeSeparateXYZ', i_0=o); r = g.math('SQRT', g.math('ADD', g.math('POWER', g.math('MULTIPLY', sp.outputs[0], 1.9), 2.), g.math('POWER', sp.outputs[2], 2.))); c = g.ramp(g.math('MULTIPLY', r, 100.), [(.50, (.004, .004, .005)), (.62, (.22, .20, .13)), (.86, (.10, .09, .06)), (.98, (.01, .01, .01))])
        b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', c); g.set(b, 'Roughness', .06); g.set(b, 'Coat Weight', 1.); finish(g, b.outputs[0]); s.eyes = []; rr = .0092 * (1.35 if pup else 1)
        for sd in (-1, 1):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=18, radius=rr); e = bpy.context.object; e.data.materials.append(em); bpy.ops.object.shade_smooth(); e.scale = (1, .62, 1); e.parent = s.root; s.eyes.append((e, (.078, sd * .0545, .0135)))
        s.pec = 0.; s.pose(0)
    def _add(s, name, S, Y, Z, F, belly, dark, uc, pec=None):
        R = np.stack([S, Y, Z], -1); o = mesh(name, R, F, s.mat, dict(rest=R, belly=belly, dark=dark, uc=uc), parent=s.root); s.parts.append((o, R, pec))
    def spine(s, S, t, amp, f, turn):
        S = np.maximum(S, 0.); w = 2 * np.pi * (S * .95 - f * t); A = amp * (.012 + .012 * S + .075 * S ** 2.2); y = A * np.sin(w) + turn * (S - .3) ** 2 * np.sign(S - .3 + 1e-9) * 1.; e = 1e-3
        return y
    def pose(s, t, amp=1., f=.55, turn=0., pec=0.):
        """t sn; yanal dalga burundan kuyruğa büyür. turn: gövde bükümü"""
        def D(R, pv):
            S, Y, Z = R.T; y = s.spine(S, t, amp, f, turn); dy = (s.spine(S + .002, t, amp, f, turn) - s.spine(S - .002, t, amp, f, turn)) / .004; c = 1 / np.sqrt(1 + dy * dy); sn = dy * c
            if pv is not None: Z = Z + (.03 * pec + .008 * np.sin(2 * np.pi * f * t * .5 + 1)) * np.abs(pv) ** 1.5
            return np.stack([.40 - (S - Y * sn), y + Y * c, Z], -1) * s.L
        for o, R, pv in s.parts: setco(o, D(R, pv))
        for e, p in s.eyes:
            q = D(np.array([p]), None)[0]; e.location = q; e.scale = (s.L, .62 * s.L, s.L); dy = float((s.spine(np.array([.08]), t, amp, f, turn) - s.spine(np.array([.076]), t, amp, f, turn))[0] / .004); e.rotation_euler = (0, 0, -math.atan(dy))
    def at(s, pos, yaw=0., pitch=0., roll=0.): s.root.location = pos; s.root.rotation_euler = (roll, -pitch, yaw)
