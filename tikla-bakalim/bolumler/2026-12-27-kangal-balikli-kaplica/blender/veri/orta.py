from sat import *; from PIL import Image; import rasterio.warp; from pyproj import Transformer; from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as edt
LA,LO=39.31145668,37.47110367; cx,cy=mx(LO),my(LA); k=1/math.cos(math.radians(LA)); D=sys.argv[1]; S=json.load(open('sec.json')); W=1
def tek(p,r,n): r*=k; return oku(p,(cx-r,cy-r,cx+r,cy+r),n,n)
which=sys.argv[2]
if which=='yakin':
    a=tek(S['yaz'][0][1],13000,2600); Image.fromarray(a.transpose(1,2,0)).save(f'{D}/tex/s2.jpg',quality=94)
    a=tek(S['yaz'][0][1],1600,1280); Image.fromarray(a.transpose(1,2,0)).save(f'{D}/tex/s3.png'); Image.fromarray(a.transpose(1,2,0)).crop((320,320,960,960)).resize((900,900)).save('s3k.png')
    a=tek(S['kis'][1][1],1600,1280); Image.fromarray(a.transpose(1,2,0)).save('s3kis.png')
else:   # 130 km yarıçap: komşu karolar
    r=130000*k; n=2600; acc=np.zeros((3,n,n),np.uint8); px=2*r/n; T=[('37','S',c+q) for c in 'BCDE' for q in 'BCD']+[('37','T',c+q) for c in 'BCDE' for q in 'EF']
    with cf.ThreadPoolExecutor(20) as ex: L=[x[0] for x in ex.map(lambda t:kar(*t,'2023/8')[:1]+[(999,'')],T) if x[0][1]]
    L.sort(); print(len(L))
    def rd(x):
        p=x[1]
        with rasterio.open('/vsicurl/'+B+p+'TCI.tif') as d: b=rasterio.warp.transform_bounds(d.crs,'EPSG:3857',*d.bounds)
        i0=max(0,int((b[0]-cx+r)/px)); i1=min(n,int((b[2]-cx+r)/px)+1); j0=max(0,int((cy+r-b[3])/px)); j1=min(n,int((cy+r-b[1])/px)+1)
        if i1<=i0 or j1<=j0: return None
        return j0,i0,oku(p,(cx-r+i0*px,cy+r-j1*px,cx-r+i1*px,cy+r-j0*px),i1-i0,j1-j0)
    with cf.ThreadPoolExecutor(16) as ex:
        for q in ex.map(rd,L):
            if q: j,i,a=q; t=acc[:,j:j+a.shape[1],i:i+a.shape[2]]; m=(t.sum(0)==0)&(a.sum(0)>0); t[:,m]=a[:,m]
    print('bos',(acc.sum(0)==0).mean()); m=acc.sum(0)==0; ix=edt(m,return_distances=False,return_indices=True); acc=acc[:,ix[0],ix[1]]; Image.fromarray(acc.transpose(1,2,0)).save(f'{D}/tex/s1.jpg',quality=93); Image.fromarray(acc.transpose(1,2,0)).resize((900,900)).save('s1k.png')
