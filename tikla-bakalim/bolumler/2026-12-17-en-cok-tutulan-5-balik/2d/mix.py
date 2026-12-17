import json, numpy as np, wave
from scipy.signal import butter,sosfilt
SR=48000; X="../orksfx/"
def rd(f):
    w=wave.open(f); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).astype(np.float32)/32768
    return a if a.shape[1]==2 else np.repeat(a,2,1)
db=lambda x:10**(x/20); rms=lambda a:np.sqrt(np.mean(a**2)+1e-12); norm=lambda a,t:a*db(t)/rms(a)
def lp(a,f): return sosfilt(butter(4,f,btype="low",fs=SR,output="sos"),a,axis=0).astype(np.float32)
def hp(a,f): return sosfilt(butter(2,f,btype="high",fs=SR,output="sos"),a,axis=0).astype(np.float32)
TL=json.load(open("timeline.json")); END=TL["END"]; N=int(END*SR); out=np.zeros((N,2),np.float32)
vo=rd("vo.wav"); vv=np.zeros((N,2),np.float32); vv[:min(N,len(vo))]=vo[:N]
def loopfill(src,n,off=0): src=src[off%len(src):]; return np.tile(src,(n//len(src)+2,1))[:n]
def place(buf,a,b,g,fade=.35):
    n=b-a; x=buf[:n].copy(); f=int(fade*SR)
    if f*2<n: r=np.linspace(0,1,f)[:,None]; x[:f]*=r; x[-f:]*=r[::-1]
    out[a:b]+=x*db(g)
uw=norm(lp(rd(X+"med_uw.wav"),3000),-20); bub=norm(rd(X+"bub_loop.wav"),-20); surf=norm(rd(X+"surf_engine.wav"),-20); sp=norm(rd(X+"splash.wav"),-20); bb=norm(rd(X+"bub_loop.wav")[10*SR:12*SR],-20); rope=norm(lp(rd(X+"rope.wav"),1800),-20)
surface={"sardalya","fabrika","hamsi"}
for s in TL["sc"]:
    a,b=int(s["s"]*SR),min(N,int(s["e"]*SR))
    if s["id"]=="chart": continue
    if s["id"] in surface:
        place(loopfill(surf,b-a,a),a,b,-29); place(loopfill(uw,b-a,a),a,b,-32)
        if s["id"]!="fabrika": place(loopfill(rope,b-a,20*SR),a,b,-30)
    else: place(loopfill(uw,b-a,a),a,b,-27); place(loopfill(bub,b-a,a*3),a,b,-36)
    if s["s"]>0:
        x=(sp if s["id"] in surface else bb)[:int(1.4*SR)]; a2=max(0,a-int(.12*SR)); b2=min(N,a2+len(x)); out[a2:b2]+=x[:b2-a2]*db(-25)
mu=norm(hp(rd(X+"ebbs.wav"),60),-20); m=loopfill(mu,N); fi,fo=int(1.2*SR),int(2.2*SR); m[:fi]*=np.linspace(0,1,fi)[:,None]; m[-fo:]*=np.linspace(1,0,fo)[:,None]
env=np.abs(vv).mean(1); k=int(.05*SR); env=np.convolve(env,np.ones(k)/k,"same"); k2=int(.35*SR); env=np.convolve((env>0.01).astype(np.float32),np.ones(k2)/k2,"same")
mixed=vv+out+m*db(-16)*db(-6*np.clip(env,0,1))[:,None]; mixed/=max(1,np.abs(mixed).max()/0.98)
w=wave.open("mix_raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mixed*32767).astype(np.int16).tobytes()); w.close(); print("ok",END)
