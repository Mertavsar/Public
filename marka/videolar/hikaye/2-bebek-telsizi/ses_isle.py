"""python3 ses_isle.py ham.wav cikis.wav : ugultuyu siler, fisiltilari duyulur seviyeye getirir. Tempo ve ton degismez."""
import sys,json,os,subprocess,numpy as np
SR=48000;D=os.path.dirname(os.path.abspath(__file__));P=json.load(open(D+'/cumlecik.json'))
f=lambda i,af,o,**k:subprocess.run(['ffmpeg','-v','error','-y',*i,'-af',af,*o],check=True,capture_output='input' not in k,**k)
r=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-af','highpass=f=62:p=2,highpass=f=62:p=2,bandreject=f=100:t=h:w=7,bandreject=f=100:t=h:w=7','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
a=np.frombuffer(r,'f4').astype(float);g=np.zeros(len(a));L=[];t=np.arange(len(a))/SR
for s,b,w in P:x=a[int(s*SR):int(b*SR)];L.append(10*np.log10((x**2).mean()))
ort=np.median(L);xs=[];ys=[]
for (s,b,w),l in zip(P,L):k=np.clip((ort-l)*.65,-5,7);xs+=[s,b];ys+=[k,k]
a*=10**(np.interp(t,xs,ys)/20)
f(['-f','f32le','-ac','1','-ar',str(SR),'-i','-'],'equalizer=f=260:t=q:w=1:g=-1.5,equalizer=f=3000:t=q:w=1:g=2.5,highshelf=f=8500:g=1.5,deesser=i=0.3:m=0.5:f=0.5,acompressor=threshold=-24dB:ratio=2.6:attack=8:release=140:makeup=2,loudnorm=I=-16:TP=-2:LRA=7',['-ar',str(SR),'-c:a','pcm_s16le',sys.argv[2]],input=a.astype('f4').tobytes());print('seviyeler',np.round(L,1))
