# kullanım: sahneler.py <sahne,sahne|hepsi> [orta | 0..1 | tam] [genişlik] ; tam: out/g_%05d.jpg (24 fps, küresel kare no)
import sys, time, json, math; sys.path.insert(0, '.'); from shark import *
FPS = 24
CUT = json.load(open('cut.json'))   # [ad, başlangıç, bitiş]: ses gelince tl_yap.py yazar
UD = {}
lerp = lambda a, b, u: a + (b - a) * u
def sm(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def fbm2(X, Y, sc, oc=5, seed=0.):
    """hızlı değer gürültüsü"""
    r = np.random.default_rng(int(seed * 10) + 5); G = r.random((256, 256)); out = 0; a = 1.
    for o in range(oc):
        x = X * sc + 31.7 * o; y = Y * sc + 17.3 * o; i = np.floor(x).astype(int); j = np.floor(y).astype(int); u = x - i; v = y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); g = lambda p, q: G[p % 256, q % 256]
        out = out + a * ((g(i, j) * (1 - u) + g(i + 1, j) * u) * (1 - v) + (g(i, j + 1) * (1 - u) + g(i + 1, j + 1) * u) * v - .5); a *= .5; sc *= 2.03
    return out
# ---------------- SU ALTI ----------------
def underwater(floor=None, surf=3.2, fish=0, grass=False, rays=9, k=.05, bright=1., area=26., center=(0, 0)):
    FOG.update(on=True, k=k); FOG['caus'] = .42 * bright; FOG['cs'] = .62; world_water(); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = .9 * bright
    sunlight(3.4 * bright, (.35, .25, 0), .05, (.82, 1, .94)); E = dict(up=[], t=[])
    m, g = new_mat('yuzey'); tv = g.add('ShaderNodeValue'); E['tv'] = tv; geo = g.add('ShaderNodeNewGeometry'); n4 = g.add('ShaderNodeTexNoise', noise_dimensions='4D'); g.set(n4, 'Vector', geo.outputs['Position']); g.set(n4, 'W', tv.outputs[0]); g.set(n4, 'Scale', .75); g.set(n4, 'Detail', 4.); g.set(n4, 'Distortion', .8)
    nz = g.math('ABSOLUTE', g.add('ShaderNodeSeparateXYZ', i_0=geo.outputs['Incoming']).outputs[2]); nz = g.math('ADD', nz, g.math('MULTIPLY', g.math('SUBTRACT', n4.outputs[0], .5), 1.1))
    col = g.ramp(nz, [(.28, (.01, .16, .26)), (.52, (.05, .42, .56)), (.70, (.35, .95, 1.)), (.92, (1., 1., 1.))]); e = g.add('ShaderNodeEmission'); g.set(e, 0, col); g.set(e, 1, 1.25 * bright); finish(g, e.outputs[0])
    n = 2; xs = np.linspace(-70, 70, n); X, Y = np.meshgrid(xs, xs, indexing='ij'); o = mesh('yuzey', np.stack([X + center[0], Y + center[1], np.full_like(X, surf)], -1).reshape(-1, 3), grid_faces(n, n), m); o.visible_shadow = False; o.visible_diffuse = False
    # ışık huzmeleri
    m, g = new_mat('huzme'); uv = g.attr('st').outputs['Vector']; sp = g.add('ShaderNodeSeparateXYZ', i_0=uv); rv = g.add('ShaderNodeValue'); E['rv'] = rv
    s4 = g.math('MULTIPLY', g.math('MULTIPLY', sp.outputs[0], g.math('SUBTRACT', 1., sp.outputs[0])), 4.); fd = g.math('MULTIPLY', sp.outputs[1], g.math('MINIMUM', g.math('MULTIPLY', g.math('SUBTRACT', 1., sp.outputs[1]), 5.), 1.))
    fl = g.math('MULTIPLY_ADD', g.math('SINE', g.math('ADD', rv.outputs[0], g.math('MULTIPLY', sp.outputs[2], 9.))), .35, .65); a = g.math('MULTIPLY', g.math('MULTIPLY', g.math('POWER', s4, 1.6), fd), g.math('MULTIPLY', fl, .16 * bright))
    em = g.add('ShaderNodeEmission'); g.set(em, 0, (.55, 1., 1., 1)); g.set(em, 1, a); tr = g.add('ShaderNodeBsdfTransparent'); ad = g.add('ShaderNodeAddShader'); g.l.new(em.outputs[0], ad.inputs[0]); g.l.new(tr.outputs[0], ad.inputs[1]); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(ad.outputs[0], ou.inputs[0])
    E['rays'] = []
    for i in range(rays):
        w = rng.uniform(.25, .9); L = 9; V = np.array([[-w * .5, 0, 0], [w * .5, 0, 0], [w * 1.0, 0, -L], [-w * 1.0, 0, -L]]); o = mesh('huzme', V, [[0, 1, 2, 3]], m, dict(st=[[0, 1, i], [1, 1, i], [1, 0, i], [0, 0, i]])); o.location = (center[0] + rng.uniform(-6, 6), center[1] + rng.uniform(-6, 6), surf); o.visible_diffuse = o.visible_glossy = o.visible_shadow = False; E['rays'].append((o, rng.uniform(-.06, .06)))
    # tanecikler
    mm, g = new_mat('tane'); e = g.add('ShaderNodeEmission'); g.set(e, 0, (.6, .95, .95, 1)); g.set(e, 1, .55 * bright); finish(g, e.outputs[0]); N_ = 700; c = rng.uniform(-1, 1, (N_, 3)) * [7, 7, 2.8] + [center[0], center[1], .2]; r = rng.uniform(.0015, .0042, N_)[:, None, None]
    q = np.array([[1, 0, -.7], [-1, 0, -.7], [0, 1, .7], [0, -1, .7]]); V = (c[:, None] + q[None] * r).reshape(-1, 3); b = np.arange(N_)[:, None, None] * 4; F = (np.array([[0, 1, 2], [0, 3, 1], [0, 2, 3], [1, 3, 2]])[None] + b).reshape(-1, 3); E['mote'] = mesh('tane', V, F, mm, smooth_=False); E['mote'].visible_shadow = False
    if floor is not None:
        m, g = new_mat('taban'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; c = g.ramp(g.noise(p, .55, 4), [(.35, (.34, .28, .18)), (.65, (.62, .54, .38))]); w = g.add('ShaderNodeTexWave', wave_type='BANDS'); g.set(w, 'Vector', p); g.set(w, 'Scale', 1.5); g.set(w, 'Distortion', 5.); g.set(w, 'Detail', 2.); c = g.mix(g.math('MULTIPLY', w.outputs[1], .25), c, (.25, .2, .13, 1)); finish(g, pbr(g, c, .95, g.bump(w.outputs[1], .6, .05), .1))
        n = 220; q = np.linspace(-1, 1, n); xs = area * np.sign(q) * np.abs(q) ** 1.6; X, Y = np.meshgrid(xs, xs, indexing='ij'); Z = floor + .5 * fbm2(X + 50, Y + 50, .16, 4); mesh('taban', np.stack([X + center[0], Y + center[1], Z], -1).reshape(-1, 3), grid_faces(n, n), m); E['Z'] = lambda x, y: floor + .5 * fbm2(np.asarray(x) - center[0] + 50, np.asarray(y) - center[1] + 50, .16, 4)
        m, g = new_mat('kaya'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; c = g.ramp(g.noise(p, 2.2, 5), [(.3, (.05, .055, .035)), (.55, (.16, .13, .085)), (.75, (.30, .19, .12))]); finish(g, pbr(g, c, .9, g.bump(g.noise(p, 9., 5), .8, .05), .15))
        for i in range(16):
            a, r = rng.uniform(0, 6.28), rng.uniform(2.2, 11); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=1); o = bpy.context.object; v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v *= (1 + .55 * fbm2(v[:, 0] * 1. + i * 3, v[:, 1] + v[:, 2] * 1.7, 1.1, 5))[:, None]; setco(o, v * [1, .8, .55]); bpy.ops.object.shade_smooth(); s = rng.uniform(.25, .8); o.scale = (s, s, s); x, y = center[0] + r * np.cos(a), center[1] + r * np.sin(a); o.location = (x, y, float(E['Z'](np.array([x]), np.array([y]))[0])); o.rotation_euler = (0, 0, a * 3); o.data.materials.append(m)
        if grass:
            m, g = new_mat('cayir'); h = g.attr('h').outputs['Fac']; rn = g.attr('r').outputs['Fac']; c = g.mix(h, (.012, .045, .012, 1), (.10, .24, .035, 1)); c = g.mix(g.math('MULTIPLY', rn, .4), c, (.16, .15, .04, 1)); finish(g, pbr(g, c, .5, caus=False)); N_ = 5200; cl = rng.uniform(-9, 9, (26, 2)); k_ = rng.integers(0, 26, N_); xy = cl[k_] + rng.normal(0, .75, (N_, 2)) + np.array(center); H = rng.uniform(.25, .75, N_); A = rng.uniform(0, 6.28, N_); E['gr'] = (xy, H, A, E['Z'](xy[:, 0], xy[:, 1])); S = np.linspace(0, 1, 5); F = (np.array([[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(4)])[None] + np.arange(N_)[:, None, None] * 10).reshape(-1, 4)
            E['gro'] = mesh('cayir', np.zeros((N_ * 10, 3)), F, m, dict(h=np.tile(np.repeat(S, 2), N_), r=np.repeat(rng.random(N_), 10)))
    if fish:
        m = simple_mat('balik', (.42, .50, .52), .28, caus=False); P, F, q, sn = loft([(.5, 0, .005, .01, .01), (.38, 0, .045, .08, .08), (.12, 0, .065, .13, .13), (-.2, 0, .035, .07, .07), (-.38, 0, .012, .03, .03), (-.5, 0, .006, .15, .15), (-.52, 0, .002, .13, .13)], 16, 26); me = mesh('balik', P * .16, F, m).data; E['fish'] = []
        for i in range(fish): o = bpy.data.objects.new('b', me); bpy.context.scene.collection.objects.link(o); E['fish'].append((o, rng.normal(0, 1, 3) * [1.3, .8, .4], rng.uniform(0, 6.28)))
        bpy.data.objects.remove(bpy.data.objects['balik'])
    return E
def uw_tick(E, t, cam, fishc=None, fdir=0.):
    tick(t); E['tv'].outputs[0].default_value = t * .35; E['rv'].outputs[0].default_value = t * .9
    for o, a in E['rays']: d = Vector(cam) - o.location; o.rotation_euler = (0, .28 + a, math.atan2(d.y, d.x) + math.pi / 2)
    E['mote'].location = (.12 * t * .5, .03 * math.sin(t), -.02 * t)
    if 'gr' in E:
        xy, H, A, Z = E['gr']; S = np.linspace(0, 1, 5)[None]; sw = (.22 * np.sin(t * 1.3 + xy[:, 0] * .8 + xy[:, 1] * .4)[:, None] + .1) * S ** 1.8 * H[:, None]; w = (.011 * (1 - S ** 3 * .8)); bx = xy[:, :1] + sw + .12 * np.cos(A)[:, None] * S * H[:, None]; by = xy[:, 1:] + .12 * np.sin(A)[:, None] * S * H[:, None]; bz = Z[:, None] - .03 + H[:, None] * S * .96
        ca, sa = -np.sin(A)[:, None] * w, np.cos(A)[:, None] * w; V = np.stack([np.stack([bx - ca, by - sa, bz], -1), np.stack([bx + ca, by + sa, bz], -1)], 2).reshape(-1, 3); setco(E['gro'], V)
    for o, p, ph in E.get('fish', []):
        c = fishc or (0, 0, 0); a = fdir + .12 * math.sin(t * .8 + ph) ; o.location = (c[0] + p[0] + .1 * math.sin(t + ph), c[1] + p[1] + .1 * math.cos(t * .7 + ph), c[2] + p[2]); o.rotation_euler = (0, 0, a + .16 * math.sin(t * 9 + ph))
def sky(elev=35., rot=200., strength=.12, sun=True, dust=1.):
    FOG['on'] = False; w = bpy.data.worlds.new('g'); bpy.context.scene.world = w; w.use_nodes = True; g = N(w.node_tree); s = g.add('ShaderNodeTexSky')
    for ty in ('MULTIPLE_SCATTERING', 'NISHITA', 'SINGLE_SCATTERING'):
        try: s.sky_type = ty; break
        except TypeError: pass
    s.sun_elevation = math.radians(elev); s.sun_rotation = math.radians(rot); s.sun_disc = False; b = w.node_tree.nodes['Background']; g.l.new(s.outputs[0], b.inputs[0]); b.inputs[1].default_value = strength; return w
def night(stars=True, base=(.006, .012, .030), hor=(.030, .050, .085), st=1.):
    FOG['on'] = False; w = bpy.data.worlds.new('n'); bpy.context.scene.world = w; w.use_nodes = True; g = N(w.node_tree); b = w.node_tree.nodes['Background']; tc = g.add('ShaderNodeTexCoord').outputs['Generated']; z = g.add('ShaderNodeSeparateXYZ', i_0=tc).outputs[2]; c = g.ramp(z, [(.0, hor), (.28, base), (1, base)])
    v = g.voro(tc, 95., 'F1'); s = g.math('MULTIPLY', g.math('LESS_THAN', v.outputs['Distance'], .055), g.math('POWER', g.add('ShaderNodeSeparateColor', i_0=v.outputs['Color']).outputs[0], 3.)); s = g.math('MULTIPLY', s, g.math('MULTIPLY', g.math('GREATER_THAN', z, .02), 1.6 if stars else 0.)); c = g.mix(1., c, g.mix(g.math('MINIMUM', s, 1.), (0, 0, 0, 1), (1, .97, .9, 1)), 'ADD'); g.l.new(c, b.inputs[0]); b.inputs[1].default_value = st; return w
def ocean(size=60., scale=.35, wind=5., res=14, rep=(2, 2), loc=(0, 0, 0), deep=(.002, .018, .035), shore=None, rough=.07):
    bpy.ops.mesh.primitive_plane_add(size=2, location=loc); o = bpy.context.object; m = o.modifiers.new('o', 'OCEAN'); m.geometry_mode = 'GENERATE'; m.resolution = res; m.spatial_size = int(size); m.repeat_x, m.repeat_y = rep; m.wave_scale = scale; m.choppiness = 1.1; m.wind_velocity = wind; m.wave_scale_min = .02; m.random_seed = 4
    mt, g = new_mat('deniz'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; bp = g.bump(g.noise(p, 5., 4, .6), .35, .05); tv = g.add('ShaderNodeValue')
    if shore is None: finish(g, pbr(g, (*deep, 1), rough, bp, .5))
    else:
        x = g.add('ShaderNodeSeparateXYZ', i_0=p).outputs[0]; nz = g.noise(p, .9, 5, .6); d = g.math('ADD', g.math('SUBTRACT', x, shore), g.math('MULTIPLY', g.math('SUBTRACT', nz, .5), 1.0)); dd = g.math('MULTIPLY', d, .1)
        c = g.ramp(dd, [(.0, tuple(v * 6 for v in deep)), (.25, tuple(v * 3.2 for v in deep)), (1., deep)]); lace = g.voro(g.add('ShaderNodeVectorMath', operation='ADD', i_0=p, i_1=g.add('ShaderNodeCombineXYZ', i_0=tv.outputs[0]).outputs[0]).outputs[0], 3.2); fo = g.ramp(lace.outputs[0], [(.02, (1, 1, 1)), (.13, (0, 0, 0))])
        edge = g.ramp(d, [(.12, (1, 1, 1)), (.34, (.55, .55, .55)), (.95, (0, 0, 0))]); fm = g.math('MULTIPLY', edge, g.math('MULTIPLY_ADD', fo, .75, g.math('MULTIPLY', g.ramp(d, [(.10, (1, 1, 1)), (.30, (0, 0, 0))]), .8)), clamp=True); c = g.mix(fm, c, (.75, .80, .82, 1)); sh = pbr(g, c, g.mix(fm, (rough,) * 3 + (1,), (.7, .7, .7, 1)), bp, .5)
        tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MAXIMUM', fm, g.ramp(d, [(.10, (.25, .25, .25)), (1., (1, 1, 1))]))); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(sh, mx.inputs[2]); finish(g, mx.outputs[0])
    o.data.materials.append(mt); return o, m, tv
def spot(loc, tgt, e, size=.5, col=(1, .86, .66), blend=.6, rad=.05):
    l = bpy.data.lights.new('sp', 'SPOT'); l.energy = e; l.spot_size = size; l.spot_blend = blend; l.color = col; l.shadow_soft_size = rad; o = bpy.data.objects.new('sp', l); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
P2 = {}
def mark(name, p): pass
# ---------------- YÜZÜŞ ----------------
def go(k, t, P, amp=1., f=.55, roll=0., pec=0.):
    """P(t) yolu boyunca yüzdürür; dönüşte gövde bükülür ve hafif yatar"""
    p, q, r = (np.array(P(t + d), float) for d in (0, .08, .55)); d = q - p; e = np.array(P(t + .63), float) - r; yaw = math.atan2(d[1], d[0]); y2 = math.atan2(e[1], e[0]); w = ((y2 - yaw + math.pi) % (2 * math.pi) - math.pi) / .55
    k.pose(t + k.ph, amp, f, max(-.55, min(.55, -w * .55)), pec); k.at(p, yaw, math.atan2(d[2], math.hypot(d[0], d[1]) + 1e-6), roll + max(-.35, min(.35, w * .45)))
def sh(L=2., ph=0., notch=0., hi=True, name='kb', mat=None, pup=False): k = Shark(name, L, notch, mat, hi, pup); k.ph = ph; return k
DUR = [2.]
def line(a, v):
    """a: sahnenin ORTASINDAKI konum; süre değişse de geçiş kadrajda kalır"""
    a, v = np.array(a, float), np.array(v, float); return lambda t: a + v * (t - DUR[0] / 2)
def circ(c, r, w, ph, z=0., wob=.15): return lambda t: (c[0] + r * math.cos(w * t + ph), c[1] + r * math.sin(w * t + ph), c[2] + z + wob * math.sin(.5 * t + ph))
def group(n, L=2., hi=False, seed=3):
    r = np.random.default_rng(seed); m = shark_mat('g'); return [sh(L * r.uniform(.9, 1.06), r.uniform(0, 5), 0, hi, f'g{i}', m) for i in range(n)]
# ---------------- KOY (havadan) ----------------
def coast(X, Y):
    """+: kara içi metre, -: denizde metre. koyun ağzı -y yönünde"""
    n = 40 * fbm2(X + 700, Y + 700, .016, 4, 1.) + 9 * fbm2(X + 700, Y + 700, .09, 3, 2.); r = np.hypot((X + 6 + .12 * Y) / 72., (Y - 6) / 96.); bay = (r - 1) * 80; hp = Y + 78 + .0016 * X ** 2; return np.minimum(bay, np.where(True, np.maximum(-1e3, hp + 0 * X), 0)) + n
def koyz(X, Y):
    d = coast(X, Y); h = np.clip(d, 0, None); up = 2.2 * smooth(d, 0, 2.5) + 105 * (1 - np.exp(-h / 120.)) * (1 + .95 * fbm2(X + 900, Y + 900, .014, 5, 3.)) + 1.3 * fbm2(X + 900, Y + 900, .22, 4, 4.) * smooth(d, 0, 4); s = np.clip(-d, 0, None); dn = -(.25 + 5.2 * (1 - np.exp(-s / 26.)) + .035 * s) - .35 * fbm2(X + 900, Y + 900, .25, 4, 5.) * smooth(s, 1, 8); return np.where(d > 0, up, dn)
def koy(trees=9000, focus=(0, 0), berrak=.135, yans=.20, ext=420):
    n = 620; q = np.linspace(-1, 1, n); a = ext * np.sign(q) * np.abs(q) ** 2. + 25 * q; X, Y = np.meshgrid(a + focus[0], a + focus[1], indexing='ij'); Z = koyz(X, Y); m, g = new_mat('arazi'); geo = g.add('ShaderNodeNewGeometry'); p = geo.outputs['Position']; z = g.add('ShaderNodeSeparateXYZ', i_0=p).outputs[2]; nn = g.noise(p, .12, 6, .65); n2 = g.noise(p, 1.3, 5, .65)
    rock = g.ramp(n2, [(.30, (.20, .155, .11)), (.5, (.40, .32, .23)), (.72, (.62, .54, .42))]); soil = g.ramp(nn, [(.35, (.055, .070, .022)), (.55, (.13, .115, .050)), (.72, (.30, .22, .13))]); bed = g.ramp(g.noise(p, .055, 5, .55), [(.44, (.045, .085, .045)), (.50, (.20, .22, .12)), (.56, (.60, .56, .42)), (.75, (.70, .66, .51))]); bed = g.mix(.25, bed, rock)
    c = g.mix(g.ramp(g.math('ADD', g.math('MULTIPLY', z, .16), g.math('MULTIPLY', n2, .35)), [(.50, (0, 0, 0)), (.75, (1, 1, 1))]), rock, soil); c = g.mix(g.math('GREATER_THAN', z, -.12), bed, c); finish(g, pbr(g, c, .95, g.bump(n2, .7, .5), .1)); mesh('arazi', np.stack([X, Y, Z], -1).reshape(-1, 3), grid_faces(n, n), m)
    # su: altı görünür, derinleştikçe renk koyulaşır
    n = 420; a = 900 * np.sign(q[::1][:n] if 0 else np.linspace(-1, 1, n)) * np.abs(np.linspace(-1, 1, n)) ** 2.4 + 25 * np.linspace(-1, 1, n); X, Y = np.meshgrid(a + focus[0], a + focus[1], indexing='ij'); D = -koyz(X, Y); m, g = new_mat('koysu'); d = g.attr('d').outputs['Fac']; p = g.add('ShaderNodeNewGeometry').outputs['Position']; tv = g.add('ShaderNodeValue'); n4 = g.add('ShaderNodeTexNoise', noise_dimensions='4D'); g.set(n4, 'Vector', p); g.set(n4, 'W', tv.outputs[0]); g.set(n4, 'Scale', .9); g.set(n4, 'Detail', 5.); g.set(n4, 'Roughness', .6)
    n5 = g.add('ShaderNodeTexNoise', noise_dimensions='4D'); g.set(n5, 'Vector', p); g.set(n5, 'W', tv.outputs[0]); g.set(n5, 'Scale', .12); g.set(n5, 'Detail', 3.); hh = g.math('ADD', n4.outputs[0], g.math('MULTIPLY', n5.outputs[0], 1.6)); nr = g.bump(hh, .10, .5)
    col = g.ramp(g.math('MULTIPLY', d, .06), [(.0, (.07, .56, .50)), (.16, (.018, .36, .40)), (.40, (.004, .13, .23)), (1., (.0015, .030, .085))]); em = g.add('ShaderNodeBsdfDiffuse'); g.set(em, 0, col); ee = g.add('ShaderNodeEmission'); g.set(ee, 0, col); g.set(ee, 1, .38); a1 = g.add('ShaderNodeAddShader'); g.l.new(em.outputs[0], a1.inputs[0]); g.l.new(ee.outputs[0], a1.inputs[1])
    tr = g.add('ShaderNodeBsdfTransparent'); g.set(tr, 0, g.ramp(g.math('MULTIPLY', d, .12), [(.0, (.95, 1, 1)), (1., (.42, .86, .90))])); fac = g.math('SUBTRACT', 1., g.math('EXPONENT', g.math('MULTIPLY', d, -berrak))); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('MAXIMUM', fac, 0.)); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(a1.outputs[0], mx.inputs[2])
    gl = g.add('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .09; g.set(gl, 'Normal', nr); fr_ = g.add('ShaderNodeFresnel'); fr_.inputs[0].default_value = 1.33; g.set(fr_, 'Normal', nr); m2 = g.add('ShaderNodeMixShader'); g.set(m2, 0, g.math('MULTIPLY', fr_.outputs[0], yans)); g.l.new(mx.outputs[0], m2.inputs[1]); g.l.new(gl.outputs[0], m2.inputs[2]); o = g.add('ShaderNodeOutputMaterial'); g.l.new(m2.outputs[0], o.inputs[0])
    su = mesh('koysu', np.stack([X, Y, np.zeros_like(X)], -1).reshape(-1, 3), grid_faces(n, n), m, dict(d=np.clip(D, 0, 60).ravel())); su.visible_shadow = False
    # kızılçam: üç gövde biçimi, örnekleme ile
    rr = np.random.default_rng(5); bm = simple_mat('govde', (.13, .075, .045), .9); me = []
    for j in range(3):
        mt, g = new_mat(f'cam{j}'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; rn = g.add('ShaderNodeObjectInfo').outputs['Random']; c = g.ramp(g.math('ADD', g.math('MULTIPLY', g.noise(p, 1.5, 4), .7), g.math('MULTIPLY', rn, .3)), [(.3, (.012, .030, .008)), (.52, (.040, .080, .018)), (.75, (.11, .15, .038))]); finish(g, pbr(g, c, .8, spec=.15)); V, F = [], []; b = 0
        for i in range(7):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1); o = bpy.context.object; v = np.array([q_.co[:] for q_ in o.data.vertices]); f = np.array([q_.vertices[:] for q_ in o.data.polygons]); bpy.data.objects.remove(o); h = i / 6; v *= (1 + .55 * fbm2(v[:, 0] + i * 5 + j * 9, v[:, 1] + v[:, 2] * 1.6, 2.2, 3))[:, None]; s = (1.55 - .95 * h) * rr.uniform(.8, 1.15); v = v * [s, s, s * .62] + [rr.normal(0, .55 * (1 - h * .7)), rr.normal(0, .55 * (1 - h * .7)), 1.9 + 4.3 * h]; V.append(v); F.append(f + b); b += len(v)
        o = mesh(f'cam{j}', np.vstack(V), np.vstack(F), mt); me.append(o.data); bpy.data.objects.remove(o)
    xy = rr.uniform(-330, 330, (trees * 5, 2)); d = coast(xy[:, 0], xy[:, 1]); dn = fbm2(xy[:, 0] + 900, xy[:, 1] + 900, .03, 3, 6.); ok = (d > 5) & (dn + rr.uniform(-.5, .5, len(d)) > -.42) & (np.hypot(*xy.T) < 330); xy = xy[ok][:trees]; z = koyz(xy[:, 0], xy[:, 1]); s = rr.uniform(.95, 1.75, len(xy))
    for i in range(len(xy)): o = bpy.data.objects.new('c', me[i % 3]); bpy.context.scene.collection.objects.link(o); o.location = (*xy[i], z[i] - .4); o.scale = (s[i], s[i], s[i] * 1.1); o.rotation_euler = (0, 0, i * 1.7)
    return tv
# ---------------- KÜÇÜK MODELLER ----------------
def cubuk(L=2., loc=(0, 0, 0), rot=0.):
    """araştırmacı ölçü çubuğu: her bant elli santimetre"""
    r = bpy.data.objects.new('cubuk', None); bpy.context.scene.collection.objects.link(r); r.location = loc; r.rotation_euler = (0, 0, rot); a = simple_mat('kir', (.62, .035, .02), .4); b = simple_mat('bey', (.80, .80, .76), .4); n = round(L / .5)
    for i in range(n): bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=.022, depth=.5, location=(-L / 2 + .25 + i * .5, 0, 0), rotation=(0, math.pi / 2, 0)); o = bpy.context.object; o.data.materials.append((a, b)[i % 2]); o.parent = r
    return r
def kamera3(loc, tgt, sc=1.):
    """üç ayaklı su altı kamerası"""
    r = bpy.data.objects.new('kam', None); bpy.context.scene.collection.objects.link(r); r.location = loc; r.scale = (sc,) * 3; r.rotation_euler = (0, 0, math.atan2(tgt[1] - loc[1], tgt[0] - loc[0])); bl = simple_mat('kg', (.030, .034, .040), .4); ye = simple_mat('ks', (.75, .42, .02), .45); le, g = new_mat('lens'); b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', (.004, .008, .02, 1)); g.set(b, 'Roughness', .03); g.set(b, 'Coat Weight', 1.); finish(g, b.outputs[0]); led_ = simple_mat('kled', (.9, .05, .02), .3, emis=((1, .08, .03, 1), 18.), caus=False)
    def cyl(r1, d, p, rt, m, v=36): bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r1, depth=d, location=p, rotation=rt); o = bpy.context.object; o.data.materials.append(m); o.parent = r; bv = o.modifiers.new('b', 'BEVEL'); bv.width = min(r1, d) * .15; bv.segments = 2; bpy.ops.object.shade_smooth(); return o
    cyl(.075, .24, (0, 0, .62), (0, math.pi / 2, 0), bl); cyl(.083, .035, (.115, 0, .62), (0, math.pi / 2, 0), ye); cyl(.083, .03, (-.115, 0, .62), (0, math.pi / 2, 0), ye); cyl(.05, .02, (.128, 0, .62), (0, math.pi / 2, 0), le); cyl(.02, .12, (0, 0, .50), (0, 0, 0), bl, 16); cyl(.009, .01, (.134, .058, .655), (0, math.pi / 2, 0), led_, 12)
    for i in range(3):
        a = i * 2.094 + .5; bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=.012, depth=.62); o = bpy.context.object; e = Vector((.32 * math.cos(a), .32 * math.sin(a), -.06)); s0 = Vector((0, 0, .47)); o.location = (e + s0) / 2; o.rotation_euler = (e - s0).to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(bl); o.parent = r
    return r
class Ray_:
    """vatoz: kanat uçları dalgalanır"""
    def __init__(s, sc=.5):
        n, m = 70, 90; u = np.linspace(-1, 1, n); v = np.linspace(-1, 1, m); U, W = np.meshgrid(u, v, indexing='ij'); half = np.power(np.clip(1 - np.abs(W) ** 1.7, 0, 1), .8); X = U * half * .62 + .10 * (1 - np.abs(W)) - .12 * np.abs(W); th = .11 * np.clip(1 - U ** 2, 0, 1) ** .7 * np.exp(-(W / .42) ** 2) + .012 * (1 - U ** 2); s.top = np.stack([X, W * .72, th], -1).reshape(-1, 3); bt = np.stack([X, W * .72, -.3 * th], -1).reshape(-1, 3); s.R = np.vstack([s.top, bt]); f = grid_faces(n, m); F = np.vstack([f, f[:, ::-1] + n * m])
        m_, g = new_mat('vatoz'); tc = g.attr('rest').outputs['Vector']; c = g.ramp(g.noise(tc, 9., 5, .6), [(.35, (.10, .075, .045)), (.55, (.21, .165, .105)), (.72, (.34, .28, .19))]); sp = g.voro(tc, 13., 'F1'); c = g.mix(g.ramp(sp.outputs[0], [(.16, (1, 1, 1)), (.24, (0, 0, 0))]), c, (.055, .04, .03, 1)); finish(g, pbr(g, c, .55, g.bump(g.noise(tc, 60., 3), .3, .01)))
        s.root = bpy.data.objects.new('vatoz', None); bpy.context.scene.collection.objects.link(s.root); s.root.scale = (sc,) * 3; s.o = mesh('vatoz', s.R, F, m_, dict(rest=s.R), parent=s.root); P, F, q, sn = loft([(-.45, .02, .035, .03, .02), (-.8, .02, .016, .016, .012), (-1.25, .01, .008, .008, .006), (-1.6, 0, .002, .002, .002)], 12, 30); s.tl = P; s.t = mesh('vk', P, F, m_, dict(rest=P), parent=s.root)
        for sd in (-1, 1): bpy.ops.mesh.primitive_uv_sphere_add(radius=.028, location=(.34, sd * .10, .075)); o = bpy.context.object; o.data.materials.append(simple_mat('vg', (.01, .01, .01), .1)); o.parent = s.root
    def pose(s, t, amp=1.):
        w = np.abs(s.R[:, 1]) / .72; V = s.R.copy(); V[:, 2] += amp * .17 * w ** 1.7 * np.sin(5.2 * t + 3.2 * s.R[:, 0]); setco(s.o, V); T = s.tl.copy(); T[:, 1] += .10 * np.sin(2 * t + 3 * T[:, 0]) * smooth(-T[:, 0], .4, 1.6); setco(s.t, T)
class Kalamar:
    def __init__(s, sc=.22):
        s.root = bpy.data.objects.new('kalamar', None); bpy.context.scene.collection.objects.link(s.root); s.root.scale = (sc,) * 3; m, g = new_mat('kalamar'); tc = g.attr('rest').outputs['Vector']; v = g.voro(tc, 24., 'F1'); c = g.mix(g.ramp(v.outputs[0], [(.10, (1, 1, 1)), (.28, (0, 0, 0))]), (.62, .47, .40, 1), (.34, .06, .035, 1)); finish(g, pbr(g, c, .25)); P, F, q, sn = loft([(-1., 0, .01, .01, .01), (-.8, 0, .09, .09, .09), (-.3, 0, .17, .17, .17), (.1, 0, .175, .175, .175), (.2, 0, .15, .15, .15), (.24, 0, .10, .10, .10), (.42, 0, .13, .12, .12), (.52, 0, .08, .07, .07)], 28, 50); mesh('km', P, F, m, dict(rest=P), parent=s.root)
        a = np.linspace(0, 1, 24); b = np.linspace(0, 1, 14); A, B = np.meshgrid(a, b, indexing='ij'); s.f = []
        for sd in (-1, 1): R = np.stack([-1 + .75 * A, sd * (.06 + .42 * np.sin(np.pi * A) ** .8 * B), 0 * A], -1).reshape(-1, 3); s.f.append((mesh('kf', R, grid_faces(24, 14), m, dict(rest=R), parent=s.root), R))
        s.a = []
        for i in range(10): an = i * .628; q = np.linspace(0, 1, 26); L = 1.15 if i in (2, 7) else .7; c0 = np.stack([.5 + L * q, .05 * math.cos(an) * (1 + 1.3 * np.sin(q * 2.6)), .05 * math.sin(an) * (1 + 1.3 * np.sin(q * 2.6))], -1); th = np.linspace(0, 6.283, 8, endpoint=False); r = (.022 * (1 - q * .85))[:, None]; R = np.stack([np.repeat(c0[:, :1], 8, 1), c0[:, 1:2] + r * np.cos(th), c0[:, 2:3] + r * np.sin(th)], -1).reshape(-1, 3); s.a.append((mesh('kk', R, grid_faces(26, 8, True), m, dict(rest=R), parent=s.root), R, i))
        for sd in (-1, 1): bpy.ops.mesh.primitive_uv_sphere_add(radius=.052, location=(.42, sd * .115, .02)); o = bpy.context.object; o.data.materials.append(simple_mat('kgz', (.01, .012, .02), .08)); o.parent = s.root
    def pose(s, t):
        for o, R in s.f: V = R.copy(); V[:, 2] += .16 * np.abs(R[:, 1]) / .45 * np.sin(7 * t + 7 * R[:, 0]); setco(o, V)
        for o, R, i in s.a: V = R.copy(); w = (R[:, 0] - .5) ** 1.5; V[:, 1] += .14 * w * np.sin(2.2 * t + i); V[:, 2] += .14 * w * np.cos(1.8 * t + i * 1.7); setco(o, V)
def rocks(P, s=1.2, seed=2):
    r = np.random.default_rng(seed); m, g = new_mat('kaya2'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; c = g.ramp(g.noise(p, 1.6, 6, .65), [(.3, (.045, .055, .035)), (.5, (.15, .13, .085)), (.72, (.34, .25, .16))]); finish(g, pbr(g, c, .9, g.bump(g.noise(p, 7., 6), .8, .07), .15))
    for x, y, z, k in P: bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6, radius=1); o = bpy.context.object; v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v *= (1 + .8 * fbm2(v[:, 0] + x * 3 + 20, v[:, 1] + v[:, 2] * 1.7 + y + 20, 1.2, 6))[:, None]; setco(o, v * [1, .85, .9]); bpy.ops.object.shade_smooth(); o.scale = (k * s,) * 3; o.location = (x, y, z); o.rotation_euler = (0, 0, r.uniform(0, 6)); o.data.materials.append(m)
def deep(dn=(.001, .012, .035), mid=(.006, .10, .20), up=(.06, .36, .52)): FOG.update(up=up, mid=mid, dn=dn)
# ---------------- SAHNELER ---------------- (fr(t, u): t saniye, u 0..1)
def s_h1():
    """havadan: berrak suda köpekbalıkları, kamera yükselip koyu açar"""
    sky(48, 215, .13); sunlight(3.6, (.62, .25, .4), .012, (1, .95, .86)); tv = koy(focus=(0, -18), berrak=.055, yans=.12); G = group(6, 2.4); R = [circ((0, -16, -.55), 1.7 + .75 * (i % 3), .34 + .03 * i, i * 1.05, -.1 * (i % 3)) for i in range(6)]
    def fr(t, u):
        tv.outputs[0].default_value = t * .7; v = sm(max(0, (u - .34) / .66)) ** 1.6; [go(k, t, p) for k, p in zip(G, R)]
        camera((lerp(.8, 26, v), lerp(-18.6, -150, v), lerp(9.6 - 1.4 * u, 105, v)), (0, lerp(-16., 0, v), lerp(-1, 6, v)), 34)
    return fr
def s_h2():
    """sürü kameranın üstüne gelir"""
    E = underwater(-1.6, 3.4, rays=11, k=.055); G = group(6, 2.1, True); P = [line((1.55 - 1.0 * i, y, z), (1.25, dy, dz)) for i, (y, z, dy, dz) in enumerate(((.15, .15, -.03, .02), (-1.0, .8, -.05, .03), (1.15, .55, .10, .02), (-.35, 1.35, 0, 0), (.9, 1.7, .05, 0), (-1.5, .1, -.12, 0)))]
    def fr(t, u): c = (3.7 - .1 * t, -.25, .25); [go(k, t, p, f=.75) for k, p in zip(G, P)]; camera(c, (0, .05, .62), 30); uw_tick(E, t, c)
    return fr
def s_cta():
    """kamera yavaşça geri kayar, köpekbalıkları iki yandan geçer"""
    E = underwater(-1.5, 3.6, rays=11, grass=True, center=(1, 0)); G = group(5, 2.1); P = [line((.1, .2, 1.05), (.55, -.10, 0)), line((.7, 1.5, 1.75), (-.55, -.03, .02)), line((-1.2, 3.2, .7), (.6, 0, .02)), line((.5, -.5, .05), (-.48, .05, 0)), line((-1.6, 1.6, 2.4), (.62, -.05, 0))]
    def fr(t, u): c = (.4 + .10 * t, -3.7 - .10 * t, .35); [go(k, t, p) for k, p in zip(G, P)]; camera(c, (.2 + .06 * t, 2, .62), 27); uw_tick(E, t, c)
    return fr
def s_koy2():
    """alçak uçuş: çamlı yamaçların arasından koya giriş"""
    sky(26, 118, .15); sunlight(3.8, (.95, .1, -.6), .014, (1, .90, .74)); tv = koy(focus=(0, -30))
    def fr(t, u): tv.outputs[0].default_value = t * .7; v = u; camera((lerp(-30, -8, v), lerp(-215, -150, v), lerp(78, 52, v)), (0, 0, 8), 29)
    return fr
def s_gelis():
    """kayalıkların arasındaki geçitten koya giren köpekbalığı"""
    E = underwater(-1.5, 3.4, rays=10, k=.052); rocks([(-.6, 2.3, -.6, 1.45), (-1.0, 3.3, .9, 1.2), (-.4, -2.5, -.7, 1.5), (-1.2, -3.2, .8, 1.3), (1.6, 3.0, -1.3, .8), (2.0, -2.6, -1.4, .7)]); G = [sh(2.2, 0), sh(2., 2, hi=False, name='k2')]; P = [line((.7, .25, .2), (1.15, -.10, .03)), line((-2.0, -.1, 1.0), (1.2, .05, 0))]
    def fr(t, u): c = (4.4, -.9 + .12 * t, -.35); [go(k, t, p) for k, p in zip(G, P)]; camera(c, (0, .1, .28), 31); uw_tick(E, t, c)
    return fr
def s_boy():
    """iki metrelik ölçü çubuğunun üstünden geçen köpekbalığı"""
    E = underwater(-1.35, 3.4, rays=9, k=.045); z = float(E['Z'](np.array([0.]), np.array([0.]))[0]); cubuk(2., (0, 0, z + .34)); [spot((0, 0, 9), (0, 0, 0), 0)]; k = sh(2.05, .4); m = simple_mat('ayak', (.05, .05, .055), .5)
    for x in (-.8, .8): bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=.014, depth=.5, location=(x, 0, z + .1)); bpy.context.object.data.materials.append(m)
    def fr(t, u): x = lerp(-1.6, .55, sm(min(1, u * 1.15)) * .85 + u * .15); c = (.15 * (u - .5), -3.35 + .3 * u, .10); go(k, t, lambda q: (lerp(-.75, .30, u) + .55 * (q - t), 0, z + .86)); camera(c, (0, 0, z + .72), 27); uw_tick(E, t, c)
    return fr
def s_yuzgec():
    """sırt yüzgecinin hemen yanında yüzen kamera"""
    E = underwater(None, 2.4, rays=11, k=.05, bright=1.1); k = sh(2.2, .6); sw = lambda q: (.85 * q, .05 * math.sin(q), .12 * math.sin(q * .6))
    def fr(t, u): go(k, t, sw); p = np.array(sw(t)); c = p + [lerp(.95, -.95, sm(u)), lerp(-1.55, -1.35, u), lerp(.22, .62, sm(u))]; camera(tuple(c), tuple(p + [.12, 0, .20]), 33); uw_tick(E, t, tuple(c))
    return fr
def s_gece():
    """gece: ışık hüzmesinde dip, vatoz kumdan kalkar, kalamar geçer, köpekbalığı süzülür"""
    deep((.0008, .004, .012), (.002, .018, .040), (.006, .050, .085)); E = underwater(-1.3, 4., rays=0, k=.085, bright=.16, fish=16); k = sh(2.15, .2); v = Ray_(.62); km = Kalamar(.24); spot((1.2, -3.6, 2.6), (0, .3, -.8), 900, .85, (.75, .92, 1.)); spot((-3., 2.5, 2.), (0, 0, -.6), 260, .9, (.35, .65, 1.)); z = float(E['Z'](np.array([0.]), np.array([0.]))[0]); sw = line((-.25, .35, z + .95), (.85, -.12, -.03))
    def fr(t, u): go(k, t, sw); v.pose(t); v.root.location = (-.75 + .36 * t, -.95 + .05 * t, z + .16 + .07 * t); v.root.rotation_euler = (0, -.12, .12); km.pose(t); km.root.location = (.95 - .22 * t, -.9, z + 1.72 + .10 * math.sin(t * 2)); km.root.rotation_euler = (0, .15, .35); c = (.15 + .05 * t, -3.7, .15); camera(c, (.1, 0, -.12), 28); uw_tick(E, t, c, (-.6, 2.2, .7), .2)
    return fr
def s_soru():
    """tam tepeden koy, yavaş dönüş"""
    sky(52, 200, .13); sunlight(3.6, (.55, .2, .2), .012, (1, .95, .86)); tv = koy(focus=(0, 0))
    def fr(t, u): tv.outputs[0].default_value = t * .7; a = -.9 + .5 * u; camera((95 * math.sin(a), -95 * math.cos(a) - 10, lerp(215, 175, u)), (0, -12, 0), 30)
    return fr
def s_kamera():
    """dibe konmuş araştırma kamerası, önünden köpekbalığı geçer"""
    E = underwater(-1.3, 3.4, rays=10, k=.05, grass=True, center=(3.5, 1)); z = float(E['Z'](np.array([.25]), np.array([-1.35]))[0]); kamera3((.25, -1.35, z - .03), (.9, 3, 0), 1.35); G = [sh(2.2, .3), sh(2., 1.7, hi=False, name='k2')]; P = [line((-.15, .35, .42), (.85, -.05, 0)), line((.6, 2.3, 1.35), (-.7, -.1, 0))]
    def fr(t, u): c = (-.55 + .10 * t, -3.35 + .08 * t, -.10); [go(k, t, p) for k, p in zip(G, P)]; camera(c, (.42, 1., .12), 28); uw_tick(E, t, c)
    return fr
def s_kis():
    """kış: soluk soğuk su, tek köpekbalığı"""
    deep((.004, .016, .028), (.030, .085, .115), (.16, .27, .32)); E = underwater(-1.7, 4.2, rays=3, k=.075, bright=.55); k = sh(2.1, .4); sw = line((.0, .9, .35), (.55, -.10, .02))
    def fr(t, u): go(k, t, sw, f=.42); c = (.15, -3.6 - .08 * t, .1); camera(c, (0, 1.2, .25), 29); uw_tick(E, t, c)
    return fr
def s_isin():
    """su ısınır: ışık açılır, köpekbalıkları birer birer katılır"""
    E = underwater(-1.6, 3.5, rays=13, k=.050, bright=1.1); G = group(6, 2.1); P = [circ((0, 1.6, .5), 1.25 + .3 * (i % 3), .38, i * 1.05 - 1.8, .42 * (i % 3) - .3) for i in range(6)]; 
    def fr(t, u):
        c = (.5 * math.sin(.2 * t), -3.0 + .12 * t, -.15)
        for i, (k, p) in enumerate(zip(G, P)): a = 1 - sm((u - i * .11 + .12) / .30); go(k, t, lambda q, p=p, a=a, i=i: tuple(np.array(p(q)) + np.array([(-6 if i % 2 else 6) * a, 7 * a, .4 * a])))
        camera(c, (0, 1.5, .62), 26); uw_tick(E, t, c)
    return fr
def s_kalabalik():
    """dipten yukarı bakış: gün ışığına karşı dönen grup"""
    E = underwater(None, 5.2, rays=14, k=.055, bright=.72); G = group(7, 2.1); P = [circ((0, 0, 1.4), 1.15 + .55 * (i % 3), .42 - .03 * (i % 3), i * .9, .55 * (i % 4)) for i in range(7)]
    def fr(t, u): [go(k, t, p) for k, p in zip(G, P)]; a = .12 * t; c = (.7 * math.sin(a), -.9 * math.cos(a), -2.3 + .22 * t); camera(c, (0, .15, 2.2), 25); uw_tick(E, t, c)
    return fr
def s_disi():
    """yetişkin dişinin başından kuyruğuna yakın plan"""
    E = underwater(None, 3., rays=9, k=.055); k = sh(2.3, .9); G = group(2, 2., seed=8); sw = lambda q: (.7 * q, .04 * math.sin(q), 0)
    def fr(t, u): go(k, t, sw); [go(g_, t, line((.9 * i + .4, 2.1 + .7 * i, .7 - 1.1 * i), (.78, 0, 0))) for i, g_ in enumerate(G)]; p = np.array(sw(t)); c = p + [lerp(1.75, .55, sm(u)), lerp(-1.25, -2.05, sm(u)), lerp(-.12, .15, u)]; camera(tuple(c), tuple(p + [lerp(.62, .10, sm(u)), 0, .06]), 27); uw_tick(E, t, tuple(c))
    return fr
def s_begen():
    """köpekbalığı kameranın üstünden geçer, karnı görünür"""
    E = underwater(None, 3.6, rays=12, k=.05, bright=1.1); k = sh(2.2, .3); G = group(2, 2., seed=5)
    def fr(t, u): go(k, t, lambda q: (lerp(1.3, -1.5, u) - .9 * (q - t), .1 - .5 * u, .55)); [go(g_, t, line((-.4 - .8 * i, 2.6 + i, 2.3 + .6 * i), (.6, .05, 0))) for i, g_ in enumerate(G)]; c = (-1.9, -1.5, -.95); camera(c, (lerp(.15, -.75, u), .1, .62), 25); uw_tick(E, t, c)
    return fr
def s_foto():
    """fotoğrafla tanıma: köpekbalığı yandan geçer (flaş ve çerçeve kurguda)"""
    E = underwater(-1.6, 3.4, rays=8, k=.045); k = sh(2.15, .5, notch=.030); sw = line((.05, .2, .15), (.42, 0, .01))
    def fr(t, u): go(k, t, sw); c = (.05 * t - .1, -3.0, .15); camera(c, (.02, 0, .2), 28); uw_tick(E, t, c)
    return fr
def s_kimlik():
    """yüzgeç kenarındaki çentik: ayırt edici iz (temsili)"""
    E = underwater(None, 2.6, rays=10, k=.05, bright=1.05); k = sh(2.2, .6, notch=.030); sw = lambda q: (.55 * q, 0, .02 * math.sin(q))
    def fr(t, u): go(k, t, sw, amp=.7); p = np.array(sw(t)); c = p + [lerp(-.35, .05, u), lerp(-1.75, -1.05, sm(u)), lerp(.42, .34, u)]; camera(tuple(c), tuple(p + [.10, 0, .23]), 34); uw_tick(E, t, tuple(c))
    return fr
def s_donus():
    """aynı çentikli dişi maviden çıkıp koyun kayalıklarına döner"""
    E = underwater(-1.6, 3.4, rays=10, k=.075); rocks([(1.4, 2.5, -.9, 1.3), (.4, -2.2, -1.3, .8), (2.4, 3.4, .6, 1.2)]); k = sh(2.2, .5, notch=.030)
    def fr(t, u): go(k, t, lambda q: (lerp(-3.6, 1.75, u ** .85) + 1.4 * (q - t), lerp(2.2, -.15, u) - .35 * (q - t), lerp(.9, .1, u)), f=.7); c = (3.6, -1.7, -.15); camera(c, (lerp(-.4, .9, u), lerp(.5, 0, u), .2), 30); uw_tick(E, t, c)
    return fr
def s_ureme():
    """deniz çayırı üstünde yan yana iki köpekbalığı"""
    E = underwater(-1.35, 3.3, rays=12, k=.045, grass=True, center=(.5, .8), fish=14); G = [sh(2.2, .2), sh(2.0, .75, name='k2')]; P = [lambda q: (.05 + .42 * (q - DUR[0] / 2), .1 + .16 * math.sin(.8 * q), .12), lambda q: (-.2 + .5 * (q - DUR[0] / 2), 1.0 - .14 * math.sin(.8 * q), .82)]
    def fr(t, u): [go(k, t, p) for k, p in zip(G, P)]; c = (.6 - .12 * t, -3.1, .5); camera(c, (.0 + .05 * t, .7, .22), 27); uw_tick(E, t, c, (1.4, 2.6, 1.5), .2)
    return fr
def s_dogur():
    """yavru annenin yanından ayrılıp yüzer"""
    E = underwater(-1.4, 3.3, rays=10, k=.05, grass=True, center=(.5, 1)); k = sh(2.3, .4); y = sh(.62, 0, name='yv', pup=True); y2 = sh(.60, .8, name='yv2', pup=True)
    def fr(t, u):
        go(k, t, line((.0, .35, .42), (.32, .05, .01))); b = sm(u * 1.25); q0 = lambda q: (-.75 + .20 * q + .95 * b + .5 * (q - t), .25 - 1.35 * b - .3 * (q - t), .18 - .52 * b); go(y, t, q0, f=1.25); go(y2, t, lambda q: (-1.15 + .32 * q + .25 * b, .05 - .75 * b, .10 - .12 * b), f=1.2); c = (.35, -3.05, .05); camera(c, (.0 + .04 * t, 0, .12), 28); uw_tick(E, t, c)
    return fr
def s_hamile():
    """gövde yavaşça saydamlaşır, içindeki yavrular görünür (temsili)"""
    deep((.001, .010, .030), (.004, .060, .125), (.03, .20, .32)); E = underwater(None, 4., rays=6, k=.05, bright=.7); mt = shark_mat('hay', True); gv = mt.node_tree.nodes[mt['gv']]; k = sh(2.3, .4, mat=mt); P = []; r = np.random.default_rng(3)
    for i in range(6): y = Shark(f'y{i}', .40, 0, None, False, True); y.ph = i * .7; y.root.parent = k.root; P.append((y, (.02 + .20 * (i // 2) - .25, (-1) ** i * .058, -.045 + .075 * (i % 2)), .12 * (-1) ** i, 0 if i % 2 else math.pi))
    sw = lambda q: (.3 * q, 0, .03 * math.sin(q)); sunlight(1.2, (1.2, 0, .3), .1, (.6, .85, 1.))
    def fr(t, u):
        gv.outputs[0].default_value = .93 * sm((u - .05) / .35); go(k, t, sw, amp=.45, f=.4)
        for y, p, a, d in P: y.pose(t + y.ph, .5, .5, .6 if d else -.6); y.at(p, a + d)
        p = np.array(sw(t)); c = p + [lerp(.5, .18, sm(u)), lerp(-3.2, -2.55, sm(u)), lerp(.15, .10, u)]; camera(tuple(c), tuple(p + [lerp(-.1, .02, sm(u)), 0, 0]), 29); uw_tick(E, t, tuple(c))
    return fr
def s_yavru():
    """yarım metrelik tek bant ile yavru"""
    E = underwater(-1.2, 3.2, rays=10, k=.045, grass=False, fish=8); z = float(E['Z'](np.array([0.]), np.array([0.]))[0]); cubuk(.5, (0, 0, z + .10)); y = sh(.64, .2, name='yv', pup=True)
    m = simple_mat('ayak', (.05, .05, .055), .5)
    for x in (-.2, .2): bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=.009, depth=.2, location=(x, 0, z + .02)); bpy.context.object.data.materials.append(m)
    def fr(t, u): go(y, t, lambda q: (lerp(-.40, .20, sm(u * .9)) + .3 * (q - t), 0, z + .30 + .01 * math.sin(2 * q)), f=1.15); c = (.12 * (u - .5), -1.42 + .1 * u, z + .34); camera(c, (0, 0, z + .24), 27); uw_tick(E, t, c, (.6, 2.8, .7), 3.)
    return fr
def s_ayril():
    """köpekbalıkları koydan maviye doğru uzaklaşır"""
    E = underwater(-1.7, 3.5, rays=9, k=.10); G = group(5, 2.15); P = [line((.35 + .75 * (i % 3), .2 + 1.05 * i, -.1 + .62 * (i % 3)), (-.05 + .03 * i, 1.05, .02)) for i in range(5)]
    def fr(t, u): c = (.9, -3.3 + .2 * t, .75); [go(k, t, p, f=.65) for k, p in zip(G, P)]; camera(c, (1., 3, .55), 27); uw_tick(E, t, c)
    return fr
def s_nerede():
    """yamaçtan aşağı, karanlığa inen dişi"""
    deep((.0006, .004, .014), (.003, .045, .095), (.03, .26, .40)); E = underwater(None, 4., rays=5, k=.085, bright=.75); k = sh(2.25, .3); m, g = new_mat('yamac'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; c = g.ramp(g.noise(p, .9, 6, .65), [(.3, (.035, .045, .035)), (.52, (.13, .12, .08)), (.72, (.28, .22, .15))]); finish(g, pbr(g, c, .95, g.bump(g.noise(p, 4., 6), .8, .12), .1)); X, Y = np.meshgrid(np.linspace(-7, 9, 260), np.linspace(-5, 12, 260), indexing='ij'); Z = -2.0 - .62 * np.clip(X + 1.6, 0, None) ** 1.12 + .75 * fbm2(X + 40, Y + 40, .42, 6, 7.); mesh('yamac', np.stack([X, Y, Z], -1).reshape(-1, 3), grid_faces(260, 260), m)
    def fr(t, u): go(k, t, line((.25, .9, -.35), (.55, .13, -.32)), f=.6); c = (-.6, -2.5, .75 - .05 * t); camera(c, (.30 + .22 * t, 1.2, -.45 - .24 * t), 27); uw_tick(E, t, c)
    return fr
def s_baska():
    """uçsuz mavide küçülen tek köpekbalığı"""
    deep((.001, .010, .035), (.008, .12, .24), (.10, .50, .66)); E = underwater(None, 5.5, rays=12, k=.055); k = sh(2.2, .3)
    def fr(t, u): go(k, t, lambda q: (-.6 + .35 * q, -1.6 + lerp(0, 4.6, u) + 1.4 * (q - t), .35 + .15 * u), f=.6); c = (.1, -4.2, -.25); camera(c, (.15, 2, .75), 26); uw_tick(E, t, c)
    return fr
def s_izle():
    """kamera gündüzden geceye izler; ışık kısılır, köpekbalıkları geçer"""
    E = underwater(-1.3, 3.4, rays=10, k=.055, center=(3, 1)); z = float(E['Z'](np.array([.0]), np.array([-1.2]))[0]); kamera3((.0, -1.2, z - .03), (-.5, -4, 0), 1.45); G = group(3, 2.1); sun = bpy.data.objects['sun'].data; wt = bpy.context.scene.world.node_tree; bg = wt.nodes['Background'].inputs[1]; wt.links.remove(bg.links[0]); sp = spot((1.6, -3.4, 1.8), (0, -1, -.5), 0, .8, (.6, .85, 1.)); P = [line((-.25, .5, .55), (.75, 0, 0)), line((1.5, 1.4, 1.2), (-.85, 0, 0)), line((-2.4, .3, .35), (1.15, 0, 0))]; fogm = [n for m in bpy.data.materials if m.node_tree for n in m.node_tree.nodes if n.type == 'EMISSION' and not n.inputs[1].is_linked]; base = [n.inputs[1].default_value for n in fogm]; e0 = sun.energy
    ca = [n for m in bpy.data.materials if m.node_tree for n in m.node_tree.nodes if n.type == 'MATH' and n.operation == 'MULTIPLY' and abs(n.inputs[1].default_value - FOG['caus'] * 7.) < 1e-5 and not n.inputs[1].is_linked]
    def fr(t, u):
        d = lerp(1., .10, sm((u - .28) / .42)); sun.energy = e0 * d; bg.default_value = d; sp.data.energy = 330 * (1 - d); [setattr(n.inputs[1], 'default_value', b * d) for n, b in zip(fogm, base)]; [setattr(n.inputs[1], 'default_value', FOG['caus'] * 7. * d) for n in ca]; [go(k, t, p) for k, p in zip(G, P)]; c = (.5 - .12 * t, -3.6 + .10 * t, -.25); camera(c, (.05, -.4, -.02), 28); uw_tick(E, t, c)
    return fr
def s_final():
    """yüz yüze: köpekbalığı yavaşça yaklaşır ve döner"""
    E = underwater(None, 3.4, rays=12, k=.06); k = sh(2.25, .3); G = group(3, 2., seed=9)
    def fr(t, u): go(k, t, lambda q: (lerp(-1.3, .75, u ** .9) + .8 * (q - t), .20 * math.sin(.7 * q) - .1 + .5 * u ** 3, .10), amp=.8); [go(g_, t, line((-2.6 - 1. * i, -.9 + 1.1 * i, 1.0 + .5 * i), (.6, .04, 0))) for i, g_ in enumerate(G)]; c = (3.1, -.85, -.12); camera(c, (.2, 0, .24), 31); uw_tick(E, t, c)
    return fr
def s_logo():
    """akşamüstü koy, kamera uzaklaşır"""
    sky(9, 118, .16); sunlight(3.2, (1.32, .1, -.62), .02, (1, .66, .38)); tv = koy(focus=(0, -30))
    def fr(t, u): tv.outputs[0].default_value = t * .7; camera((lerp(-10, -26, u), lerp(-165, -200, u), lerp(48, 66, u)), (0, 0, 10), 29)
    return fr
if __name__ == '__main__':
    who = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'orta'; W = int(sys.argv[3]) if len(sys.argv) > 3 else 576; th = int(os.environ.get('TH', 0)); names = [c[0] for c in CUT] if who == 'hepsi' else who.split(','); os.makedirs('out', exist_ok=True); D0 = dict(FOG)
    for nm in names:
        a, b = next((c[1], c[2]) for c in CUT if c[0] == nm); F = range(math.ceil(a * FPS - 1e-6), math.ceil(b * FPS - 1e-6)); p, P = int(os.environ.get('P', 0)), int(os.environ.get('NP', 1)); st = int(os.environ.get('STEP', 1))
        L = F if mode == 'tam' else [F[min(len(F) - 1, int(len(F) * (.5 if mode == 'orta' else float(mode))))]]
        if mode == 'tam': L = [n for n in F if n % st == 0 and (n // 2) % P == p and not os.path.exists(f'out/g_{n:05d}.jpg')]
        if not L: continue
        DUR[0] = b - a; rng = np.random.default_rng(7); CAUS.clear(); CIMG.clear(); FOG.update(D0); S = reset(W, W * 16 // 9, int(os.environ.get('SPP', 5)))
        if th: S.render.threads_mode = 'FIXED'; S.render.threads = th
        import lib; lib.rng = rng; t0 = time.time(); fr = globals()['s_' + nm](); tb = time.time() - t0
        S.cycles.denoising_prefilter = 'ACCURATE'; S.cycles.denoising_quality = 'BALANCED'; S.cycles.transparent_max_bounces = 8; S.cycles.max_bounces = 3; S.cycles.diffuse_bounces = 1; S.cycles.glossy_bounces = 1; S.cycles.transmission_bounces = 1
        for n in L:
            fp = os.path.join(HERE, 'out', f'g_{n:05d}.jpg' if mode == 'tam' else f'k_{nm}_{mode}.jpg'); t = n / FPS - a; t1 = time.time(); fr(t, t / (b - a)); S.render.filepath = fp + '.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(fp + '.tmp.jpg', fp)
            if mode != 'tam': print('KARE', nm, n, round(time.time() - t1, 1), 'kurulum', round(tb, 1), flush=True)
        if mode == 'tam': print('SAHNE TAMAM', nm, round(time.time() - t0), flush=True)
