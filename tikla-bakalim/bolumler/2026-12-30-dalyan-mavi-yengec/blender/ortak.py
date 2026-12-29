# Boncuk Koyu'ndan alınan ortak su altı / gökyüzü / deniz araçları
import sys, math, json, time, os; import lib; from lib import *
DUR = [2.]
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
    FOG.update(on=True, k=k); FOG['caus'] = .26 * bright; FOG['cs'] = 1.05; world_water(); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = .9 * bright
    sunlight(3.4 * bright, (.35, .25, 0), .05, (.82, 1, .94)); E = dict(up=[], t=[])
    m, g = new_mat('yuzey'); tv = g.add('ShaderNodeValue'); E['tv'] = tv; geo = g.add('ShaderNodeNewGeometry'); n4 = g.add('ShaderNodeTexNoise', noise_dimensions='4D'); g.set(n4, 'Vector', geo.outputs['Position']); g.set(n4, 'W', tv.outputs[0]); g.set(n4, 'Scale', .75); g.set(n4, 'Detail', 4.); g.set(n4, 'Distortion', .8)
    nz = g.math('ABSOLUTE', g.add('ShaderNodeSeparateXYZ', i_0=geo.outputs['Incoming']).outputs[2]); nz = g.math('ADD', nz, g.math('MULTIPLY', g.math('SUBTRACT', n4.outputs[0], .5), 1.1))
    col = g.ramp(nz, FOG.get('yuz') or [(.28, (.01, .16, .26)), (.52, (.05, .42, .56)), (.70, (.35, .95, 1.)), (.92, (1., 1., 1.))]); e = g.add('ShaderNodeEmission'); g.set(e, 0, col); g.set(e, 1, 1.25 * bright); finish(g, e.outputs[0])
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
        m, g = new_mat('taban'); p = g.add('ShaderNodeNewGeometry').outputs['Position']; c = g.ramp(g.noise(p, .55, 4), FOG.get('kum') or [(.35, (.34, .28, .18)), (.65, (.62, .54, .38))]); w = g.add('ShaderNodeTexWave', wave_type='BANDS'); g.set(w, 'Vector', p); g.set(w, 'Scale', 1.5); g.set(w, 'Distortion', 5.); g.set(w, 'Detail', 2.); c = g.mix(g.math('MULTIPLY', w.outputs[1], .25), c, (.25, .2, .13, 1)); finish(g, pbr(g, c, .95, g.bump(w.outputs[1], .6, .05), .1))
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
    """her seferinde aynı çizilen gökyüzü: ufuktan tepeye geçiş + ince bulut; alçak güneşte sıcak ufuk"""
    FOG['on'] = False; w = bpy.data.worlds.new('g'); bpy.context.scene.world = w; w.use_nodes = True; g = N(w.node_tree); b = w.node_tree.nodes['Background']; tc = g.add('ShaderNodeTexCoord').outputs['Generated']; sp = g.add('ShaderNodeSeparateXYZ', i_0=tc); z = sp.outputs[2]; k = min(1., max(0., (elev - 6) / 26)); L = lambda a, c: tuple(a[i] + (c[i] - a[i]) * k for i in range(3))
    c = g.ramp(z, [(.0, L((.95, .42, .17), (.62, .78, .92))), (.10, L((.62, .36, .28), (.42, .64, .88))), (.30, L((.16, .20, .34), (.17, .39, .74))), (1., L((.03, .06, .16), (.06, .20, .52)))]); zz = g.math('MAXIMUM', z, .04); cv = g.add('ShaderNodeCombineXYZ'); g.set(cv, 0, g.math('DIVIDE', sp.outputs[0], g.math('ADD', zz, .12))); g.set(cv, 1, g.math('DIVIDE', sp.outputs[1], g.math('ADD', zz, .12))); n = g.noise(cv.outputs[0], 1.15, 7, .60, .4); f = g.math('MULTIPLY', g.ramp(n, [(.48, (0, 0, 0)), (.72, (1, 1, 1))]), g.ramp(z, [(.03, (0, 0, 0)), (.16, (.85, .85, .85))])); c = g.mix(f, c, (*L((.95, .50, .32), (.95, .97, 1.)), 1)); g.l.new(c, b.inputs[0]); b.inputs[1].default_value = strength * (8.5 if elev > 10 else 6.); return w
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
