# ses gelene kadar: kelimeleri hece payına göre dağıtıp ../ses/captions.json üretir, zaman.py onu kullanır
import json, re, sys; sys.path.insert(0, '../blender'); from plan import P, C, h
W = []
for (n, x, b), (_, a, e) in zip(P, C):
    t = a + .06; w = x.split(); q = h(x) / 6.3
    for k in w: d = max(1, h(k)) / 6.3; W.append(dict(w=k, s=round(t, 3), e=round(t + d, 3))); t += d
json.dump(W, open('../ses/captions.json', 'w'), ensure_ascii=False)
