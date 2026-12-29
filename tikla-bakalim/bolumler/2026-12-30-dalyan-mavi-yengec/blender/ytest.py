from yengec import *
import sys
S = reset(700, 700, 12); sky(40, 200, .12); sunlight(3., (.5, .3, 0), .05); m = simple_mat('z', (.35, .33, .28), .9, caus=False); bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, -.2)); bpy.context.object.data.materials.append(m)
Y = Yengec(True, yumurta=len(sys.argv) > 1); S.render.threads_mode = 'FIXED'; S.render.threads = 4
for i, (c, tg, L, md) in enumerate((((0.02, 0, 2.6), (0, 0, 0), 62, 'y'), ((1.7, -.5, .55), (0, 0, -.02), 50, 'y'), ((-1.3, .9, .7), (0, 0, 0), 45, 'z'), ((.95, .25, .10), (.1, 0, 0), 50, 'y'))):
    (Y.yuru(.4, .5) if md == 'y' else Y.yuz(.3)); Y.at((0, 0, 0 if md == 'y' else .5)); camera(c, (tg[0], tg[1], tg[2] + (0 if md == 'y' else .5)) , L); S.render.filepath = f'{HERE}/out/t{i}.jpg'; bpy.ops.render.render(write_still=True)
