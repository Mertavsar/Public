import numpy as np; from PIL import Image; from scipy import ndimage as nd
B='/home/user/Public/tikla-bakalim/bolumler/2026-12-30-dalyan-mavi-yengec/blender/tex/'
im=np.concatenate([np.concatenate([np.asarray(Image.open(f'dem3/{x}_{y}.png').convert('RGB')).astype(float) for x in range(8)],1) for y in range(8)],0); Z=im[...,0]*256+im[...,1]+im[...,2]/256-32768
W,Hh=4096,2048; lon=(np.arange(W)+.5)/W*360-180; lat=90-(np.arange(Hh)+.5)/Hh*180; la=np.clip(lat,-85,85); X=(lon+180)/360*2048-.5; Y=(1-np.arcsinh(np.tan(np.radians(la)))/np.pi)/2*2048-.5; YY,XX=np.meshgrid(Y,X,indexing='ij'); E=nd.map_coordinates(Z,[YY,XX],order=1,mode='nearest'); LA=np.abs(np.repeat(lat[:,None],W,1)); sl=np.repeat(lat[:,None],W,1)
f=lambda c:np.array(c,float); lin=lambda x,xs,cs:np.stack([np.interp(x,xs,[c[i] for c in cs]) for i in range(3)],-1)
sea=lin(E,[-7000,-4500,-2500,-300,-60,0],[(4,22,58),(8,36,82),(14,54,106),(34,104,146),(64,150,172),(92,176,184)])
r=np.random.default_rng(2); n=sum(a*nd.zoom(r.normal(0,1,(int(Hh/s)+2,int(W/s)+2)),(s,s),order=1)[:Hh,:W] for s,a in ((128,1.),(48,.7),(16,.5),(6,.3)))
yas=lin(sl+4*n,[-60,-45,-30,-15,0,12,20,33,42,55,66,75],[(120,120,90),(112,118,76),(140,130,84),(72,98,46),(38,76,34),(96,112,52),(190,166,116),(160,140,92),(98,112,62),(70,92,54),(110,112,88),(225,230,235)])
# kuru kuşak: Kuzey Afrika / Arabistan ; nemli: Doğu ABD, Avrupa
LO=np.repeat(lon[None],Hh,0); cl=lambda x0,x1,y0,y1,s=5:np.clip(np.minimum(np.minimum(LO-x0,x1-LO)/s,np.minimum(sl-y0,y1-sl)/s)+.5+.15*n,0,1)[...,None]
yas=yas*(1-cl(-16,56,14,33))+f((206,180,128))*cl(-16,56,14,33); yas=yas*(1-cl(-100,-65,25,50))+f((74,100,50))*cl(-100,-65,25,50); yas=yas*(1-cl(-12,45,43,60))+f((82,108,58))*cl(-12,45,43,60); yas=yas*(1-cl(26,46,36,42,2))+f((140,130,84))*cl(26,46,36,42,2)
dg=np.clip((E-900)/3000,0,1)[...,None]; yas=yas*(1-dg*.7)+f((150,136,118))*dg*.7; ka=np.clip((E-4200)/1200,0,1)[...,None]; yas=yas*(1-ka)+f((235,238,242))*ka
gr=((sl>60)&(LO>-73)&(LO<-12)&(E>0)&(sl>62))|(sl<-62); yas[gr]=(232,238,243); gy,gx=np.gradient(nd.gaussian_filter(np.maximum(E,0),1)); sh=np.clip(1+(-gx*.0022+gy*-.0022),.55,1.4)[...,None]
C=np.where((E>0)[...,None],yas*sh*(1+.03*n)[...,None],sea); C=np.clip(C,0,255).astype(np.uint8); Image.fromarray(C).save(B+'dunya_col.jpg',quality=93); np.save(B+'dunya_z.npy',nd.zoom(np.clip(E,-200,6000),.25,order=1).astype(np.float32)); Image.fromarray(C).resize((1400,700)).save('dk.jpg'); Image.fromarray(((E<=0)*255).astype(np.uint8)).save(B+'dunya_su.png')
