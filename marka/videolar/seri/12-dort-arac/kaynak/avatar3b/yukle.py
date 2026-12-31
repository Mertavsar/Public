import numpy as np,glob,os
from concurrent.futures import ProcessPoolExecutor
D='/home/user/usc-ict/ict-facekit/FaceXModel/'
def v(p):
    return np.array([l.split()[1:4] for l in open(p) if l.startswith('v ')],float)
if __name__=='__main__':
    F=sorted(glob.glob(D+'*.obj'))
    with ProcessPoolExecutor(4) as e:R=dict(zip([os.path.basename(f)[:-4] for f in F],e.map(v,F)))
    b=R.pop('generic_neutral_mesh');vt=[];f=[];ft=[]
    for l in open(D+'generic_neutral_mesh.obj'):
        if l.startswith('vt '):vt.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('f '):
            q=[x.split('/') for x in l.split()[1:]];f.append([int(a[0])-1 for a in q]);ft.append([int(a[1])-1 for a in q])
    idn=sorted(k for k in R if k.startswith('identity'));ex=sorted(k for k in R if not k.startswith('identity'))
    np.savez('ict.npz',b=b,I=np.array([R[k]-b for k in idn],'f4'),E=np.array([R[k]-b for k in ex],'f4'),en=ex,vt=np.array(vt),f=np.array([x+[-1]*(4-len(x)) for x in f]),ft=np.array([x+[-1]*(4-len(x)) for x in ft]))
    print(b.min(0),b.max(0),len(idn),len(ex),[float(np.abs(R[k]-b).max()) for k in idn[:6]+idn[-3:]],set(map(len,f)))
