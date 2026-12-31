import json
A='/home/user/Public/marka/videolar/seri/13-ofis/'
t=.05;o=[]
for l in open(A+'metin.txt').read().strip().split('\n'):
    s=[]
    for w in l.split():
        d=.07+.062*len(w.strip('.,!?'));s.append(dict(w=w,t=round(t,2),d=round(d,2)));t+=d+(.12 if w[-1]==',' else 0)
    t+=.3;o.append(s)
json.dump(dict(dur=round(t+1.1,2),satir=o),open(A+'zaman.json','w'),ensure_ascii=False);print('sure',t+1.1)
