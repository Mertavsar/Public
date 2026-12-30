import re,json,math,sys,os,numpy as np,urllib.request,concurrent.futures as cf
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_HTTP_MAX_RETRY='4',GDAL_HTTP_RETRY_DELAY='1',CURL_CA_BUNDLE='/root/.ccr/ca-bundle.crt')
import rasterio; from rasterio.vrt import WarpedVRT; from rasterio.transform import from_bounds; from rasterio.enums import Resampling as R
B='https://sentinel-cogs.s3.us-west-2.amazonaws.com/'
def get(u):
    for i in range(4):
        try: return urllib.request.urlopen(u,timeout=25).read().decode()
        except Exception as e: er=e
    return ''
def kar(z,b,sq,ay):   # (bulut, dolu, id) listesi
    s=get(f'{B}?list-type=2&prefix=sentinel-s2-l2a-cogs/{z}/{b}/{sq}/{ay}/&delimiter=/'); L=[]
    for p in re.findall(r'<Prefix>(sentinel-s2-l2a-cogs/[^<]+_L2A/)</Prefix>',s):
        n=p.rstrip('/').split('/')[-1]; j=get(B+p+n+'.json')
        try: d=json.loads(j)['properties']; L.append((d.get('eo:cloud_cover',99)+ .6*d.get('s2:nodata_pixel_percentage',d.get('sentinel:data_coverage') and 100-d['sentinel:data_coverage'] or 0),p))
        except Exception: pass
    return sorted(L)
mx=lambda lo:lo*20037508.34/180; my=lambda la:math.log(math.tan(math.pi/4+math.radians(la)/2))*6378137
def oku(p,bb,W,H,res=R.average):
    with rasterio.open('/vsicurl/'+B+p+'TCI.tif') as d:
        with WarpedVRT(d,crs='EPSG:3857',transform=from_bounds(*bb,W,H),width=W,height=H,resampling=R.bilinear,nodata=0) as v: return v.read()
