"""python3 ses.py ses.json muzik.mp3 cikis.wav [seslendirme.wav|-] [muzik_bas] [yagmur_sonu] [kapi_ani]
Korku ses tasarimi: yagmur, ugultu, titresim, gicirti, kalp, vurus. Hepsi hesapla uretilir."""
import sys,json,subprocess,numpy as np
A=sys.argv;SR=48000;J=json.load(open(A[1]));N=int((J['dur']+.02)*SR);rg=np.random.default_rng(4)
oku=lambda f,ss=0:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).astype(float)
T=lambda d:np.arange(int(d*SR))/SR;gur=lambda d:rg.standard_normal(int(d*SR))
def bant(x,a,b):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F*=1/(1+(a/np.maximum(f,1))**4)/(1+(f/b)**4);y=np.fft.irfft(F,len(x));return y/(abs(y).max()+1e-9)
def ton(f0,f1,d,k):t=T(d);return np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(t/d))/SR)*np.exp(-t*k)
def yanki(x,d=1.6,g=.35):
    ir=gur(d)*np.exp(-T(d)*5);n=len(x)+len(ir);y=np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(bant(ir,150,3500),n),n);y/=abs(y).max()+1e-9;y*=g;y[:len(x)]+=x;return y
def uret(a):
    if a=='vurus':t=T(1.8);return yanki(ton(75,30,1.8,2.6)*.95+bant(gur(1.8),40,320)*np.exp(-t*7)*.5,2.,.25)
    if a=='titre':t=T(.75);g=((t%.42)<.28)*1.;g=np.convolve(g,np.ones(500)/500,'same');return (np.tanh(3*np.sin(2*np.pi*158*t))*.5+bant(gur(.75),250,1500)*.25)*g*.5
    if a=='tik':return yanki(ton(1900,1500,.05,70)*.3,.3,.08)
    if a=='kalp':
        o=np.zeros(int(.6*SR))
        for j,g in((0,1),(.23,.7)):x=(ton(70,40,.3,13)+bant(gur(.3),30,140)*np.exp(-T(.3)*20)*.4)*g;k=int(j*SR);o[k:k+len(x)]+=x
        return o
    if a=='adim':t=T(.2);return yanki(bant(gur(.2),90,900)*np.exp(-t*38)*.7+ton(110,60,.2,30)*.5,1.2,.22)
    if a=='anahtar':t=T(.06);return yanki(bant(gur(.06),900,7000)*np.exp(-t*120)*.9,1.,.12)
    if a=='gicir':
        d=1.9;t=T(d);f=210+90*np.sin(2*np.pi*.55*t+.4)+60*np.sin(2*np.pi*1.7*t)+25*np.cumsum(gur(d))/SR**.5;p=np.cumsum(f)/SR;s=2*(p%1)-1
        v=np.abs(np.sin(2*np.pi*1.1*t))**.6*np.sin(np.pi*np.minimum(1,t/d))**.5*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(6*t)));return yanki(bant(s*v,500,2800)*.55,1.8,.3)
    if a=='ugul':t=T(6.);return (np.sin(2*np.pi*41*t)+.7*np.sin(2*np.pi*43.6*t)+bant(gur(6.),40,190)*.7)*np.minimum(1,t/2.5)*np.minimum(1,(6-t)/.4)*.3
    raise SystemExit('efekt yok: '+a)
C={};fx=np.zeros(N+SR*4)
for t,a,g in J['sfx']:
    x=C.setdefault(a,uret(a));i=max(0,int(t*SR));x=x[:max(0,len(fx)-i)];fx[i:i+len(x)]+=x*g*rg.uniform(.92,1.04)
fx=np.repeat(fx[:N,None],2,1)*.5
ys=float(A[6]) if len(A)>6 else 0;tt=np.arange(N)/SR
yg=np.stack([bant(gur(N/SR+.01)[:N],500,7500)+.6*bant(gur(N/SR+.01)[:N],120,700) for _ in(0,1)],1);yg/=np.sqrt((yg**2).mean())
yz=np.where(tt<ys,1.,.16)*np.minimum(1,tt/.15+.4);yz=np.convolve(np.pad(yz,2400,'edge'),np.ones(4801)/4801,'valid')[:N];yg=yg*yz[:,None]*.022
m=oku(A[2],float(A[5]) if len(A)>5 else 0)
while len(m)<N:m=np.concatenate([m,m])
m=m[:N]/np.sqrt((m[:N]**2).mean());so=int(.12*SR);son=np.ones(N);son[-so:]=np.linspace(1,0,so)
if len(A)>4 and A[4]!='-':
    v=oku(A[4]);v=np.concatenate([v,np.zeros((max(0,N-len(v)),2))])[:N];e=np.abs(v).max(1);v*=.17/np.sqrt((v[e>np.percentile(e,60)]**2).mean())
    h=480;z=np.pad(e,(0,-len(e)%h)).reshape(-1,h).max(1);z=(z>z.max()*.05).astype(float);z=np.convolve(z,np.ones(25)/25,'same');z=np.repeat(np.minimum(1,z*1.6),h)[:N]
    k=(1-.5*z)[:,None];o=v+m*.05*k+yg*k+fx*.55*(1-.25*z)[:,None]
else:o=m*.07+yg*1.5+fx*.8
o*=son[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',A[3]],input=o.astype('f4').tobytes());print(A[3],round(N/SR,2))
