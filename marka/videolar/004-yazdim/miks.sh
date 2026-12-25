#!/bin/bash
# bash miks.sh <gecici klasor> : ses iyilestirme + muzik + ortam -> ses-son.wav
set -e; O=$1; python3 ses.py $O/ortam.wav
ffmpeg -v error -y -i kaynak/ses-ham.mp3 -af "highpass=f=75,equalizer=f=260:t=q:w=1.1:g=-2.5,equalizer=f=3200:t=q:w=1:g=2.2,treble=g=2:f=9500,acompressor=threshold=-24dB:ratio=3:attack=8:release=120:makeup=2,deesser=i=0.35,aresample=44100" -ac 1 $O/v.wav
python3 - $O <<'P'
import json,sys,wave,numpy as np
from numpy.fft import rfft,irfft,rfftfreq
O=sys.argv[1];Z=json.load(open('zaman.json'));SR=44100;N=int(Z['dur']*SR);A=[l['a'] for l in Z['lines']]
def rd(p):
    w=wave.open(p);a=np.frombuffer(w.readframes(w.getnframes()),'int16').astype(float)/32768;return a.reshape(-1,w.getnchannels()).T
import subprocess;subprocess.run(['ffmpeg','-v','error','-y','-i','kaynak/muzik-wholesome.mp3','-ac','2','-ar','44100',O+'/m.wav'],check=True)
v=rd(O+'/v.wav')[0];V=np.zeros(N)
for a,b,t in Z['kesim']:
    i=int((a-.05)*SR);x=v[max(i,0):int((b+.10)*SR)].copy();f=int(.02*SR);x[:f]*=np.linspace(0,1,f);x[-2*f:]*=np.linspace(1,0,2*f);j=int((t-.05)*SR);V[j:j+len(x)]+=x[:N-j]
V/=np.abs(V).max();M=rd(O+'/m.wav')[:,:N];q=np.arange(N)/SR
fr=rfftfreq(N,1/SR);lo=np.stack([irfft(rfft(m)/np.sqrt(1+(fr/330)**6),N) for m in M])
# geri sarimda muzik bogulur, AHSAP'ta vurusla acilir
ac=np.interp(q,[0,A[1]+.1,A[1]+.9,A[3]-.04,A[3]],[1,1,0,0,1]);G=np.interp(q,[0,.05,A[1]+.1,A[1]+1,A[3]-.04,A[3],Z['dur']-.7,Z['dur']],[0,.8,.8,.55,.7,1,1,0])
M=(M*ac+lo*(1-ac))*G
def env(x,a,r):
    e=np.abs(x);k=441;e=e[:len(e)//k*k].reshape(-1,k).max(1);o=np.zeros(len(e));c=0
    for i,y in enumerate(e): c+=(y-c)*(a if y>c else r);o[i]=c
    return np.interp(np.arange(N),np.arange(len(o))*k,o)
d=1-.55*np.clip(env(V,.35,.05)/.25,0,1);amb=rd(O+'/ortam.wav')[:,:N]
X=V*.80+M*.80*d+amb*.27*(.55+.45*d);X=np.tanh(X*.95)
w=wave.open(O+'/mix.wav','wb');w.setparams((2,2,SR,0,'NONE',''));w.writeframes((X.T/np.abs(X).max()*.95*32767).astype('int16').tobytes())
g=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);mask=env(V,.5,.05)>.1
print('konusurken ses/muzik/ortam dB',round(g(V[mask]*.8),1),round(g((M*.80*d)[:,mask]),1),round(g((amb*.27)[:,mask]),1))
P
ffmpeg -v error -y -i $O/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 44100 $O/ses-son.wav
ffmpeg -hide_banner -i $O/ses-son.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
