# vo_ham.mp3 -> vo.wav: "bu sarı," ve "Sonra" sözleri kısa geçişle çıkarılır
import subprocess,numpy as np
r=48000; x=np.frombuffer(subprocess.run("ffmpeg -loglevel error -i vo_ham.mp3 -ac 1 -ar 48000 -f f32le -".split(),capture_output=True).stdout,np.float32).copy()
def kes(x,a,b,cf=.018):
    a,b,n=int(a*r),int(b*r),int(cf*r); w=np.linspace(0,1,n); ref=x[a:a+n]
    b+=max(range(-240,240),key=lambda d:float(np.dot(ref,x[b+d:b+d+n]))/(np.linalg.norm(x[b+d:b+d+n])+1e-6))
    return np.concatenate([x[:a],x[a:a+n]*(1-w)+x[b:b+n]*w,x[b+n:]]).astype(np.float32)
x=kes(x,53.86,54.42); x=kes(x,51.475,52.15)
subprocess.run("ffmpeg -loglevel error -y -f f32le -ar 48000 -ac 1 -i - -c:a pcm_s16le vo.wav".split(),input=x.tobytes(),check=True); print(len(x)/r)
