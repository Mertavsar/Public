# kareleri birlestirir: agiz (acik x sekil), goz kirpma, kas, derinlikten hafif bas donusu
import numpy as np,json,sys,subprocess
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates
W,H=1080,720;ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def oku(a):
    x=np.asarray(Image.open('k/%s.png'%a).convert('RGBA'),'f4')/255;x=x.copy();x[...,:3]*=x[...,3:];return x
T=oku('temel');yy,xx=np.mgrid[0:H,0:W].astype('f4')
def mas(x0,x1,y0,y1,f):return (ss(x0*W,x0*W+f,xx)*(1-ss(x1*W-f,x1*W,xx))*ss((1-y1)*H,(1-y1)*H+f,yy)*(1-ss((1-y0)*H-f,(1-y0)*H,yy)))[...,None]
MA=mas(.32,.68,.20,.58,38);MG=mas(.33,.67,.44,.68,26)
A=np.array([[oku('a%d%s'%(j,s)) for s in 'gny'] for j in range(5)]);MB=oku('mbp');K=[T]+[oku('k%d'%i) for i in range(3)];KS=oku('kas');US=oku('ust');JV=np.array([0,.06,.13,.21,.30])
D=np.asarray(Image.open('k/derin.png').convert('I;16') if Image.open('k/derin.png').mode.startswith('I') else Image.open('k/derin.png').getchannel(0),'f4');D=D/D.max()
if D.max()>0:pass
al=T[...,3];zc=np.where(al>.5,D,np.nan);med=np.nanmedian(zc[200:520,400:700]);dz=np.where(al>.5,D-med,0.);w_=gaussian_filter((al>.5).astype('f4'),14)+1e-3;dz=gaussian_filter(dz,14)/w_;dz=np.clip(dz/ (np.abs(dz[100:560,330:750]).max()+1e-6),-1,1)
def kur(agz,t,Zz,bak=None):pass
Zj=json.load(open(sys.argv[1]));ag=np.array(json.load(open(sys.argv[2])));N=int(sys.argv[3]);P0=int(sys.argv[4]);P1=int(sys.argv[5]);cik=sys.argv[6]
UN={'a':(1,-.1),'e':(.7,-.75),'ı':(.45,-.25),'i':(.4,-1),'o':(.75,.8),'ö':(.65,.9),'u':(.42,1),'ü':(.4,1)};HE=[];KA=[]
for l in Zj['satir']:
    for w in l:
        s=w['w'].replace('İ','i').replace('I','ı').lower();h=[c for c in s if c.isalpha()];n=len(h)
        for i,c in enumerate(h):
            tt=w['t']+w['d']*(i+.5)/n
            if c in UN:HE.append((tt,*UN[c]))
            elif c in 'mbp':KA.append(tt)
HE=np.array(HE);KA=np.array(KA);S=[l[0]['t'] for l in Zj['satir']]
def ic(L,t,h=.2):return max([0]+[float(min(ss(a-h,a+.05,t),1-ss(b-h,b,t))) for a,b in L])
soru=[(S[0]+1.3,S[1]),(S[6],S[6]+.9),(S[14],S[14]+1.6)];sas=[(S[2],S[3]),(S[5],S[6]),(S[13]-.1,S[14]),(S[15],S[16]),(S[17],Zj['dur']-.8)];yuk=[(S[k]+.1,S[k]+.8) for k in(3,7,10,13)]
KP=[1.35,3.9,6.05,9.3,12.05,15.6,18.7,21.9,25,28.3,31.2,33.15,36.1,38.7]
def durum(t):
    i=(t+.02)*30;j=int(i);e=(ag[j] if j<len(ag) else 0)*(1-i+j)+(ag[j+1] if j+1<len(ag) else 0)*(i-j)
    g=np.exp(-((HE[:,0]-t)/.07)**2);G=g.sum()
    o,sh=((g*HE[:,1]).sum()/G,(g*HE[:,2]).sum()/G) if G>.02 else (.35,0);op=o*min(1,e*1.3);sh*=min(1,e*2.2);kp=float(np.exp(-((KA-t)/.038)**2).max())if len(KA) else 0;return op,sh,kp*(e>.03),e
def cerceve(n):
    t=n/30;op=sh=kp=e=0
    for d_,w_ in((-.022,.25),(0,.5),(.022,.25)):a=durum(t+d_);op+=a[0]*w_;sh+=a[1]*w_;kp+=a[2]*w_;e+=a[3]*w_
    op*=1-ss(.1,.7,kp);sh*=1-ss(.1,.7,kp);kp=ss(.55,.9,kp)
    v=np.interp(op*.29,JV,range(5));j=min(3,int(v));f=v-j;s=np.clip(sh,-1,1)+1;q=min(1,int(s));r=ss(.2,.8,s-q)
    M_=(1-f)*((1-r)*A[j,q]+r*A[j,q+1])+f*((1-r)*A[j+1,q]+r*A[j+1,q+1]);M_=M_*(1-kp*.85)+MB*kp*.85
    b=max(0,max(1-abs(t-z-.07)/.085 for z in KP));u=ic(yuk,t);k_=max(ic(soru,t),.7*ic(sas,t),.25*e);y=T*(1-u)+US*u;y=y+(KS-T)*k_*(1-u*.5);v=min(2.999,b*3.2);j=int(v)
    if b>0:y=y+((K[j]*(1-v+j)+K[j+1]*(v-j))-T)*1.0*(1-.0)
    I=T+(M_-T)*MA;I=I+(np.clip(y,0,1)-T)*MG
    # hafif donus: derinlik kaymasi + boyundan yukari egilme
    yw=6.5*np.sin(t*.9)+3.5*np.sin(t*2.1+1)+5*ic(soru,t)-4*ic(sas,t);pt=3.2*np.sin(t*1.3+.5)-5.5*u+3*e*np.sin(t*5.1);rl=np.radians(1.1*np.sin(t*.7+.3)+1.8*ic(soru,t)-1.4*ic(sas,t));bs=1-ss(500,690,yy);nf=1.6*np.sin(t*2)
    cx,cy=545,600;X=xx-cx;Y=yy-cy;sx=X*np.cos(rl)+Y*np.sin(rl);sy=-X*np.sin(rl)+Y*np.cos(rl)
    U=xx+((sx-X)+yw*dz)*bs;V=yy+((sy-Y)+pt*dz)*bs+nf*ss(720,560,yy)*0+nf*.6
    return np.stack([map_coordinates(I[...,c],[V,U],order=1,mode='nearest') for c in range(4)],-1)
if cik!='-':
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','%dx%d'%(W,H),'-r','30','-i','-','-c:v','ffv1','-pix_fmt','bgra',cik],stdin=subprocess.PIPE)
    for n in range(P0,P1):
        x=cerceve(n);a=x[...,3:];x[...,:3]=np.where(a>1e-3,x[...,:3]/np.maximum(a,1e-3),0);p.stdin.write((np.clip(x,0,1)*255+.5).astype('u1').tobytes())
    p.stdin.close();p.wait()
