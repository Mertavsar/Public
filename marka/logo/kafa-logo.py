from PIL import Image,ImageDraw,ImageFilter
import sys
R='/home/user/Public/marka/logo/';Q=3
def yap(zemin,ic,S,cx,ty,cikis):
    L=Image.open(R+zemin).convert('RGBA').resize((1080*Q,)*2,Image.LANCZOS)
    k=Image.open('kafa.png');n=Image.open('boyun.png');w,h=k.size;s=S*Q
    f=lambda i:i.resize((round(w*s),round(h*s)),Image.LANCZOS);k=f(k);n=f(n);x=round(cx*Q-450*s);y=round(ty*Q-73*s)
    # halkanin ici: zemin + govde + boyun
    d=Image.new('L',L.size);ImageDraw.Draw(d).ellipse([(665-121.5)*Q,(420-121.5)*Q,(665+121.5)*Q,(420+121.5)*Q],fill=255)
    i=Image.new('RGBA',L.size,ic);g=Image.new('RGBA',L.size);D=ImageDraw.Draw(g);by=y+985*s
    D.ellipse([x+(-40)*s,by-130*s,x+1180*s,by+900*s],fill=(24,25,34,255));g=g.filter(ImageFilter.GaussianBlur(1));i.alpha_composite(g);i.alpha_composite(n,(x,y))
    L.paste(i,(0,0),d)
    # kafanin halkaya dusen golgesi
    a=Image.new('L',L.size);a.paste(k.getchannel('A'),(x+4*Q,y+7*Q));a=a.filter(ImageFilter.GaussianBlur(7*Q)).point(lambda v:int(v*.38))
    halka=Image.new('L',L.size);DD=ImageDraw.Draw(halka);DD.ellipse([(665-179)*Q,(420-179)*Q,(665+179)*Q,(420+179)*Q],fill=255)
    from PIL import ImageChops
    L.paste(Image.new('RGBA',L.size,(8,14,34,255)),(0,0),ImageChops.multiply(a,halka))
    L.alpha_composite(k,(x,y));B=L.convert('RGB');w=425;B.crop((int((515-w)*Q),int((529-w)*Q),int((515+w)*Q),int((529+w)*Q))).resize((1080,1080),Image.LANCZOS).save(cikis)
yap('dp-ai.png',(222,232,250,255),.355,668,168,'l1.png')
