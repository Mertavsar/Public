from sat import *
lo0,lo1,la0,la1=25.,46.,35.2,42.8; bb=(mx(lo0),my(la0),mx(lo1),my(la1)); W=4600; H=round(W*(bb[3]-bb[1])/(bb[2]-bb[0]))
from pyproj import Transformer
T={}
for zone in (35,36,37,38):
    tr=Transformer.from_crs(4326,32600+zone,always_xy=True); 
    for lo in np.arange(max(lo0,-180+6*(zone-1)),min(lo1,-180+6*zone)+.01,.45):
        for la in np.arange(la0,la1,.4):
            if not(35.7<la<42.3 and 25.4<lo<45): continue
            e,n=tr.transform(lo,la); col=int(e//100000); row=int(n//100000)%20
            if not 1<=col<=8: continue
            C=['STUVWXYZ','ABCDEFGH','JKLMNPQR'][zone%3][col-1]; Rr='ABCDEFGHJKLMNPQRSTUV'; r=Rr[(row+(5 if zone%2==0 else 0))%20]; T[(zone,'S' if la<40 else 'T',C+r)]=1
print(len(T))
def is_(k):
    z,b,s=k; L=kar(z,b,s,'2024/8')[:1] or []
    if not L or L[0][0]>12: L=sorted(L+kar(z,b,s,'2023/8')[:1])
    return k,L[:1]
acc=np.zeros((3,H,W),np.uint8)
with cf.ThreadPoolExecutor(24) as ex: S=[x for x in ex.map(is_,T) if x[1]]
print('sahne',len(S)); S.sort(key=lambda x:x[1][0][0])
def rd(x):
    p=x[1][0][1]
    try:
        with rasterio.open('/vsicurl/'+B+p+'TCI.tif') as d: b=rasterio.warp.transform_bounds(d.crs,'EPSG:3857',*d.bounds)
        px=(bb[2]-bb[0])/W; i0=max(0,int((b[0]-bb[0])/px)); i1=min(W,int((b[2]-bb[0])/px)+1); j0=max(0,int((bb[3]-b[3])/px)); j1=min(H,int((bb[3]-b[1])/px)+1)
        if i1<=i0 or j1<=j0: return None
        w=(bb[0]+i0*px,bb[3]-j1*px,bb[0]+i1*px,bb[3]-j0*px); return j0,i0,oku(p,w,i1-i0,j1-j0)
    except Exception as e: return str(e)[:80]
import rasterio.warp
with cf.ThreadPoolExecutor(16) as ex:
    for r in ex.map(rd,S):
        if r is None: continue
        if isinstance(r,str): print(r); continue
        j,i,a=r; t=acc[:,j:j+a.shape[1],i:i+a.shape[2]]; m=(t.sum(0)==0)&(a.sum(0)>0); t[:,m]=a[:,m]
from PIL import Image; Image.fromarray(acc.transpose(1,2,0)).save('tr.png'); json.dump([lo0,lo1,la0,la1],open('tr.json','w')); print(acc.shape,(acc.sum(0)==0).mean())
