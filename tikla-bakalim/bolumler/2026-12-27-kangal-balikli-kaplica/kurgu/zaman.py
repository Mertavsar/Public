# captions.json -> cut.json + tl.json (sahneler sese oturur)
import json, re
W = json.load(open('../ses/captions.json')); src = open('../blender/plan.py').read(); P = eval(src[src.index('P = [')+4:src.index('\nt = 0')]); P = [p for p in P if p[0] not in ('beni', 'kangal')]; i = 0; S = []; ch = []
for n, x, b in P:
    k = len(x.split()); w = W[i:i+k]; assert [a['w'] for a in w] == x.split(), (n, x, [a['w'] for a in w]); i += k; S.append((n, w[0]['s'])); cur = []
    for a in w:
        cur.append(dict(w=a['w'], s=round(a['s'], 3), e=round(a['e'], 3), c='white'))
        if len(cur) >= 3 or a['w'][-1] in '.?!,': ch.append(cur); cur = []
    if cur: ch.append(cur)
assert i == len(W); q = lambda t: round(round(t * 24) / 24, 5); st = [0] + [q(s - .06) for _, s in S[1:]] + [q(W[-1]['e'] + .75)]
C = [[n, st[j], st[j+1]] for j, (n, _) in enumerate(S)]; json.dump(C, open('cut.json', 'w')); json.dump(dict(END=C[-1][2], ch=ch), open('tl.json', 'w'), ensure_ascii=False); K = {n: b - a for n, a, b in json.load(open('kaynak.json'))}
for n, a, b in C: print(f'{n:9}{a:7.2f}{b:7.2f}', 'hız %.2f' % (K.get(n, b - a) / (b - a)))
