"""Satir baslarina film duraklari ekler (bosluk.json: satir -> saniye).
python3 bosluk.py <zaman.json> [ses.wav cikis.wav]"""
import sys,json,os,wave,numpy as np
B={int(k):v for k,v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bosluk.json'))).items()}
z=json.load(open(sys.argv[1]));L=z['satir'];kes=[]
for i in B:kes.append(((L[i-1][-1]['t']+L[i-1][-1]['d']+L[i][0]['t'])/2,B[i]))
top=0
for i,l in enumerate(L):
    top+=B.get(i,0)
    for w in l:w['t']=round(w['t']+top,3)
z['dur']=round(z['dur']+top,2);json.dump(z,open(sys.argv[1],'w'),ensure_ascii=False);print('sure',z['dur'],[l[0]['t'] for l in L])
if len(sys.argv)>2:
    f=wave.open(sys.argv[2]);p=f.getparams();a=np.frombuffer(f.readframes(f.getnframes()),'int16').reshape(-1,p.nchannels);o=[];s=0
    for t,g in sorted(kes):n=int(t*p.framerate);o+=[a[s:n],np.zeros((int(g*p.framerate),p.nchannels),'int16')];s=n
    o.append(a[s:]);w=wave.open(sys.argv[3],'w');w.setparams(p);w.writeframes(np.concatenate(o).astype('int16').tobytes())
