import numpy as np; from PIL import Image, ImageDraw; from scipy import ndimage as nd
B='/home/user/Public/tikla-bakalim/bolumler/2026-12-30-dalyan-mavi-yengec/blender/tex/'
q=np.load('arazi.npz'); su,saz,orm,kum,sehir,Z=[q[k] for k in ('su','saz','orm','kum','sehir','Z')]; x0,y0=int(q['x0']),int(q['y0']); h,w=su.shape
of=lambda p:(p[0]+(9493-9488)*256-x0,p[1]+(6384-6372)*256-y0)
K=[(548,230),(548,350),(545,440),(530,480),(540,560),(590,620),(635,640),(620,665),(590,690),(600,715),(560,735),(525,770),(550,820),(578,880),(550,945),(515,950),(470,920),(475,870),(462,845),(370,880),(360,940),(355,1010),(395,1050),(395,1130),(415,1170),(395,1200),(340,1195),(200,1125),(188,1130),(186,1190)]
im=Image.new('L',(w,h)); d=ImageDraw.Draw(im); d.line([of(p) for p in K],fill=255,width=9,joint='curve'); kan=np.asarray(im)>0; su|=kan; saz&=~su; orm&=~su; kum&=~su; sehir&=~su&~orm
np.save('kanal.npy',np.array([of(p) for p in K]))
rng=np.random.default_rng(3)
def gur(s,o=4):
    r=0;a=1.
    for i in range(o): r=r+a*nd.zoom(rng.normal(0,1,(int(h/s)+3,int(w/s)+3)),(h/(int(h/s)+3),w/(int(w/s)+3)),order=1)[:h,:w]; a*=.6; s=max(1,s/2.2)
    return r/r.std()
lab,n=nd.label(su); sz=nd.sum(su,lab,range(n+1)); den=lab==lab[h-10,20]; m=np.array(of((186,1185))); gol=su&~den
Y,X=np.mgrid[0:h,0:w]; agiz=np.hypot(X-of((190,1125))[0],Y-of((190,1125))[1])
# kanal denize açıldığı için deniz/göl aynı parça olabilir: ağız çizgisinin kuzeydoğusu lagün sayılır
yy=[(p[0],p[1]) for p in map(of,[(-700,900),(90,1165),(188,1135),(330,1230),(450,1360),(515,1530),(330,1590),(310,1790),(300,2000)])]; xs=np.array([p[0] for p in yy]); ys=np.array([p[1] for p in yy])
im=Image.new('L',(w,h)); d=ImageDraw.Draw(im); d.line([of(p) for p in [(120,1120),(188,1128),(205,1134),(300,1190),(380,1255),(440,1325),(480,1385),(515,1450),(512,1530),(560,1560)]],fill=255,width=7); bar=(np.asarray(im)>0)|nd.binary_dilation(kum,iterations=2)
lab,n=nd.label(su&~bar); den=lab==lab[h-10,20]; sea=(nd.binary_dilation(den,iterations=9)&su&~(nd.binary_dilation((lab>0)&~den,iterations=5)))|den; gol=su&~sea; yk=nd.binary_dilation(sea,iterations=26)&saz; ky=nd.binary_dilation(kum,iterations=30); kum|=yk&ky; orm|=yk&~ky; saz&=~yk
C=np.zeros((h,w,3)); f=lambda c:np.array(c,float); n1,n2,n3=gur(90),gur(12),gur(3,2)
tar=nd.zoom(rng.integers(0,6,(h//26+2,w//34+2)),(26,34),order=0)[:h,:w]; jx=(6*n2).astype(int); pal=f([(150,146,92),(116,128,70),(172,158,112),(98,116,58),(188,172,128),(130,134,82)]); tar=tar[np.clip(Y+jx//2,0,h-1),np.clip(X+jx//2,0,w-1)]; C[:]=pal[tar]*(1+.05*n2+.05*n3)[...,None]
eg=np.hypot(*np.gradient(nd.gaussian_filter(Z,2)))/7.6; dag=(Z>25)&~orm; C[dag]=(f((132,122,84))*(1+.12*n2+.08*n3)[...,None])[dag]
o=f((44,66,30))*(1+.10*n1+.12*n2+.16*n3)[...,None]; kaya=np.clip((eg-.62)/.35,0,1)[...,None]; o=o*(1-kaya*.8)+f((150,140,120))*kaya*.8; C[orm]=o[orm]
s=f((92,104,56))*(1+.10*n1+.14*n2+.10*n3)[...,None]; s+=np.clip(n2,0,2)[...,None]*f((5,3,2)); C[saz]=s[saz]
C[kum]=(f((236,218,174))*(1+.02*n3)[...,None])[kum]
bi=(nd.zoom(rng.random((h//5+2,w//5+2)),5,order=0)[:h,:w]>.62)&sehir; t=f((128,136,92))*(1+.12*n3)[...,None]; C[sehir]=t[sehir]; C[bi]=f((176,92,62)); bb=(nd.zoom(rng.random((h//5+2,w//5+2)),5,order=0)[:h,:w]>.86)&sehir; C[bb]=f((226,216,200))
dk=nd.distance_transform_edt(su); u=np.clip(dk/70,0,1)[...,None]; g=f((66,112,96))*(1-u)+f((26,78,92))*u; g=g*(1+.03*n1)[...,None]; dd=nd.distance_transform_edt(~(nd.binary_dilation(~su,iterations=1))); v=np.clip(dk/150,0,1)[...,None]**.55; se=f((112,206,196))*(1-v)+f((10,74,128))*v; se=se*(1+.03*n1)[...,None]
C[gol]=g[gol]; C[sea]=se[sea]; bul=np.exp(-(agiz/105)**2)*(1+.35*n1+.25*n2); bul=np.clip(bul*1.15,0,1)[...,None]*.95; C[sea]=(C*(1-bul)+f((74,132,104))*bul)[sea]
C=np.clip(C,0,255); C=np.stack([nd.gaussian_filter(C[...,i],.7) for i in range(3)],-1); Image.fromarray(C.astype(np.uint8)).save(B+'arazi_col.jpg',quality=93); Image.fromarray((su*255).astype(np.uint8)).save(B+'arazi_su.png')
Zs=nd.gaussian_filter(Z,1.2); Zs[su]=0; Zs=np.where(su,0,np.maximum(Zs,.6)); st=4; np.save(B+'arazi_z.npy',Zs[::st,::st].astype(np.float32)); np.savez(B+'arazi_bilgi.npz',kanal=np.array([of(p) for p in K]),w=w,h=h,st=st); Image.fromarray(C.astype(np.uint8)).crop((500,1300,1700,3100)).resize((800,1200)).save('ad.jpg')
