import base64,io,time,json,urllib.request,sys
from PIL import Image,ImageDraw,ImageFilter
exec(open('sil2.py').read().split("kiz=[")[0].split("def is_")[0])
R=lambda a,c,d,e:[(a,c),(d,c),(d,e),(a,e)]
KOP=[[R(344,443,396,560),R(438,428,505,582),R(508,428,552,548)],[[(565,500),(590,415),(660,415),(700,490),(715,430),(745,410),(800,420),(860,415),(905,430),(905,545),(870,640),(860,700),(880,775),(800,800),(790,700),(735,700),(705,600),(705,815),(585,815),(595,620),(565,580)]],[R(545,438,735,500),R(585,600,610,630)],[R(880,425,908,548)]]
KIZ=[[[(745,1110),(790,1110),(800,1055),(870,1045),(885,1100),(880,1245),(805,1245),(800,1190),(750,1190)]],[[(884,1045),(910,1028),(965,1040),(960,1110),(985,1240),(890,1240)]],[[(280,0),(642,0),(642,97),(618,105),(618,250),(575,350),(480,374),(380,352),(306,250),(306,110),(280,92)]]]
def is_(ad,im,G,s,lim):
    im.save(f'out/{ad}0.png')
    for i,P in enumerate(G):
        m=Image.new('L',im.size,0)
        for p in P:ImageDraw.Draw(m).polygon([(x*s,y*s) for x,y in p],fill=255)
        m=m.filter(ImageFilter.MaxFilter(9));m.save(f'out/{ad}m{i+1}.png');t=time.time()
        r=urllib.request.Request('http://localhost:8080/api/v1/inpaint',json.dumps({'image':b(im),'mask':b(m),'hd_strategy':'Resize','hd_strategy_resize_limit':lim}).encode(),{'Content-Type':'application/json'})
        im=Image.open(io.BytesIO(urllib.request.urlopen(r).read())).convert('RGB');im.save(f'out/{ad}{i+1}.png');print(ad,i+1,round(time.time()-t,1),flush=True)
is_('kop',Image.open('f/k4.jpg').convert('RGB'),KOP,1.8,1600)
z=Image.open('f/z4.jpg').convert('RGB');is_('kiz',z,KIZ,z.width/1080,1620)
