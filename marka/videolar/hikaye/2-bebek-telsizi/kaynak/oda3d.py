# Bebek Telsizi 3D sahneleri. env: SC=ir|oda|cihaz|telefon|yatak  KISI=0|1|2|3 (kapida: yok, baba, +kadin, +kadin kameraya bakar)
# BEB=ayakta|kol  PAN=0..1 (besik -> kapi)  SAC=1 (ust kenardan sac)  YAKIN=1  OUT W H SPP  KARE=a-b-n (pan kareleri)
import os,math,random
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../1-son-siparis/kaynak/sahne3d.py')
SB=os.environ.get('SC','ir');os.environ['SAHNE']='yok';KY=open(K).read();exec(KY.split('# ================= sahneler')[0]);random.seed(5)
S.render.resolution_x,S.render.resolution_y=W,H;KISI=int(env('KISI','0'));rad=math.radians;V=Vector
ten=mat('ten',lambda k:bsdf(k,lin(214,168,142),.5,0.,k.noise(90,3),.08,.002,**{'Subsurface Weight':.15,'Subsurface Radius':(.02,.008,.004)}))
def dondur(obs,loc,rz=0.,s=1.):
    e=bpy.data.objects.new('e',None);C.objects.link(e)
    for o in obs:
        if o.parent is None:o.parent=e
    e.location=loc;e.rotation_euler[2]=rz;e.scale=(s,)*3;return e
def gozler(par,r,dx,y,z,ir,bak=(0,0)):
    a=mat('ak',lambda k:bsdf(k,lin(236,232,226),.12));p=isik('parla',(255,255,255),5.) if ir else duz('bebek',(14,10,9),.06);o=[]
    for s in(-1,1):
        o.append(top(a,(s*dx,y,z),r));o.append(top(p,(s*dx+bak[0]*r*.5,y-r*.72,z+bak[1]*r*.5),r*(.42 if ir else .90),(1,.6,1)))
    return o
def bebek(loc,rz,kol=False,ir=True,egim=-18):
    """besikte ayakta duran 11 aylik bebek, -y'ye bakar"""
    tu=kumas('tulum',(206,196,176),700)
    g=birles([boru([(0,.01,.50),(0,.0,.42),(0,.0,.32),(0,.005,.24)],[.05,.078,.092,.098],tu),boru([(-.085,.002,.452),(-.04,.004,.478),(.04,.004,.478),(.085,.002,.452)],[.040,.046,.046,.040],tu)]+[boru([(s*.045,.005,.25),(s*.055,-.01,.14),(s*.058,-.0,.04)],[.058,.05,.043],tu) for s in(-1,1)]+[top(tu,(s*.06,-.02,.03),.04,(.9,1.45,.75)) for s in(-1,1)],.006,tu,5);o=[g]
    for s in(-1,1):
        p=[(s*.075,.0,.455),(s*.125,-.05,.53),(s*.14,-.10,.65)] if kol else [(s*.075,.0,.455),(s*.118,-.05,.39),(s*.10,-.15,.43)]
        o.append(boru(p,[.037,.034,.028],tu));e=p[-1];o.append(top(ten,(e[0],e[1]-(.0 if kol else .02),e[2]+(.03 if kol else 0)),.027,(1,.8,1.15)))
        for j in range(4 if kol else 0):o.append(boru([(e[0]+(j-1.5)*.011,e[1],e[2]+.04),(e[0]+(j-1.5)*.017,e[1]-.004,e[2]+.072)],.0062,ten))
    kx=bpy.data.objects.new('kx',None);C.objects.link(kx);kx.location=(0,-.008,.492);kx.rotation_euler=(rad(egim),0,rad(4))
    b=birles([top(ten,(0,.012,.105),.098,(.93,1.,.98)),top(ten,(0,-.028,.062),.072,(1.08,.85,.8)),top(ten,(-.043,-.052,.058),.032),top(ten,(.043,-.052,.058),.032),top(ten,(0,-.066,.030),.022,(1.2,.8,.8)),top(ten,(0,0,.0),.04,(1,1,1.2)),top(ten,(0,-.092,.074),.0125,(1.15,1,.9)),top(ten,(-.092,.015,.078),.021,(.5,.9,1.2)),top(ten,(.092,.015,.078),.021,(.5,.9,1.2))],.004,ten,5)
    h=[b]+gozler(None,.0165 if ir else .0128,.034,-.074 if ir else -.079,.092,ir,(0,.5 if ir else .1))
    ag=duz('agiz',(60,18,20),.5);h.append(boru([(-.027,-.090,.050),(-.014,-.099,.040),(0,-.101,.037),(.014,-.099,.040),(.027,-.090,.050)],[.002,.006,.0075,.006,.002],ag) if ir else boru([(-.013,-.0945,.041),(0,-.0985,.043),(.013,-.0945,.041)],[.003,.0055,.003],duz('dud',(176,112,100),.5)))
    sc=duz('ince',(74,50,34),.6)
    for i in range(260):
        a=random.uniform(0,2*pi);f=random.uniform(0,1.05);n=V((math.sin(f)*math.cos(a),math.sin(f)*math.sin(a)*.95+.25,math.cos(f))).normalized();p=V((0,.012,.105))+V((n.x*.092,n.y*.099,n.z*.097));t=V((random.uniform(-.012,.012),random.uniform(-.004,.02),-.004))
        h.append(boru([tuple(p),tuple(p+n*.006+t*.6),tuple(p+n*.004+t*1.6)],.0009,sc))
    for x in h:x.parent=kx
    return dondur(o+[kx],loc,rz)
def kadin(loc,rz,bas=(0,0,0),egil=0.,ir=True,yuz=False):
    ge=mat('gece',lambda k:bsdf(k,lin(196,192,184),.9,0.,k.noise(26,6),.5,.01));so=mat('soluk',lambda k:bsdf(k,k.mix(k.rg(k.noise(18,5),.4,.7),lin(188,180,172),lin(120,112,112)),.55));o=[]
    v=[];f=[];N=96;Hz=[(1.50,.075,.06),(1.46,.15,.075),(1.38,.185,.095),(1.2,.165,.10),(1.0,.165,.105),(.7,.21,.15),(.4,.25,.19),(.1,.29,.22)]
    for i,(z,a,b) in enumerate(Hz):
        for j in range(N):
            t=2*pi*j/N;w=1+(.0 if i<3 else .035*(i-2)/5*math.sin(t*13+i*.3)+.02*math.sin(t*7));v.append((math.cos(t)*a*w,math.sin(t)*b*w,z))
        if i:
            for j in range(N):p=(i-1)*N;q=i*N;f.append((p+j,p+(j+1)%N,q+(j+1)%N,q+j))
    me=bpy.data.meshes.new('g');me.from_pydata(v,[],f);me.shade_smooth();g=ob(me,'g',ge);q=g.modifiers.new('s','SUBSURF');q.render_levels=2;o.append(g)
    for s in(-1,1):o+=[boru([(s*.16,.0,1.42),(s*.21,.01,1.2),(s*.215,-.03,1.0),(s*.20,-.07,.84)],[.05,.042,.034,.026],ge),top(ge,(s*.150,.0,1.425),.054,(1.15,1.,.9)),boru([(s*.20,-.07,.86),(s*.198,-.08,.79)],[.021,.019],so),*el(s*.196,-.085,.765,s,so,1.35)]
    kx=bpy.data.objects.new('kk',None);C.objects.link(kx);kx.location=(0,0,1.47);kx.rotation_euler=tuple(rad(a) for a in bas)
    h=[birles([top(so,(0,.005,.155),.092,(.86,1.,1.16)),top(so,(0,-.03,.09),.058,(.9,.9,1.05)),top(so,(0,-.093,.135),.012,(.8,1.1,1.6)),boru([(0,.02,-.06),(0,.01,.08)],[.05,.046],so)],.005,so,5)]
    cu=duz('cukur',(20,16,16),.9)
    for s in(-1,1):h.append(top(cu,(s*.032,-.076,.158),.021,(1.05,.55,.85)));h.append(top(isik('kgoz',(255,255,255),6. if yuz else .15),(s*.032,-.088,.157),.0062))
    sc=mat('sac',lambda k:bsdf(k,lin(16,13,13),.42))
    for i in range(760):
        a=random.uniform(0,2*pi);on=math.sin(a)<-.35
        if on and abs(math.cos(a))<(.33 if yuz else .10):continue
        x,y=math.cos(a),math.sin(a);r=random.uniform(.96,1.12);L=random.uniform(.42,.62);dx=random.uniform(-.03,.03)
        h.append(boru([(x*.02,.01+y*.02,.268),(x*.070*r,.005+y*.080*r,.232),(x*.094*r,.005+y*.105*r,.14),(x*.105*r+dx*.4,.0+y*.105*r,.0),(x*.115*r+dx,y*.115*r-.01,.155-L)],[.0025,.0032,.0034,.003,.0012],sc))
    h.append(top(sc,(0,.022,.168),.094,(.93,1.,1.14)))
    for x in h:x.parent=kx
    e=dondur(o+[kx],loc,rz);e.rotation_euler[0]=rad(egil);return e
def el(x,y,z,s,mt,L=1.):
    o=[top(mt,(x,y,z),.036,(.55,1.,1.25))]
    for j in range(4):
        a=y+(j-1.5)*.017;o.append(boru([(x,a,z-.025),(x-s*.004,a*1.0,z-.062*L),(x-s*.016,a,z-(.092-.008*abs(j-1.3))*L)],[.0098,.0088,.0062],mt))
    o.append(boru([(x-s*.006,y-.030,z+.012),(x-s*.012,y-.047,z-.022),(x-s*.018,y-.046,z-.05)],[.011,.010,.007],mt));return [birles(o,.0035,mt,3)]
def baba(loc,rz):
    """kapida duran baba, elinde telsiz"""
    ti=kumas('tisort',(120,126,132),500);es=kumas('esof',(60,64,72),500);o=[]
    o.append(birles([boru([(-.16,.01,1.395),(-.07,.01,1.44),(.07,.01,1.44),(.16,.01,1.395)],[.075,.085,.085,.075],ti),boru([(0,.01,1.50),(0,.01,1.42),(0,.0,1.28),(0,0,1.10),(0,0,.94)],[.07,.13,.175,.165,.165],ti)]+[boru([(s*.14,.01,1.41),(s*.225,.0,1.30),(s*.25,-.01,1.17)],[.07,.066,.06],ti) for s in(-1,1)],.009,ti,4))
    o.append(birles([boru([(s*.085,0,.98),(s*.10,-.01,.68),(s*.105,0,.40),(s*.11,.01,.08)],[.105,.088,.07,.06],es) for s in(-1,1)]+[top(es,(s*.115,-.06,.045),.055,(.85,2.,.75)) for s in(-1,1)],.009,es,4))
    o+=[boru([(-.25,-.01,1.2),(-.27,.0,1.02),(-.25,-.05,.84)],[.045,.04,.03],ten),*el(-.247,-.058,.80,-1,ten),boru([(.25,-.01,1.2),(.25,-.08,1.07),(.12,-.25,1.13)],[.045,.04,.03],ten),top(ten,(.135,-.262,1.13),.036,(1.2,.8,.9))]+[boru([(.15,-.275,1.125+j*.017),(.142,-.312,1.137+j*.017),(.115,-.318,1.140+j*.017)],[.0095,.009,.007],ten) for j in range(4)]
    o+=[kutu(.06,-.30,1.17,.15,.02,.10,duz('arka',(120,120,116),.75),.008,(rad(-25),0,0)),sil(duz('arka',(120,120,116),.75),(.0,-.285,1.245),.006,.07,(rad(-25),0,0)),kutu(.06,-.287,1.175,.12,.002,.072,isik('kucuk',(190,210,200),3.5),0,(rad(-25),0,0))]
    kx=bpy.data.objects.new('kb',None);C.objects.link(kx);kx.location=(0,0,1.5);kx.rotation_euler=(rad(20),0,rad(5));sc=duz('bsac',(30,22,18),.8);kr=duz('kirpik',(26,18,16),.8);dd=duz('dudak',(150,92,80),.6)
    h=[birles([top(ten,(0,.01,.15),.097,(.85,1.,1.18)),top(ten,(0,-.03,.075),.062,(.95,.95,.9)),top(ten,(0,-.098,.125),.014,(.8,1.2,1.4)),boru([(0,.02,-.05),(0,.01,.08)],[.058,.055],ten)],.005,ten,5),birles([top(sc,(0,.03,.175),.101,(.9,.98,1.1)),top(sc,(0,-.02,.235),.07,(1.05,1.1,.6))],.005,sc,2)]
    for q in(-1,1):
        h+=[top(ten,(q*.034,-.080,.142),.0165,(1.2,.7,.85)),boru([(q*.018,-.089,.136),(q*.034,-.0945,.1325),(q*.050,-.084,.137)],[.0012,.0022,.0012],kr),boru([(q*.016,-.092,.163),(q*.034,-.093,.170),(q*.054,-.080,.164)],[.003,.0045,.002],kr),top(ten,(q*.084,.015,.135),.022,(.4,.9,1.4))]
    h.append(boru([(-.022,-.086,.075),(0,-.0945,.077),(.022,-.086,.075)],[.0015,.0045,.0015],dd))
    for i in range(420):
        a=random.uniform(0,2*pi);f=random.uniform(.05,1.25);n=V((math.sin(f)*math.cos(a),math.sin(f)*math.sin(a),math.cos(f)));p=V((0,.03,.175))+V((n.x*.089,n.y*.096,n.z*.108));h.append(boru([tuple(p),tuple(p+n*.010+V((.006,-.010,.002)))],[.0024,.0008],sc))
    for x in h:x.parent=kx
    return dondur(o+[kx],loc,rz)
def besik(x,y):
    ag=ahsap('besik',(226,214,194),(200,184,160),0,.4);W2,D2=.62,.34;o=[]
    for sx in(-1,1):
        for sy in(-1,1):kutu(x+sx*W2,y+sy*D2,.47,.045,.045,.94,ag,.01)
    for sy in(-1,1):
        kutu(x,y+sy*D2,.90,W2*2,.032,.05,ag,.012);kutu(x,y+sy*D2,.30,W2*2,.03,.05,ag,.01)
        for i in range(13):sil(ag,(x-W2+.09+i*(2*W2-.18)/12,y+sy*D2,.6),.009,.58,v=16)
    for sx in(-1,1):
        kutu(x+sx*W2,y,.90,.032,D2*2,.05,ag,.012);kutu(x+sx*W2,y,.30,.03,D2*2,.05,ag,.01)
        for i in range(6):sil(ag,(x+sx*W2,y-D2+.09+i*(2*D2-.18)/5,.6),.009,.58,v=16)
    kutu(x,y,.36,W2*2-.05,D2*2-.05,.12,kumas('yatak',(224,220,210),300),.03)
    b=mat('battaniye',lambda k:bsdf(k,k.mix(k.m('LESS_THAN',k.m('PINGPONG',k.xyz()[0],.05),.02),lin(150,164,172),lin(216,212,200)),.95,0.,k.noise(12,6),.9,.03));top(b,(x+.32,y+.02,.43),.2,(1.2,1.2,.32))
def oda(ir,acik):
    dv=mat('oda',lambda k:bsdf(k,k.mix(k.rg(k.noise(1.4,6),.3,.75),lin(196,194,184),lin(172,170,160)),.8,0.,k.noise(160,4),.10,.002));prk=ahsap('parke',(150,104,64),(104,66,38),.09,.35);bey=duz('beyaz',(214,210,200),.45);tv=duz('tavan',(206,202,192),.85)
    kutu(1.5,1.7,-.05,3.4,3.8,.1,prk,0);kutu(1.5,1.7,2.65,3.4,3.8,.1,tv,0);kutu(-.05,1.7,1.3,.1,3.6,2.7,dv,0);kutu(1.5,-.05,1.3,3.2,.1,2.7,dv,0)
    # pencere duvari y=3.4, pencere x .35-1.35
    for a,b,z0,z1 in((-.1,.35,0,2.6),(1.35,3.1,0,2.6),(.35,1.35,0,1.05),(.35,1.35,2.15,2.6)):kutu((a+b)/2,3.45,(z0+z1)/2,b-a,.1,z1-z0,dv,0)
    for x in(.37,.85,1.33):kutu(x,3.44,1.6,.045,.06,1.1,bey,.006)
    for z in(1.07,2.13):kutu(.85,3.435,z,1.,.075,.05,bey,.006)
    pt=mat('perde',lambda k:k.n('ShaderNodeMixShader',{0:.5,1:k.n('ShaderNodeBsdfDiffuse',{0:(*lin(170,176,186),1)}).outputs[0],2:k.n('ShaderNodeBsdfTranslucent',{0:(*lin(190,196,206),1)}).outputs[0]}).outputs[0])
    for a,b in((.12,.50),(1.22,1.62)):
        v=[];f=[]
        for j in range(81):
            u=j/80;px=a+(b-a)*u;py=3.31+.028*math.sin(u*40);v+=[(px,py,.35),(px,py,2.32)]
            if j:q=2*j;f.append((q-2,q,q+1,q-1))
        me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);me.shade_smooth();ob(me,'p',pt)
    sil(bey,(.87,3.32,2.33),.012,1.7,(0,pi/2,0))
    # kapi duvari x=3, bosluk y .45-1.35
    for a,b,z0,z1 in((-.1,.45,0,2.6),(1.35,3.5,0,2.6),(.45,1.35,2.08,2.6)):kutu(3.05,(a+b)/2,(z0+z1)/2,.1,b-a,z1-z0,dv,0)
    for y in(.45,1.35):kutu(3.03,y,1.04,.16,.06,2.12,bey,.006)
    kutu(3.03,.9,2.092,.175,.975,.07,bey,.006)
    pv=bpy.data.objects.new('pv',None);C.objects.link(pv);pv.location=(3.0,.48,0)
    P=[kutu(.0,.42,1.05,.045,.83,2.02,bey,.005),kutu(-.025,.42,1.55,.012,.6,.75,bey,.01),kutu(-.025,.42,.55,.012,.6,.7,bey,.01),sil(krom(),(-.05,.76,1.03),.009,.05,(0,pi/2,0)),boru([(-.075,.765,1.03),(-.078,.70,1.03),(-.075,.65,1.028)],.009,krom())]
    for o in P:o.parent=pv
    pv.rotation_euler[2]=rad(-acik*1.0) if 0 else rad(acik)
    kutu(4.4,.9,1.3,.1,3.4,2.7,duz('kdv',(150,142,130),.9),0);kutu(3.85,.9,-.05,1.3,3.4,.1,prk,0);kutu(3.75,.9,2.65,1.4,3.4,.1,tv,0)
    for y in(-.8,2.6):kutu(3.75,y,1.3,1.4,.1,2.7,duz('kdv',(150,142,130),.9),0)
    # dolap, hali, komodin, oyuncaklar, donence
    kutu(2.2,3.1,1.0,1.0,.55,2.0,bey,.008);[kutu(2.2+s*.25,2.815,1.02,.485,.02,1.9,bey,.006) for s in(-1,1)];[sil(krom(),(2.2+s*.05,2.79,1.05),.008,.14) for s in(-1,1)]
    sil(kumas('hali',(170,150,130),260),(1.55,1.55,.008),.75,.016,v=80)
    ay=kumas('ayi',(140,100,66),500);dondur([birles([top(ay,(0,0,.13),.12,(1,.9,1.1)),top(ay,(0,-.01,.31),.09),top(ay,(-.065,0,.385),.034),top(ay,(.065,0,.385),.034),top(ay,(-.1,-.1,.05),.05,(.8,1.5,.8)),top(ay,(.1,-.1,.05),.05,(.8,1.5,.8)),top(ay,(-.13,-.03,.18),.04,(.8,1,1.6)),top(ay,(.13,-.03,.18),.04,(.8,1,1.6)),top(ay,(0,-.08,.29),.04)],.006,ay,3)],(1.85,2.55,.0),rad(-30))
    besik(.85,2.75)
    dt=duz('tel',(190,190,190),.4);boru([(.18,3.1,.9),(.18,3.1,1.65),(.3,3.05,1.82),(.75,2.8,1.84)],.009,dt)
    for i in range(4):
        a=i*pi/2+.4;px,py=.75+.17*math.cos(a),2.8+.17*math.sin(a);boru([(.75,2.8,1.83),(px,py,1.80)],.004,dt);boru([(px,py,1.80),(px,py,1.62)],.0015,dt);top(duz('s%d'%i,((220,190,90),(150,180,200),(210,140,130),(170,190,150))[i],.6),(px,py,1.60),.035,(1,1,.8))
    return pv
KAM=V((.16,.16,2.28))
def pan(u):
    e=u*u*(3-2*u);a=rad(76.5+(19-76.5)*e);d=lambda b,c:b+(c-b)*e
    yon(S.camera,KAM,KAM+V((math.cos(a),math.sin(a),-math.tan(rad(d(31,24)))*1.)),rad(2*math.sin(u*9)*(1-u)))
an=lambda t:None
if SB=='ir':
    dunya((20,20,24),.02);oda(True,-0. if KISI==0 else -96)
    bebek((.80,2.60,.42),rad(-14),env('BEB')=='kol',True,-34)
    c=kam(KAM,(1,1,1),float(env('MM','19')));l=lamba('SPOT',tuple(KAM+V((.03,.03,.05))),95,(255,255,255),.03,(0,0,0),spot_size=2.6,spot_blend=1.)
    PN=float(env('PAN','0'));pan(PN)
    if env('BAK'):yon(c,KAM,tuple(float(q) for q in env('BAK').split(',')),rad(1.5))
    l.rotation_euler=c.rotation_euler
    if KISI:l.data.energy=62;l.data.spot_size=.95;lamba('POINT',(2.815,.82,1.27),.75,(255,255,255),.06)
    if KISI==0:lamba('AREA',(3.5,.9,.6),14,(255,255,255),.5,(0,0,0));lamba('POINT',(3.25,.9,.05),1.2,(255,255,255),.05)
    else:
        baba((3.02,.88,0),rad(-90+14))
        if KISI>=2:kadin((3.17,1.15,.06),rad(-90+(40 if KISI==2 else 16)),(16,-14,0) if KISI==2 else (20,-24,0),7,True,KISI==3)
    if env('SAC'):
        sc=isik('sacc',(0,0,0),0.);bpy.context.view_layer.update();M=S.camera.matrix_world
        for i in range(900):
            tut=random.choice((.012,.028,.043,.055,.068));x=random.gauss(tut,.0045);z=-random.uniform(.28,.40);L=random.uniform(.05,.12)+(.10 if tut in(.043,.055) else .03);y=.36*abs(z)/.38;fa=tut*90;am=random.uniform(.0015,.004);k=random.uniform(-.008,.008)
            boru([tuple(M@V((x*(1-.25*u)+am*math.sin(fa+u*4.2)+k*u*u,y+.12-(L+.12)*u,z))) for u in(0,.2,.4,.6,.8,1.)],[.0005,.0005,.0005,.00045,.0003,.0001],sc)
    def an(t):
        if env('KARE'):pan(t);l.rotation_euler=c.rotation_euler
    S.view_settings.exposure=.1
elif SB=='oda':
    dunya((30,44,80),.12);oda(False,-96)
    bebek((.86,2.62,.42),rad(52),False,False,-10)
    lamba('AREA',(.85,4.6,2.6),260,(150,180,255),.5,(rad(-65),0,0));lamba('POINT',(2.75,3.2,2.1),1.2,(255,170,90),.1);lamba('AREA',(3.6,.9,1.35),.9,(190,215,205),.15,(0,rad(90),0))
    if env('YAKIN'):[bpy.data.objects.remove(o) for o in list(C.objects) if o.type=='LIGHT' and o.location.y<4];lamba('AREA',(.95,3.32,1.7),7,(150,180,255),.6,(rad(-75),0,0))
    if env('YAKIN'):kam((2.5,1.42,1.32),(.90,2.62,1.0),46,0.,2.0)
    else:kam((3.3,.92,1.56),(1.05,2.55,.98),27)
    S.view_settings.exposure=-1.15 if env('YAKIN') else .5
elif SB in('cihaz','telefon','yatak'):
    dunya((18,26,48),.10);ks=ahsap('kom',(96,62,38),(58,34,20),0,.35);kutu(0,.1,-.03,.62,.5,.06,ks,.01)
    ga=kumas('duv',(120,112,104),200);kutu(0,.75,.4,9,.1,4.4,mat('ydv',lambda k:bsdf(k,k.mix(k.rg(k.noise(1.4,6),.3,.75),lin(140,136,130),lin(112,108,104)),.8,0.,k.noise(160,4),.1,.002)),0)
    pl=duz('govde',(222,222,216),.38);DW,DH=.150,.215
    M=Matrix.Translation((0,.0,.112))@Matrix.Rotation(rad(-9),4,'X')
    p=[kutu(0,0,0,DW,.026,DH,pl,.018,seg=6),kutu(0,-.0125,.022,DW-.016,.003,DH-.066,siyah(),.006),sil(pl,(.055,.0,DH/2+.035),.0065,.08)]
    p+=[kutu(x,-.0135,-.087,.024,.004,.011,duz('dugme',(168,170,166),.45),.002) for x in(-.045,0,.045)]
    SW,SH=DW-.026,DH-.076;p.append(kutu(0,-.0143,.022,SW,.0004,SH,isik('ekr',(120,150,140),.9),0))
    bpy.context.view_layer.update()
    for o in p:o.matrix_world=M@o.matrix_world
    lamba('AREA',(0,-.16,.16),.35,(120,190,160),.12,(rad(90),0,0));lamba('AREA',(-1.2,-.6,1.2),5,(110,140,220),.6,(rad(50),0,rad(-60)))
    # su bardagi, agri kesici, kitap
    cm=mat('camb',lambda k:k.n('ShaderNodeBsdfGlass',{0:(.95,.97,1,1),1:.02,2:1.45}).outputs[0]);sil(cm,(.17,.09,.06),.033,.12);[top(duz('hap',(236,234,228),.4),(.115+.02*i,-.07+.012*i,.004),.007,(1,1,.5)) for i in range(2)]
    if SB=='cihaz':
        kam((.0,-.40,.150),(0,0,.118),39,0.,2.4)
        def kose(ad):
            r=[];bpy.context.view_layer.update()
            for x,z in((-SW/2,SH/2),(SW/2,SH/2),(SW/2,-SH/2),(-SW/2,-SH/2)):q=world_to_camera_view(S,S.camera,M@V((x,-.0146,.022+z)));r.append([round(q.x*1080,2),round((1-q.y)*1920,2)])
            json.dump(r,open(ad,'w'));print('ekran',r)
        kose(OUT.rsplit('.',1)[0]+'.json')
    elif SB=='yatak':
        ny=kumas('nev',(150,152,160),160);kt=bpy.data.textures.new('yk','CLOUDS');kt.noise_scale=.16
        def yas(px,py):
            o=kutu(px,py,.04,.66,.42,.17,kumas('yas',(196,194,190),300),.075,(rad(14),0,random.uniform(-.1,.1)),8);q=o.modifiers.new('ss','SUBSURF');q.render_levels=3;q=o.modifiers.new('d','DISPLACE');q.texture=kt;q.strength=.05
        kutu(-1.25,-.55,-.32,1.75,2.1,.5,kumas('yt',(170,168,164),200),.09)
        for px,py in((-.86,.22),(-1.7,.22)):yas(px,py)
        g=top(ny,(-1.72,-.9,-.06),.4,(.95,1.9,.30));d=bpy.data.textures.new('kv','CLOUDS');d.noise_scale=.22;q=g.modifiers.new('d','DISPLACE');q.texture=d;q.strength=.10
        lamba('POINT',(0,-.2,.2),1.1,(120,190,160),.05);lamba('AREA',(-3.2,-1.2,1.9),30,(140,156,200),.7,(rad(50),0,rad(-75)))
        kam((-.1,-2.25,1.25),(-.86,.05,.05),27)
    else:
        bpy.context.view_layer.update();T=Matrix.Translation((0,-1.2,.428))@Matrix.Rotation(rad(-80),4,'X')@Matrix.Rotation(rad(5),4,'Y')
        q=kutu(0,-1.2,.30,2.2,1.6,.2,ga,.08);telefon(T,1.5);kam((0,-1.40,.83),(0,-1.2,.42),64,0.,2.8)
        lamba('AREA',(0,-1.32,.62),.6,(170,190,220),.1,(rad(-25),0,0));ekrankose(T)
    S.view_settings.exposure=.7
exec('#'+KY.split('# ================= cizim')[1].replace("if SC in('el','motor'):ekrankose(M)","pass"))
