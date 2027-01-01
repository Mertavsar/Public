from PIL import Image,ImageDraw,ImageFilter
import numpy as np
K=1.02
im=Image.open('c3.png').convert('RGB');W,H=im.size;a=np.asarray(im).astype(float)
def egri(p,n=14):
    p=np.array(p,float)*K;o=[];m=len(p)
    for i in range(m):
        q=[p[(i+j)%m] for j in(-1,0,1,2)]
        for t in np.arange(n)/n:o.append(.5*(2*q[1]+(q[2]-q[0])*t+(2*q[0]-5*q[1]+4*q[2]-q[3])*t*t+(3*q[1]-q[0]-3*q[2]+q[3])*t**3))
    return [tuple(x) for x in o]
def maske(p,b=1.2):
    m=Image.new('L',(W*2,H*2));ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in egri(p)],fill=255);return np.asarray(m.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(b))).astype(float)/255
kafa=maske([(440,80),(395,93),(345,124),(307,163),(268,190),(240,222),(219,262),(210,290),(160,308),(112,352),(85,400),(92,430),(125,443),(170,440),(206,434),(206,470),(217,515),(219,580),(222,660),(231,730),(246,800),(270,862),(300,925),(340,982),(385,1012),(440,1020),(490,1006),(535,975),(590,925),(640,870),(678,810),(697,750),(702,678),(725,674),(760,645),(788,590),(796,540),(782,500),(758,487),(744,430),(727,350),(703,260),(664,180),(608,118),(545,82),(505,73)])
kep=maske([(440,80),(345,124),(240,222),(212,288),(300,275),(440,285),(560,330),(650,395),(700,420),(740,440),(727,350),(703,260),(664,180),(608,118),(545,82),(505,73)],.5)>.5
el=maske([(498,90),(520,60),(640,50),(860,200),(900,460),(800,520),(757,468),(728,452),(700,395),(672,300),(655,232),(600,196),(545,178),(508,150),(508,118)],.5)>.5
# sapkanin elle kapanan yerini cevresindeki kumasla doldur
d=el&(kafa>.02);sert=np.array([25,25,31.]);b=a.copy();b[el&~d]=sert
b[d]=sert
bilinen=~d
for olc,tur in((8,500),(4,400),(2,300),(1,200)):
    s=lambda z:np.asarray(Image.fromarray(z.astype('uint8')).resize((W//olc,H//olc),Image.BILINEAR)).astype(float)
    kb=np.asarray(Image.fromarray((d*255).astype('uint8')).resize((W//olc,H//olc),Image.BILINEAR))>100;x=s(b.clip(0,255))
    for _ in range(tur):
        y=(np.roll(x,1,0)+np.roll(x,-1,0)+np.roll(x,1,1)+np.roll(x,-1,1))/4;x[kb]=y[kb]
    bb=np.asarray(Image.fromarray(x.clip(0,255).astype('uint8')).resize((W,H),Image.BICUBIC)).astype(float);b[d]=bb[d]
yy,xx=np.mgrid[:H,:W];g=np.random.default_rng(2).normal(0,1.6,(H,W,1));b[d]=(b+g)[d]
# el kenarindan kalan turuncu lekeler
m=b[...,0]-b[...,2]>3;m&=maske([(440,70),(340,115),(230,220),(225,272),(330,262),(450,275),(600,330),(700,385),(735,400),(727,340),(710,250),(670,170),(608,105),(540,70)],.5)>.5
m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4))).astype(float)[...,None]/255
koyu=np.asarray(Image.fromarray(b.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(25))).mean(2,keepdims=True)*.0+np.array([27,27,34.]);b=b*(1-m)+koyu*m
o=np.dstack([b.clip(0,255),kafa*255]).astype('uint8');Image.fromarray(o).save('kafa.png')
# boyun ve govde: yalnizca halkanin icinde gorunecek
boy=maske([(470,990),(560,955),(640,875),(697,750),(712,770),(715,810),(690,880),(640,950),(560,1000),(500,1012)],1)
Image.fromarray(np.dstack([a,boy*255]).astype('uint8')).save('boyun.png')
z=Image.new('RGB',(W,H),'white');z.paste(Image.open('kafa.png'),(0,0),Image.open('kafa.png'));z.save('k.png')
