"""python3 capa.py metin.txt ses16k.wav zaman.json : cumleler olculen duraklara sabitlenir, kelimeler hece ile dagilir"""
import sys,json,re,wave,numpy as np
L=[l.split() for l in open(sys.argv[1]) if l.strip()];ok={'Pixelfx.':4,'Teardown!':2,"Claude'a":2,"Claude'un":2}
hece=lambda w:ok.get(w) or max(1,len(re.findall('[aeıioöuüâî]',w.lower().replace('i̇','i'))))
C={(0,0):.04,(1,0):2.21,(2,0):4.57,(3,0):6.13,(3,1):6.72,(4,0):7.77,(5,0):10.15,(6,0):12.15,(6,2):13.09,(7,0):14.07,(7,1):14.71,(8,0):15.67,(9,0):18.80,(10,0):21.02,(10,1):21.52,(11,0):22.52,(12,0):25.07,(13,0):26.85,(13,1):27.47,(14,0):28.38,(15,0):33.21,(16,0):36.22,(17,0):37.27}
f=wave.open(sys.argv[2]);a=np.frombuffer(f.readframes(f.getnframes()),'int16').astype(float);e=np.sqrt((a[:len(a)//160*160].reshape(-1,160)**2).mean(1));v=e>np.percentile(e,95)*.05
D=[(i,j) for i,l in enumerate(L) for j in range(len(l))];K=sorted(C);Z={}
for n,k in enumerate(K):
    b=C[k];s=C[K[n+1]] if n+1<len(K) else len(v)/100;W=[d for d in D if d>=k and (n+1==len(K) or d<K[n+1])]
    F=np.flatnonzero(v[int(b*100):int(s*100)])+int(b*100);t=sum(hece(L[i][j]) for i,j in W);p=0
    for i,j in W:
        q=p+hece(L[i][j]);x=F[int(p/t*(len(F)-1))]/100;y=F[int(q/t*(len(F)-1))]/100;Z[i,j]=(x,max(.08,y-x));p=q
    print(L[k[0]][k[1]],round(b,2),'%.1f hece/sn'%(t/(len(F)/100)))
o=[[dict(w=w,t=round(Z[i,j][0],3),d=round(Z[i,j][1],3)) for j,w in enumerate(l)] for i,l in enumerate(L)];u=o[-1][-1];json.dump(dict(dur=round(u['t']+u['d']+1.5,2),satir=o),open(sys.argv[3],'w'),ensure_ascii=False)
