# gorselleri /gecici/dort altina koyar; klip() 0001.jpg'den baslar
import os,glob
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
O='g/'
def yaz(im,ad,i,q=92):
    os.makedirs(O+ad,exist_ok=True);im.save(f'{O}{ad}/{i+1:04d}.jpg',quality=q)
def pix(i):
    im=Image.open(f'k/px_montage/{i:03d}.png')
    C=[im.crop((2+158*c,2+138*r,2+158*c+156,2+138*r+136)) for r in range(3) for c in range(5)]
    s=Image.new('RGB',(3*156+8,4*136+12),(16,14,24))
    for n,c in enumerate([0,6,2,4,3,8,1,7,12,10,11,14]):s.paste(C[c],(n%3*160,n//3*140))
    yaz(s.resize((s.width*2,s.height*2),0),'pg',i,90)
    for ad,c in(('ates',6),('portal',4),('delik',8)):yaz(C[c].resize((936,816),0),ad,i)
def act(i):
    im=Image.open(f'k/px_acts/{i:03d}.png');w,h=im.size;s=im.crop((w//2+2,0,w,h//3*2)) ;yaz(s.resize((s.width*2,s.height*2),0),'act',i,90)
def kop(a):
    n,i=a;yaz(Image.open(f'k/{n}/{i:03d}.jpg'),n,i,94)
if __name__=='__main__':
    with ProcessPoolExecutor(2) as e:
        list(e.map(pix,range(120)));list(e.map(act,range(225)))
        list(e.map(kop,[(n,i) for n in('red_riding_hood','little_horse','linear_algebra','perkform','ais','bee','octopus','scorpion') for i in range(len(glob.glob(f'k/{n}/*.jpg')))]))
    Image.open('/home/user/dozentwelve/papermorph/img/readme/bookshelf.webp').convert('RGB').save('g/raf.jpg',quality=93)
