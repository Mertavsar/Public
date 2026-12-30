from balik import *
WHO=None
import sys
S = reset(960, 540, 24); FOG.update(up=(.12, .52, .62), mid=(.010, .17, .27), dn=(.002, .03, .07)); E = underwater(None, 5., rays=6, k=.05); k = Kefal(); q = Kefal('g', L=.45, genc=True)
k.pose(.1); k.at((0, 0, 0), .0); q.pose(.2); q.at((.55, -.6, -.32), .5); c = (0, -2.3, .1); camera(c, (0, 0, -.03), 60); bpy.context.scene.camera.data.sensor_fit = 'HORIZONTAL'; uw_tick(E, .3, c); S.render.filepath = os.path.join(HERE, 'out/t_balik.jpg'); bpy.ops.render.render(write_still=True)
S = reset(960, 540, 24); CAUS.clear(); CIMG.clear(); E = underwater(None, 5., rays=4, k=.05); l = Larva(); l.pose(.05); l.at((0, 0, 0)); camera((0, -2.3, .1), (0, 0, -.03), 60); bpy.context.scene.camera.data.sensor_fit = 'HORIZONTAL'; uw_tick(E, .3, c); S.render.filepath = os.path.join(HERE, 'out/t_larva.jpg'); bpy.ops.render.render(write_still=True)
