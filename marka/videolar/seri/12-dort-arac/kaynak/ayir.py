import sys,os
from PIL import Image,ImageSequence
from concurrent.futures import ProcessPoolExecutor
P='/home/user/dozentwelve/papermorph/img/readme/';N='/home/user/nateherkai/scroll-craft/media/';T='/home/user/elvarofficial/teardown/docs/'
S={n.replace('-','_'):P+n+'.webp' for n in ['apollo-13','apollo-13-short','apollo-13-explore','linear-algebra','little-horse','elephant','magicians','red-riding-hood','physics','pandemic']}
S|={n:N+n+'.webp' for n in ['ais','nateherk','perkform']}|{n:T+n+'.gif' for n in ['bee','octopus','scorpion']}
def f(a):
    n,p=a;im=Image.open(p);d=0;t=[]
    os.makedirs('k/'+n,exist_ok=True);i=0
    for fr in ImageSequence.Iterator(im):
        fr.convert('RGB').save(f'k/{n}/{i:03d}.jpg',quality=93);d+=fr.info.get('duration',0);i+=1
    I=[Image.open(f'k/{n}/{int((i-1)*q/5):03d}.jpg').resize((320,int(320*im.size[1]/im.size[0]))) for q in range(6)]
    s=Image.new('RGB',(1920,I[0].size[1]));[s.paste(x,(320*q,0)) for q,x in enumerate(I)];s.save(f'k/{n}.jpg')
    return n,i,d/1000,im.size
with ProcessPoolExecutor(3) as e:
    for r in e.map(f,S.items()):print(*r)
