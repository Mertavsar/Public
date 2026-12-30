# kullanım: pisir.py <yetişkin|yavru> parça:boyut ...
import sys; sys.path.insert(0, '.'); from lib import *
os.makedirs('tex', exist_ok=True); S = reset(64, 64, 1); S.render.threads_mode = 'FIXED'; S.render.threads = 2
yg = sys.argv[1] == 'yavru'; FOG['on'] = False; T = Turtle(tag=False, young=yg, name='m', barn=False, baked=False)
P = dict(kabuk=T.shell, bas=T.head, yF=T.fl['F', 1], yB=T.fl['B', 1], karin=T.pl)
for a in sys.argv[2:]: k, sz = a.split(':'); bake(P[k], f'{T.pre}_{k}', int(sz))
