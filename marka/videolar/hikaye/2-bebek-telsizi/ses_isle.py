"""python3 ses_isle.py ham.wav cikis.wav : ugultuyu siler, fisiltilari duyulur seviyeye getirir. Tempo ve ton degismez."""
import sys,json,os,subprocess,numpy as np
SR=48000;D=os.path.dirname(os.path.abspath(__file__));P=json.load(open(D+'/cumlecik.json'))
f=lambda i,af,o,**k:subprocess.run(['ffmpeg','-v','error','-y',*i,'-af',af,*o],check=True,stdout=subprocess.PIPE,**k)
r=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-af','highpass=f=62:p=2','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
a=np.frombuffer(r,'f4').astype(float);g=np.zeros(len(a));L=[];t=np.arange(len(a))/SR
for s,b,w in P:x=a[int(s*SR):int(b*SR)];L.append(10*np.log10((x**2).mean()))
ort=np.median(L);xs=[];ys=[]
for (s,b,w),l in zip(P,L):k=np.clip((ort-l)*.65,-5,7);xs+=[s,b];ys+=[k,k]
a*=10**(np.interp(t,xs,ys)/20)
# kadinin fisiltilari: tini incelir, telsiz hoparlorunden gelir, arkasinda hafif yanki kalir. Zamanlama ayni.
for s,b in((P[0][0],P[1][1]),*[(p[0],p[1]) for p in P if p[2] in('Uyumamış.','Uyu.')]):
    i,j=int((s-.04)*SR),int((b+.55)*SR);x=a[i:j].copy()
    y=np.frombuffer(f(['-f','f32le','-ac','1','-ar',str(SR),'-i','-'],'asetrate=%d,aresample=%d,atempo=%.5f,highpass=f=380:p=2,lowpass=f=4600:p=2,equalizer=f=2300:t=q:w=1:g=4,aecho=0.9:0.7:70|140|230:0.35|0.22|0.13'%(SR*1.2,SR,1/1.2),['-f','f32le','-'],input=x.astype('f4').tobytes()).stdout,'f4').astype(float)
    y=np.resize(np.pad(y,(0,max(0,len(x)-len(y)))),len(x));y*=np.sqrt((x**2).mean()/(y**2).mean())*1.25;n=int(.02*SR);k=np.ones(len(x));k[:n]=np.linspace(0,1,n);k[-n:]=np.linspace(1,0,n);a[i:j]=y*k
f(['-f','f32le','-ac','1','-ar',str(SR),'-i','-'],'equalizer=f=260:t=q:w=1:g=-1.5,equalizer=f=3000:t=q:w=1:g=2.5,highshelf=f=8500:g=1.5,deesser=i=0.3:m=0.5:f=0.5,acompressor=threshold=-24dB:ratio=2.6:attack=8:release=140:makeup=2,loudnorm=I=-16:TP=-2:LRA=7',['-ar',str(SR),'-c:a','pcm_s16le',sys.argv[2]],input=a.astype('f4').tobytes());print('seviyeler',np.round(L,1))
