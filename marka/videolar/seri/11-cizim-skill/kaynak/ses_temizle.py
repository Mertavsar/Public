import wave,numpy as np
w=wave.open('ses/v.wav');a=np.frombuffer(w.readframes(w.getnframes()),'int16').astype(float);SR=48000;n=int(.006*SR)
for i,j,sus in((24.392,24.442,.025),(13.772,13.848,.032)):   # s ile k arasina giren unlu
    A=a[:int(i*SR)].copy();B=a[int(j*SR):].copy();A[-n:]*=np.linspace(1,0,n);B[:n]*=np.linspace(0,1,n)
    ek=int((j-i-sus)*SR);p=int({24.392:23.05,13.772:13.57}[i]*SR)   # sureyi onceki durakta geri ver
    a=np.concatenate([A[:p],np.zeros(ek),A[p:],np.zeros(int(sus*SR)),B])
o=wave.open('ses/temiz.wav','w');o.setparams((1,2,SR,0,'NONE',''));o.writeframes(a.clip(-32767,32767).astype('int16').tobytes());o.close()
