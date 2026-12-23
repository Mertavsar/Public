# midye modeli. birim: 1 = yetişkin midyenin boyu (~7 cm). yerel eksen: x burun(0)->arka(1), y kalınlık, z sırt(+)/karın(-)
from ortak import *
from scipy.interpolate import PchipInterpolator as PC
from mathutils import Quaternion
ZD = PC([0, .06, .15, .3, .48, .64, .8, .92, .98, 1], [.015, .085, .18, .305, .385, .392, .325, .20, .10, .03]); ZV = PC([0, .06, .15, .3, .5, .7, .85, .95, 1], [-.005, -.032, -.046, -.050, -.044, -.056, -.048, -.012, .03])
TY = PC([0, .05, .2, .4, .6, .8, .93, 1], [.014, .062, .142, .178, .168, .116, .056, .0]); HX = np.array([.45, 0, .37]) / math.hypot(.45, .37); STEM = np.array([.20, 0, -.035])
def valve(sg, n=120, m=80, k=1., inset=0., ruf=0.):
    x = .5 - .5 * np.cos(np.linspace(0, np.pi, n)); w = .5 - .5 * np.cos(np.linspace(0, np.pi, m)); X, Wv = np.meshgrid(x, w, indexing='ij'); lo, hi = ZV(X), ZD(X); Z = lo + (hi - lo) * Wv; Y = TY(X) * np.sin(np.pi * Wv ** .72) ** .68 * k
    ang = np.arctan2(Z - .005, X + .02); r = np.hypot(X + .02, Z - .005); xx = np.linspace(0, 1, 900); ed = np.concatenate([np.stack([xx, ZV(xx)], 1), np.stack([xx, ZD(xx)], 1)]); ea = np.arctan2(ed[:, 1] - .005, ed[:, 0] + .02); er = np.hypot(ed[:, 0] + .02, ed[:, 1] - .005); bins = np.linspace(-.6, 1.5, 160); R = np.array([er[np.abs(ea - b) < .02].max() if (np.abs(ea - b) < .02).any() else np.nan for b in bins]); ok = ~np.isnan(R); S = np.clip(r / np.interp(ang, bins[ok], R[ok]), 0, 1)
    if inset: c = np.array([.5, .16]); X = c[0] + (X - c[0]) * (1 - inset); Z = c[1] + (Z - c[1]) * (1 - inset * 1.6)
    e = np.minimum(np.minimum(Wv, 1 - Wv) * 4, 1) * smooth(1 - X, 0, .06)
    if ruf: Y = Y + ruf * np.exp(-(e / .16) ** 2) * (np.sin(X * 95) + .5 * np.sin(X * 173 + 1))
    P = np.stack([X, sg * Y, Z], -1).reshape(-1, 3); F = grid_faces(n, m); return P, (F if sg < 0 else F[:, ::-1]), S.ravel(), e.ravel(), ang.ravel()
def kabuk_mat(name='kabuk', tone=0.):
    m, g = new_mat(name); s = g.attr('s').outputs['Fac']; an = g.attr('an').outputs['Fac']; rn = g.add('ShaderNodeObjectInfo').outputs['Random']; cv = g.add('ShaderNodeCombineXYZ'); g.set(cv, 0, g.math('MULTIPLY', s, 22.)); g.set(cv, 1, g.math('MULTIPLY', an, 1.2)); g.set(cv, 2, g.math('MULTIPLY', rn, 9.)); rg = g.noise(cv.outputs[0], 1., 6, .65); cr = g.add('ShaderNodeCombineXYZ'); g.set(cr, 0, g.math('MULTIPLY', an, 26.)); g.set(cr, 1, s); rd = g.noise(cr.outputs[0], 1., 3); tc = g.attr('rest').outputs['Vector']
    c = g.ramp(g.math('MULTIPLY_ADD', rd, .35, g.math('MULTIPLY', rg, .7)), [(.32, (.004, .005, .010)), (.50, (.012, .017, .042)), (.64, (.040, .055, .125)), (.78, (.12, .11, .13))])
    c = g.mix(g.ramp(g.math('ADD', s, g.math('MULTIPLY', g.noise(tc, 16., 5), .28)), [(.20, (1, 1, 1)), (.34, (0, 0, 0))]), c, (.34, .30, .27, 1)); c = g.mix(g.ramp(s, [(.90, (0, 0, 0)), (1., (.7, .7, .7))]), c, (.055, .034, .014, 1))
    c = g.mix(g.ramp(g.noise(tc, 7., 6, .7), [(.60, (0, 0, 0)), (.72, (.55, .55, .55))]), c, (.07, .085, .04, 1)); h = g.math('ADD', g.math('MULTIPLY', rg, .9), g.math('MULTIPLY', g.noise(tc, 60., 4), .15)); finish(g, pbr(g, c, g.math('MULTIPLY_ADD', rg, .3, .16), g.bump(h, .55, .02), .55)); return m
def doku_mat(name, a, b, rough=.35, sc=14.):
    m, g = new_mat(name); tc = g.attr('rest').outputs['Vector']; c = g.mix(g.attr('e').outputs['Fac'], (*b, 1), (*a, 1)); c = g.mix(g.math('MULTIPLY', g.noise(tc, sc, 5), .45), c, (*[v * .45 for v in a], 1)); finish(g, pbr(g, c, rough, g.bump(g.noise(tc, sc * 3, 4), .4, .01), .5)); return m
def tube(C, r, m=8, flat=1., up=(0, 0, 1)):
    """C: n×3 eğri, r: n yarıçap"""
    C = np.asarray(C, float); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; A = np.cross(T, np.array(up) + 1e-3); A /= np.linalg.norm(A, axis=1)[:, None] + 1e-9; B = np.cross(T, A); th = np.linspace(0, 2 * np.pi, m, endpoint=False); r = np.broadcast_to(np.asarray(r, float), len(C)); return (C[:, None] + (A[:, None] * np.cos(th)[None, :, None] + B[:, None] * np.sin(th)[None, :, None] * flat) * r[:, None, None]).reshape(-1, 3)
def bez(a, b, c, d, n): u = np.linspace(0, 1, n)[:, None]; return (1 - u) ** 3 * a + 3 * (1 - u) ** 2 * u * b + 3 * (1 - u) * u ** 2 * c + u ** 3 * d
NT, MT = 18, 6; ND = 5; MD = 14
class Midye:
    def __init__(s, Z, name='midye', L=1., soft=True, mat=None, threads=()):
        s.Z = Z; s.L = L; s.root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(s.root); s.root.scale = (L,) * 3; s.v = []; mt = mat or kabuk_mat(name + 'k'); nac = simple_mat(name + 'sedef', (.55, .60, .72), .18) if soft else None; man = doku_mat(name + 'manto', (.62, .30, .10), (.055, .022, .012)) if soft else None
        for sg in (-1, 1):
            P, F, S, e, an = valve(sg); o = mesh(name, P, F, mt, dict(rest=P, s=S, an=an), parent=s.root); s.v.append((o, sg))
            if soft:
                P, F, S, e, an = valve(-sg, k=-.90); o = mesh(name + 'ic', P, F, nac, dict(rest=P), parent=s.root); s.v.append((o, sg)); P, F, S, e, an = valve(-sg, k=-.80, inset=.035, ruf=.010); o = mesh(name + 'manto', P, F, man, dict(rest=P, e=smooth(e, .05, .30)), parent=s.root); s.v.append((o, sg))
        for o, _ in s.v: o.rotation_mode = 'QUATERNION'
        s.gape(0.); s.th = []; s.foot = None
        if soft:
            fm = doku_mat(name + 'ayak', (.30, .105, .040), (.16, .045, .030), .28, 9.); n, m = 40, 14; s.foot = mesh(name + 'ayak', np.zeros((n * m, 3)), grid_faces(n, m, True), fm, dict(rest=np.stack([np.repeat(np.linspace(0, 1, n), m), np.tile(np.arange(m) / m, n), np.zeros(n * m)], -1), e=np.repeat(np.linspace(0, 1, n), m)))
        if len(threads): s.ip(threads, name)
    def ip(s, pts, name):
        """pts: tutunma noktaları (dünya x,y)"""
        s.th = [np.array([x, y, float(s.Z(np.array([x]), np.array([y]))[0])]) for x, y in pts]; tm = doku_mat(name + 'ip', (.42, .235, .060), (.42, .235, .060), .26, 30.); N_ = len(pts); f1 = grid_faces(NT, MT, True); f2 = grid_faces(ND, MD, True); k = NT * MT + ND * MD; F = np.vstack([np.vstack([f1, f2 + NT * MT]) + i * k for i in range(N_)]); V = np.random.default_rng(1).random((N_ * k, 3)); s.tho = mesh(name + 'ip', np.zeros((N_ * k, 3)), F, tm, dict(rest=V * .3, e=np.ones(N_ * k))); s.r = np.random.default_rng(4).random((N_, 3))
    def at(s, p, yaw=0., pitch=.28, roll=0.):
        """p: ip kökünün dünyadaki yeri"""
        M = Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Rotation(-pitch, 4, 'Y') @ Matrix.Rotation(roll, 4, 'X'); q = M @ Vector(STEM * s.L); s.M = Matrix.Translation(Vector(p) - q) @ M @ Matrix.Scale(s.L, 4); s.root.matrix_world = s.M; s.S = np.array(p, float)
    def gape(s, g):
        for o, sg in s.v: o.rotation_quaternion = Quaternion(Vector(HX), sg * g)
    def w(s, p): return np.array(s.M @ Vector(p))
    def threads(s, G, slack=.0, S=None, r=.0048, t=0., tw=0.):
        """G: her ipin 0..1 varlığı; slack: gevşeklik; S: ip kökü (bırakınca ayrı verilir)"""
        S = s.S if S is None else np.array(S, float); V = []
        for i, P in enumerate(s.th):
            g = float(G[i]) if hasattr(G, '__len__') else float(G); d = P - S; q = s.r[i]; sl = slack * (.6 + .8 * q[0]); a = S; b = S + d * .33 + np.array([0, 0, -.03 - sl * .25]) + np.array([-d[1], d[0], 0]) * (q[1] - .5) * (.12 + sl); c = P + np.array([-d[0] * .22, -d[1] * .22, .05 + .04 * q[2] - sl * .03]) + np.array([-d[1], d[0], 0]) * (q[2] - .5) * sl; C = bez(a, b, c, P + [0, 0, .006], NT)
            if tw: C += (np.sin(np.linspace(0, np.pi, NT)) * tw * math.sin(t * 31 + i * 2.1))[:, None] * np.array([.2, 1, .3])
            C = np.maximum(C, np.stack([C[:, 0], C[:, 1], s.Z(C[:, 0], C[:, 1]) + .004], -1)) if slack else C
            rr = r * s.L * g * (1 + .5 * np.linspace(1, 0, NT) ** 3); V.append(tube(C, rr + 1e-6, MT)); th = np.linspace(0, 2 * np.pi, MD, endpoint=False); R = np.array([.024, .0225, .017, .009, .003]) * s.L * g + 1e-6; H = np.array([-.004, .003, .007, .011, .016]) * s.L * g; yaw = math.atan2(d[1], d[0]); x = R[:, None] * np.cos(th) * 1.45; y = R[:, None] * np.sin(th); V.append(np.stack([P[0] + x * math.cos(yaw) - y * math.sin(yaw), P[1] + x * math.sin(yaw) + y * math.cos(yaw), P[2] + np.repeat(H[:, None], MD, 1)], -1).reshape(-1, 3))
        setco(s.tho, np.vstack(V))
    def ayak(s, e, T, t=0., press=0., B=(.27, 0, -.03)):
        """e: 0..1 uzama; T: ucun değdiği dünya noktası"""
        n, m = 40, 14
        if e < .02: setco(s.foot, np.zeros((n * m, 3)) + s.w((.4, 0, .1))); return
        A = s.w((.36, 0, .07)); B = s.w(B); T = np.array(T, float); mid = (B + T) / 2 + np.array([0, 0, .10 * s.L * (1 - .4 * press)]); wv = np.array([math.sin(t * 2.3), math.cos(t * 1.9), .5 * math.sin(t * 3.1)]) * .05 * s.L * (1 - press); C = bez(A, B + (B - A) * .35, mid + wv, T + wv * .6, 200); C = C[np.linspace(0, 199 * e, n).astype(int)] + np.linspace(0, 1e-4, n)[:, None]; u = np.linspace(0, 1, n); r = s.L * np.interp(u, [0, .3, .7, .88, .97, 1], [.058, .046, .035, .037 + .010 * press, .028, .004]); P = tube(C, r * (.55 + .45 * min(1, e * 1.5)), m, .62); setco(s.foot, P)
# ---------------- KAYALIK ----------------
def zemin(seed=0., amp=.55, sc=.42):
    return lambda x, y: amp * fbm2(np.asarray(x, float) + 60 + seed, np.asarray(y, float) + 60, sc, 6, 3.) - .012 * (np.asarray(x, float) ** 2 * .35 + np.asarray(y, float) ** 2)
def duz(Z, c, r=.9):
    """midyenin durduğu yeri yumuşat"""
    z0 = float(Z(np.array([c[0]]), np.array([c[1]]))[0]); return lambda x, y: (lambda k: Z(x, y) * (1 - k * .85) + z0 * k * .85)(np.exp(-((np.asarray(x) - c[0]) ** 2 + (np.asarray(y) - c[1]) ** 2) / r ** 2))
def kayalik(Z, koloni=34, yakin=0, bos=((0, 0, 1.25),), cay=900, bar=170, ext=13., seed=2, tone=1.):
    r = np.random.default_rng(seed); m, g = new_mat('kaya'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; n1 = g.noise(p, 1.3, 6, .65); n2 = g.noise(p, 7., 6, .7); n3 = g.noise(p, .55, 4); c = g.ramp(g.math('MULTIPLY_ADD', n2, .5, g.math('MULTIPLY', n1, .5)), [(.32, tuple(v * tone for v in (.022, .022, .018))), (.5, tuple(v * tone for v in (.105, .092, .066))), (.68, tuple(v * tone for v in (.27, .235, .17)))]); c = g.mix(g.ramp(n3, [(.52, (0, 0, 0)), (.60, (.75, .75, .75))]), c, (.30, .085, .105, 1)); c = g.mix(g.ramp(g.noise(p, 2.4, 5), [(.55, (0, 0, 0)), (.66, (.7, .7, .7))]), c, (.050, .085, .018, 1)); finish(g, pbr(g, c, .85, g.bump(g.math('ADD', n2, g.math('MULTIPLY', g.noise(p, 28., 4), .3)), .8, .06), .2))
    n = 420; q = np.linspace(-1, 1, n); a = ext * np.sign(q) * np.abs(q) ** 1.9 + .8 * q; X, Y = np.meshgrid(a, a, indexing='ij'); mesh('kaya', np.stack([X, Y, Z(X, Y)], -1).reshape(-1, 3), grid_faces(n, n), m); serb = lambda x, y, k=0: all(math.hypot(x - bx, y - by) > br + k for bx, by, br in bos)
    # midye kolonisi
    if koloni:
        km = [kabuk_mat(f'kol{i}') for i in range(2)]; me = []
        for i in range(2):
            P0, F0, S0, _, a0 = valve(-1, 60, 40); P1, F1, S1, _, a1 = valve(1, 60, 40); P = np.vstack([P0, P1]); o = mesh('kol', P, np.vstack([F0, F1 + len(P0)]), km[i], dict(rest=P, s=np.concatenate([S0, S1]), an=np.concatenate([a0, a1]))); me.append(o.data); bpy.data.objects.remove(o)
        ce = [(r.uniform(-7, 7), r.uniform(-3, 9)) for _ in range(9)]; ce = [(yakin * q * math.cos(a_), yakin * q * math.sin(a_) + .4) for q, a_ in zip((.55, .62, .7, .8, .9, .6, .75, 1., .85), (0.35, 1.2, 1.9, 2.7, 3.5, 4.1, 5.3, .8, 2.3))] if yakin else ce; k = 0; tr = 0
        while k < koloni and tr < 4000:
            tr += 1; c = ce[tr % 9]; x, y = c[0] + r.normal(0, .75), c[1] + r.normal(0, .75)
            if not serb(x, y): continue
            s = r.uniform(.45, .95); o = bpy.data.objects.new('kol', me[k % 2]); bpy.context.scene.collection.objects.link(o); o.scale = (s,) * 3; o.location = (x, y, float(Z(np.array([x]), np.array([y]))[0]) - .03); o.rotation_euler = (r.normal(0, .5), -r.uniform(.1, .75), r.uniform(0, 6.28)); k += 1
    if bar:
        bm, g = new_mat('kabuklu'); p = g.add('ShaderNodeTexCoord').outputs['Object']; finish(g, pbr(g, g.mix(g.noise(p, 9., 4), (.62, .58, .50, 1), (.28, .25, .20, 1)), .8, g.bump(g.noise(p, 14., 3), .6, .05), .2)); th = np.linspace(0, 2 * np.pi, 24, endpoint=False); pr = [(1., 0), (.86, .35), (.62, .72), (.50, .80), (.40, .72), (.32, .30), (.02, .22)]; V = np.array([[R * (1 + .09 * math.sin(6 * a_)) * math.cos(a_), R * (1 + .09 * math.sin(6 * a_)) * math.sin(a_), h] for R, h in pr for a_ in th]); o = mesh('bar', V, grid_faces(len(pr), 24, True), bm); md = o.data; bpy.data.objects.remove(o); cc = [(r.uniform(-5, 5), r.uniform(-3, 6)) for _ in range(12)]
        for i in range(bar):
            c = cc[i % 12]; x, y = c[0] + r.normal(0, .5), c[1] + r.normal(0, .5)
            if not serb(x, y, -.55): continue
            s = r.uniform(.035, .10); o = bpy.data.objects.new('bar', md); bpy.context.scene.collection.objects.link(o); o.scale = (s, s, s * r.uniform(.7, 1.2)); o.location = (x, y, float(Z(np.array([x]), np.array([y]))[0]) - .01)
    E = {}
    if cay:
        m, g = new_mat('yosun'); h = g.attr('h').outputs['Fac']; rn = g.attr('r').outputs['Fac']; c = g.mix(h, (.015, .05, .010, 1), (.13, .26, .035, 1)); c = g.mix(g.math('MULTIPLY', rn, .6), c, (.22, .055, .040, 1)); finish(g, pbr(g, c, .45, caus=False)); cl = np.array([c_ for c_ in [(r.uniform(-7, 7), r.uniform(-2.5, 8)) for _ in range(60)] if serb(*c_, .1)][:26]); kk = r.integers(0, len(cl), cay); xy = cl[kk] + r.normal(0, .22, (cay, 2)); H = r.uniform(.25, .85, cay); S = np.linspace(0, 1, 9); F = (np.array([[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(8)])[None] + np.arange(cay)[:, None, None] * 18).reshape(-1, 4); E['y'] = (xy, H, r.uniform(0, 6.28, cay), Z(xy[:, 0], xy[:, 1])); E['yo'] = mesh('yosun', np.zeros((cay * 18, 3)), F, m, dict(h=np.tile(np.repeat(S, 2), cay), r=np.repeat(r.random(cay), 18)))
    return E
def yosun(E, t, guc=1., hiz=1.):
    """guc: akıntı eğmesi (+x yönüne)"""
    if 'y' not in E: return
    xy, H, A, Z = E['y']; S = np.linspace(0, 1, 9)[None]; th = np.clip(guc * (.95 + .22 * np.sin(t * 5.5 * hiz + xy[:, 0] * 1.3 + A)), 0, 1.45)[:, None] * S ** .7; ds = H[:, None] / 8; dx = np.sin(th) * ds; dz = np.cos(th) * ds; bx = xy[:, :1] + np.cumsum(dx, 1) - dx[:, :1]; bz = Z[:, None] - .02 + np.cumsum(dz, 1); by = xy[:, 1:] + .07 * np.sin(t * 7 * hiz + A[:, None] + S * 4) * S * H[:, None]; w = .016 * (1 - S ** 2 * .85); ca, sa = np.cos(A)[:, None] * w * .4, w; setco(E['yo'], np.stack([np.stack([bx - ca, by - sa, bz], -1), np.stack([bx + ca, by + sa, bz], -1)], 2).reshape(-1, 3))
def akinti(n=420, box=(9, 5, 4), c=(0, 0, 1.2), uz=.35, kal=.006, par=.8, seed=5):
    """akıntıyla akan parçacık çizgileri"""
    m, g = new_mat('akis'); e = g.add('ShaderNodeEmission'); g.set(e, 0, (.65, 1., .95, 1)); g.set(e, 1, par); tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MULTIPLY', g.attr('h').outputs['Fac'], .5)); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); o_ = g.add('ShaderNodeOutputMaterial'); g.l.new(mx.outputs[0], o_.inputs[0]); r = np.random.default_rng(seed); P = r.uniform(-1, 1, (n, 3)) * box; k = r.uniform(.4, 1.5, n); F = (np.array([[0, 1, 4, 3], [1, 2, 5, 4]])[None] + np.arange(n)[:, None, None] * 6).reshape(-1, 4); o = mesh('akis', np.zeros((n * 6, 3)), F, m, dict(h=np.tile([0, 1, 0, 0, 1, 0], n))); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
    def upd(t, v, cam):
        x = (P[:, 0] + v * t * (.75 + .5 * k / 1.5) + box[0]) % (2 * box[0]) - box[0]; Q = np.stack([x, P[:, 1] + .12 * np.sin(x * 1.1 + P[:, 2] * 3), P[:, 2] + .10 * np.sin(x * 1.4 + P[:, 1] * 2)], -1) + c; d = np.array(cam) - Q; a = np.cross(np.array([1., 0, 0]), d); a /= np.linalg.norm(a, axis=1)[:, None] + 1e-6; L = (uz * k * abs(v) / 5 + .02)[:, None] * [[1., 0, 0]]; dc = np.linalg.norm(d, axis=1); w = a * (kal * (.6 + k) * smooth(dc, 1.0, 2.2) * np.clip(dc / 3.2, 0, 1.6))[:, None]; setco(o, np.stack([Q - L - w, Q - w, Q + L - w, Q - L + w, Q + w, Q + L + w], 1).reshape(-1, 3))
    return upd
