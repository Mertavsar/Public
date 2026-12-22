# kullanım: sahneler.py <sahne,sahne|hepsi> [orta | tam] [genişlik] ; tam: out/g_%05d.jpg (24 fps, küresel kare no)
import sys, time, json; sys.path.insert(0, '.'); from lib import *
from bpy_extras.object_utils import world_to_camera_view as w2c
FPS = 24
CUT = [('h1', 0.0, 3.175), ('h2', 3.175, 4.85), ('cta', 5.95, 9.88333), ('bul', 9.88333, 12.46667), ('tank', 12.46667, 16.13333), ('cihaz', 16.13333, 18.98333), ('sal', 18.98333, 20.53333), ('nefes', 20.53333, 23.64167), ('uydu', 23.64167, 25.55), ('soru', 25.55, 27.15), ('dunya', 32.6, 36.3), ('kayip', 36.3, 41.0), ('begen', 41.0, 43.4), ('asil', 43.4, 45.55), ('yuva', 45.55, 49.85), ('kirik', 49.85, 52.7), ('yuz', 52.7, 54.2), ('koca', 54.2, 56.57), ('yavru', 56.57, 59.75), ('hafiza', 59.75, 62.55), ('iz', 62.55, 65.28), ('yeni', 65.28, 67.02), ('final', 72.0, 75.35), ('sahil', 75.35, 78.15), ('logo', 78.15, 80.14)]
UD = {'h1': 3.55, 'h2': 2.55, 'cta': 4.35, 'bul': 2.75, 'tank': 4.0, 'cihaz': 3.1, 'sal': 1.8, 'nefes': 3.4, 'uydu': 2.2}  # eski kareleri kullanılan sahnelerin kamera süresi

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
    FOG.update(on=True, k=k); FOG['caus'] = .55 * bright; world_water(); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = .9 * bright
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
    mm, g = new_mat('tane'); e = g.add('ShaderNodeEmission'); g.set(e, 0, (.6, .95, .95, 1)); g.set(e, 1, .55 * bright); finish(g, e.outputs[0]); N_ = 700; c = rng.uniform(-1, 1, (N_, 3)) * [7, 7, 2.8] + [center[0], center[1], .2]; r = rng.uniform(.0025, .008, N_)[:, None, None]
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
def swimmer(T, t, pos, yaw=0., roll=0., pitch=0., amp=1., f=.42, glide=0., sc=1.):
    T.swim(t, amp, f, glide); T.root.location = (pos[0], pos[1], pos[2] + T.bob); T.root.rotation_euler = (roll, -pitch + T.pit, yaw); T.root.scale = (sc,) * 3
# ---------------- GÖK / KUMSAL ----------------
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
SH = 3.0   # kıyı çizgisi x
def sandz(X, Y): return (SH - X) * .075 + .10 * fbm2(X + 40, Y + 40, .35, 3, 2.) * smooth(SH - X, -.5, 3) - .25 * smooth(X, SH, SH + 6)
def beach(focus=(0, 0), track=None, night_=False, hills=True, wave=.10):
    """kumsal: deniz +x yönünde; track: [(x0,y0),(x1,y1)] kaplumbağa izi"""
    n = 520; q = np.linspace(-1, 1, n); d = 24 * np.sign(q) * np.abs(q) ** 2.1 + q * 1.2; X, Y = np.meshgrid(d + focus[0], d + focus[1], indexing='ij'); Z = sandz(X, Y); Z += .006 * fbm2(X, Y, 9., 3, 3.)
    if track:
        (x0, y0), (x1, y1) = track; L = math.hypot(x1 - x0, y1 - y0); c, s = (x1 - x0) / L, (y1 - y0) / L; al = (X - x0) * c + (Y - y0) * s; ac = -(X - x0) * s + (Y - y0) * c; on = smooth(al, 0, .2) * smooth(L - al, 0, .2); Z -= on * .035 * np.exp(-(ac / .26) ** 4); Z += on * .02 * np.exp(-((np.abs(ac) - .33) / .06) ** 2)
        for sd in (-1, 1): ph = (al + (.17 if sd > 0 else 0) + np.abs(ac) * .35) / .34 % 1; b = np.exp(-((ac * sd - .52) / .16) ** 2); Z -= on * b * .055 * np.exp(-((ph - .5) / .20) ** 2); Z += on * b * .035 * np.exp(-((ph - .85) / .10) ** 2)
    m, g = new_mat('kum'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; x = g.add('ShaderNodeSeparateXYZ', i_0=p).outputs[0]; c = g.ramp(g.noise(p, 1.3, 5), [(.3, (.50, .385, .245)), (.7, (.66, .53, .36))]); gr = g.noise(p, 260., 2, .7); c = g.mix(.35, c, g.ramp(gr, [(.32, (.16, .11, .07)), (.52, (.55, .44, .30)), (.72, (.85, .76, .60))]))
    wet = g.ramp(g.math('ADD', g.math('MULTIPLY', g.math('SUBTRACT', x, SH - 1.5), 1.), g.math('MULTIPLY', g.noise(p, .8, 3), .8)), [(.2, (0, 0, 0)), (.6, (1, 1, 1))]); c = g.mix(wet, c, (.17, .125, .08, 1)); h = g.math('ADD', g.math('MULTIPLY', gr, .012), g.math('MULTIPLY', g.noise(p, 28., 4), .02)); finish(g, pbr(g, c, g.mix(wet, (.95, .95, .95, 1), (.22, .22, .22, 1)), g.bump(h, .6, .35), .3))
    mesh('kum', np.stack([X, Y, Z], -1).reshape(-1, 3), grid_faces(n, n), m)
    o, md, tv = ocean(50, wave, 3.2, 11, (3, 3), (SH + 70, -75, 0), (.004, .055, .085) if not night_ else (.002, .008, .016), SH); o.location = (SH - 3 + 0, -75, 0)
    if hills:
        m, g = new_mat('tepe'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; c = g.ramp(g.noise(p, .045, 6, .65), [(.35, (.030, .055, .018)), (.55, (.075, .10, .040)), (.70, (.26, .22, .15))]); hz = (.33, .43, .52, 1) if not night_ else (.010, .017, .030, 1); c = g.mix(.45 if not night_ else .8, c, hz); finish(g, pbr(g, c, 1., spec=0.))
        n = 150; a = np.linspace(-1, 1, n); X, Y = np.meshgrid(a * 260 + 120, a * 190, indexing='ij')
        for s, ax in ((1, 230), (-1, -250)): Zh = np.clip(62 * np.exp(-((X - 150) / 170) ** 2) * (1 + 1.1 * fbm2(X + 300 * s, Y, .017, 6, 4.)) * np.exp(-(Y / 120) ** 2) - 6, -3, 200); mesh('tepe', np.stack([X + 60, Y + ax, Zh], -1).reshape(-1, 3), grid_faces(n, n), m)
    return dict(md=md, tv=tv, sea=o)
def sea_tick(B, t): B['md'].time = t * .9 + 3; B['tv'].outputs[0].default_value = t * .12; B['sea'].location.z = .045 * math.sin(t * .9)
def crawler(T, t, x, y, yaw, f=.55, amp=1., sc=1., dz=.12):
    T.crawl(t, f, amp); z = float(sandz(np.array([x]), np.array([y]))[0]); T.root.location = (x, y, z + (dz + T.bob) * sc); sl = -.075; T.root.rotation_euler = (0, -sl * math.cos(yaw) * 1. + T.pit * .6, yaw); T.root.scale = (sc,) * 3
def led(T, on):
    m = T.led.data.materials[0]; b = [n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0]; b.inputs['Emission Color'].default_value = (.1, 1, .25, 1); b.inputs['Emission Strength'].default_value = 14 * on
def spot(loc, tgt, e, size=.5, col=(1, .86, .66), blend=.6, rad=.05):
    l = bpy.data.lights.new('sp', 'SPOT'); l.energy = e; l.spot_size = size; l.spot_blend = blend; l.color = col; l.shadow_soft_size = rad; o = bpy.data.objects.new('sp', l); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def fieldlines(n, mk, r=.007, col=(.15, .75, 1.), st=5.):
    """manyetik alan çizgileri: mk(i) -> nokta dizisi"""
    out = []
    m, g = new_mat('alan'); s = g.attr('s').outputs['Fac']; tv = g.add('ShaderNodeValue'); w = g.math('POWER', g.math('MULTIPLY_ADD', g.math('SINE', g.math('SUBTRACT', g.math('MULTIPLY', s, 14.), tv.outputs[0])), .5, .5), 3.); e = g.add('ShaderNodeEmission'); g.set(e, 0, (*col, 1)); g.set(e, 1, g.math('MULTIPLY_ADD', w, st, st * .22)); gv = g.add('ShaderNodeValue'); gv.outputs[0].default_value = 1.; tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, gv.outputs[0]); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); o = g.add('ShaderNodeOutputMaterial'); g.l.new(mx.outputs[0], o.inputs[0])
    for i in range(n):
        P = np.array(mk(i)); k = len(P); T_ = np.gradient(P, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None] + 1e-9; A = np.cross(T_, [0.1, .2, 1.]); A /= np.linalg.norm(A, axis=1)[:, None] + 1e-9; B = np.cross(T_, A); th = np.linspace(0, 2 * np.pi, 6, endpoint=False); V = P[:, None] + r * (A[:, None] * np.cos(th)[None, :, None] + B[:, None] * np.sin(th)[None, :, None]); ob = mesh('alan', V.reshape(-1, 3), grid_faces(k, 6, True), m, dict(s=np.repeat(np.linspace(0, 1, k) + i * .13, 6))); ob.visible_shadow = False; out.append(ob)
    return out, tv, gv
P2 = {}   # ekran noktaları (kurgu için)
def mark(name, p): s = bpy.context.scene; c = w2c(s, s.camera, Vector(p)); P2.setdefault(name, []).append([round(c.x * 1080, 1), round((1 - c.y) * 1920, 1)])
def tagtip(T, frac=1.): bpy.context.view_layer.update(); return T.tag.matrix_world @ Vector((-.055 - .058 * frac, 0, .105 + .08 * frac))

# ---------------- SAHNELER: her biri kare(t, u) döndürür ----------------
def s_h1():
    E = underwater(None, 2.3, 0, rays=12, bright=1.15); T = Turtle()
    def fr(t, u): x = -1.2 + t * .62; swimmer(T, t + .5, (x, 0, .1), 0, .10 * math.sin(t), .05); c = (x + 2.05 - .40 * sm(u), .85 - .35 * u, -.30 + .15 * u); camera(c, (x + .30, 0, .16), 30); uw_tick(E, t, c); led(T, 1 if int(t * 2) % 2 == 0 else .1); mark('tag', tagtip(T))
    return fr
def s_h2():
    E = underwater(None, 3.4, 0, rays=7, bright=.8, k=.085); T = Turtle()
    def fr(t, u): x = t * .75; swimmer(T, t + 4, (x, 0, -.1 - .35 * u), 0, 0, -.16); c = (-1.45, -.60, .85); camera(c, (x + .1, 0, -.2 - .2 * u), 34); uw_tick(E, t + 4, c); led(T, (1 if int(t * 5) % 2 == 0 else .05) if t < 1.0 else 0); mark('tag', tagtip(T))
    return fr
def s_cta():
    E = underwater(-1.5, 3.0, 26, True, 6, bright=1.05); T = Turtle()
    def fr(t, u): x = -1.3 + t * .55; swimmer(T, t, (x, .1, -.45), .1, 0, 0); c = (x - .5, -1.7, 1.75); camera(c, (x + .15, .15, -.75), 26); uw_tick(E, t + 8, c, (1.4 + t * .4, 1.6, -.8), 0)
    return fr
def s_bul():
    sky(42, 230, .10); B = beach((0, 0), None); sunlight(3.6, (.75, .25, .6), .012, (1, .95, .86)); T = Turtle(tag=False)
    def fr(t, u): crawler(T, t * .5, .2, 0, .5, .3, .22); T.set_head(.1, -.10 + .05 * math.sin(t * 1.6)); a = -2.2 + .35 * u; r = 2.35 - .5 * u; c = (.2 + r * math.cos(a), r * math.sin(a), 1.25 - .2 * u); camera(c, (.15, 0, .22), 30); sea_tick(B, t); bpy.context.view_layer.update(); mark('kirik', T.root.matrix_world @ Vector((-.31, -.33, .03)))
    return fr
def s_tank():
    FOG['on'] = False; world_flat((.75, .85, .95), .55); sunlight(2.4, (.5, .3, 0), .08, (1, .97, .92)); FOG.update(on=True, k=.0001); FOG['caus'] = .42; FOG['cs'] = 1.5; T = Turtle(tag=False); m, g = new_mat('havuz'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; c = g.mix(g.noise(p, 3., 4), (.015, .17, .34, 1), (.03, .25, .44, 1)); finish(g, pbr(g, c, .35))
    th = np.linspace(0, 2 * np.pi, 96, endpoint=False)
    def ring(r, z): return np.stack([r * np.cos(th), r * np.sin(th), np.full(96, z)], -1)
    P = np.concatenate([ring(r, -.75) for r in np.linspace(.02, 1.55, 12)] + [ring(1.62, -.70), ring(1.66, .35), ring(1.72, .39), ring(1.80, .37), ring(1.82, -.9)]); mesh('havuz', P, grid_faces(17, 96, True), m); fl = simple_mat('beton', (.42, .41, .38), .8, caus=False); mesh('zemin', [[-9, -9, -.9], [9, -9, -.9], [9, 9, -.9], [-9, 9, -.9]], [[0, 1, 2, 3]], fl)
    o, md, tv = ocean(4, .012, 2., 10, (1, 1), (-2, -2, .16)); o.scale = (1, 1, 1); mt, g = new_mat('su'); gl = g.add('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .02; tr = g.add('ShaderNodeBsdfTransparent'); g.set(tr, 0, (.80, .97, 1., 1)); p = g.add('ShaderNodeNewGeometry').outputs['Position']; nr = g.bump(g.noise(p, 4., 3), .5, .06); g.set(gl, 'Normal', nr); fr_ = g.add('ShaderNodeFresnel'); g.set(fr_, 'IOR', 1.33); g.set(fr_, 'Normal', nr); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, fr_.outputs[0]); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(gl.outputs[0], mx.inputs[2]); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(mx.outputs[0], ou.inputs[0]); o.data.materials.clear(); o.data.materials.append(mt)
    V = np.concatenate([ring(1.655, .16), ring(.01, .16)]); o.hide_render = True; mesh('su', V, grid_faces(2, 96, True), mt)
    def fr(t, u): a = .55 + t * .17; swimmer(T, t, (.42 * math.cos(a), .42 * math.sin(a), -.18), a + 1.75, .06, 0, .45, .3); tick(t); c = (-.35 + .3 * u, -2.35 + .25 * u, 3.1 - .3 * u); camera(c, (0, .10, -.05), 30)
    return fr
def s_cihaz():
    sky(38, 215, .10); B = beach((0, 0)); sunlight(3.4, (.7, -.3, .4), .012, (1, .93, .82)); T = Turtle()
    def fr(t, u): crawler(T, t * .4, .3, 0, .2, .3, .15); drop = (1 - sm(t / .75)); T.tag.location = (.14, 0, .196 + .55 * drop); c = (1.05 - .25 * u, -1.05 + .35 * u, .95 - .1 * u); camera(c, (.42, 0, .50 + .12 * drop), 34, 4., None); sea_tick(B, t); led(T, 0 if t < 1.25 else (1 if int((t - 1.25) * 4) % 2 == 0 else .05)); mark('tag', tagtip(T))
    return fr
def s_sal():
    sky(30, 160, .11); B = beach((1.2, 0), ((-7, -1.2), (1.0, 0))); sunlight(3.2, (.9, 0, -.7), .012, (1, .92, .80)); T = Turtle()
    def fr(t, u): x = 1.15 + t * .42; crawler(T, t, x, .02 + (x - 1.) * .15, .15); c = (x - 2.0, -.70, 1.0); camera(c, (x + .5, .1, .12), 26); sea_tick(B, t); led(T, 1 if int(t * 3) % 2 == 0 else .05)
    return fr
def s_nefes():
    sky(28, 150, .11); o, md, tv = ocean(26, .22, 3.6, 12, (5, 5), (-65, -65, 0), (.002, .030, .050)); sunlight(3., (1.0, .1, -.9), .012, (1, .92, .8)); T = Turtle()
    def fr(t, u):
        r = sm(t / 1.1); x = t * .22; swimmer(T, t, (x, 0, -.42 + .36 * r), 0, 0, .10 * r, .55, .34); T.set_head(0, .30 * r); md.time = t * .9 + 2; c = (x + 1.55, -1.75, .62 + .1 * u); camera(c, (x + .22, 0, .34), 34); led(T, 1 if t > 1.0 and int(t * 4) % 2 == 0 else .05); mark('tag', tagtip(T))
    return fr
def earth(lat0=37., lon0=26., r=1.):
    m, g = new_mat('dunya'); tc = g.attr('uvw').outputs['Vector']; im = g.add('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(HERE, 'tex/dunya.png'), check_existing=True); im.image.colorspace_settings.name = 'Non-Color'; g.set(im, 0, g.add('ShaderNodeUVMap', uv_map='uv').outputs[0]); ps = g.attr('ps').outputs['Vector']; nz = g.noise(ps, 5., 7, .62); z = g.math('ABSOLUTE', g.add('ShaderNodeSeparateXYZ', i_0=ps).outputs[2])
    dry = g.ramp(g.math('ADD', g.math('ABSOLUTE', g.math('SUBTRACT', z, .42)), g.math('MULTIPLY', g.math('SUBTRACT', nz, .5), .7)), [(.05, (.50, .36, .19)), (.22, (.12, .16, .055)), (.45, (.04, .085, .03))]); land = g.mix(g.ramp(z, [(.86, (0, 0, 0)), (.95, (1, 1, 1))]), dry, (.8, .84, .88, 1)); sea = g.ramp(g.noise(ps, 2.5, 5), [(.35, (.004, .022, .070)), (.7, (.008, .055, .12))]); c = g.mix(im.outputs[0], sea, land)
    cl = g.ramp(g.noise(ps, 3.2, 9, .62, .9), [(.53, (0, 0, 0)), (.70, (1, 1, 1))]); c = g.mix(g.math('MULTIPLY', cl, .8), c, (.9, .92, .95, 1)); rg = g.mix(im.outputs[0], (.42, .42, .42, 1), (.9, .9, .9, 1)); sh = pbr(g, c, rg, g.bump(g.math('MULTIPLY', im.outputs[0], g.math('ADD', nz, .4)), .35, .02), .4); lw = g.add('ShaderNodeLayerWeight'); g.set(lw, 0, .32); at = g.add('ShaderNodeEmission'); g.set(at, 0, (.10, .38, 1., 1)); g.set(at, 1, g.math('MULTIPLY', g.math('POWER', lw.outputs[1], 2.5), 1.3)); ad = g.add('ShaderNodeAddShader'); g.l.new(sh, ad.inputs[0]); g.l.new(at.outputs[0], ad.inputs[1]); finish(g, ad.outputs[0])
    n, k = 181, 361; la = np.radians(np.linspace(-90, 90, n)); lo = np.radians(np.linspace(-180, 180, k)); A, O = np.meshgrid(la, lo, indexing='ij'); P = np.stack([np.cos(A) * np.cos(O), np.cos(A) * np.sin(O), np.sin(A)], -1).reshape(-1, 3); o = mesh('dunya', P * r, grid_faces(n, k), m, dict(ps=P)); u = np.stack([(O / np.pi + 1) / 2, A / np.pi + .5], -1).reshape(-1, 2); l = o.data.uv_layers.new(name='uv'); vi = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', vi); l.data.foreach_set('uv', u[vi].astype(np.float32).ravel()); return o
def ll(la, lo, r=1.): a, o = math.radians(la), math.radians(lo); return Vector((math.cos(a) * math.cos(o), math.cos(a) * math.sin(o), math.sin(a))) * r
def s_uydu():
    night(True, (.0008, .001, .003), (.0008, .001, .003)); earth(); sunlight(4.2, (0, 0, 0), .01).rotation_euler = (-ll(25, 70)).to_track_quat('-Z', 'Y').to_euler(); S = bpy.data.objects.new('uydu', None); bpy.context.scene.collection.objects.link(S); go = simple_mat('altin', (.55, .32, .07), .28, caus=False); pn = simple_mat('panel', (.012, .025, .11), .18, caus=False); wh = simple_mat('beyaz', (.7, .7, .7), .4, caus=False)
    [setattr([n for n in go.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0].inputs['Metallic'], 'default_value', .9)]
    def bx(sz, loc, mt): bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = sz; o.data.materials.append(mt); b = o.modifiers.new('b', 'BEVEL'); b.width = .02; o.parent = S; return o
    bx((.5, .5, .75), (0, 0, 0), go); [bx((.02, .30, .62), (0, s * (.62 + .36 * i), 0), pn) for s in (-1, 1) for i in range(4)]; [bx((.03, 1.75, .02), (.0, s * 1.1, z), wh) for s in (-1, 1) for z in (-.2, .2)]; bpy.ops.mesh.primitive_cone_add(radius1=.24, radius2=.05, depth=.16, location=(0, 0, -.50)); o = bpy.context.object; o.data.materials.append(wh); o.parent = S; bx((.05, .05, .5), (.2, .2, -.6), wh)
    def fr(t, u):
        p = ll(39 + 2 * u, 20 + 5 * u, 1.32); S.location = p; S.scale = (.075,) * 3; S.rotation_euler = (p.to_track_quat('Z', 'Y').to_matrix() @ Matrix.Rotation(.5, 3, 'Z')).to_euler(); c = ll(24, 12 + 3 * u, 1.78) + Vector((0, 0, .08)); camera(c, ll(38, 23, 1.17), 30); bpy.context.scene.camera.rotation_euler.rotate_axis('Z', .1); mark('uydu', p); mark('yer', ll(36.8, 28.6))
    return fr
def s_soru():
    E = underwater(None, 2.6, 0, rays=9, bright=1.); T = Turtle()
    def fr(t, u): x = t * .7; swimmer(T, t + 2, (x, 0, .05), 0, 0, .03); c = (-2.1 + .2 * t, -.15, .75); camera(c, (x + .6, 0, .3), 28); uw_tick(E, t + 20, c); led(T, 1 if int(t * 2) % 2 == 0 else .05)
    return fr
def s_dunya():
    night(True, (.0008, .001, .003), (.0008, .001, .003)); E = earth(); L = sunlight(4., (0, 0, 0), .01); m, g = new_mat('yay'); e = g.add('ShaderNodeEmission'); g.set(e, 0, (1., .62, .06, 1)); g.set(e, 1, 5.); s = g.attr('s').outputs['Fac']; cv = g.add('ShaderNodeValue'); tr = g.add('ShaderNodeBsdfTransparent'); mx = g.add('ShaderNodeMixShader'); g.set(mx, 0, g.math('LESS_THAN', s, cv.outputs[0])); g.l.new(tr.outputs[0], mx.inputs[1]); g.l.new(e.outputs[0], mx.inputs[2]); ou = g.add('ShaderNodeOutputMaterial'); g.l.new(mx.outputs[0], ou.inputs[0])
    n = 240; a0 = ll(36.8, 28.6); ax = Vector((0, 0, 1)); w = a0.cross(Vector((0, 0, 1))).normalized(); w = -w; w = (w + ax * .12).normalized(); w = (w - a0 * w.dot(a0)).normalized(); P = []; th = np.linspace(0, 2 * np.pi, 8, endpoint=False)
    for i in range(n): a = 2 * math.pi * .624 * i / (n - 1); p = a0 * math.cos(a) + w * math.sin(a); nr = a0.cross(w); P.append([(p * 1.012 + (p * math.cos(k) + nr * math.sin(k)) * .010)[:] for k in th])
    mesh('yay', np.array(P).reshape(-1, 3), grid_faces(n, 8, True), m, dict(s=np.repeat(np.linspace(0, 1, n), 8)))
    def fr(t, u): q = sm((t - .3) / 2.6); cv.outputs[0].default_value = q; lo = 35 + 205 * sm(t / 3.4); c = ll(18, lo, 3.75); camera(c, (0, 0, -.10), 34); L.rotation_euler = (-ll(28, lo - 35)).to_track_quat('-Z', 'Y').to_euler(); a = 2 * math.pi * .624 * q; mark('uc', (a0 * math.cos(a) + w * math.sin(a)) * 1.02)
    return fr
def s_kayip():
    night(True, (.007, .016, .042), (.050, .085, .135), 1.4); o, md, tv = ocean(48, .75, 6.5, 12, (6, 6), (-140, -20, 0), (.001, .006, .012)); sunlight(1.6, (1.25, 0, .25), .02, (.62, .78, 1.)); m, g = new_mat('ay'); e = g.add('ShaderNodeEmission'); p = g.add('ShaderNodeTexCoord').outputs['Object']; g.set(e, 0, g.ramp(g.noise(p, .05, 4), [(.4, (.55, .58, .62)), (.6, (1, .98, .9))])); g.set(e, 1, 2.4); finish(g, e.outputs[0]); bpy.ops.mesh.primitive_uv_sphere_add(radius=26, location=(-160, 900, 300)); bpy.context.object.data.materials.append(m); bpy.ops.object.shade_smooth()
    def fr(t, u): md.time = t * .9; c = (0, -8 + t * .5, 2.5 + .25 * u); camera(c, (-1.5, 30, 3.0 + 1.0 * u), 26)
    return fr
def s_begen():
    E = underwater(-1.6, 2.6, 34, True, 7, bright=1.1); T = Turtle()
    def fr(t, u): x = -1.6 + t * .75; swimmer(T, t + 1, (x, .3, -.35), -.12, .08, 0); c = (.25, -2.2, -.35); camera(c, (x * .55 + .1, .3, -.32), 28); uw_tick(E, t + 30, c, (-.2 + t * .5, 1.8, .2), 0); led(T, 1 if int(t * 2) % 2 == 0 else .05)
    return fr
def nightbeach(focus, track=None):
    night(True, (.012, .026, .060), (.070, .11, .165), 1.9); B = beach(focus, track, True, True); sunlight(2.6, (.85, .15, 1.9), .02, (.62, .78, 1.)); return B
def s_asil():
    B = nightbeach((.5, 0)); T = Turtle(tag=False)
    def fr(t, u): x = 3.75 - t * .40; crawler(T, t, x, 0, math.pi); c = (-.35 + .1 * t, -.75, .72); camera(c, (x, 0, .16), 34); sea_tick(B, t)
    return fr
def s_yuva():
    B = nightbeach((.4, 0), ((3.2, 0), (.9, 0))); T = Turtle(tag=False)
    def fr(t, u): x = .75 - t * .24; crawler(T, t, x, 0, math.pi); a = .55 - .75 * u; c = (x + .2 + 2.6 * math.sin(a), -2.35 + .2 * u, 1.35); camera(c, (x - .06, .1, .16), 23); sea_tick(B, t)
    return fr
def s_kirik():
    B = nightbeach((0, 0), ((3.2, 0), (.2, 0))); T = Turtle(tag=False); L = spot((-.2, 1.7, 1.9), (0, 0, .3), 95, .42)
    def fr(t, u): crawler(T, t * .3, 0, 0, math.pi, .3, .12); bpy.context.view_layer.update(); k = T.root.matrix_world @ Vector((-.31, -.33, .03)); q = sm((t - .4) / 1.4); tg = Vector((-.1, 0, .32)).lerp(k, q); L.rotation_euler = (tg - L.location).to_track_quat('-Z', 'Y').to_euler(); c = Vector((.95, 2.35, 1.75)).lerp(k + Vector((.30, .72, .50)), sm(t / 2.6)); camera(c, Vector((0, .1, .2)).lerp(k + Vector((-.03, -.04, 0)), sm(t / 2.2)), 32); sea_tick(B, t); mark('kirik', k)
    return fr
def s_yuz():
    B = nightbeach((0, 0)); T = Turtle(tag=False); spot((-1.9, -.9, 1.2), (-.7, 0, .3), 70, .7)
    def fr(t, u): crawler(T, 1.2 + t * .3, 0, 0, math.pi, .3, .1); T.set_head(-.18, .12); bpy.context.view_layer.update(); h = T.root.matrix_world @ Vector((.70, 0, .05)); c = h + Vector((-.62 + .08 * u, -.52, .10)); camera(c, h + Vector((.05, .02, .045)), 34, 3.2); sea_tick(B, t)
    return fr
def s_koca():
    E = underwater(-7.5, 11, 0, False, 10, k=.075, bright=1., area=40); T = Turtle(tag=False)
    def fr(t, u): x = -.6 + t * .5; swimmer(T, t, (x, 0, -.5), .3); c = (-.2, -.9, 4.2 + 2.2 * u); camera(c, (.1, .25, -.5), 26); uw_tick(E, t + 3, c)
    return fr
def babies(n, seed=2):
    A = [Turtle(tag=False, young=True, name=f'y{i}') for i in range(3)]; R = np.random.default_rng(seed); out = []
    for i in range(n):
        T = A[i % 3]
        if i < 3: rt = T.root
        else:
            rt = bpy.data.objects.new('kopya', None); bpy.context.scene.collection.objects.link(rt)
            for ch in T.root.children: c = ch.copy(); bpy.context.scene.collection.objects.link(c); c.parent = rt
        out.append((rt, R.uniform(-1, 1, 3)))
    return A, out
def dawnbeach(focus): sky(4.5, 80, .16); B = beach(focus); sunlight(1.7, (1.32, 0, -1.25), .02, (1., .62, .36)); return B
def s_yavru():
    B = dawnbeach((1.2, 0)); A, L = babies(16)
    def fr(t, u):
        for i, T in enumerate(A): T.crawl(t + i * .37, 1.5, 1.)
        for i, (rt, r) in enumerate(L): x = .15 + (i % 8) * .16 + r[0] * .10 + t * .16; y = r[1] * .42; z = float(sandz(np.array([x]), np.array([y]))[0]); rt.location = (x, y, z + .017); rt.rotation_euler = (0, .07, r[2] * .3 + .06 * math.sin(t * 5 + i)); rt.scale = (.115,) * 3
        c = (-.55 + t * .15, -.32, .52); camera(c, (.75 + t * .16, .0, .13), 28, 5., 1.1); sea_tick(B, t)
    return fr
def s_hafiza():
    B = dawnbeach((1.6, 0)); A, L = babies(3)
    def mk(i): y = -.35 + i * .10; s = np.linspace(0, 1, 60); return np.stack([-1.5 + s * 5.5, y + .05 * np.sin(s * 7 + i), .20 + .10 * np.sin(s * 5 + i * .9) + .035 * (i % 3) + .15 * np.sin(np.pi * s)], -1)
    spot((2.2, -1.3, 1.2), (1.2, 0, .1), 45, .6, (1, .85, .7)); FL, tv, gv = fieldlines(12, mk, .0016, st=6.)
    def fr(t, u):
        for i, T in enumerate(A): T.crawl(t + i * .3, 1.2, .8)
        for i, (rt, r) in enumerate(L): x = 1.15 + [0, -.22, -.12][i] + t * .06; y = [0, .16, -.17][i]; z = float(sandz(np.array([x]), np.array([y]))[0]); rt.location = (x, y, z + .017); rt.rotation_euler = (0, .07 - .06, [-.0, .1, -.1][i]); rt.scale = (.115,) * 3
        x = 1.15 + t * .06; c = (x + .30 - .05 * u, -.27, .235); camera(c, (x + .02, 0, .185), 30, 6., .40); tv.outputs[0].default_value = t * 5; gv.outputs[0].default_value = sm((t - .2) / .8); sea_tick(B, t)
    return fr
def s_iz():
    E = underwater(None, 3.0, 0, rays=8, bright=.95); T = Turtle(tag=False)
    def mk(i): a = i / 14 * 2 * math.pi; r = .75 + .35 * (i % 3); s = np.linspace(0, 1, 90); return np.stack([-3 + s * 14, r * np.cos(a) * (1 - .5 * s) + .1 * np.sin(s * 9 + i), .1 + r * np.sin(a) * (1 - .5 * s) + .1 * np.cos(s * 8 + i)], -1)
    FL, tv, gv = fieldlines(14, mk, .0065, st=3.2)
    def fr(t, u): x = t * .65; swimmer(T, t + 3, (x, 0, .1), 0, .05 * math.sin(t)); c = (x - 1.9 + .3 * u, -1.05, .95); camera(c, (x + .45, 0, .22), 26); uw_tick(E, t + 40, c); tv.outputs[0].default_value = t * 5; gv.outputs[0].default_value = sm(t / .6)
    return fr
def s_yeni():
    sky(40, 200, .10); B = beach((0, 0)); sunlight(3.5, (.65, -.2, -.5), .012, (1, .94, .84)); T = Turtle()
    def fr(t, u): crawler(T, t * .4 + 2, .3, 0, .1, .3, .2); drop = (1 - sm(t / .6)); T.tag.location = (.14, 0, .196 + .5 * drop); c = (.95, 1.35 - .25 * u, .98); camera(c, (.42, 0, .42 + .1 * drop), 32, 4.5); sea_tick(B, t); led(T, 0 if t < .9 else (1 if int((t - .9) * 5) % 2 == 0 else .05)); mark('tag', tagtip(T))
    return fr
def s_final():
    E = underwater(-1.8, 2.4, 30, True, 12, bright=1.2); T = Turtle()
    def fr(t, u): x = -1. + t * .6; swimmer(T, t + .8, (x, 0, .1), 0, .08 * math.sin(t * .8), .05); a = -.55 - 1.25 * sm(u); r = 2.15; c = (x + .22 + r * math.cos(a), r * math.sin(a), -.35 + .5 * u); camera(c, (x + .24, 0, .14), 24); uw_tick(E, t + 50, c, (x - .6, 1.9, -.2), 0); led(T, 1 if int(t * 2) % 2 == 0 else .05)
    return fr
def s_sahil():
    sky(5.5, 78, .17); B = beach((1.2, 0), ((-7, -1.), (.7, 0))); sunlight(2.0, (1.30, 0, -1.25), .02, (1., .64, .38)); T = Turtle()
    def fr(t, u): x = .75 + t * .36; crawler(T, t, x, .02, .06); c = (x - 2.3, -1.05, 1.1 + .1 * u); camera(c, (x + .55, .1, .28), 25); sea_tick(B, t); led(T, 1 if int(t * 3) % 2 == 0 else .05)
    return fr
def s_logo():
    E = underwater(None, 2.3, 0, rays=12, bright=1.15); T = Turtle()
    def fr(t, u): t2 = t - 1.95; x = -1.2 + t2 * .62; swimmer(T, t2 + .5, (x, 0, .1), 0, .10 * math.sin(t2), .05); c = (x + 2.05 + .40 * (1 - u), .85, -.30); camera(c, (x + .30, 0, .16), 30); uw_tick(E, t2 + 10, c)
    return fr
if __name__ == '__main__':
    who = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'orta'; W = int(sys.argv[3]) if len(sys.argv) > 3 else 576; th = int(os.environ.get('TH', 0)); names = [c[0] for c in CUT] if who == 'hepsi' else who.split(','); os.makedirs('out', exist_ok=True)
    for nm in names:
        a, b = next((c[1], c[2]) for c in CUT if c[0] == nm); rng = np.random.default_rng(7); CAUS.clear(); CIMG.clear(); P2.clear(); FOG.update(on=False, caus=1., cs=.42); S = reset(W, W * 16 // 9, int(os.environ.get('SPP', 12)))
        if th: S.render.threads_mode = 'FIXED'; S.render.threads = th
        import lib; lib.rng = rng; t0 = time.time(); fr = globals()['s_' + nm](); tb = time.time() - t0; F = range(math.ceil(a * FPS - 1e-6), math.ceil(b * FPS - 1e-6))
        S.cycles.denoising_prefilter = 'FAST'; S.cycles.denoising_quality = 'BALANCED'; 
        if nm in ('cta', 'begen', 'final', 'koca'): S.cycles.samples = 5; S.cycles.denoising_quality = 'FAST'; S.cycles.transparent_max_bounces = 7
        S.cycles.max_bounces = 3; S.cycles.diffuse_bounces = 1; S.cycles.glossy_bounces = 1; S.cycles.transmission_bounces = 1
        p, P = int(os.environ.get('P', 0)), int(os.environ.get('NP', 1)); st = int(os.environ.get('STEP', 1))
        for n in (F if mode == 'tam' else [F[int(len(F) * float(mode))] if mode != 'orta' else F[len(F) // 2]]):
            fp = os.path.join(HERE, 'out', f'g_{n:05d}.jpg' if mode == 'tam' else f'k_{nm}.jpg'); t = n / FPS - a
            if mode == 'tam' and p > 0 and (n % st or (n // st) % P != p or os.path.exists(fp)): continue
            fr(t, t / UD.get(nm, b - a))
            if mode == 'tam' and (n % st or (n // st) % P != p or os.path.exists(fp)): continue
            t0 = time.time(); S.render.filepath = fp + '.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(fp + '.tmp.jpg', fp)
            if mode != 'tam': print('KARE', nm, n, round(time.time() - t0, 1), 'kurulum', round(tb, 1), flush=True)
        if mode == 'tam' and p == 0: json.dump(P2, open(os.path.join(HERE, 'out', f'p_{nm}.json'), 'w'))
        if mode == 'tam': print('SAHNE TAMAM', nm, round(time.time() - t0), flush=True)
