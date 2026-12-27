# Kangal setleri: sıcak havuz (su altı), karlı bozkır vadisi (su üstü), buhar, kar, el çevresinde balıklar
from kbalik import *
from harita2 import *
def fog_sicak(): FOG.update(up=(.40, .74, .62), mid=(.055, .29, .25), dn=(.020, .125, .105), yuz=[(.28, (.05, .24, .20)), (.52, (.17, .52, .43)), (.70, (.62, .95, .82)), (.92, (1., 1., .97))])
def fog_serin(): FOG.update(up=(.30, .56, .66), mid=(.030, .15, .20), dn=(.010, .065, .095), yuz=[(.28, (.03, .15, .20)), (.52, (.10, .36, .46)), (.70, (.55, .85, .95)), (.92, (1., 1., 1.))])
def havuz(surf=3., k=.045, bright=1.25, n=900, box=(5, 4.5), r=(.10, .42), c=(0, 1.), rays=10, serin=False, yos=.0, iri=8, amp=.25, bos=None, ton=1.6, akn=0, seed=3, zemin=True, tavan=None):
    """sıcak havuz: açık renk iri çakıl, temiz su"""
    fog_serin() if serin else fog_sicak(); W = Set(); FOG['yuz'] = [(a, tuple(min(v, t) for v, t in zip(c, tavan))) for a, c in FOG['yuz']] if tavan else FOG['yuz']; W.E = underwater(None, surf, rays=rays, k=k, bright=bright); FOG['caus'] *= .75; W.Z = lambda x, y: amp * fbm2(np.asarray(x, float) + 160, np.asarray(y, float) + 60, .30, 4, 5.)
    if zemin:
        m, g = new_mat('kum'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; finish(g, pbr(g, g.ramp(g.noise(p, 4., 6, .7), [(.3, (.20, .17, .12)), (.6, (.42, .36, .26)), (.78, (.58, .52, .40))]), .9, g.bump(g.noise(p, 26., 4), .6, .03), .2)); q = np.linspace(-1, 1, 180); a = 16 * np.sign(q) * np.abs(q) ** 1.7; X, Y = np.meshgrid(a, a, indexing='ij'); mesh('kum', np.stack([X, Y, W.Z(X, Y)], -1).reshape(-1, 3), grid_faces(180, 180), m); W.mt = tas_mat('ktas', 1.25, yos); cakil(W.Z, n, box, r, c, mat=W.mt, bos=bos, seed=seed); q = np.random.default_rng(seed + 8)
        for i in range(iri): me = ico(5, i + 60 + seed, (1, .85, .6), .42); me.materials.append(W.mt); o = bpy.data.objects.new('iri', me); bpy.context.scene.collection.objects.link(o); s = q.uniform(.5, 1.1); x, y = q.uniform(-4, 4), q.uniform(2.4, 6.5); o.scale = (s,) * 3; o.location = (x, y, float(W.Z(np.array([x]), np.array([y]))[0]) + .1); o.rotation_euler = (0, 0, q.uniform(0, 6))
    W.ak = akis(akn, (6, 4, surf / 2), (0, 1, surf / 2 + .1), par=.55, kal=.0038, uz=.28, col=(.85, 1., .95)) if akn else None
    def tk(t, cam, v=0.): W.ak and W.ak(t, v, cam); uw_tick(W.E, t, cam)
    W.tick = tk; return W
class ElSuru:
    """balıklar elin yüzeyine gelir, ağızlarıyla değip sallanır. e.pose/at çağrıldıktan sonra tick()"""
    def __init__(s, e, n, S, seed=4, L=(.8, 1.05), t0=(-.6, 1.6), sure=1.1, R=(2.6, 4.2), zmin=None, sec=None, dik=.55, zmax=None):
        s.zmax = zmax
        s.e, s.S, s.n = e, S, n; q = np.random.default_rng(seed); bpy.context.view_layer.update(); P, N_ = s.yuzey(); W = np.array([v[2] for v in s.yer]); ok = W < .05
        if sec is not None: ok &= sec(P, N_, s.yer)
        I = np.flatnonzero(ok); s.idx = []; T = []
        for i in q.permutation(I):
            if all(np.linalg.norm(P[i] - p) > s.ara for p in T): s.idx.append(i); T.append(P[i])
            if len(T) >= n: break
        s.n = n = len(T); s.L = q.uniform(*L, n); s.t0 = q.uniform(*t0, n); s.su = sure * q.uniform(.8, 1.3, n); s.ph = q.uniform(0, 6.28, n); s.yv = q.normal(0, .35, (n, 3)); a = q.uniform(0, 6.28, n); rr = q.uniform(*R, n); s.bas = np.stack([rr * np.cos(a), rr * np.sin(a) * .8 + .6, q.uniform(-1.0, 1.0, n)], -1); s.dik = dik; s.zmin = zmin
    ara = .20
    def yuzey(s):
        dg = bpy.context.evaluated_depsgraph_get(); ev = s.e.o.evaluated_get(dg); me = ev.to_mesh(); n = len(me.vertices); V = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', V); N_ = np.empty(n * 3, np.float32); me.vertices.foreach_get('normal', N_); s.yer = V.reshape(-1, 3).copy(); M = np.array(ev.matrix_world); P = V.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; N_ = N_.reshape(-1, 3) @ np.linalg.inv(M[:3, :3]); N_ /= np.linalg.norm(N_, axis=1)[:, None] + 1e-9; ev.to_mesh_clear(); return P, N_
    def tick(s, t, ek=0.):
        bpy.context.view_layer.update(); P, N_ = s.yuzey(); mr = P[s.idx].mean(0)
        for j, i in enumerate(s.idx):
            p, nn = P[i], N_[i]; h = -(nn * s.dik * 1.6 + s.yv[j]); h[2] *= .75; h = h / np.linalg.norm(h); vur = max(0., math.sin(t * (7.5 + 2.2 * math.sin(s.ph[j])) + s.ph[j] * 3)); geri = .020 + .055 * (1 - vur) * (.4 + .6 * (math.sin(t * .9 + s.ph[j]) > -.2)); hedef = p - h * geri; u = (t - s.t0[j]) / s.su[j]; w = clamp01(u); w = 1 - (1 - w) ** 2.2; st = mr + s.bas[j]; ort = (st + hedef) / 2 + np.array([0, 0, .45 * math.sin(s.ph[j])]) ; pos = (1 - w) ** 2 * st + 2 * w * (1 - w) * ort + w * w * hedef; vel = 2 * (1 - w) * (ort - st) + 2 * w * (hedef - ort); vel = vel / (np.linalg.norm(vel) + 1e-9); b = sm((u - .55) / .45); d = vel * (1 - b) + h * b; d = d + .12 * b * np.array([math.sin(t * 9 + s.ph[j]), math.cos(t * 8 + s.ph[j]), 0])
            if s.zmin is not None: pos[2] = max(pos[2], s.zmin)
            if u < 0: pos = st + vel * u * .8
            if s.zmax is not None: pos[2] = min(pos[2], s.zmax)
            s.S.yon(j, t, pos, d, s.L[j], 0, 1.7 if u < 1 else 1.25)
def dolas(S, i0, n, t, c, box, v=.5, seed=3, L=(.75, 1.)):
    """serbest gezinen balıklar: yumuşak kapalı eğriler"""
    q = np.random.default_rng(seed); A = q.uniform(0, 6.28, (n, 4)); w = q.uniform(.7, 1.3, n) * v; l = q.uniform(*L, n); sg = q.choice([-1, 1], n)
    def f(i, t): a = A[i, 0] + sg[i] * w[i] * t; return np.array([c[0] + box[0] * math.cos(a) * (.75 + .25 * math.sin(A[i, 1])), c[1] + box[1] * math.sin(a + .5 * math.sin(A[i, 2])), c[2] + box[2] * math.sin(1.3 * a + A[i, 3])])
    for i in range(n): p = f(i, t); d = f(i, t + .04) - p; S.set(i0 + i, t, p, math.atan2(d[1], d[0]), math.atan2(d[2], math.hypot(d[0], d[1])) * .7, l[i])
# ---------------- KARLI VADİ ----------------
def buhar_mat(name='buhar', col=(.93, .96, 1.), a=.5):
    m, g = new_mat(name); uv = g.attr('uvw').outputs['Vector']; sp = g.add('ShaderNodeSeparateXYZ', i_0=uv); oi = g.add('ShaderNodeObjectInfo').outputs['Random']; tv = g.add('ShaderNodeValue'); x = g.math('SUBTRACT', sp.outputs[0], .5); y = g.math('SUBTRACT', sp.outputs[1], .5); r = g.math('MULTIPLY', g.math('SQRT', g.math('ADD', g.math('MULTIPLY', x, x), g.math('MULTIPLY', y, y))), 2.)
    cv = g.add('ShaderNodeCombineXYZ'); g.set(cv, 0, g.math('MULTIPLY_ADD', oi, 37., g.math('MULTIPLY', sp.outputs[0], 1.4))); g.set(cv, 1, g.math('SUBTRACT', g.math('MULTIPLY', sp.outputs[1], 1.4), g.math('MULTIPLY', tv.outputs[0], .22))); g.set(cv, 2, g.math('MULTIPLY', tv.outputs[0], .16)); n = g.noise(cv.outputs[0], 2.1, 6, .58, .7); al = g.math('MULTIPLY', g.ramp(n, [(.40, (0, 0, 0)), (.72, (1, 1, 1))]), g.ramp(r, [(.0, (1, 1, 1)), (.45, (.45, .45, .45)), (.90, (0, 0, 0))])); al = g.math('MULTIPLY', al, a); e = g.add('ShaderNodeEmission'); g.set(e, 0, (*col, 1)); g.set(e, 1, .95); tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, al); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(mx.outputs[0], ou.inputs[0]); return m, tv
def buhar(yer, a=.5, col=(.93, .96, 1.), seed=5):
    """yer: (x, y, z, boy) listesi; kameraya dönen, yükselen buhar yaprakları"""
    m, tv = buhar_mat(a=a, col=col); me = mesh('bh', np.array([[-.5, 0, 0], [.5, 0, 0], [.5, 0, 1], [-.5, 0, 1]], float), [[0, 1, 2, 3]], m, dict(uvw=[[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0]])); d = me.data; bpy.data.objects.remove(me); O = []
    for i, (x, y, z, s) in enumerate(yer): o = bpy.data.objects.new('bh', d); bpy.context.scene.collection.objects.link(o); o.location = (x, y, z); o.scale = (s * 1.7, 1, s); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; O.append(o)
    def f(t, cam):
        tv.outputs[0].default_value = t
        for o in O:
            ds = math.hypot(cam[0] - o.location[0], cam[1] - o.location[1]); o.hide_render = ds < o.scale[2] * .9
            o.rotation_euler = (0, 0, math.atan2(cam[1] - o.location[1], cam[0] - o.location[0]) + PI / 2)
    return f
def kar_yag(n=900, box=(6, 9, 5), c=(0, 3, 2), r=(.008, .022), v=.9, ruz=.35, seed=8):
    """yağan kar taneleri; ruz: yan rüzgâr"""
    V0, F0 = damla_ag(); q = np.random.default_rng(seed); C = q.uniform(-1, 1, (n, 3)) * box; R = q.uniform(*r, n); ph = q.uniform(0, 6.28, n); vv = v * q.uniform(.7, 1.3, n); m, g = new_mat('karT'); e = g.add('ShaderNodeEmission'); g.set(e, 0, (.95, .97, 1., 1)); g.set(e, 1, .95); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(e.outputs[0], ou.inputs[0]); F = (F0[None] + np.arange(n)[:, None, None] * len(V0)).reshape(-1, 3); o = mesh('karT', np.zeros((n * len(V0), 3)), F, m, smooth_=False); o.visible_shadow = o.visible_diffuse = False; b = np.array(box)
    def f(t, cc=None):
        P = C.copy(); P[:, 2] -= vv * t; P[:, 0] += ruz * t + .10 * np.sin(t * 1.7 + ph); P[:, 1] += .08 * np.cos(t * 1.3 + ph); P = (P + b) % (2 * b) - b + np.array(cc if cc is not None else c); setco(o, (P[:, None] + V0[None] * R[:, None, None]).reshape(-1, 3))
    return f
def kavak(h=7., seed=1):
    """yapraksız kavak: gövde + yukarı dönük dallar"""
    q = np.random.default_rng(seed); V = []; F = []; n = 0
    def ek(P, r): nonlocal n; a, f = boru(np.array(P, float), r, 6); V.append(a); F.append(f + n); n += len(a)
    ek([(.06 * math.sin(z * .8 + seed), .05 * math.cos(z), z) for z in np.linspace(0, h, 14)], np.linspace(.13, .015, 14))
    for i in range(70): z0 = h * q.uniform(.16, .95); a = q.uniform(0, 6.28); l = (h - z0 * .82) * q.uniform(.18, .34); u = np.linspace(0, 1, 6); ek(np.stack([math.cos(a) * l * .42 * u ** .8, math.sin(a) * l * .42 * u ** .8, z0 + l * u ** 1.2], -1), np.linspace(.035, .006, 6) * (1.2 - z0 / h * .6))
    return np.vstack(V), np.vstack(F)
def kis(elev=26, rot=205, st=.10, gunes=3.0, gcol=(1, .95, .88), gr=(1.0, .5, 0), puslu=.004, renk=None, hav=((0, 2.5, 3.2, 2.3),), agac=26, buh=.42, kar_n=900, kar_c=(0, 3, 2), kar_b=(6, 9, 5), su=((.045, .34, .29), (.24, .52, .42)), res=300, tasr=(.10, .30), bsay=16, ot_n=170, dm=1.):
    """karla kaplı bozkır vadisi + taş kenarlı sıcak havuz(lar). hav: (x, y, rx, ry); su yüzeyi z=0"""
    W = Set(); sky(elev, rot, st); sunlight(gunes, gr, .04, gcol); pus(puslu, *(renk or ((.62, .74, .86), (.70, .78, .86), (.62, .70, .78)))); q = np.random.default_rng(12)
    def sd(x, y): return np.min([np.hypot((x - a) / rx, (y - b) / ry) * min(rx, ry) - min(rx, ry) + .30 * fbm2(x + 40, y + 40, .5, 3) for a, b, rx, ry in hav], 0)
    def Z(x, y): x = np.asarray(x, float); y = np.asarray(y, float); d = sd(x, y); u = np.abs(x - 7 * np.sin(y * .018)); tepe = smooth(u, 16, 120) * 26 * (1 + 1.1 * fbm2(x + 700, y + 700, .016, 6)) + 34 * smooth(y, 90, 250) * (1 + 1.2 * fbm2(x + 300, y + 900, .013, 6)); return np.where(d < 0, -.05 + np.maximum(d, -1.0) * 1.1, .26 * smooth(d, -.02, .5)) + .22 * fbm2(x + 90, y + 90, .22, 4) * smooth(d, .3, 3) + tepe * smooth(d, 4, 18)
    W.Z = Z; k = np.linspace(-1, 1, res); ax = 170 * np.sign(k) * np.abs(k) ** 2.6; ay = np.concatenate([-22 * np.linspace(1, 0, 50) ** 1.6, 260 * np.linspace(0, 1, res + 80)[1:] ** 2.3]); X, Y = np.meshgrid(ax, ay, indexing='ij'); m, g = new_mat('kar'); geo = g.add('ShaderNodeNewGeometry'); p = geo.outputs['Position']; nz = g.add('ShaderNodeSeparateXYZ', i_0=geo.outputs['Normal']).outputs[2]; pz = g.add('ShaderNodeSeparateXYZ', i_0=p).outputs[2]; n = g.noise(p, .16, 7, .66); n2 = g.noise(p, 2.2, 5, .6); ot = g.ramp(g.math('ADD', g.math('SUBTRACT', 1., nz), g.math('MULTIPLY', g.math('SUBTRACT', n, .5), .55)), [(.055, (0, 0, 0)), (.13, (1, 1, 1))]); c = g.mix(n2, (.80, .85, .93, 1), (.90, .93, .97, 1)); c = g.mix(g.math('MULTIPLY', ot, .75), c, (.27, .215, .15, 1)); isl = g.ramp(pz, [(.0, (1, 1, 1)), (.10, (0, 0, 0))]); c = g.mix(isl, c, (.30, .25, .18, 1)); finish(g, pbr(g, c, .75, g.bump(g.math('ADD', n2, g.math('MULTIPLY', g.noise(p, 22., 3), .15)), .45, .06), .25, caus=False)); mesh('kar', np.stack([X, Y, Z(X, Y)], -1).reshape(-1, 3), grid_faces(res, len(ay)), m)
    mt, W.tv = su_mat(su[0], su[1], .0, .10, (.86, .98, .94), sc=.7); W.su = []; tm = tas_mat('kis', .95, .12); TM, tg = new_mat('karli'); tp = tg.add('ShaderNodeNewGeometry'); tz = tg.add('ShaderNodeSeparateXYZ', i_0=tp.outputs['Normal']).outputs[2]; rr = tg.add('ShaderNodeObjectInfo').outputs['Random']; tn = tg.noise(tp.outputs['Position'], 3., 5); tc = tg.mix(rr, (.13, .12, .11, 1), (.34, .32, .28, 1)); tc = tg.mix(tn, tc, (.09, .085, .08, 1)); tc = tg.mix(tg.ramp(tg.math('ADD', tz, tg.math('MULTIPLY', tg.math('SUBTRACT', tn, .5), .5)), [(.55, (0, 0, 0)), (.68, (1, 1, 1))]), tc, (.88, .92, .97, 1)); finish(tg, pbr(tg, tc, .7, tg.bump(tg.noise(tp.outputs['Position'], 14., 4), .5, .03), .3, caus=False)); R_ = [ico(4, i + 3, (1, .8, .7), .42) for i in range(6)]; [r.materials.append(TM) for r in R_]; bl = []
    for a, b, rx, ry in hav:
        kk = 110; gx = np.linspace(a - rx * 1.35, a + rx * 1.35, kk); gy = np.linspace(b - ry * 1.35, b + ry * 1.35, kk); A, B = np.meshgrid(gx, gy, indexing='ij'); mesh('su', np.stack([A, B, 0 * A - .02], -1).reshape(-1, 3), grid_faces(kk, kk), mt, dict(st=np.stack([A, B, 0 * A - 1], -1).reshape(-1, 3), dep=np.clip(-Z(A, B), .0, 1.6).ravel() * dm))
        cev = int(2 * PI * math.sqrt((rx * rx + ry * ry) / 2) / (tasr[1] * 1.15) * 1.6)
        for i in range(cev):
            th = i / cev * 2 * PI + q.normal(0, .02); s = q.uniform(*tasr) * (1.5 if q.random() < .15 else 1); x, y = a + (rx * 1.02 + q.normal(.0, .10)) * math.cos(th), b + (ry * 1.02 + q.normal(.0, .10)) * math.sin(th); o = bpy.data.objects.new('kt', R_[i % 6]); bpy.context.scene.collection.objects.link(o); o.scale = (s, s, s * .8); o.location = (x, y, .06 + s * .12); o.rotation_euler = (q.normal(0, .2), q.normal(0, .2), q.uniform(0, 6))
        for i in range(bsay): th = q.uniform(0, 6.28); w = q.random() ** .5 * .85; bl.append((a + rx * w * math.cos(th), b + ry * w * math.sin(th), -.12, q.uniform(.7, 1.2) * min(3., max(rx, ry) * .55)))
    if ot_n:
        N1 = ot_n * 26; ox = q.uniform(-1, 1, ot_n) * 13; oy = q.uniform(-4, 34, ot_n); ok = sd(ox, oy) > .55; ox, oy = ox[ok], oy[ok]; no = len(ox); N1 = no * 26; bx = np.repeat(ox, 26) + q.normal(0, .07, N1); by = np.repeat(oy, 26) + q.normal(0, .07, N1); bz = Z(bx, by) - .03; hh = q.uniform(.18, .62, N1) * np.repeat(q.uniform(.5, 1.2, no), 26); aa = q.uniform(0, 6.28, N1); eg_ = q.uniform(.1, .5, N1); u_ = np.linspace(0, 1, 4)[None]; cx_ = bx[:, None] + np.cos(aa)[:, None] * eg_[:, None] * hh[:, None] * u_ ** 2; cy_ = by[:, None] + np.sin(aa)[:, None] * eg_[:, None] * hh[:, None] * u_ ** 2; cz_ = bz[:, None] + hh[:, None] * u_; w_ = .008 * (1 - u_ * .8); dx, dy = -np.sin(aa)[:, None] * w_, np.cos(aa)[:, None] * w_; mo, go = new_mat('kuruot'); finish(go, pbr(go, go.mix(go.noise(go.add('ShaderNodeNewGeometry').outputs['Position'], 3., 3), (.52, .38, .18, 1), (.30, .20, .09, 1)), .9, caus=False)); mesh('ot', np.stack([np.stack([cx_ - dx, cy_ - dy, cz_], -1), np.stack([cx_ + dx, cy_ + dy, cz_], -1)], 2).reshape(-1, 3), (np.array([[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(3)])[None] + np.arange(N1)[:, None, None] * 8).reshape(-1, 4), mo)
    W.bh = buhar(bl, buh); W.kar = kar_yag(kar_n, kar_b, kar_c) if kar_n else None
    if agac:
        am, ag = new_mat('kavak'); ac = ag.mix(ag.noise(ag.add('ShaderNodeNewGeometry').outputs['Position'], 5., 4), (.20, .17, .14, 1), (.42, .38, .33, 1)); finish(ag, pbr(ag, ac, .9, caus=False)); KM = []
        for i in range(4): v, f = kavak(7, i + 1); o = mesh('kv', v, f, am); KM.append(o.data); bpy.data.objects.remove(o)
        for i in range(agac): y = q.uniform(9, 62); x = 7 * math.sin(y * .018) + q.choice([-1, 1]) * q.uniform(5.5, 15); s = q.uniform(.6, 1.15); o = bpy.data.objects.new('kv', KM[i % 4]); bpy.context.scene.collection.objects.link(o); o.scale = (s,) * 3; o.location = (x, y, float(Z(x, y)) - .1); o.rotation_euler = (0, 0, q.uniform(0, 6))
    def tk(t, cam, kc=None): W.tv.outputs[0].default_value = t * .35; W.bh(t, cam); W.kar and W.kar(t, kc)
    W.tick = tk; return W
def mansonu(e, m=None):
    """sıvanmış kazak kolu"""
    m = m or 0; mt, g = new_mat('kazak'); u = g.attr('uvw').outputs['Vector']; w = g.add('ShaderNodeSeparateXYZ', i_0=u); a = g.math('ABSOLUTE', g.math('SINE', g.math('MULTIPLY_ADD', w.outputs[0], 90., g.math('MULTIPLY', g.math('SINE', g.math('MULTIPLY', w.outputs[1], 160.)), .8)))); c = g.mix(a, (.10, .025, .022, 1), (.46, .07, .055, 1)); finish(g, pbr(g, c, .9, g.bump(a, .8, .02), .1, caus=False)); P = []; Z_ = [.115, .112, .116, .128, .140, .150, .152, .165, .30, .42]; R_ = [.041, .046, .050, .051, .050, .047, .045, .050, .060, .066]; th = np.linspace(0, 2 * PI, 60, endpoint=False)
    for z, r in zip(Z_, R_): P.append(np.stack([r * 1.02 * np.cos(th), r * .98 * np.sin(th), z + .002 * np.sin(th * 3)], -1))
    P = np.array(P) * 1.; o = mesh('kol', P.reshape(-1, 3), grid_faces(len(Z_), 60, True), mt, dict(uvw=np.stack([np.tile(th / (2 * PI), len(Z_)), np.repeat(Z_, 60), np.zeros(60 * len(Z_))], -1))); o.parent = e.root; return o
