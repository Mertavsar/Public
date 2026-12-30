import sys, time; sys.path.insert(0, '.'); from lib import *
FOG['on'] = True; S = reset(608, 1080, 16); world_water(); sunlight(3.2, (.35, .25, 0), .05, (.85, 1, .95)); T = Turtle()
out = '/tmp/claude-0/s/510698787592/scratchpad/t'
for i, (loc, tgt, t) in enumerate([((1.9, 1.5, .75), (.1, 0, 0), .55), ((1.5, -.62, .12), (.55, 0, .03), 1.6), ((-.9, -1.4, 1.35), (0, 0, 0), 2.3)]):
    T.swim(t); T.root.rotation_euler = (0, T.pit, 0); tick(t); camera(loc, tgt, 40); S.render.filepath = f'{out}{i}.jpg'; a = time.time(); bpy.ops.render.render(write_still=True); print('KARE', i, round(time.time() - a, 1))
