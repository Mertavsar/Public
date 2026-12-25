# Konusma YOK: yalnizca ortam ve efektler. python3 ses.py cikti.wav
import json,wave,sys,numpy as np
from numpy.fft import rfft,irfft,rfftfreq
SR=44100;Z=json.load(open('zaman.json'));L=Z['lines'];A=lambda i:L[i]['a'];D=Z['dur'];N=int(D*SR);r=np.random.default_rng(3);q=np.arange(N)/SR;M=np.zeros((2,N))
def band(n,lo,hi,sl=0):
    f=rfftfreq(n,1/SR);X=rfft(r.standard_normal(n));g=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4);g*=np.maximum(f,20.)**-sl;y=irfft(X*g,n);return y/np.abs(y).max()
env=lambda *p:np.interp(q,[a for a,_ in p],[b for _,b in p])
def put(x,t,g,pan=0.):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:N-i];M[0,i:i+len(x)]+=x*g*(1-max(pan,0));M[1,i:i+len(x)]+=x*g*(1+min(pan,0))
RW=A(1)+.1
rain=env((0,1),(RW,1),(RW+.5,0),(A(6),0),(A(6)+1,1),(A(9)+2,.8),(A(9)+2.8,.22),(D-.35,.3),(D,1))
sea=env((0,1),(RW+.6,1),(RW+1.2,0),(A(4),0),(A(4)+1,1),(A(9)+2,.8),(A(9)+2.8,.1),(D-.35,.1),(D,1))
for c in(0,1):
    M[c]+=band(N,900,9000,.25)*rain*.42;M[c]+=band(N,90,700,.5)*sea*.4*(.55+.45*np.sin(2*np.pi*q/4.3+c*.5)**2)
def thud(f=70,d=.45):
    t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+f*.09*(1-np.exp(-t*30))))*np.exp(-t*11)+band(len(t),200,2500)*np.exp(-t*60)*.6
def clack():
    d=.13;t=np.arange(int(d*SR))/SR;f=r.uniform(420,1100);return (np.sin(2*np.pi*f*t)*.6+np.sin(2*np.pi*f*2.71*t)*.35)*np.exp(-t*r.uniform(38,70))+band(len(t),600,5000)*np.exp(-t*120)*.7
def whoosh(d,rev=False,lo=200,hi=2600):
    n=int(d*SR);y=band(n,lo,hi,.3)*np.sin(np.linspace(0,np.pi,n))**2;y*=np.linspace(.3,1,n)**1.5;return y[::-1] if rev else y
put(whoosh(2.0),RW-.1,.55)
for i in range(46): put(clack(),RW+1.0+r.uniform(0,.8),.10,r.uniform(-.6,.6))
put(thud(80),A(2)+.12,.55);put(thud(62,.6),A(2)+.26,.6)
for i in range(95): put(clack(),A(3)+.35+1.45*(i/95)+r.uniform(-.03,.05),.15,r.uniform(-.7,.7))
put(thud(66,.6),A(3)+.46,.5);put(thud(90,.4),A(3)+1.85,.35)
put(whoosh(1.9,lo=80,hi=1800),A(4)-.1,1.0);put(band(int(1.6*SR),300,6000,.3)*np.exp(-np.linspace(0,5,int(1.6*SR))),A(4)+1.0,.5)
put(whoosh(1.8,lo=120,hi=900),A(5),.5)
def bell(f,d=3):
    t=np.arange(int(d*SR))/SR;return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,a,k in[(1,1,1.6),(2.76,.35,3.5),(5.4,.15,7)])
put(bell(523.3),A(5)+1.0,.06);put(bell(784),A(5)+1.25,.045,.3)
n=int(3.6*SR);t=np.arange(n)/SR;th=band(n,28,190,.6)*np.exp(-t*1.2)*(1+.6*np.sin(t*21)*np.exp(-t));put(th,A(6)+.5,.95);put(band(int(.3*SR),800,8000)*np.exp(-np.linspace(0,12,int(.3*SR))),A(6)+.38,.4)
for k,x in enumerate((.1,.19,.33)): put(clack(),A(7)+x,.3)
n=int((D-A(7)-.35)*SR);t=np.arange(n)/SR;hum=(np.sin(2*np.pi*100*t)+.4*np.sin(2*np.pi*200*t))*.010;put(hum*np.minimum(1,t*3)*np.minimum(1,(t[-1]-t)*3),A(7)+.3,1)
# yazan kisi: tuslar kamera yaklastikca duyulur
x=A(7)+.8
while x<D-.1:
    k=np.interp(x,[A(7),A(9)+1,A(9)+3.4],[.03,.07,.26]);d=int(.035*SR);t=np.arange(d)/SR;put(band(d,1500,7000)*np.exp(-t*150)+np.sin(2*np.pi*r.uniform(180,260)*t)*np.exp(-t*110)*.6,x,k,.15);x+=r.choice([.09,.11,.13,.17,.32])
put(whoosh(1.3),A(9)+1.7,.35)
M=np.tanh(M*1.05);f=int(.004*SR);M[:,-f:]*=np.linspace(1,.6,f)
w=wave.open(sys.argv[1],'wb');w.setparams((2,2,SR,0,'NONE',''));w.writeframes((M.T/np.abs(M).max()*.9*32767).astype('int16').tobytes())
