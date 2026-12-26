"""metin.txt -> zaman.json. Ses yokken tahmin (hece), ses varken kelime zamanlari.
python3 zaman.py <klasor>            tahmin
python3 zaman.py <klasor> ses.wav    sesteki duraklara oturt"""
import sys,json,re,wave,numpy as np
K=sys.argv[1];L=[l.strip() for l in open(K+'/metin.txt') if l.strip()]
hece=lambda w:max(1,len(re.findall('[aeıioöuüâî]',w.lower().replace('i̇','i'))))
W=[[dict(w=x,s=hece(x)) for x in l.split()] for l in L];D=[w for l in W for w in l]
H=.150
if len(sys.argv)<3:
    t=.12
    for l in W:
        for w in l:
            w['t']=round(t,3);w['d']=round(w['s']*H+.03,3);t+=w['d']
            t+=.36 if w['w'][-1] in '.?!' or w['w'][-2:] in('."','?"') else .16 if w['w'][-1] in ',:' else 0
        t+=.12
    dur=t+.9
else:
    f=wave.open(sys.argv[2]);sr=f.getframerate();a=np.frombuffer(f.readframes(f.getnframes()),'int16').astype(float)[::f.getnchannels()];h=sr//100
    e=np.sqrt((a[:len(a)//h*h].reshape(-1,h)**2).mean(1));e/=np.percentile(e,95);v=e>.06
    seg=[];i=0                                   # konusulan parcalar
    while i<len(v):
        if v[i]:
            j=i
            while j<len(v) and v[j:j+14].any():j+=1
            if j-i>8:seg.append([i/100,j/100])
            i=j
        i+=1
    # parcalari cumle parcalarina en az hatayla dagit (dinamik programlama)
    c=[];b=[]
    for w in D:
        b.append(w)
        if w['w'][-1] in '.?!,:"':c.append(b);b=[]
    if b:c.append(b)
    n=len(c);m=len(seg);hc=[sum(w['s'] for w in x) for x in c];top=sum(s[1]-s[0] for s in seg)/sum(hc)
    INF=1e9;F=[[INF]*(m+1) for _ in range(n+1)];G={};F[0][0]=0
    for i in range(n):
        for j in range(m):
            if F[i][j]>=INF:continue
            for p in range(1,4):
                for q in range(1,4):
                    if i+p>n or j+q>m or (p>1 and q>1):continue
                    x=(seg[j+q-1][1]-seg[j][0])/(sum(hc[i:i+p])*top+.05*(p-1)+.2*(q-1));k=F[i][j]+np.log(x)**2*sum(hc[i:i+p])+.4*(p+q-2)
                    if k<F[i+p][j+q]:F[i+p][j+q]=k;G[i+p,j+q]=(i,j)
    assert F[n][m]<INF,'ses ile metin eslesmedi: %d parca, %d cumlecik'%(m,n)
    i,j=n,m
    while i:
        p,q=G[i,j];ws=[w for x in c[p:i] for w in x];S=seg[q:j];tot=sum(s[1]-s[0] for s in S);u=tot/sum(w['s'] for w in ws);pos=0
        def T(x):
            for s in S:
                if x<=s[1]-s[0]+1e-6:return s[0]+x
                x-=s[1]-s[0]
            return S[-1][1]
        for w in ws:
            w['t']=round(T(pos+1e-4),3);pos+=w['s']*u;w['d']=round(max(.08,T(pos-1e-4)-w['t']),3)
        i,j=p,q
    dur=D[-1]['t']+D[-1]['d']+1.1;print('hata',round(F[n][m]/sum(hc),4))
json.dump(dict(dur=round(dur,2),satir=[[dict(w=w['w'],t=w['t'],d=w['d']) for w in l] for l in W]),open(K+'/zaman.json','w'),ensure_ascii=False)
print(K,round(dur,1),'sn',[l[0]['t'] for l in W])
