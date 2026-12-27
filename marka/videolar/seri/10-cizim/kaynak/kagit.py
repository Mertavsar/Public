import cv2,numpy as np,yaml,json
im=cv2.imread('o_sarimsak/image.png')[160:3870,100:2990];im=cv2.resize(im,(2023,2597),interpolation=cv2.INTER_AREA);H,W=im.shape[:2]
g=im.astype(np.float32);L=g.min(2);base=cv2.medianBlur(cv2.resize(L,(W//4,H//4)).astype('uint8'),101);base=cv2.resize(base,(W,H)).astype(np.float32)
m=((base-L)>13).astype('uint8');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2)))
# yalnizca karakter bolgesi ve soldaki kalem noktasi
r=np.zeros_like(m);bb=yaml.safe_load(open('o_sarimsak/bounding_box.yaml'));f=4.032;k=2023/2890
x0,x1,y0,y1=[int(v) for v in ((bb['left']*f-100)*k-30,(bb['right']*f-100)*k+30,(bb['top']*f-160)*k-30,(bb['bottom']*f-160)*k+30)]
r[y0:y1,x0:x1]=1;m&=r
m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23)))
w=1-m.astype(np.float32)
def nb(s):
    a=cv2.GaussianBlur(g*w[...,None],(0,0),s);b=cv2.GaussianBlur(w,(0,0),s);return a/np.maximum(b,1e-4)[...,None],b
lo=None
for s in(60,30,16):
    a,b=nb(s)
    lo=a if lo is None else lo+(a-lo)*np.clip(b*4,0,1)[...,None]
hi=g-cv2.GaussianBlur(g,(0,0),16)      # kagit dokusu: karakterin ustundeki bos yerden
p=hi[2200:2460,800:2000];p=np.concatenate([p,p[::-1]],0);p=np.tile(p,(8,3,1))[:H,:W]
fill=lo+p;a=cv2.GaussianBlur(m.astype(np.float32),(0,0),3)[...,None];a=np.maximum(a,cv2.erode(m,np.ones((5,5)))[...,None])
out=np.clip(g*(1-a)+fill*a,0,255).astype('uint8')
cv2.imwrite('v/kagit.jpg',im,[1,94]);cv2.imwrite('v/bos.jpg',out,[1,94])
c=yaml.safe_load(open('o_sarimsak/char_cfg.yaml'))
T=lambda x,y:[((x+bb['left'])*f-100)*k/W,((y+bb['top'])*f-160)*k/H]
json.dump({'kutu':T(0,0)+T(c['width'],c['height']),'ek':{j['name']:T(*j['loc'])+[j['parent']] for j in c['skeleton']}},open('v/ek.json','w'))
cv2.imwrite('kb.jpg',np.hstack([im,out])[::3,::3])
