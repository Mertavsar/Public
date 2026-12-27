# sahne varliklari: dolu/bos kagit + kare olculeri
import sys,json;sys.path.insert(0,'/home/user/Public/.claude/skills/cizim-canlandir');sys.dont_write_bytecode=True
import canlandir as c,numpy as np
from PIL import Image
S='/tmp/claude-0/s/864549638012/scratchpad/'
o={}
for ad,f,e in [('seker','sk/seker.png','sk/seker.json'),('adam','sk/adam.png','sk/adam.json'),('kiz','sk/kiz.png','test1/eklem.json')]:
    im,J,u=c.oku(S+f,S+e,800);m=c.maske(im,J,c.kemikler(J,u),22);zem,kay,_=c.sahne(im,m,J)
    H,W=zem.shape[:2];ys,xs=np.nonzero(m);bh=int(ys.max()-ys.min()+1)
    o[ad]=dict(W=W//2*2,H=H//2*2,yer=float(max(J[k[2]][1] for k in u if 'ayak' in k[2])+kay[1]),alt=float(ys.max()+kay[1]),ust=float(ys.min()+kay[1]),cx=float((xs.min()+xs.max())/2+kay[0]),bh=bh)
    if ad!='seker':continue
    # dikey kagit: 1300x1670, karakter ortada
    PW,PH=1300,1670;ox,oy=int(PW/2-o[ad]['cx']+kay[0]),int(PH*.56-(ys.min()+ys.max())/2)
    a=np.zeros((PH,PW,3));b=np.ones((PH,PW),bool);h,w=m.shape
    from PIL import ImageFilter
    g=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(19)))>0
    r=np.asarray(im,float)
    x0,y0=max(ox,0),max(oy,0)
    a[oy:oy+h,ox:ox+w]=r;b[oy:oy+h,ox:ox+w]=g
    bos=c.doldur(a,b);bl=np.asarray(Image.fromarray(bos.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(26)),float)
    bl+=np.random.default_rng(3).normal(0,1.6,bl.shape[:2])[...,None]
    al=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.2)),float)[...,None]/255
    d=bl.copy();d[oy:oy+h,ox:ox+w]=d[oy:oy+h,ox:ox+w]*(1-al)+r*al
    for n,q in(('dolu',d),('bos',bl)):Image.fromarray(q.clip(0,255).astype('uint8')).save(S+f'n/{n}.jpg',quality=95)
    o['ek']={k:[(v[0]+ox)/PW,(v[1]+oy)/PH] for k,v in J.items()}
    o['kagit']=dict(ox=ox-kay[0],oy=oy-kay[1],PW=PW,PH=PH)
json.dump(o,open(S+'n/olcu.json','w'));print(o)
