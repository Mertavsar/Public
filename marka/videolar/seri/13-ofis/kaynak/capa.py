"""python3 capa.py metin.txt ses16k.wav zaman.json : cumleler olculen duraklara sabitlenir, kelimeler hece ile dagilir"""
import sys,json,re,wave,numpy as np
L=[l.split() for l in open(sys.argv[1]) if l.strip()];ok={'Pixelfx.':4,'Teardown!':2,"Claude'a":2,"Claude'un":2}
hece=lambda w:ok.get(w) or max(1,len(re.findall('[aeıioöuüâî]',w.lower().replace('i̇','i'))))
C={(0,0):.0,(0,3):1.28,(1,0):2.84,(2,0):4.79,(3,0):5.94,(4,0):6.71,(4,2):7.83,(5,0):8.98,(6,0):10.3,(6,4):12.13,(7,0):13.51,(8,0):15.62,(9,0):17.2,(10,0):18.57,(11,0):19.78,(12,0):21.02,(13,0):23.16,(14,0):24.62,(14,2):25.62,(15,0):26.76,(15,3):27.83,(16,0):29.18,(16,4):30.85,(16,7):32.04,(17,0):32.81,(17,3):33.94,(18,0):35.13}
f=wave.open(sys.argv[2]);a=np.frombuffer(f.readframes(f.getnframes()),'int16').astype(float);e=np.sqrt((a[:len(a)//160*160].reshape(-1,160)**2).mean(1));v=e>np.percentile(e,95)*.05
D=[(i,j) for i,l in enumerate(L) for j in range(len(l))];K=sorted(C);Z={}
for n,k in enumerate(K):
    b=C[k];s=C[K[n+1]] if n+1<len(K) else len(v)/100;W=[d for d in D if d>=k and (n+1==len(K) or d<K[n+1])]
    F=np.flatnonzero(v[int(b*100):int(s*100)])+int(b*100);t=sum(hece(L[i][j]) for i,j in W);p=0
    for i,j in W:
        q=p+hece(L[i][j]);x=F[int(p/t*(len(F)-1))]/100;y=F[int(q/t*(len(F)-1))]/100;Z[i,j]=(x,max(.08,y-x));p=q
    print(L[k[0]][k[1]],round(b,2),'%.1f hece/sn'%(t/(len(F)/100)))
o=[[dict(w=w,t=round(Z[i,j][0],3),d=round(Z[i,j][1],3)) for j,w in enumerate(l)] for i,l in enumerate(L)];u=o[-1][-1];json.dump(dict(dur=round(u['t']+u['d']+1.5,2),satir=o),open(sys.argv[3],'w'),ensure_ascii=False)
