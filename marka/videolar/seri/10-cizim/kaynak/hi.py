# yuksek cozunurluklu doku: K kat
import cv2,yaml,sys,numpy as np,os
s,d,K,g=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
im=cv2.imread(s+'/image.png');bb=yaml.safe_load(open(s+'/bounding_box.yaml'));c=yaml.safe_load(open(s+'/char_cfg.yaml'))
H,W=im.shape[:2];sc=min(1,1000/max(H,W));f=K/sc
t=(bb['top']/sc,bb['bottom']/sc,bb['left']/sc,bb['right']/sc);cr=im[round(t[0]):round(t[1]),round(t[2]):round(t[3])]
w,h=c['width']*K,c['height']*K;cr=cv2.resize(cr,(w,h),interpolation=cv2.INTER_AREA if cr.shape[0]>h else cv2.INTER_CUBIC)
m=cv2.imread(s+'/mask.png',0);m=cv2.GaussianBlur(cv2.resize(m,(w,h),interpolation=cv2.INTER_CUBIC),(0,0),2.2*K);m=np.clip((m.astype(float)-90)*5,0,255).astype('uint8')
os.makedirs(d,exist_ok=True);cv2.imwrite(d+'/texture.png',cv2.cvtColor(cr,cv2.COLOR_BGR2BGRA));cv2.imwrite(d+'/mask.png',m)
c['width'],c['height']=w,h
for j in c['skeleton']:j['loc']=[int(x*K) for x in j['loc']]
yaml.dump(c,open(d+'/char_cfg.yaml','w'));print(d,w,h)
