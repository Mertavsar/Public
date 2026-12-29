import numpy as np; from PIL import Image; from scipy import ndimage as nd
B='/home/user/Public/tikla-bakalim/bolumler/2026-12-30-dalyan-mavi-yengec/blender/tex/'
def mos(d,x0,y0,nx,ny): 
    im=Image.new('RGB',(nx*256,ny*256))
    for x in range(nx):
        for y in range(ny): im.paste(Image.open(f'{d}/{x0+x}_{y0+y}.png').convert('RGB'),(x*256,y*256))
    return im
ter=lambda a:(a[...,0]*256.+a[...,1]+a[...,2]/256.)-32768
S=2 # z14 pikseli
A=mos('osm',4744,3186,6,11).resize((6*512,11*512),Image.LANCZOS); A14=mos('osm14',9493,6384,5,7); A.paste(A14,((9493-9488)*256,(6384-6372)*256)); a=np.asarray(A).astype(int)
H=ter(np.asarray(mos('dem12',2371,1592,5,7)).astype(float)); # z12: 2371 -> z14 9484
def zornek(X,Y): return nd.map_coordinates(nd.gaussian_filter(H,1.0),[(Y/4-1592*256),(X/4-2371*256)],order=1,mode='nearest')
h,w=a.shape[:2]; Y,X=np.mgrid[0:h,0:w]; Z=zornek(X+9488*256.,Y+6372*256.)
r,g,b=a[...,0],a[...,1],a[...,2]; su=(abs(r-170)<14)&(abs(g-211)<12)&(abs(b-223)<12)
su=nd.binary_closing(su,iterations=3); lab,n=nd.label(~su); sz=nd.sum(~su,lab,range(n+1)); su|=(sz[lab]<2500)&(Z<3)&(nd.uniform_filter(su.astype(float),61)>.62)
deniz=(Z<=.3)&(nd.uniform_filter((Z<=.3).astype(float),41)>.9)&(Y>h*.66)&(X<w*.27); su|=deniz
lab,n=nd.label(su); sz=nd.sum(su,lab,range(n+1)); su=sz[lab]>400
sazmavi=(b-r>25)&(b>190)&~su&(Z<6); saz=nd.uniform_filter(sazmavi.astype(float),25)>.05; saz=nd.binary_closing(saz,iterations=8); saz&=~su
orm=(abs(r-173)<16)&(abs(g-209)<14)&(abs(b-158)<18); orm=nd.uniform_filter(nd.binary_closing(orm,iterations=9).astype(float),13)>.4
kum=(r>235)&(g>215)&(b>150)&(b<205)&(Z<12)&(Y>h*.7); kum=nd.binary_opening(nd.binary_closing(kum,iterations=2),iterations=1)
sehir=(abs(r-224)<8)&(abs(g-223)<8)&(abs(b-223)<8); sehir=nd.uniform_filter(sehir.astype(float),21)>.35
x0,x1,y0,y1=int(w*.22),int(w*.86),int(h*.31),int(h*.90); sl=(slice(y0,y1),slice(x0,x1)); print(w,h,x1-x0,y1-y0)
su,saz,orm,kum,sehir,Z=[q[sl] for q in (su,saz,orm,kum,sehir,Z)]
np.savez_compressed('arazi.npz',su=su,saz=saz,orm=orm,kum=kum,sehir=sehir,Z=Z.astype(np.float32),x0=x0,y0=y0)
C=np.zeros((*su.shape,3),np.uint8)+np.array([200,190,150],np.uint8); C[orm]=(40,80,35); C[saz]=(120,140,60); C[sehir]=(180,110,80); C[kum]=(240,225,170); C[su]=(40,120,150); Image.fromarray(C).resize((C.shape[1]//2,C.shape[0]//2)).save('arazi_k.jpg')
