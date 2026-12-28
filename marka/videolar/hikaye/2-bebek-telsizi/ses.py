"""python3 ses.py ses.json muzik.mp3 cikis.wav [seslendirme.wav|-] [muzik_bas]
Telsiz ses tasarimi: parazit, muzik kutusu ninnisi, servo, nefes, telefon, kalp, vurus. Hepsi hesapla uretilir."""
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
    if a=='parazit':t=T(.45);return bant(gur(.45),900,6000)*np.exp(-t*7)*(.6+.4*np.sign(np.sin(2*np.pi*37*t)))*.55
    if a=='nefes':
        d=2.4;t=T(d);e=np.exp(-((t-.55)/.30)**2)+.8*np.exp(-((t-1.6)/.42)**2);return yanki(bant(gur(d),500,2600)*e*.5,1.,.15)
    if a=='servo':t=T(.6);return bant((2*((t*(330+22*np.sin(2*np.pi*3*t)))%1)-1)+.6*gur(.6),350,3000)*np.minimum(1,t/.05)*np.minimum(1,(.6-t)/.06)*.42
    if a=='cal':
        d=2.2;t=T(d);return bant(np.sin(2*np.pi*425*t)*((t>.1)&(t<1.5)),300,3000)*.22
    if a=='hat':
        d=1.6;t=T(d);return bant(np.sin(2*np.pi*425*t)*((t%.5)<.25),300,3000)*.3
    if a=='ciglik':
        d=1.5;t=T(d);return yanki(sum(np.sin(2*np.pi*np.cumsum(f*(1+.05*t/d)+9*np.sin(2*np.pi*(6+i)*t))/SR) for i,f in enumerate((1245,1319,1397,1480,1865)))/5*np.exp(-t*2.2)*np.minimum(1,t/.02)*.6,1.8,.3)
    if a=='ninnison':return np.zeros(10)
    if a=='ninni':   # muzik kutusu, kucuk telsiz hoparlorunden
        v=.46;nota=[(76,1),(72,1),(69,2),(76,1),(72,1),(69,2),(74,1),(72,1),(71,1),(69,1),(68,3),(None,1),(76,1),(72,1),(69,2),(77,1),(76,1),(72,2),(74,1),(71,1),(68,1),(71,1),(69,3),(None,1)]
        N0=int(40*SR);o=np.zeros(N0+SR*3);p=0.;k=0
        while p<38:
            m,u=nota[k%len(nota)];L=u*v*(1+.03*np.sin(k*1.7));k+=1
            if m:
                q=T(1.6);f=440*2**((m-69)/12)*(1+.004*np.sin(k*2.1));x=(np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*f*3.01*q)*np.exp(-q*7)+.15*np.sin(2*np.pi*f*5.4*q)*np.exp(-q*14))*np.exp(-q*3.2);i=int(p*SR);o[i:i+len(x)]+=x
            p+=L
        o=bant(o[:N0],500,3400);return np.tanh(o*1.6)*.42+bant(gur(40),1200,5000)[:N0]*.02
    raise SystemExit('efekt yok: '+a)
C={};fx=np.zeros(N+SR*4)
NS=[t for t,a,g in J['sfx'] if a=='ninnison']
for t,a,g in J['sfx']:
    x=C.setdefault(a,uret(a));i=max(0,int(t*SR));x=x[:max(0,len(fx)-i)];x=x[:int((NS[0]-t)*SR)] if a=='ninni' and NS else x;fx[i:i+len(x)]+=x*g*rg.uniform(.92,1.04)
fx=np.repeat(fx[:N,None],2,1)*.5
tt=np.arange(N)/SR
yg=np.stack([bant(gur(N/SR+.01)[:N],40,260)+.12*bant(gur(N/SR+.01)[:N],1500,6000) for _ in(0,1)],1);yg/=np.sqrt((yg**2).mean());yg*=.012   # gece ugultusu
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
