"""cumlecik.json (bas, son, sozler) -> zaman.json; kelimeler hece sayisina gore dagilir"""
import json,re,os
D=os.path.dirname(os.path.abspath(__file__));P=json.load(open(D+'/cumlecik.json'));h=lambda w:max(1,len(re.findall('[aeıioöuü]',w.lower().replace('i̇','i'))));K=[]
for s,b,x in P:
    ws=x.split();u=(b-s)/sum(map(h,ws));t=s
    for w in ws:K.append(dict(w=w,t=round(t,3),d=round(h(w)*u,3)));t+=h(w)*u
L=[l.split() for l in open(D+'/metin.txt') if l.strip()];o=[];i=0
for l in L:
    assert [k['w'] for k in K[i:i+len(l)]]==l,(l,K[i:i+len(l)]);o.append(K[i:i+len(l)]);i+=len(l)
json.dump(dict(dur=round(P[-1][1]+1.6,2),satir=o),open(D+'/zaman.json','w'),ensure_ascii=False)
