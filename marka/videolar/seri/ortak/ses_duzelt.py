# KULLANMA: esnetme ve cift tiz ayari sesi yankili yapiyor (15-vapur, kullanici duydu). Yerine ses_temiz.py.
import subprocess,wave,numpy as np
SR=48000;H=480
f=wave.open('ham.wav');a=np.frombuffer(f.readframes(f.getnframes()),'int16').astype(float)/32768
e=20*np.log10(np.sqrt((a[:len(a)//H*H].reshape(-1,H)**2).mean(1))+1e-9);v=e>-42
P=[];i=0
while i<len(v):
    if v[i]:
        j=i
        while j<len(v) and v[j:j+12].any():j+=1
        P.append([max(0,i-3),min(len(v),j+5)]);i=j
    i+=1
import os
o=[];HIZ=float(os.environ.get('HIZ','1.17'))
for k,(i,j) in enumerate(P):
    x=a[i*H:j*H].copy();n=int(.012*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    r=np.sqrt((x**2).mean());x*=np.clip(.1/r,.8,1.35)      # cumleler ayni guclulukte
    o.append(x)
    if k+1<len(P):g=(P[k+1][0]-j)*H/SR;o.append(np.zeros(int(SR*(min(g,.17) if g<.3 else .21))))
x=np.concatenate(o)
af=(f'rubberband=tempo={HIZ}:pitch=1.03:formant=preserved:pitchq=quality:transients=mixed,highpass=f=80,'
 'equalizer=f=360:t=q:w=1.0:g=-4,equalizer=f=1800:t=q:w=1.0:g=3,equalizer=f=3600:t=q:w=0.9:g=6,highshelf=f=7000:g=6,'
 'aexciter=amount=1.6:drive=5:freq=6500:ceil=15000,deesser=i=0.35:m=0.5:f=0.5,'
 'acompressor=threshold=-22dB:ratio=3.5:attack=6:release=90:makeup=2.5,loudnorm=I=-16:TP=-2:LRA=6')
p=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',af,'-ar','48000','ses.wav'],input=x.astype('f4').tobytes());print(len(P))
