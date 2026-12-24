# Gercek yukseklik verisinden (AWS Terrain Tiles, terrarium) golgeli harita dokusu uretir.
import sys,os,io,numpy as np,urllib.request as U
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image,ImageFilter
C=sys.argv[1];os.makedirs(C,exist_ok=True);Z,X0,X1,Y0,Y1=7,63,80,39,52
def get(a):
    x,y=a;f=f'{C}/{Z}_{x}_{y}.png'
    if not os.path.exists(f):
        b=U.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png',timeout=30).read();open(f,'wb').write(b)
    return x,y,np.asarray(Image.open(f).convert('RGB')).astype('f4')
H=np.zeros(((Y1-Y0+1)*256,(X1-X0+1)*256),'f4')
with P(16) as p:
    for x,y,a in p.map(get,[(x,y) for x in range(X0,X1+1) for y in range(Y0,Y1+1)]):
        H[(y-Y0)*256:(y-Y0+1)*256,(x-X0)*256:(x-X0+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
h,w=H.shape;print(w,h,H.min(),H.max())
L=np.maximum(H,0);sea=H<=0
gy,gx=np.gradient(L/900*7);n=np.sqrt(gx*gx+gy*gy+1);s=np.array([-.62,-.42,.66]);s/=np.linalg.norm(s)
sh=np.clip((-gx*s[0]-gy*s[1]+s[2])/n,0,1)
# alcak gunesin dusurdugu golge
shad=np.zeros_like(L);E=L/900*7
for k in range(1,34):
    dx,dy=int(round(-.83*k)),int(round(-.56*k));r=np.roll(np.roll(E,-dy,0),-dx,1)-k*.62;shad=np.maximum(shad,r-E)
shad=np.clip(shad/1.6,0,1)
def ramp(v,st):
    xs=[a for a,_ in st];return np.stack([np.interp(v,xs,[int(c[i:i+2],16) for _,c in st]) for i in(1,3,5)],-1).astype('f4')
land=ramp(L,[(0,'#b98a55'),(250,'#c79a62'),(700,'#c08752'),(1300,'#a86a42'),(2000,'#94624a'),(2700,'#d8cfc6'),(3600,'#ffffff')])
land*=(.30+.98*sh*(1-.62*shad))[...,None]
blur=lambda m,r:np.asarray(Image.fromarray((m*255).astype('u1')).filter(ImageFilter.GaussianBlur(r))).astype('f4')/255
near=blur((~sea).astype('f4'),9);wide=blur((~sea).astype('f4'),40)
wat=ramp(-H,[(0,'#1c6672'),(150,'#14505f'),(1200,'#0d3a4c'),(3500,'#082738')])+near[...,None]*np.array([26,58,56],'f4')+wide[...,None]*np.array([6,18,22],'f4')
m=blur(sea.astype('f4'),.8)[...,None];o=land*(1-m)+wat*m
edge=np.clip(1-abs(m-.5)*2,0,1);o=o*(1-.35*edge)+np.array([255,226,170])*.35*edge
Image.fromarray(np.clip(o,0,255).astype('u1')).save('harita.jpg',quality=90,subsampling=0)
L.reshape(h//8,8,w//8,8).mean((1,3)).astype('<f4').tofile('yukseklik.bin')
