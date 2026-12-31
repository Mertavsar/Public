"""python3 capa.py metin.txt ses16k.wav zaman.json : cumleler olculen duraklara sabitlenir, kelimeler hece ile dagilir"""
import sys,json,re,wave,numpy as np
L=[l.split() for l in open(sys.argv[1]) if l.strip()];ok={'Pixelfx.':4,'Teardown!':2,"Claude'a":2,"Claude'un":2}
hece=lambda w:ok.get(w) or max(1,len(re.findall('[aeıioöuüâî]',w.lower().replace('i̇','i'))))
C={(0,0):.06,(1,0):2.24,(2,0):3.55,(3,0):5.21,(4,0):6.6,(4,4):8.4,(5,0):9.8,(6,0):11.96,(7,0):13.61,(8,0):14.95,(9,0):16.14,(10,0):17.42,(11,0):19.59,(12,0):22.54,(13,0):23.91,(14,0):25.9,(15,0):27.51,(16,0):29.38}
f=wave.open(sys.argv[2]);a=np.frombuffer(f.readframes(f.getnframes()),'int16').astype(float);e=np.sqrt((a[:len(a)//160*160].reshape(-1,160)**2).mean(1));v=e>np.percentile(e,95)*.05
D=[(i,j) for i,l in enumerate(L) for j in range(len(l))];K=sorted(C);Z={}
for n,k in enumerate(K):
    b=C[k];s=C[K[n+1]] if n+1<len(K) else len(v)/100;W=[d for d in D if d>=k and (n+1==len(K) or d<K[n+1])]
    F=np.flatnonzero(v[int(b*100):int(s*100)])+int(b*100);t=sum(hece(L[i][j]) for i,j in W);p=0
    for i,j in W:
        q=p+hece(L[i][j]);x=F[int(p/t*(len(F)-1))]/100;y=F[int(q/t*(len(F)-1))]/100;Z[i,j]=(x,max(.08,y-x));p=q
    print(L[k[0]][k[1]],round(b,2),'%.1f hece/sn'%(t/(len(F)/100)))
o=[[dict(w=w,t=round(Z[i,j][0],3),d=round(Z[i,j][1],3)) for j,w in enumerate(l)] for i,l in enumerate(L)];u=o[-1][-1];json.dump(dict(dur=round(u['t']+u['d']+1.5,2),satir=o),open(sys.argv[3],'w'),ensure_ascii=False)
