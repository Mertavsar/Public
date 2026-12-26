"""python3 miks.py ses.json muzik.mp3 cikis.wav [seslendirme.wav] [muzik_baslangic_sn]
Efektleri uretir, muzikle karistirir; seslendirme varsa muzigi onun altinda kisar."""
import sys,json,subprocess,numpy as np
SR=48000;J=json.load(open(sys.argv[1]));N=int((J['dur']+.02)*SR);rg=np.random.default_rng(4)
oku=lambda f,ss=0,af='anull':np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-af',af,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).astype(float)
def T(d):return np.arange(int(d*SR))/SR
def bant(x,a,b):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F*=1/(1+(a/np.maximum(f,1))**4)*1/(1+(f/b)**4);y=np.fft.irfft(F,len(x));return y/(abs(y).max()+1e-9)
gur=lambda d:rg.standard_normal(int(d*SR))
def ton(f0,f1,d,k):t=T(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*k)
def uret(a):
    if a=='pop':return ton(320,820,.11,26)*.5
    if a=='kap':return np.concatenate([ton(700,900,.05,20),ton(1050,1300,.1,25)])*.35
    if a=='tik':return bant(gur(.03),2500,9000)*np.exp(-T(.03)*170)*.3
    if a=='kalem':return bant(gur(.07),1800,6500)*np.sin(np.pi*T(.07)/.07)*.13
    if a=='kagit':t=T(.26);return bant(gur(.26),900,8000)*np.sin(np.pi*t/.26)**.6*(.6+.4*np.sin(t*190))*.3
    if a=='damga':t=T(.32);return ton(170,55,.32,15)*.85+bant(gur(.32),300,3000)*np.exp(-t*50)*.4
    if a=='gum':t=T(.9);return ton(120,34,.9,5)*.9+bant(gur(.9),60,1400)*np.exp(-t*7)*.55
    if a=='delik':t=T(.14);return ton(420,130,.14,22)*.6+bant(gur(.14),800,5000)*np.exp(-t*60)*.3
    if a=='islik':t=T(.3);return ton(1700,600,.3,1)*.12*np.sin(np.pi*t/.3)
    if a=='su':t=T(.6);return bant(gur(.6),350,3200)*np.exp(-t*6)*np.minimum(1,t*40)*.4
    if a=='vu':t=T(.34);return bant(gur(.34),300,4200)*np.sin(np.pi*t/.34)**2*.34
    if a=='tara':t=T(1.1);return (ton(300,1400,1.1,.2)*.08+bant(gur(1.1),2000,9000)*.07)*np.sin(np.pi*t/1.1)
    if a=='pir':
        o=np.zeros(int(.9*SR))
        for i,f in enumerate((1047,1319,1568,2093)):x=ton(f,f,.6,8)*.2;j=int(i*.06*SR);o[j:j+len(x)]+=x
        return o
    if a=='motor':t=T(.6);return bant(np.sign(np.sin(2*np.pi*38*t))+gur(.6)*.4,40,500)*np.sin(np.pi*t/.6)*.3
    if a=='kalp':
        o=np.zeros(int(.45*SR))
        for j,g in((0,1),(.2,.7)):x=ton(85,45,.2,16)*g;k=int(j*SR);o[k:k+len(x)]+=x
        return o*.9
    raise SystemExit('efekt yok: '+a)
C={};fx=np.zeros(N+SR*2)
for t,a,g in J['sfx']:
    x=C.setdefault(a,uret(a));i=max(0,int(t*SR));x=x[:max(0,len(fx)-i)];fx[i:i+len(x)]+=x*g*rg.uniform(.88,1.05)
fx=np.repeat(fx[:N,None],2,1)*.55
m=oku(sys.argv[2],float(sys.argv[5]) if len(sys.argv)>5 else 0)
while len(m)<N:m=np.concatenate([m,m])
m=m[:N]/np.sqrt((m[:N]**2).mean());so=int(1.2*SR);m[-so:]*=np.linspace(1,0,so)[:,None]**1.5
if len(sys.argv)>4 and sys.argv[4]!='-':
    import os;v=oku(sys.argv[4],0,'anull' if os.environ.get('HAZIR') else 'highpass=f=75,equalizer=f=220:t=q:w=1.1:g=-2,equalizer=f=3200:t=q:w=1.2:g=2.5,equalizer=f=9500:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2')
    v=np.concatenate([v,np.zeros((max(0,N-len(v)),2))])[:N];e=np.abs(v).max(1);ak=np.sqrt((v[e>np.percentile(e,60)]**2).mean());v*=.17/ak
    h=480;z=np.pad(e,(0,-len(e)%h)).reshape(-1,h).max(1);z=(z>z.max()*.05).astype(float);z=np.convolve(z,np.ones(25)/25,'same');z=np.repeat(np.minimum(1,z*1.6),h)[:N]
    o=v+m*(.055*(1-.6*z))[:,None]+fx*.6
else:o=m*.09+fx
g=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',sys.argv[3]],stdin=subprocess.PIPE);g.communicate(o.astype('f4').tobytes());print(sys.argv[3],round(N/SR,2))
