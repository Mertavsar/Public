import base64,io,time,json,urllib.request
from PIL import Image,ImageDraw,ImageFilter
b=lambda i:base64.b64encode((lambda s:(i.save(s,'PNG'),s.getvalue())[1])(io.BytesIO())).decode()
def is_(ad,f,G):
    im=Image.open(f).convert('RGB');im.save(ad+'0.png')
    for i,P in enumerate(G):
        m=Image.new('L',im.size,0)
        for p in P:ImageDraw.Draw(m).polygon(p,fill=255)
        m=m.filter(ImageFilter.MaxFilter(7));m.save(f'{ad}m{i+1}.png');t=time.time()
        r=urllib.request.Request('http://localhost:8080/api/v1/inpaint',json.dumps({'image':b(im),'mask':b(m),'hd_strategy':'Original'}).encode(),{'Content-Type':'application/json'})
        im=Image.open(io.BytesIO(urllib.request.urlopen(r).read())).convert('RGB');im.save(f'{ad}{i+1}.png');print(ad,i+1,round(time.time()-t,1),flush=True)
kiz=[[[(745,1110),(790,1110),(800,1055),(870,1045),(885,1100),(880,1245),(805,1245),(800,1190),(750,1190)]],[[(884,1045),(910,1028),(965,1040),(960,1110),(985,1240),(890,1240)]],[[(280,0),(642,0),(642,97),(618,105),(618,250),(575,350),(480,374),(380,352),(306,250),(306,110),(280,92)]]]
R=lambda a,c,d,e:[(a,c),(d,c),(d,e),(a,e)]
kop=[[R(344,443,396,560)],[R(438,428,505,582),R(508,428,552,548)],[[(565,500),(590,415),(660,415),(700,490),(715,430),(745,410),(800,420),(860,415),(895,440),(895,540),(870,640),(860,700),(880,775),(800,800),(790,700),(730,700),(705,600),(705,815),(585,815),(595,620),(565,580)]],[R(545,440,700,497)]]
is_('kiz','f/kiz.jpg',kiz);is_('kop','f/kopru.jpg',kop)
o=Image.new('RGB',(2200,1620));o.paste(Image.open('kiz3.png'),(0,0));o.paste(Image.open('kop4.png').resize((1110,740)),(1085,0));o.paste(Image.open('kiz3.png').crop((250,0,1080,420)),(1085,760));o.save('k.jpg')
