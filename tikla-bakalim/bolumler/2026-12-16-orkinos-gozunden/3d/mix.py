import json, numpy as np, wave, subprocess
SR=48000
def rd(f):
    w=wave.open(f); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768; return a
def db(x): return 10**(x/20)
def rms(a): return np.sqrt(np.mean(a**2)+1e-12)
def norm(a,target_db): return a*db(target_db)/rms(a)
def lp(a,f):
    from scipy.signal import butter,sosfilt; s=butter(4,f,btype="low",fs=SR,output="sos"); return sosfilt(s,a,axis=0).astype(np.float32)
def hp(a,f):
    from scipy.signal import butter,sosfilt; s=butter(2,f,btype="high",fs=SR,output="sos"); return sosfilt(s,a,axis=0).astype(np.float32)
TL=json.load(open("../orkinos3d/timeline.json")); END=TL["END"]; N=int(END*SR)
S=TL["S"]; starts=[max(0,s["s"]-.09) for s in S]+[END]; ids=[s["id"].split("#")[0] for s in S]
vo=rd("vo.wav"); out=np.zeros((N,2),np.float32); vv=np.zeros((N,2),np.float32); vv[:min(N,len(vo))]=vo[:N]
def seg(i): return int(starts[i]*SR), int(starts[i+1]*SR)
def loopfill(src,n,off=0):
    src=src[off:]; r=np.tile(src,(n//len(src)+2,1)); return r[:n]
def place(buf,a,b,gain_db,fade=.4):
    n=b-a; x=buf[:n].copy(); f=int(fade*SR); 
    if f*2<n:
        ramp=np.linspace(0,1,f)[:,None]; x[:f]*=ramp; x[-f:]*=ramp[::-1]
    out[a:b]+=x*db(gain_db)
surface={"gozlemci","cekme","izmir","cta","cekmiyor","kis"}; mapset={"japon"}
uw=norm(lp(rd("med_uw.wav"),3000),-20); bub=norm(rd("bub_loop.wav"),-20); surf=norm(rd("surf_engine.wav"),-20)
eng=norm(lp(rd("engine.wav"),500),-20); rope=norm(lp(rd("rope.wav"),1800),-20)
# ortam yatağı sahneye göre
for i,nm in enumerate(ids):
    a,b=seg(i)
    if nm in mapset: continue
    if nm in surface: place(loopfill(surf,b-a,a % len(surf)),a,b,-27)
    else:
        place(loopfill(uw,b-a,a % len(uw)),a,b,-27); place(loopfill(bub,b-a,(a*3) % len(bub)),a,b,-36)
    if nm=="gemi": bu=norm(rd("boat_uw.wav"),-20); x=np.zeros((b-a,2),np.float32); L=min(len(bu),b-a); x[:L]=bu[:L]; place(x,a,b,-22,fade=.05)
    if nm in ("duvar","buz"): place(loopfill(rope,b-a,int(20*SR)),a,b,-27)
    if nm=="cekme": place(loopfill(norm(rd("engine.wav"),-20),b-a),a,b,-28)
# geçişlerde baloncuk/şıpırtı (stil değişimi)
toon={"hayal","acele","canli","garip","kayit","like","nereye","stereo","besi","kis","comment","comment2"}
bb=norm(rd("bub_loop.wav")[int(10*SR):int(12*SR)],-20); sp=norm(rd("splash.wav"),-20)
prev=None
for i,nm in enumerate(ids):
    sty="t" if nm in toon else ("s" if nm in surface else ("m" if nm in mapset else "c"))
    if prev is not None and sty!=prev:
        a=int(max(0,starts[i]-.15)*SR); x=(sp if sty=="s" else bb)[:int(1.6*SR)]; b=min(N,a+len(x)); out[a:b]+=x[:b-a]*db(-24)
    prev=sty
# müzik: sakin, konuşmanın altında, ducking
mu=rd("ebbs.wav"); mu=norm(hp(mu,60),-20); m=np.zeros((N,2),np.float32); m[:min(N,len(mu))]=mu[:N]
fi,fo=int(1.5*SR),int(2.5*SR); m[:fi]*=np.linspace(0,1,fi)[:,None]; m[-fo:]*=np.linspace(1,0,fo)[:,None]
env=np.abs(vv).mean(1); k=int(.05*SR); env=np.convolve(env,np.ones(k)/k,"same"); env=np.convolve((env>0.01).astype(np.float32),np.ones(int(.35*SR))/int(.35*SR),"same")
duck=db(-6*np.clip(env,0,1))[:,None]
mixed=vv*1.0+out+m*db(-17)*duck
pk=np.abs(mixed).max(); mixed=mixed/max(1,pk/0.98)
w=wave.open("mix_raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mixed*32767).astype(np.int16).tobytes()); w.close()
print("ok",END)
