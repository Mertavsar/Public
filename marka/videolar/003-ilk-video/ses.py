# Seslendirme (Piper) + efekt miksi + zamanlama. Kullanim: python3 ses.py <piper model klasoru> <ses adi> <cikti klasoru>
import sys,json,wave,numpy as np
from piper import PiperVoice,SynthesisConfig
md,v,out=sys.argv[1:];SR=44100
L=[("Bu videoda kamera yok, mikrofon yok.","Bu videoda kamera yok, mikrofon yok."),
("Üç adımda yapay zekaya yaptırdım.","Üç adımda yapay zekaya yaptırdım."),
("Üçüncüyü atlayanın videosu yapay duruyor.","Üçüncüyü atlayanın videosu yapay duruyor."),
("Bir: metin. Yapay zekaya konunu söyle. Otuz saniyelik, konuşur gibi bir metin iste.","Bir: metin. Yapay zekaya konunu söyle. 30 saniyelik, konuşur gibi bir metin iste."),
("İki: ses. Metni Paypır'a ver. Ücretsiz, açık kaynak, Türkçe konuşuyor.","İki: ses. Metni Piper'a ver. Ücretsiz, açık kaynak, Türkçe konuşuyor."),
("Şu an duyduğun ses öyle yapıldı.","Şu an duyduğun ses öyle yapıldı."),
("Üç, en önemlisi: görüntü. Güzel bir video yap, deme.","Üç, en önemlisi: görüntü. “Güzel bir video yap” deme."),
("Her cümlede ekranda ne olacağını tek tek yaz.","Her cümlede ekranda ne olacağını tek tek yaz."),
("Ekran iki saniyede bir değişsin.","Ekran 2 saniyede bir değişsin."),
("Metin, ses, görüntü. Hepsi bu.","Metin, ses, görüntü. Hepsi bu."),
("Kaydet, ilk videonu yaparken aç.","Kaydet, ilk videonu yaparken aç."),
("Kamera yok, bahane de yok.","Kamera yok, bahane de yok.")]
o=PiperVoice.load(f'{md}/tr_TR-{v}-medium.onnx');rng=np.random.default_rng(5)
def tts(x):
    s=np.concatenate([c.audio_float_array for c in o.synthesize(x,SynthesisConfig(length_scale=.9))]);k=np.where(abs(s)>.02)[0];s=s[max(0,k[0]-300):k[-1]+1500]
    s=np.interp(np.arange(0,len(s),22050/SR),np.arange(len(s)),s);return s/abs(s).max()*.9
t=.08;T=[];clips=[]
for sp,show in L:
    a=tts(sp);T.append({"t":round(t,3),"d":round(len(a)/SR,3),"text":show});clips.append((t,a));t+=len(a)/SR+.16
DUR=t+1.3;N=int(DUR*SR);voice=np.zeros(N);fx=np.zeros(N)
for s,a in clips: voice[int(s*SR):int(s*SR)+len(a)]+=a
def whoosh(n=.5):
    k=int(n*SR);x=rng.standard_normal(k);f=np.r_[np.linspace(.02,.2,k//2),np.linspace(.2,.02,k-k//2)];y=np.zeros(k);z=0.
    for i in range(k): z+=f[i]*(x[i]-z);y[i]=z
    return y*np.sin(np.linspace(0,np.pi,k))**2
def blip(f0,d=.5):
    q=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f0*q)+.4*np.sin(2*np.pi*f0*2*q))*np.exp(-q*9)
def put(x,s,g):
    i=max(0,int(s*SR));x=x[:N-i];fx[i:i+len(x)]+=x*g
for i in[1,3,4,6,9,11]: put(whoosh(),T[i]["t"]-.3,.5)
for i,f in[(3,660),(4,740),(6,880),(9,990)]: put(blip(f),T[i]["t"],.12)
q=np.arange(N)/SR;pad=np.zeros(N)
for c,ch in enumerate([(110,165,220,277),(98,147,196,247),(123.5,185,247,311),(110,165,220,330)]*4):
    e=np.clip(np.minimum((q-c*4)/1.2,(c*4+4.8-q)/1.2),0,1)
    for f in ch: pad+=e*(np.sin(2*np.pi*f*q)+.4*np.sin(2*np.pi*f*1.004*q))
m=np.tanh((voice*.85+fx+pad*.010)*1.1)*.8
w=wave.open(f'{out}/ses.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((m*32767).astype('int16').tobytes())
env=[round(float(np.abs(voice[i:i+SR//30]).max()),3) for i in range(0,N,SR//30)]
json.dump({"dur":round(DUR,3),"lines":T,"env":env},open(f'{out}/zaman.json','w'),ensure_ascii=False)
print(round(DUR,2),[ (x["t"],x["d"]) for x in T])
