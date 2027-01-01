"""python3 ses_temiz.py ham.mp3 cikis.wav [hiz=1.05]
Seslendirmeyi bozmadan hazirlar. Sesi ESNETMEZ (rubberband/atempo yanki ve metalik ses yapiyor): hiz yalnizca teyp gibi
yeniden orneklemeyle verilir, 1.06'yi gecme. Uzun sessizlikleri kisaltir, tek hafif filtre uygular. Karistirirken HAZIR=1 ver."""
import sys,subprocess,numpy as np
SR=48000;H=480;hiz=float(sys.argv[3]) if len(sys.argv)>3 else 1.05;assert 1<=hiz<=1.06
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').astype(float)
e=20*np.log10(np.sqrt((a[:len(a)//H*H].reshape(-1,H)**2).mean(1))+1e-9);v=e>-45
P=[];i=0
while i<len(v):
    if v[i]:
        j=i
        while j<len(v) and v[j:j+14].any():j+=1
        P.append([max(0,i-5),min(len(v),j+10)]);i=j      # kelime sonu kuyrugu kesilmesin
    i+=1
o=[];F=int(.03*SR)
for k,(i,j) in enumerate(P):
    if k and i<P[k-1][1]:i=P[k-1][1]
    x=a[i*H:j*H].copy();n=min(F,len(x)//3);x[:n//4]*=np.linspace(0,1,n//4);x[-n:]*=np.linspace(1,0,n)**1.5;o.append(x)
    if k+1<len(P):o.append(np.zeros(int(SR*np.clip((P[k+1][0]-j)*H/SR,0,.14))))
x=np.concatenate(o)
af=f'asetrate={round(SR*hiz)},aresample={SR}:resampler=soxr:precision=28,highpass=f=70,equalizer=f=3500:t=q:w=0.8:g=2,acompressor=threshold=-20dB:ratio=2:attack=12:release=160:makeup=1.3,volume={0.9/abs(x).max()*.8:.3f},alimiter=limit=0.89'
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',af.replace('resampler=soxr:precision=28','filter_size=64'),'-ar',str(SR),sys.argv[2]],input=x.astype('f4').tobytes(),check=True);print(len(P),'parca',round(len(x)/SR/hiz,2),'sn')
