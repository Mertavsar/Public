# insan eli: generic-hand (webxr-input-profiles, MIT, Amazon) modeli + uzatılmış önkol + prosedürel deri. Birim: 1 = 8 cm (balık boyu)
from setler import *
import bmesh
from mathutils import Matrix, Quaternion
EK = 12.5
def deri_mat(name='deri', koyu=1.):
    m, g = new_mat(name); R = g.attr('rst').outputs['Vector']; k = g.attr('bog').outputs['Fac']; tn = g.attr('tir').outputs['Fac']
    a = tuple(v * koyu for v in (.56, .315, .205)); c = g.mix(g.ramp(g.noise(R, 26., 4), [(.35, (0, 0, 0)), (.65, (1, 1, 1))]), (*a, 1), (a[0] * 1.10, a[1] * 1.14, a[2] * 1.16, 1)); c = g.mix(g.math('MULTIPLY', k, .60), c, (a[0] * .98, a[1] * .66, a[2] * .60, 1)); c = g.mix(g.math('MULTIPLY', g.ramp(g.noise(R, 11., 3), [(.52, (0, 0, 0)), (.66, (1, 1, 1))]), .22), c, (a[0] * .80, a[1] * .78, a[2] * .84, 1)); c = g.mix(g.math('MULTIPLY', tn, .85), c, (.70, .43, .36, 1))
    v = g.voro(R, 620., 'F1'); h = g.math('ADD', g.math('MULTIPLY', v.outputs['Distance'], .55), g.math('MULTIPLY', g.noise(R, 90., 5, .65), 1.2)); cr = g.math('MULTIPLY', g.math('SINE', g.math('MULTIPLY', g.attr('boy').outputs['Fac'], 1500.)), g.math('MULTIPLY', k, .5)); h = g.math('MULTIPLY', g.math('ADD', h, cr), g.math('SUBTRACT', 1., tn))
    b = g.add('ShaderNodeBsdfPrincipled'); g.set(b, 'Base Color', c); g.set(b, 'Roughness', g.math('MULTIPLY_ADD', tn, -.22, .46)); g.set(b, 'Normal', g.bump(h, .30, .012)); g.set(b, 'Subsurface Weight', .22); g.set(b, 'Subsurface Radius', (.10, .035, .018)); g.set(b, 'Subsurface Scale', 1.); g.set(b, 'Specular IOR Level', .45); g.set(b, 'Emission Color', c); g.set(b, 'Emission Strength', g.math('MULTIPLY_ADD', caustic(g), .30, .07) if FOG['on'] else .02); finish(g, b.outputs[0]); return m
class El:
    """parmak ucu -z (yerel), bilek/önkol +z; pose() parmakları açar kapar"""
    def __init__(s, yan='right', mat=None, kol=.42, sub=2):
        n0 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(HERE, yan + '.glb')); yeni = [o for o in bpy.data.objects if o not in n0]; s.a = [o for o in yeni if o.type == 'ARMATURE'][0]; s.o = [o for o in yeni if o.type == 'MESH' and 'hand' in o.name][0]
        for o in yeni:
            if o not in (s.a, s.o): bpy.data.objects.remove(o)
        me = s.o.data; J = {b.name: b.head_local.copy() for b in s.a.data.bones}; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); dl = bm.verts.layers.deform.verify(); wi = s.o.vertex_groups['wrist'].index
        bm.normal_update(); zt = max(v.co.z for v in bm.verts); kp = [f for f in bm.faces if f.normal.z > .6 and f.calc_center_median().z > zt - .012]; print('kapak', len(kp), zt); bmesh.ops.delete(bm, geom=kp, context='FACES')
        ed = [e for e in bm.edges if e.is_boundary and min(v.co.z for v in e.verts) > .05]; c0 = sum((v.co for e in ed for v in e.verts), Vector()) / max(1, 2 * len(ed)); s.bil = c0.copy()
        L = [.012, .025, .04, .05, .06, .06, .06, .06]; z = 0; R0 = (.0295, .0245); s.ned = len(ed)
        for i, d in enumerate(L):
            r = bmesh.ops.extrude_edge_only(bm, edges=ed); vs = [v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]; ed = [e for e in r['geom'] if isinstance(e, bmesh.types.BMEdge) and e.is_boundary]; z += d; u = min(1, z / .30); k = 1 - (1 - min(1, z / .05)) ** 2
            for v in vs:
                q = v.co - c0; a = math.atan2(q.y / R0[1], q.x / R0[0]) if q.length > 1e-6 else 0; rx, ry = R0[0] * (1 + .42 * u), R0[1] * (1 + .85 * u); v.co = Vector((lerp(v.co.x, c0.x + rx * math.cos(a), k * .8), lerp(v.co.y, c0.y + ry * math.sin(a), k * .8), c0.z + z)); v[dl].clear(); v[dl][wi] = 1.
        bm.normal_update(); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); V = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3)
        bog = np.zeros(len(V)); tir = np.zeros(len(V))
        for n, p in J.items():
            if 'proximal' in n or 'intermediate' in n or 'distal' in n or 'tip' in n: d = np.linalg.norm(V - np.array(p), axis=1); bog = np.maximum(bog, np.exp(-(d / (.012 if 'tip' not in n else .014)) ** 2))
        s.J = J; s.V = V
        for k, v in (('bog', bog), ('tir', tir), ('boy', V[:, 2])): at = me.attributes.new(k, 'FLOAT', 'POINT'); at.data.foreach_set('value', v.astype(np.float32))
        at = me.attributes.new('rst', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', V.ravel()); me.materials.clear(); s.m = mat or deri_mat(); me.materials.append(s.m)
        md = s.o.modifiers.new('sb', 'SUBSURF'); md.levels = md.render_levels = sub; me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); s.root = bpy.data.objects.new('el', None); bpy.context.scene.collection.objects.link(s.root); s.a.parent = s.root; s.a.location = -c0; s.root.scale = (EK,) * 3; s.a.hide_render = False
        for b in s.a.pose.bones: b.rotation_mode = 'QUATERNION'
        s.pose(0)
    def don(s, n, eks, a):
        """n kemiğini dinlenme eksenine göre döndür, alt kemikler hiyerarşisiz: zinciri elle taşı"""
        s.R[n] = (eks, a)
    def pose(s, t, kivrim=.15, acik=.5, oyna=.05, sey=0.):
        """kivrim: 0 düz .. 1 yumruk; acik: parmak arası açıklık"""
        for pi, (p, ka) in enumerate((('thumb', .55), ('index-finger', .85), ('middle-finger', 1.), ('ring-finger', 1.05), ('pinky-finger', 1.1))):
            kk = ['metacarpal', 'phalanx-proximal', 'phalanx-distal', 'tip'] if p == 'thumb' else ['phalanx-proximal', 'phalanx-intermediate', 'phalanx-distal', 'tip']; H = [s.J[f'{p}-{k}'] for k in kk]; w = kivrim * ka + oyna * math.sin(t * 1.5 + pi * 1.1); M = Matrix.Identity(4); d = (H[1] - H[0]).normalized()
            pal = s.palm(); e1 = d.cross(pal).normalized(); sp = (pi - 2.2) * .085 * acik * (1 if p != 'thumb' else 1.4)
            for i, k in enumerate(kk):
                T = Matrix.Translation(H[i]); r = Matrix.Rotation(w * (.75 if i == 0 else 1.05), 4, e1)
                if i == 0: r = Matrix.Rotation(sp, 4, pal) @ r
                if i < 3: M = M @ T @ r @ T.inverted()
                b = s.a.pose.bones[f'{p}-{k}']; b.matrix = M @ b.bone.matrix_local
    def palm(s):
        a, b, c = s.J['index-finger-phalanx-proximal'], s.J['pinky-finger-phalanx-proximal'], s.J['wrist']; n = (a - c).cross(b - c).normalized(); return n
    def at(s, pos, rot): s.root.location = pos; s.root.rotation_euler = rot
