# Taslak ses + efekt miksi. Kullanim: python3 ses.py <satir klasoru> <ses adi> cikti.wav
# Kendi sesinle: her satiri <ad>00.wav ... <ad>11.wav (22050 Hz mono) olarak kaydet.
import sys,wave,numpy as np
d,v,out=sys.argv[1:];SR=44100;D=3.3;T1=5.0;END=T1+8*D;DUR=END+5.2
N=int(DUR*SR);m=np.zeros(N);rng=np.random.default_rng(3)
def put(x,t,g):
    i=int(t*SR);x=x[:N-i];m[i:i+len(x)]+=x*g
def load(i):
    w=wave.open(f'{d}/{v}{i:02}.wav');a=np.frombuffer(w.readframes(w.getnframes()),'int16')/32768;r=w.getframerate();return np.interp(np.arange(0,len(a),r/SR),np.arange(len(a)),a)
starts=[.12,2.45]+[T1+i*D+.12 for i in range(8)]+[END+.15,END+3.15]
def whoosh(n=.75):
    k=int(n*SR);x=rng.standard_normal(k);f=np.linspace(.02,.22,k//2);f=np.r_[f,f[::-1]];f=np.r_[f,[.02]*(k-len(f))];y=np.zeros(k);z=0.
    for i in range(k): z+=f[i]*(x[i]-z);y[i]=z
    return y*np.sin(np.linspace(0,np.pi,k))**2
def clink(f0):
    t=np.arange(int(1.1*SR))/SR;return sum(a*np.sin(2*np.pi*f0*r*t)*np.exp(-t*q) for r,a,q in[(1,1,6),(2.76,.5,10),(5.4,.25,18)])
# yumusak zemin
t=np.arange(N)/SR;pad=np.zeros(N)
for c,ch in enumerate([(110,164.8,220,261.6),(87.3,130.8,220,261.6),(130.8,196,246.9,329.6),(98,146.8,196,293.7)]*3):
    e=np.clip(np.minimum((t-c*4)/1.2,(c*4+4.8-t)/1.2),0,1)
    for f in ch: pad+=e*(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*1.003*t))
m+=pad*.011
for a in[2.2,END+1.2]+[T1+i*D+1.45 for i in range(8)]: put(whoosh(),a,.55)
put(clink(2100),.0,.10);put(clink(2350),END+1.85,.09)
for i in range(8): put(clink(1050*2**([0,2,4,5,7,9,11,12][i]/12)),T1+i*D+2.2,.045)
for i,s in enumerate(starts):
    x=load(i);lim=(starts+[DUR])[i+1]-s;print(i,round(s,2),round(len(x)/SR,2),'TASIYOR' if len(x)/SR>lim else 'ok');put(x,s,.8)
m=np.tanh(m*1.1)*.8
w=wave.open(out,'wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((m*32767).astype('int16').tobytes())
