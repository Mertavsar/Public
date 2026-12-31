# parcalar oldugu gibi kalir, yalnizca duraklarin sessiz ortasi kisalir
import subprocess,wave,numpy as np
SR=48000;H=480;w=wave.open('ham.wav');a=np.frombuffer(w.readframes(w.getnframes()),'int16').astype(float)/32768
e=20*np.log10(np.sqrt((a[:len(a)//H*H].reshape(-1,H)**2).mean(1))+1e-9);q=e<-44;o=[];i=0;son=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        if j-i>26 and j<len(q)-3 and i>0:
            m=i+13;o.append(a[son*H:m*H].copy());son=j-10
        i=j
    i+=1
o.append(a[son*H:].copy());n=240
for x in o:x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
x=np.concatenate(o);print(len(a)/SR,len(x)/SR,len(o))
af='rubberband=tempo=1.07:formant=preserved:pitchq=quality,highpass=f=75,equalizer=f=260:t=q:w=1:g=-1.5,equalizer=f=3400:t=q:w=1:g=2,highshelf=f=8500:g=2,acompressor=threshold=-20dB:ratio=2.6:attack=8:release=110:makeup=2,loudnorm=I=-16:TP=-2:LRA=7'
subprocess.run(['ffmpeg','-v','error','-y','-f','f64le','-ac','1','-ar',str(SR),'-i','-','-af',af,'-ar','48000','ses.wav'],input=x.tobytes(),check=True)
