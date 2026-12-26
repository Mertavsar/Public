# Caretta filmi ortak kütüphane: sahne kurulumu, malzemeler, kaplumbağa modeli ve yüzme/yürüme deformasyonu
import bpy, math, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
from mathutils import Vector, Matrix, noise
rng = np.random.default_rng(7)
def smooth(x, a=0., b=1.):
    x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)

def reset(w=608, h=1080, spp=14):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles
    c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .04
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 4; c.transparent_max_bounces = 12
    c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.sample_clamp_direct = 12
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.render.use_persistent_data = True
    s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 96; s.render.fps = 24
    s.render.use_motion_blur = False
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'
    return s

class N:
    """düğüm ağacı yardımcı"""
    def __init__(s, tree): s.t = tree; s.n = tree.nodes; s.l = tree.links
    def add(s, typ, **k):
        n = s.n.new(typ)
        for a, v in k.items():
            if a.startswith('i_'):
                key = a[2:]; key = int(key) if key.isdigit() else key.replace('_', ' ')
                s.set(n, key, v)
            else: setattr(n, a, v)
        return n
    def set(s, n, key, v):
        sock = n.inputs[key]
        if isinstance(v, bpy.types.NodeSocket): s.l.new(v, sock)
        elif isinstance(v, bpy.types.Node): s.l.new(v.outputs[0], sock)
        else: sock.default_value = v
    def math(s, op, a, b=0., c=0., clamp=False):
        n = s.add('ShaderNodeMath', operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b, c)): s.set(n, i, v)
        return n.outputs[0]
    def mix(s, f, a, b, blend='MIX'):
        n = s.add('ShaderNodeMix', data_type='RGBA', blend_type=blend, clamp_factor=True)
        s.set(n, 0, f); s.set(n, 6, a); s.set(n, 7, b); return n.outputs[2]
    def ramp(s, f, stops, interp='LINEAR'):
        n = s.add('ShaderNodeValToRGB'); r = n.color_ramp; r.interpolation = interp
        while len(r.elements) < len(stops): r.elements.new(.5)
        for e, (p, c) in zip(r.elements, stops): e.position = p; e.color = c if len(c) == 4 else (*c, 1)
        s.set(n, 0, f); return n.outputs[0]
    def noise(s, vec, scale, det=4, rough=.55, dist=0.):
        n = s.add('ShaderNodeTexNoise'); s.set(n, 'Vector', vec); s.set(n, 'Scale', scale); s.set(n, 'Detail', det); s.set(n, 'Roughness', rough); s.set(n, 'Distortion', dist); return n.outputs[0]
    def voro(s, vec, scale, feat='DISTANCE_TO_EDGE', rnd=1.):
        n = s.add('ShaderNodeTexVoronoi', feature=feat); s.set(n, 'Vector', vec); s.set(n, 'Scale', scale); s.set(n, 'Randomness', rnd); return n
    def bump(s, h, strength=.5, dist=.01, nrm=None):
        n = s.add('ShaderNodeBump'); s.set(n, 'Height', h); s.set(n, 'Strength', strength); s.set(n, 'Distance', dist)
        if nrm is not None: s.set(n, 'Normal', nrm)
        return n.outputs[0]
    def attr(s, name): return s.add('ShaderNodeAttribute', attribute_name=name)

FOG = dict(on=False, k=.045, up=(.10, .46, .62), mid=(.012, .17, .30), dn=(.002, .03, .075), caus=1.0)
def new_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; m.node_tree.nodes.clear(); return m, N(m.node_tree)
def water_col(g):
    """bakış yönüne göre su rengi"""
    geo = g.add('ShaderNodeNewGeometry'); sep = g.add('ShaderNodeSeparateXYZ', i_0=geo.outputs['Incoming'])
    z = g.math('MULTIPLY_ADD', sep.outputs[2], -.5, .5)
    return g.ramp(z, [(.12, FOG['dn']), (.46, FOG['mid']), (.62, FOG['mid']), (.93, FOG['up'])])
def finish(g, shader):
    """su altındaysa sis katar"""
    out = g.add('ShaderNodeOutputMaterial')
    if not FOG['on']: g.l.new(shader, out.inputs[0]); return
    d = g.add('ShaderNodeCameraData').outputs['View Distance']; lp = g.add('ShaderNodeLightPath').outputs['Is Camera Ray']
    f = g.math('SUBTRACT', 1., g.math('EXPONENT', g.math('MULTIPLY', d, -FOG['k']))); f = g.math('MULTIPLY', f, lp)
    e = g.add('ShaderNodeEmission'); g.set(e, 0, water_col(g)); g.set(e, 1, 1.)
    mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, f); g.l.new(shader, mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); g.l.new(mx.outputs[0], out.inputs[0])
CAUS = []
CIMG = []
def caustic(g, scale=None):
    """yukarı bakan yüzeylere düşen hareketli ışık ağı: tex/c içindeki 48 kare, tick() ile ilerler"""
    if not CIMG: CIMG.extend(bpy.data.images.load(os.path.join(HERE, f'tex/c/c_{i:02d}.png'), check_existing=True) for i in range(48)); [setattr(i.colorspace_settings, 'name', 'Non-Color') for i in CIMG]
    geo = g.add('ShaderNodeNewGeometry'); m = g.add('ShaderNodeMapping'); g.set(m, 'Vector', geo.outputs['Position']); m.inputs['Scale'].default_value = (scale or FOG.get('cs', .42),) * 3
    t = g.add('ShaderNodeTexImage'); t.image = CIMG[0]; g.set(t, 0, m.outputs[0]); CAUS.append(t)
    nz = g.add('ShaderNodeSeparateXYZ', i_0=geo.outputs['Normal']).outputs[2]
    return g.math('MULTIPLY', t.outputs[0], g.math('MULTIPLY', g.math('MAXIMUM', nz, 0.), g.math('MULTIPLY', FOG['caus'], 7.)))
def pbr(g, col, rough=.6, nrm=None, spec=.4, sss=0., sss_col=None, caus=True, emis=None):
    b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', col); g.set(b, 'Roughness', rough); g.set(b, 'Specular IOR Level', spec)
    if nrm is not None: g.set(b, 'Normal', nrm)
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.03, .012, .006); b.inputs['Subsurface Scale'].default_value = .6
    if FOG['on'] and caus:
        c = caustic(g); e = g.mix(1., col, (.75, 1., .95, 1), 'MULTIPLY'); g.set(b, 'Emission Color', e); g.set(b, 'Emission Strength', c)
    elif emis: g.set(b, 'Emission Color', emis[0]); g.set(b, 'Emission Strength', emis[1])
    return b.outputs[0]

def mesh(name, V, F, mat=None, attrs=None, smooth_=True, parent=None):
    me = bpy.data.meshes.new(name); V = np.asarray(V, dtype=np.float32); F = np.asarray(F, dtype=np.int32)
    me.from_pydata([], [], []) ; me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel())
    k = F.shape[1]; me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, k, dtype=np.int32))
    me.update(calc_edges=True); me.validate()
    if smooth_: me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), dtype=bool))
    for a, d in (attrs or {}).items():
        d = np.asarray(d, dtype=np.float32); vec = d.ndim == 2
        at = me.attributes.new(a, 'FLOAT_VECTOR' if vec else 'FLOAT', 'POINT'); at.data.foreach_set('vector' if vec else 'value', d.ravel())
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if mat: me.materials.append(mat)
    if parent: o.parent = parent
    return o
def setco(o, V): o.data.vertices.foreach_set('co', np.asarray(V, dtype=np.float32).ravel()); o.data.update()
def grid_faces(n, m, wrap=False):
    i = np.arange(n - 1)[:, None]; j = np.arange(m if wrap else m - 1)[None, :]; j2 = (j + 1) % m
    a = i * m + j; b = i * m + j2; c = (i + 1) * m + j2; d = (i + 1) * m + j
    return np.stack([a, b, c, d], -1).reshape(-1, 4)
def fbm3(P, scale, oct=4, seed=0.):
    return np.array([noise.fractal(Vector((p[0] * scale + seed, p[1] * scale, p[2] * scale)), 1., 2., oct) for p in P])

# ---------------- KAPLUMBAĞA ----------------
def skin_mat(young=False):
    m, g = new_mat('deri'); tc = g.attr('rest').outputs['Vector']; bl = g.attr('belly').outputs['Fac']; ss = g.attr('sc').outputs['Fac']
    big = g.voro(tc, 26.); sm = g.voro(tc, 62.); col = g.voro(tc, 26., 'F1')
    e = g.mix(ss, sm.outputs[0], big.outputs[0]) ; ed = g.math('MULTIPLY', e, 1.)
    line = g.ramp(ed, [(.02, (1, 1, 1)), (.10, (0, 0, 0))])
    dark = g.mix(col.outputs['Color'], (.060, .021, .008, 1), (.150, .058, .020, 1)); dark = g.mix(g.noise(tc, 9.), dark, (.07, .034, .018, 1))
    if young: dark = (.045, .036, .032, 1)
    c = g.mix(g.math('MULTIPLY', line, .75), dark, (.44, .28, .11, 1) if not young else (.16, .13, .10, 1))
    c = g.mix(bl, c, (.72, .56, .32, 1) if not young else (.25, .2, .16, 1))
    h = g.math('ADD', g.math('MINIMUM', ed, .12), g.math('MULTIPLY', g.noise(tc, 160., 3), .02))
    finish(g, pbr(g, c, g.math('MULTIPLY_ADD', g.noise(tc, 40.), .3, .32), g.bump(h, .7, .03), .45, sss=0.)); return m
def shell_mat(young=False):
    m, g = new_mat('kabuk'); tc = g.attr('rest').outputs['Vector']; ed = g.attr('edge').outputs['Fac']; loc = g.attr('loc').outputs['Vector']; ids = g.attr('sid').outputs['Fac']
    mp = g.add('ShaderNodeSeparateXYZ', i_0=loc); ang = g.math('ARCTAN2', mp.outputs[1], mp.outputs[0]); rad = g.add('ShaderNodeVectorMath', operation='LENGTH', i_0=loc).outputs['Value']
    cv = g.add('ShaderNodeCombineXYZ'); g.set(cv, 0, g.math('MULTIPLY', ang, 2.2)); g.set(cv, 1, g.math('MULTIPLY', rad, 3.)); g.set(cv, 2, g.math('MULTIPLY', ids, 7.3))
    streak = g.noise(cv.outputs[0], 1.15, 7, .62, .9)
    c = g.ramp(streak, [(.30, (.022, .008, .004)), (.44, (.085, .026, .009)), (.56, (.19, .064, .018)), (.70, (.38, .17, .048))])
    c = g.mix(g.ramp(ed, [(.0, (1, 1, 1)), (.10, (0, 0, 0))]), c, (.035, .020, .012, 1))
    alg = g.ramp(g.noise(tc, 5.5, 6, .7), [(.52, (0, 0, 0)), (.70, (1, 1, 1))]); c = g.mix(g.math('MULTIPLY', alg, .45), c, (.055, .060, .022, 1))
    c = g.mix(g.ramp(g.noise(tc, 70., 2), [(.72, (0, 0, 0)), (.80, (1, 1, 1))]), c, (.50, .44, .33, 1))
    if young: c = g.mix(.75, c, (.05, .038, .032, 1))
    rings = g.math('SINE', g.math('MULTIPLY', ed, 150.)); h = g.math('ADD', g.math('MULTIPLY', rings, .012), g.math('MULTIPLY', g.noise(tc, 55., 5), .30)); h = g.math('ADD', h, g.math('MULTIPLY', alg, .2))
    finish(g, pbr(g, c, g.math('MULTIPLY_ADD', g.noise(tc, 22.), .35, .22), g.bump(h, .55, .008), .5)); return m
def simple_mat(name, col, rough=.5, metal=0., emis=None, caus=True):
    m, g = new_mat(name); b = pbr(g, (*col, 1), rough, caus=caus, emis=emis); finish(g, b); return m

def carapace():
    n, m = 300, 220; u = np.linspace(-1, 1, n); v = np.linspace(-1, 1, m); U, Vv = np.meshgrid(u, v, indexing='ij')
    # u: +1 baş tarafı. en geniş yer önde, arkaya doğru daralan yürek biçimi
    t = (U + 1) / 2; hw = .415 * np.power(np.clip(np.sin(np.pi * np.power(t, .80)), 0, 1), .60) * (1 - .10 * (1 - t))
    ser = 1 + .018 * np.abs(np.sin(t * np.pi * 12)) * smooth(1 - t, .35, .9); X = .5 * U * (1 - .02 * Vv ** 2); Y = Vv * hw * ser
    dome = .185 * np.power(np.clip(1 - np.abs(U) ** 2.3, 0, 1), .62) * (1 + .12 * U); a = np.abs(Vv)
    Z = dome * np.power(np.clip(1 - a ** 2.1, 0, 1), .70) + .012 * np.exp(-(Vv * hw / .02) ** 2) * dome / .185
    Z = Z - .03 * smooth(a, .80, 1.) * (1 - .3 * t)
    P = np.stack([X, Y, Z], -1).reshape(-1, 3); uv = np.stack([U, Vv], -1).reshape(-1, 2)
    seeds = [(x, 0., 1.) for x in (.70, .37, .02, -.34, -.70)] + [(x, s * y, 1.) for s in (-1, 1) for x, y in ((.80, .52), (.53, .53), (.19, .53), (-.17, .53), (-.53, .52))]
    nm = len(seeds); mt = np.linspace(-.93, .93, 12); seeds += [(x, s * .97, 0.) for s in (-1, 1) for x in mt]; S = np.array(seeds)
    hwv = np.interp(uv[:, 0], u, hw[:, 0]); D = np.empty((len(P), len(S)))
    for i, (sx, sy, big) in enumerate(S):
        dx = (uv[:, 0] - sx) * .5; dy = (uv[:, 1] - sy) * .415
        D[:, i] = np.hypot(dx, dy * (1. if big else 1.75)) + (0 if big else .012)
    # kenar plakaları yalnız dış şeritte
    rim = smooth(np.abs(uv[:, 1]), .76, .80); D[:, nm:] += (1 - rim)[:, None] * 1.; D[:, :nm] += rim[:, None] * 1.
    o = np.argsort(D, 1)[:, :2]; f1 = np.take_along_axis(D, o[:, :1], 1)[:, 0]; f2 = np.take_along_axis(D, o[:, 1:2], 1)[:, 0]
    edge = np.clip((f2 - f1), 0, .12); edge = np.minimum(edge, np.where(np.abs(np.abs(uv[:, 1]) - .78) < .2, np.abs(np.abs(uv[:, 1]) - .78) * .42, 1))
    P[:, 2] += (-.0065 * np.exp(-(edge / .0055) ** 2) + .006 * smooth(edge, 0, .07)) * smooth(1 - np.abs(uv[:, 1]), 0, .05)
    P[:, 2] += .004 * fbm3(P, 9., 4)
    loc = np.stack([uv[:, 0] * .5 - S[o[:, 0], 0] * .5, (uv[:, 1] - S[o[:, 0], 1]) * .415, np.zeros(len(P))], -1) * 10
    return P, grid_faces(n, m), edge, loc, o[:, 0].astype(float), uv
def plastron():
    n, m = 90, 60; u = np.linspace(-1, 1, n); v = np.linspace(-1, 1, m); U, Vv = np.meshgrid(u, v, indexing='ij'); t = (U + 1) / 2
    hw = .405 * np.power(np.clip(np.sin(np.pi * np.power(t, .80)), 0, 1), .60) * (1 - .10 * (1 - t))
    Z = -.03 - .085 * np.power(np.clip(1 - np.abs(U) ** 3, 0, 1), .6) * np.power(np.clip(1 - np.abs(Vv) ** 3.2, 0, 1), .7)
    return np.stack([.49 * U, Vv * hw, Z], -1).reshape(-1, 3), grid_faces(n, m)[:, ::-1]
def loft(sec, m=48, n=70, ex=2.2):
    """kesitler: x, z, yarı-genişlik, üst yarı-yükseklik, alt yarı-yükseklik"""
    sec = np.array(sec, float); k = np.linspace(0, 1, len(sec)); q = np.linspace(0, 1, n)
    from scipy.interpolate import PchipInterpolator
    C = PchipInterpolator(k, sec)(q); th = np.linspace(0, 2 * np.pi, m, endpoint=False); c, s = np.cos(th), np.sin(th)
    c = np.sign(c) * np.abs(c) ** (2 / ex); s = np.sign(s) * np.abs(s) ** (2 / ex)
    X = np.repeat(C[:, :1], m, 1); Y = C[:, 2:3] * c[None]; Z = C[:, 1:2] + np.where(s[None] > 0, C[:, 3:4], C[:, 4:5]) * s[None]
    return np.stack([X, Y, Z], -1).reshape(-1, 3), grid_faces(n, m, True), np.repeat(q[:, None], m, 1).ravel(), np.tile(np.sin(th), n)
def flipper_rest(front=True):
    n, m = 70, 30; s = np.linspace(0, 1, n); th = np.linspace(0, 2 * np.pi, m, endpoint=False)
    if front:
        chord = np.interp(s, [0, .12, .28, .45, .65, .85, .95, 1], [.075, .085, .098, .098, .080, .050, .026, .003]); sweep = -.02 + .05 * np.sin(s * np.pi * .9) - .20 * s ** 2.1; thick = np.interp(s, [0, .3, .7, 1], [.040, .024, .012, .002]); L = .56
    else:
        chord = np.interp(s, [0, .2, .55, .8, .95, 1], [.055, .062, .092, .085, .045, .003]); sweep = -.10 * s ** 1.4; thick = np.interp(s, [0, .4, 1], [.032, .016, .002]); L = .27
    from scipy.ndimage import gaussian_filter1d
    chord[1:-1] = gaussian_filter1d(chord, 2)[1:-1]
    cx = np.cos(th); cz = np.sin(th); off = sweep[:, None] + chord[:, None] * cx[None] ; z = thick[:, None] * cz[None] * (.55 + .45 * np.sqrt(np.clip((cx + 1.05) / 2.05, 0, 1)))[None]
    return dict(s=s, off=off, z=z, L=L, F=grid_faces(n, m, True), n=n, m=m, belly=np.tile(smooth(-cz, .15, .7), n), sc=np.repeat(np.clip(1.15 - s, 0, 1)[:, None], m, 1).ravel())
def flipper_pose(R, side, root, sweep0, flap, twist, bend, sb=0.):
    """root'tan dışarı uzanan yüzgeç; açılar boyunca birikir. flap: kökte yukarı açı, bend: uca eklenen, sb: geriye kıvrım"""
    n = R['n']; ds = R['L'] / (n - 1); s = R['s']; el = flap + bend * s ** 1.3; az = sweep0 + sb * s
    d = np.stack([-np.sin(az) * np.cos(el), np.cos(az) * np.cos(el), np.sin(el)], -1); c = np.zeros((n, 3)); c[1:] = np.cumsum(d[:-1] * ds, 0)
    fwd = np.stack([np.cos(az), np.sin(az), np.zeros(n)], -1); up = np.cross(fwd, d); tw = twist * (.35 + .65 * s); ct, st = np.cos(tw)[:, None], np.sin(tw)[:, None]
    f2 = fwd * ct + up * st; u2 = up * ct - fwd * st
    P = c[:, None, :] + f2[:, None, :] * R['off'][:, :, None] + u2[:, None, :] * R['z'][:, :, None]; P = P.reshape(-1, 3)
    P[:, 1] *= side; return P + np.array([root[0], root[1] * side, root[2]])

class Turtle:
    def __init__(s, tag=True, young=False, name='tuba', barn=True, baked=True):
        s.root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(s.root); s.young = young; pre = 'yavru' if young else 'tuba'; s.pre = pre
        if baked: sh, hd, fF, fB, sk = (baked_mat(f'{pre}_{k}') for k in ('kabuk', 'bas', 'yF', 'yB', 'karin'))
        else: sh, sk = shell_mat(young), skin_mat(young); hd = fF = fB = sk
        P, F, edge, loc, sid, uv = carapace(); s.shP = P; s.uv = uv
        if not young:   # kabuk kırığı (Tuba'nın tanındığı iz): arka sağ kenarda çentikler
            for cx, cy, r, d in ((-.60, -.93, .085, .055), (-.72, -.86, .06, .04)):
                k = np.exp(-(((uv[:, 0] - cx) / r) ** 2 + ((uv[:, 1] - cy) / (r * 1.6)) ** 2) ** 2); P[:, 1] += k * d; P[:, 2] -= k * .012; edge = np.where(k > .35, np.minimum(edge, np.abs(k - .6) * .05), edge)
        s.shell = mesh(name + '_kabuk', P, F, sh, dict(rest=P, edge=edge * 10 / 1.2, loc=loc, sid=sid), parent=s.root); add_uv(s.shell, uv * .5 + .5)
        P, F = plastron(); s.pl = mesh(name + '_karin', P, F, sk, dict(rest=P, belly=np.ones(len(P)), sc=np.ones(len(P))), parent=s.root); add_uv(s.pl, P[:, :2] + .5)
        # baş + boyun
        sec = [(.30, .015, .10, .055, .060), (.42, .025, .098, .066, .066), (.52, .034, .092, .070, .066), (.60, .042, .100, .080, .070), (.68, .046, .108, .085, .070), (.745, .042, .095, .076, .060), (.80, .030, .070, .056, .046), (.835, .018, .045, .038, .034), (.856, .008, .022, .020, .022), (.862, .004, .004, .004, .006)]
        sec = [(x, z, w * (1 + .14 * float(smooth(np.array(x), .5, .64))), u * (1 + .10 * float(smooth(np.array(x), .5, .64))), d * 1.08) for x, z, w, u, d in sec]
        P, F, q, sn = loft(sec, 72, 120, 2.25); s.headP = P.copy(); jaw = np.exp(-((P[:, 2] - (.008 + .10 * np.clip(P[:, 0] - .70, 0, 1) * -.35)) / .0035) ** 2) * smooth(P[:, 0], .70, .75); P2 = P.copy(); P2[:, 1] *= 1 - .07 * jaw; P2[:, 0] -= .006 * jaw * smooth(P[:, 0], .82, .86)
        br = np.exp(-((P[:, 0] - .755) / .03) ** 2 - ((P[:, 2] - .083) / .018) ** 2); P2[:, 1] *= 1 + .10 * br; s.headP = P2
        s.head = mesh(name + '_bas', P2, F, hd, dict(rest=P, belly=smooth(-sn, .25, .75), sc=np.clip(smooth(P[:, 0], .5, .62) * .95, 0, 1)), parent=s.root)
        add_uv(s.head, np.stack([q, np.tile(np.arange(72) / 72, 120)], -1))
        s.headpiv = bpy.data.objects.new(name + '_bp', None); bpy.context.scene.collection.objects.link(s.headpiv); s.headpiv.parent = s.root
        em, g = new_mat('goz'); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', (.006, .005, .004, 1)); g.set(b, 'Roughness', .06); g.set(b, 'Coat Weight', 1.); finish(g, b.outputs[0])
        lid = simple_mat('kapak', (.13, .055, .024), .5) if baked else sk; s.eyes = []
        for sd in (-1, 1):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=.0215); e = bpy.context.object; e.data.materials.append(em); bpy.ops.object.shade_smooth(); e.parent = s.root; e.location = (.752, sd * .0885, .060); s.eyes.append(e)
            th = np.linspace(0, 2 * np.pi, 40, endpoint=False); ph = np.linspace(0, 2 * np.pi, 14, endpoint=False); T_, P_ = np.meshgrid(th, ph, indexing='ij'); r = .0075 * (1 + .35 * np.sin(T_))
            LP = np.stack([(.0225 + r * np.cos(P_)) * np.cos(T_) * 1.18, sd * (r * np.sin(P_) + .004), (.0195 + r * np.cos(P_)) * np.sin(T_) * .92], -1).reshape(-1, 3); LF = grid_faces(40, 14, True); LF = np.vstack([LF, np.stack([39 * 14 + np.arange(14), 39 * 14 + (np.arange(14) + 1) % 14, (np.arange(14) + 1) % 14, np.arange(14)], -1)])
            l = mesh(name + '_kapak', LP, LF, lid, dict(rest=LP * 1.3 + .3, belly=np.zeros(len(LP)), sc=np.zeros(len(LP))), parent=s.root); l.location = (.752, sd * .094, .060); l.rotation_euler = (0, 0, -sd * .42); s.eyes.append(l)
        s.eyehome = [e.location.copy() for e in s.eyes]
        s.RF, s.RB = flipper_rest(True), flipper_rest(False); s.fl = {}
        for k, R in (('F', s.RF), ('B', s.RB)):
            for sd in (-1, 1):
                P0 = flipper_pose(R, sd, (0, 0, 0), 0, 0, 0, 0); s.fl[k, sd] = mesh(name + f'_y{k}{sd}', P0, R['F'] if sd > 0 else R['F'][:, ::-1], fF if k == 'F' else fB, dict(rest=P0 + .5, belly=R['belly'], sc=R['sc']), parent=s.root); add_uv(s.fl[k, sd], np.stack([np.repeat(R['s'], R['m']), np.tile(np.arange(R['m']) / R['m'], R['n'])], -1))
        P, F, q, sn = loft([(-.40, -.02, .05, .03, .03), (-.48, -.025, .028, .02, .02), (-.55, -.03, .010, .009, .009), (-.565, -.03, .002, .002, .002)], 24, 24); dolgu = simple_mat('dolgu', (.16, .085, .042) if not young else (.05, .04, .035), .55) if baked else sk; mesh(name + '_kuyruk', P, F, dolgu, dict(rest=P, belly=np.zeros(len(P)), sc=np.zeros(len(P))), parent=s.root)
        # omuz/kalça derisi: gövde altında yumuşak dolgu
        P, F, q, sn = loft([(-.44, -.03, .10, .04, .05), (-.30, -.03, .26, .06, .07), (0, -.03, .33, .07, .075), (.28, -.02, .27, .07, .075), (.40, .0, .14, .06, .07)], 40, 40); mesh(name + '_ic', P, F, dolgu, dict(rest=P, belly=smooth(-sn, -.1, .4), sc=np.zeros(len(P))), parent=s.root)
        if barn and not young:
            bm = simple_mat('midyecik', (.36, .33, .27), .85); zz = P
            idx = [i for i in rng.choice(len(s.shP), 900) if abs(uv[i, 0]) < .9 and abs(uv[i, 1]) < .9 and (uv[i, 0] < -.1 or abs(uv[i, 1]) > .55)][:14]
            for i in idx:
                r = rng.uniform(.005, .012); bpy.ops.mesh.primitive_cone_add(vertices=14, radius1=r, radius2=r * .45, depth=r * .9, location=s.shP[i] + np.array([0, 0, r * .25])); o = bpy.context.object; o.data.materials.append(bm); o.parent = s.root; o.rotation_euler = (-uv[i, 1] * .7, 0, 0)
        s.tag = None
        if tag: s.add_tag()
        s.swim(0)
    def add_tag(s):
        t = bpy.data.objects.new('cihaz', None); bpy.context.scene.collection.objects.link(t); t.parent = s.root; t.location = (.14, 0, .196); t.rotation_euler = (0, .06, 0); s.tag = t
        ep = simple_mat('epoksi', (.30, .29, .26), .45); bd = simple_mat('govde', (.035, .038, .042), .35); an = simple_mat('anten', (.02, .02, .02), .4); wh = simple_mat('etiket', (.75, .75, .72), .5)
        def box(sz, loc, mat, bev=.006):
            bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = sz; bpy.ops.object.transform_apply(location=False, scale=True); b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; o.data.materials.append(mat); o.parent = t; bpy.ops.object.shade_smooth(); return o
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=16, radius=1, location=(0, 0, -.012)); o = bpy.context.object; o.scale = (.088, .066, .020); o.data.materials.append(ep); o.parent = t; bpy.ops.object.shade_smooth()
        box((.105, .062, .034), (0, 0, .012), bd, .010); box((.040, .034, .004), (-.01, 0, .030), wh, .0015); s.led = box((.007, .007, .004), (.030, .015, .030), simple_mat('led', (.02, .5, .1), .3), .001)
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=.0022, depth=.17, location=(-.055, 0, .105)); a = bpy.context.object; a.data.materials.append(an); a.parent = t; a.rotation_euler = (0, -.35, 0)
    def set_head(s, yaw=0., pitch=0.):
        P = s.headP; piv = np.array([.44, 0, .02]); w = smooth(P[:, 0], .36, .60)[:, None]
        def tr(Q, w):
            q = Q - piv; a = yaw * w[:, 0]; b = -pitch * w[:, 0]; x = q[:, 0] * np.cos(b) + q[:, 2] * np.sin(b); z = -q[:, 0] * np.sin(b) + q[:, 2] * np.cos(b); return np.stack([x * np.cos(a) - q[:, 1] * np.sin(a), x * np.sin(a) + q[:, 1] * np.cos(a), z], -1) + piv
        setco(s.head, tr(P, w))
        for i, e in enumerate(s.eyes):
            p = tr(np.array([s.eyehome[i]]), np.ones((1, 1)))[0]; e.location = p; e.rotation_euler = (0, -pitch, yaw - (0 if i % 2 == 0 else (-1 if i < 2 else 1) * .42))
    def swim(s, t, amp=1., f=.42, glide=0.):
        """t saniye; kanat çırpar gibi yüzüş"""
        w = 2 * np.pi * f * t; a = amp * (1 - glide)
        for sd in (-1, 1):
            fl = a * .62 * np.sin(w) + .02 - .10 * glide; tw = -a * .55 * np.cos(w); bd = -a * .55 * np.sin(w - .95 + np.pi) * -.8; sw = .42 - a * .20 * np.cos(w + .5) + .35 * glide
            setco(s.fl['F', sd], flipper_pose(s.RF, sd, (.315, .225, -.012), sw, fl, tw, bd, .35 + .2 * glide))
            setco(s.fl['B', sd], flipper_pose(s.RB, sd, (-.33, .165, -.03), .95 + .10 * np.sin(w * 1. + sd * .6), -.05 + a * .10 * np.sin(w + 1.), .1, .10, .35))
        s.set_head(.05 * np.sin(w * .31), .05 * np.sin(w - .6) * a + .02); s.bob = .035 * np.sin(w + np.pi) * a; s.pit = .045 * np.cos(w + np.pi) * a
    def crawl(s, t, f=.55, amp=1.):
        """kumda sürünme: ön yüzgeçler çapraz çalışır"""
        for sd in (-1, 1):
            w = 2 * np.pi * f * t + (np.pi if sd > 0 else 0); lift = np.maximum(0, np.sin(w)) * amp; st = np.cos(w) * amp
            setco(s.fl['F', sd], flipper_pose(s.RF, sd, (.315, .225, -.03), .55 + .55 * st, -.12 + .42 * lift, .25 - .3 * lift, -.18 + .25 * lift, .55))
            setco(s.fl['B', sd], flipper_pose(s.RB, sd, (-.33, .165, -.05), .95 - .35 * st, -.16 + .16 * lift, .1, .02, .3))
        s.set_head(.06 * np.sin(2 * np.pi * f * t * .5), .10 + .06 * np.sin(2 * np.pi * f * t)); s.bob = .012 * abs(np.sin(2 * np.pi * f * t)); s.pit = .02 * np.sin(4 * np.pi * f * t)

def camera(loc, tgt, lens=35, fstop=None, focus=None, shift=0.):
    s = bpy.context.scene
    if not s.camera:
        c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); s.collection.objects.link(c); s.camera = c
    c = s.camera; c.location = loc; c.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = lens; c.data.sensor_width = 36; c.data.sensor_fit = 'VERTICAL'; c.data.sensor_height = 36; c.data.clip_end = 5000; c.data.clip_start = .02; c.data.shift_y = shift
    c.data.dof.use_dof = fstop is not None
    if fstop: c.data.dof.aperture_fstop = fstop; c.data.dof.focus_distance = focus or (Vector(tgt) - Vector(loc)).length
    return c
def sunlight(energy, rot, angle=.02, col=(1, 1, 1)):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = energy; l.angle = angle; l.color = col; o = bpy.data.objects.new('sun', l); o.rotation_euler = rot; bpy.context.scene.collection.objects.link(o); return o
def world_flat(col, strength=1.):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (*col, 1); b.inputs[1].default_value = strength; return w
def world_water():
    """su altı: kameraya sis rengi, ışık olarak yukarıdan mavi"""
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes.clear(); g = N(w.node_tree)
    lp = g.add('ShaderNodeLightPath').outputs['Is Camera Ray']; tc = g.add('ShaderNodeTexCoord').outputs['Generated']; z = g.math('MULTIPLY_ADD', g.add('ShaderNodeSeparateXYZ', i_0=tc).outputs[2], .5, .5)
    cam = g.ramp(z, [(.12, FOG['dn']), (.46, FOG['mid']), (.62, FOG['mid']), (.93, FOG['up'])]); li = g.ramp(z, [(.0, (.02, .06, .08)), (.5, (.05, .22, .32)), (1., (.55, 1., 1.1))])
    b = g.add('ShaderNodeBackground'); g.set(b, 0, g.mix(lp, li, cam)); g.set(b, 1, g.math('ADD', g.math('MULTIPLY', lp, -.0), 1.)); o = g.add('ShaderNodeOutputWorld'); g.l.new(b.outputs[0], o.inputs[0])
def tick(t):
    if CIMG:
        im = CIMG[int(t * 12) % 48]
        for n in CAUS: n.image = im

# ---------------- PİŞİRME: prosedürel malzeme -> resim ----------------
def add_uv(o, uv):
    l = o.data.uv_layers.new(name='uv'); vi = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', vi); q = uv[vi].copy()
    q = q.reshape(-1, 4, 2); w = (q[:, :, 1].max(1) - q[:, :, 1].min(1)) > .5; q[w] = np.where((q[w] < .5) & np.array([False, True])[None, None], q[w] + 1, q[w]); l.data.foreach_set('uv', q.reshape(-1, 2).astype(np.float32).ravel())
def baked_mat(name, rough_mul=1.):
    m, g = new_mat(name); uv = g.add('ShaderNodeUVMap', uv_map='uv').outputs[0]; im = {}
    for k in ('col', 'nrm', 'rgh'):
        t = g.add('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(HERE, f'tex/{name}_{k}.png'), check_existing=True); t.image.colorspace_settings.name = 'sRGB' if k == 'col' else 'Non-Color'; g.set(t, 0, uv); im[k] = t.outputs[0]
    n = g.add('ShaderNodeNormalMap', uv_map='uv'); g.set(n, 'Color', im['nrm']); g.set(n, 'Strength', 1.)
    finish(g, pbr(g, im['col'], im['rgh'], n.outputs[0], .5)); return m
def bake(o, name, size=2048):
    s = bpy.context.scene; mat = o.data.materials[0]; nt = mat.node_tree; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    old = s.cycles.samples; s.cycles.samples = 1; s.cycles.use_denoising = False
    for k, typ in (('col', 'DIFFUSE'), ('nrm', 'NORMAL'), ('rgh', 'ROUGHNESS')):
        im = bpy.data.images.new(name + k, size, size, float_buffer=False); im.colorspace_settings.name = 'sRGB' if k == 'col' else 'Non-Color'; t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; nt.nodes.active = t
        a = dict(type=typ, margin=8, use_clear=True)
        if typ == 'DIFFUSE': a['pass_filter'] = {'COLOR'}
        bpy.ops.object.bake(**a); im.filepath_raw = os.path.join(HERE, f'tex/{name}_{k}.png'); im.file_format = 'PNG'; im.save(); nt.nodes.remove(t)
    s.cycles.samples = old; s.cycles.use_denoising = True; print('pişti', name, flush=True)
