X0,Y0=34.1613,39.1533;kx=111320*math.cos(math.radians(Y0));ky=111000
def oku(f):
    for r in pq.read_table(f+'.pq').to_pylist():
        yield r,shapely.transform(shapely.from_wkb(r['geometry']),lambda a:(a-[X0,Y0])*[kx,ky])
KAM=D@V((-.35,-8.9,1.75))
cev=shapely.box(-120,-180,330,190) if not HAVA else shapely.box(-260,-300,480,420)
SK=[float(x) for x in sys.argv[6].split(',')] if len(sys.argv)>6 and ',' in sys.argv[6] else [22.5,46.5,1.95,95,8,18,27]
# ---------- yer
yollar=[];park=None
gen={'secondary':8,'tertiary':8.5,'residential':6.5}
for r,g in oku('yol'):
    if r['subtype']=='road' and g.intersects(cev):yollar.append(g.intersection(cev).buffer((10 if (r.get('names')or{}).get('primary')=='34. Sokak' else gen.get(r['class'],3))/2))
for r,g in oku('lu'):
    if (r.get('names')or{}).get('primary')=='Masal Parkı':park=g
yol=shapely.unary_union(yollar);kald=yol.buffer(2.6).difference(yol)
park=park.difference(yol.buffer(2.6))
def duz(ad,g,z,m,kal=0):
    q=G(ad,m)
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon' or p.area<.05:continue
        for t in shapely.constrained_delaunay_triangles(p).geoms:
            c=list(shapely.geometry.polygon.orient(t).exterior.coords)[:3];q.poly([V((x,y,z)) for x,y in c])
        if kal:
            for h in [p.exterior,*p.interiors]:
                c=list(h.coords)
                for a,b in zip(c,c[1:]):q.poly([V((*a,z-kal)),V((*b,z-kal)),V((*b,z)),V((*a,z))])
    return q.yap()
duz('zemin',cev.buffer(700),-.03,mat('toprak',(.2,.19,.15),.95,var=.3,vs=.3))
duz('asfalt',yol,0,mat('asfalt',(.15,.15,.152),.9,var=.22,vs=7,bump=(90,.6,False)))

KM=mat('kald',(.33,.31,.29),.85);n_=KM.node_tree.nodes;l_=KM.node_tree.links;br=n_.new('ShaderNodeTexBrick');tq=n_.new('ShaderNodeTexCoord');l_.new(tq.outputs['Object'],br.inputs['Vector'])
br.inputs['Color1'].default_value=(.36,.33,.3,1);br.inputs['Color2'].default_value=(.27,.235,.21,1);br.inputs['Mortar'].default_value=(.1,.095,.085,1);br.inputs['Scale'].default_value=2.2;br.inputs['Mortar Size'].default_value=.012
l_.new(br.outputs[0],n_['Principled BSDF'].inputs['Base Color']);bu=n_.new('ShaderNodeBump');bu.invert=True;bu.inputs['Distance'].default_value=.012;l_.new(br.outputs[1],bu.inputs['Height']);l_.new(bu.outputs[0],n_['Principled BSDF'].inputs['Normal'])
duz('kaldirim',kald,.13,KM,.13)
cim=mat('cimzemin',(.055,.09,.02),.95,var=.5,vs=1.5,bump=(30,1,False))
avlu=cev.difference(yol.buffer(2.55)).difference(park.buffer(.1))
avb=mat('avlu',(.25,.24,.225),.9,var=.35,vs=.9,bump=(50,.4,False));duz('avlu',avlu,.125,avb)
duz('park',park,.12,cim,.12)
sr=G('serit',mat('serit',(.7,.7,.68),.7))
for r,g in oku('yol'):
    if r['subtype']=='road' and r['class'] in('tertiary','secondary') and g.intersects(cev):
        for q in getattr(g.intersection(cev),'geoms',[g.intersection(cev)]):
            s=0
            while s+2<q.length:
                a,b=q.interpolate(s),q.interpolate(s+2);t=V((b.x-a.x,b.y-a.y,0)).normalized();n=V((-t.y,t.x,0));sr.box(V(((a.x+b.x)/2,(a.y+b.y)/2,0)),t,n,2,.13,.005,.012);s+=5
sr.yap()
# ---------- binalar
sv=G('siva',mat('siva',vc=True,ro=.85,var=.13,vs=.5,bump=(60,.15,False)));cr=G('cerceve',mat('pvc',vc=True,ro=.45));cam=G('cam',mat('cam',(.035,.05,.065),.06,var=.3,vs=.4));km=G('demir',mat('demir',vc=True,ro=.45));kr=G('kiremit',mat('kiremit',(.36,.1,.05),.85,var=.3,vs=2,bump=(14,1,False)));pr=G('perde',mat('perde',vc=True,ro=.9))
RENK=[(.68,.67,.64),(.6,.61,.62),(.7,.65,.55),(.55,.58,.62),(.72,.71,.69),(.62,.57,.48)];VUR=[(.3,.31,.33),(.42,.43,.45),(.36,.3,.25)]
# 34. Sokak: kat sayisi uydudaki cephe ve golge boyundan olculdu (zemin haric). renk: uyduda gorunen dogu cephesi. ad: haritadaki isyerinin turu (kisi/firma adi yazilmaz)
BYZ=(.74,.73,.71);GRI=(.55,.57,.6);AGRI=(.64,.65,.66);KREM=(.68,.57,.42)
ELLE={547:(5,BYZ,'FİZYOTERAPİ'),548:(5,GRI,0),549:(5,BYZ,0),538:(6,AGRI,0),539:(6,GRI,0),540:(5,BYZ,0),569:(4,KREM,0),543:(4,BYZ,'ZÜCCACİYE'),544:(3,KREM,0),545:(3,BYZ,0),546:(3,AGRI,0),537:(2,KREM,0),570:(4,AGRI,0),573:(4,AGRI,0),578:(4,AGRI,0),651:(4,GRI,0),652:(4,BYZ,0),572:(3,KREM,0),571:(2,BYZ,0),579:(3,AGRI,'REKLAM'),581:(3,GRI,0),582:(4,BYZ,0),621:(4,KREM,0),580:(3,BYZ,0),574:(5,GRI,0),577:(5,AGRI,0),576:(5,BYZ,0),583:(4,KREM,0),622:(3,KREM,0),623:(5,GRI,'MARKET'),618:(5,AGRI,0),514:(0,KREM,0),515:(0,KREM,0),516:(0,KREM,0),-1:(3,KREM,0)}
SK34=shapely.unary_union([g for r_,g in oku('yol') if (r_.get('names')or{}).get('primary')=='34. Sokak'])
_u=lambda x,y:(x/9.41-47.6,5.5-y/9.41)   # uydu karesi -> metre
KOSE=shapely.Polygon([_u(245,960),_u(368,886),_u(449,1068),_u(318,1145)])
Z=V((0,0,1))
DUK=['MARKET','FIRIN','BERBER','ECZANE','EMLAK','ÇAY EVİ','KASAP','MANAV','TERZİ','KIRTASİYE','ÇİĞ KÖFTE','PASTANE','TUHAFİYE','NALBUR','KURUYEMİŞ','LOKANTA'];ODAK=V((SK[0],SK[1],0))
def cephe(a,b,kat,renk,vur,zem,seed,dukkan,tabela=None):
    rn=random.Random(seed);u=(b-a);L=u.length;u.normalize();n=V((u.y,-u.x,0));KH=2.95;ZH=3.4;top=ZH+kat*KH
    sv.poly([a,b,b+Z*top,a+Z*top],renk)
    if L<2.6:return
    k=max(1,round(L/3.3));dx=L/k;tip=[rn.choice('ppbp') for _ in range(k)]
    if L>9 and 'b' not in tip:tip[k//2]='b'
    for f in range(kat):sv.box((a+b)/2+n*.03,u,n,L,.1,ZH+f*KH-.12,ZH+f*KH+.06,mix(renk,(1,1,1),.25))
    for i in range(k):
        m=a+u*dx*(i+.5)
        if tip[i]=='p' and i%3==0:sv.box(m-u*dx/2+n*.06,u,n,.5,.14,ZH,top,vur)
        for f in range(kat):
            z=ZH+f*KH;w=1.45 if tip[i]=='p' else 2.0;z0=z+(.95 if tip[i]=='p' else .1);z1=z+2.35;w=min(w,dx-.5)
            cam.poly([m-u*w/2+n*.015+Z*z0,m+u*w/2+n*.015+Z*z0,m+u*w/2+n*.015+Z*z1,m-u*w/2+n*.015+Z*z1])
            if rn.random()<.7:
                pw=rn.uniform(.25,.5)*w;q=m+u*(w/2-pw/2)*rn.choice((-1,1));pc=rn.choice(((.6,.58,.53),(.5,.45,.38),(.65,.65,.65)));pr.poly([q-u*pw/2+n*.018+Z*(z0+.03),q+u*pw/2+n*.018+Z*(z0+.03),q+u*pw/2+n*.018+Z*(z1-.03),q-u*pw/2+n*.018+Z*(z1-.03)],mix(pc,(.1,.12,.14),.45))
            ce=(.75,.75,.75)
            for s in(-1,0,1):cr.box(m+u*s*w/2+n*.03,u,n,.07,.09,z0,z1,ce)
            for zz in(z0,z1):cr.box(m+n*.03,u,n,w+.07,.09,zz-.035,zz+.035,ce)
            if tip[i]=='p':sv.box(m+n*.1,u,n,w+.25,.24,z0-.1,z0-.03,mix(renk,(1,1,1),.4))
            else:
                d=1.15;bw=min(dx-.15,2.9);sv.box(m+n*d/2,u,n,bw,d,z-.14,z+.02,mix(renk,(1,1,1),.2));o=m+n*d;t=rn.random()
                if t<.3: # camekanli balkon
                    sv.box(o-n*.05,u,n,bw,.1,z,z+.95,renk);cam.poly([o-u*bw/2+Z*(z+.95),o+u*bw/2+Z*(z+.95),o+u*bw/2+Z*(z+2.6),o-u*bw/2+Z*(z+2.6)])
                    for s in(-1,1):q=m+u*s*bw/2;sv.poly([q+Z*z,q+n*d+Z*z,q+n*d+Z*(z+.95),q+Z*(z+.95)],renk);cam.poly([q+Z*(z+.95),q+n*d+Z*(z+.95),q+n*d+Z*(z+2.6),q+Z*(z+2.6)])
                    for s in range(5):cr.box(o+u*(s/4-.5)*bw,u,n,.06,.06,z+.95,z+2.6,ce)
                    for zz in(z+.95,z+2.1,z+2.6):cr.box(o,u,n,bw,.07,zz-.03,zz+.03,ce)
                else:
                    kc=(.6,.6,.6) if t<.7 else (.08,.06,.05)
                    for zz in(z+.12,z+.95):
                        km.box(o,u,n,bw,.05,zz,zz+.05,kc)
                        for s in(-1,1):km.box(m+u*s*bw/2+n*d/2,n,u,d,.05,zz,zz+.05,kc)
                    for s in range(int(bw/.13)):km.box(o+u*(s*.13-bw/2),u,n,.022,.022,z+.12,z+.97,kc)
                    for s in(-1,1):
                        for e in range(8):km.box(m+u*s*bw/2+n*e*.14,u,n,.022,.022,z+.12,z+.97,kc)
                    if rn.random()<.45: # camasir
                        for e in range(rn.randint(3,6)):
                            x=rn.uniform(-.45,.4)*bw;pr.poly([o+n*.06+u*x+Z*(z+.3),o+n*.06+u*(x+.35)+Z*(z+.28),o+n*.06+u*(x+.35)+Z*(z+.93),o+n*.06+u*x+Z*(z+.93)],rn.choice(((.5,.06,.05),(.7,.7,.7),(.08,.15,.4),(.6,.45,.1),(.1,.3,.25))))
            if tip[i]=='p' and rn.random()<.22:
                q=m+u*min(1.15,dx/2-.3)+n*.2;cr.box(q,u,n,.75,.3,z+.2,z+.75,(.7,.7,.68));km.box(q+n*.16,u,n,.45,.02,z+.27,z+.68,(.12,.12,.12))
        # zemin kat
        w=dx-.5
        if (dukkan if tabela is None else (tabela and i==k//2)):
            cam.poly([m-u*w/2+n*.02+Z*.35,m+u*w/2+n*.02+Z*.35,m+u*w/2+n*.02+Z*2.5,m-u*w/2+n*.02+Z*2.5]);tc=rn.choice(((.5,.03,.03),(.03,.12,.35),(.55,.3,.03),(.05,.25,.1),(.12,.12,.13)));sv.box(m+n*.15,u,n,dx-.12,.3,2.6,3.25,tc)
            if (m-ODAK).length<95:
                ya=tabela or rn.choice(DUK);c_=bpy.data.curves.new('tb','FONT');c_.body=ya;c_.size=.42;c_.extrude=.015;c_.align_x='CENTER';c_.align_y='CENTER';c_.font=ft;c_.materials.append(bpy.data.materials['beyaz']);o_=bpy.data.objects.new('tb',c_);C.objects.link(o_);o_.matrix_world=Matrix.Translation(m+n*.32+Z*2.93)@Matrix.Rotation(math.atan2(u.y,u.x),4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Scale(min(1,(dx-.5)/(len(ya)*.29)),4)
            cr.box(m+u*w*.25+n*.05,u,n,w*.4,.06,.15,.35,(.25,.25,.25));km.box(m+u*w*.1+n*.1,u,n,.03,.05,1.0,1.4,(.7,.7,.7))
            if rn.random()<.55:
                for e in range(8):
                    x0_=(e/8-.5)*(dx-.3);x1_=((e+1)/8-.5)*(dx-.3);tcc=(.75,.73,.68) if e%2 else tc;kz=[m+u*x0_+n*.3+Z*2.62,m+u*x1_+n*.3+Z*2.62,m+u*x1_+n*1.45+Z*2.2,m+u*x0_+n*1.45+Z*2.2];pr.poly(kz,tcc);pr.poly([kz[3],kz[2],kz[2]-Z*.22,kz[3]-Z*.22],tcc)
            if rn.random()<.5:
                for e in range(rn.randint(2,4)):
                    x_=rn.uniform(-.4,.4)*dx;sv.box(m+u*x_+n*.75,u,n,.5,.4,.13,rn.uniform(.45,.8),rn.choice(((.5,.3,.12),(.5,.05,.04),(.1,.3,.1),(.55,.4,.05))))
            for s in(-1,0,1):cr.box(m+u*s*w/2+n*.04,u,n,.07,.08,.3,2.5,(.2,.2,.2))
        else:
            cam.poly([m-u*.7+n*.02+Z*1.1,m+u*.7+n*.02+Z*1.1,m+u*.7+n*.02+Z*2.5,m-u*.7+n*.02+Z*2.5])
            for s in range(8):km.box(m+u*(s*.2-.7)+n*.08,u,n,.02,.02,1.1,2.5,(.1,.1,.1))
    km.box(a+u*.18+n*.07,u,n,.09,.09,0,top,(.55,.55,.55))
def cati(p,z,rn,m,elle=False):
    c=V((p.centroid.x,p.centroid.y,0));o=p.buffer(.55,join_style='mitre')
    if o.geom_type!='Polygon':return
    k=[V((x,y,0)) for x,y in list(shapely.geometry.polygon.orient(o).exterior.coords)[:-1]];d=2.0
    sv.poly([q+Z*z for q in k][::-1],(.6,.58,.55));sv.poly([q+Z*(z+.2) for q in k],(.4,.2,.12))
    ic=p.buffer(-3.2,join_style='mitre')
    for a,b in zip(k,k[1:]+k[:1]):
        sv.poly([a+Z*z,b+Z*z,b+Z*(z+.2),a+Z*(z+.2)],(.65,.63,.6));f=.62
        a2=a+(c-a)*f;b2=b+(c-b)*f;m.poly([a+Z*(z+.2),b+Z*(z+.2),b2+Z*(z+.2+d),a2+Z*(z+.2+d)])
    m.poly([q+(c-q)*.62+Z*(z+.2+d) for q in k])
    if p.area>90 and not elle:
        for _ in range(rn.randint(1,4)):
            q=c+V((rn.uniform(-.3,.3)*p.area**.5,rn.uniform(-.3,.3)*p.area**.5,0));zz=z+.2+d
            if not p.buffer(-2.2).contains(shapely.Point(q.x,q.y)):continue
            cr.box(q+V((0,.9,0)),V((1,0,0)),V((0,1,0)),1.7,.5,zz+1.1,zz+1.6,(.72,.72,.72));cam.poly([q+V((-.9,-1,zz+.15)),q+V((.9,-1,zz+.15)),q+V((.9,.6,zz+1.2)),q+V((-.9,.6,zz+1.2))])
            for xx in(-.8,.8):cr.box(q+V((xx,.9,0)),V((1,0,0)),V((0,1,0)),.05,.05,zz,zz+1.1,(.5,.5,.5))
    for _ in range(6 if elle else 3):
        q=k[rn.randrange(len(k))];q=q+(c-q)*rn.uniform(.35,.6);sv.box(q,V((1,0,0)),V((0,1,0)),.7,.5,z+.5,z+3.1,(.45,.2,.13));cr.box(q,V((1,0,0)),V((0,1,0)),.85,.65,z+3.1,z+3.2,(.5,.5,.5))
camera2=shapely.Point(KAM.x,KAM.y);bak=shapely.Point(B.x,B.y)
say=0
for i,(r,g) in [*enumerate(oku('bina')),(-1,({},KOSE))]:
    g=g.simplify(.3)
    if g.geom_type!='Polygon' or not g.intersects(cev) or g.area<12 or g.intersects(camera2.buffer(10)):continue
    v=V((g.centroid.x-KAM.x,g.centroid.y-KAM.y,0));bk=V((B.x-KAM.x,B.y-KAM.y,0));aci=math.degrees(v.angle(bk))
    if MOD=='kus' and (aci>62 or v.length>260):continue
    if MOD=='sokak' and (g.centroid.x<-45 or v.length>230):continue
    rn=random.Random(i*13+5);kat=0 if g.area<45 else rn.choice((4,4,5,5)) if g.area>150 else rn.choice((2,3,4));renk=rn.choice(RENK);vur=rn.choice(VUR);k=[V((x,y,0)) for x,y in list(shapely.geometry.polygon.orient(g).exterior.coords)[:-1]];el=ELLE.get(i)
    if el:kat,renk=el[:2];vur=(.33,.34,.36)
    for j,(a,b) in enumerate(zip(k,k[1:]+k[:1])):cephe(a,b,kat,renk,vur,0,i*50+j,g.area>130 and yol.distance(g)<9,None if not el else (el[2] if el[2] and (b-a).length>7 and ((SK34 if i!=623 else yol).distance(shapely.LineString([a.xy,b.xy]).centroid)<(16 if i!=623 else 9)) else ''))
    if i in(570,573):sv.poly([q+Z*(3.4+kat*2.95+.02) for q in k],(.6,.59,.57))
    else:cati(g,3.4+kat*2.95,rn,kr,bool(el));say+=1
print('bina',say,'yuz',len(sv.f)+len(cr.f)+len(km.f))
for q in(sv,cr,cam,km,kr,pr):q.yap()
# ---------- bitki
def yaprakmat(ad,c,t=.35):return mat(ad,c,.55,vc=True,trans=t)
def kume(ad,m,n,boy,en,renkler,sek,kat=1):
    g=G(ad,m)
    for _ in range(n):
        p=sek();d=V((R(-1,1),R(-1,1),R(-.6,1))).normalized();u=d.cross(V((R(-1,1),R(-1,1),R(-1,1)))).normalized();L=boy*R(.7,1.25);w=en*R(.7,1.2);c=mix(random.choice(renkler),(0,0,0),R(0,.3));nn=d.cross(u)
        g.poly([p,p+d*L*.45+u*w+nn*L*.06,p+d*L,p+d*L*.45-u*w+nn*L*.06],c)
    return g
yp=yaprakmat('yap',(.1,.2,.04))
def topk(r,kac,sq=1.0):
    k=[(V((R(-1,1)*r*.7,R(-1,1)*r*.7,R(-.8,.8)*r*sq)),R(.35,.6)*r) for _ in range(kac)]
    def s():
        c,q=random.choice(k);d=V((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();return c+d*q*R(.7,1.05)
    return s
def agac(ad,r,h,ren,n,boy,en):
    s=topk(r,16,.95);g=kume(ad,yp,n,boy,en,ren,lambda:s()+V((0,0,h)));go=G(ad+'g',odun,True);boru(go,egri([V((0,0,-.2)),V((.06,.03,h*.4)),V((0,0,h*.95))],6),lambda t:.17*(1-t)+.05,lambda t:(1,1,1),10)
    for _ in range(9):
        a=R(0,6.3);boru(go,egri([V((0,0,h*R(.45,.7))),V((math.cos(a)*r*.35,math.sin(a)*r*.35,h*.85)),V((math.cos(a)*r*.7,math.sin(a)*r*.7,h+R(-.2,.5)*r))],6),lambda t:.06*(1-t)+.012,lambda t:(1,1,1),7)
    return g.yap(False),go.yap(False)
YS=[(.06,.15,.025),(.09,.2,.03),(.045,.11,.025)];KS=[(.45,.015,.02),(.6,.03,.03),(.33,.01,.02)]
A1=agac('ihlamur',2.6,4.6,YS,26000,.17,.055);A2=agac('mese',2.2,4.2,[(.04,.1,.03),(.06,.13,.04)],24000,.15,.045);
def akca():
    g=G('akca',yp);go=G('akcag',odun,True)
    for _ in range(9):
        a=R(0,6.3);u=[V((0,0,0)),V((math.cos(a)*.15,math.sin(a)*.15,.6)),V((math.cos(a)*R(.3,.6),math.sin(a)*R(.3,.6),R(1.1,1.7))),V((math.cos(a)*R(.5,1.05),math.sin(a)*R(.5,1.05),R(1.4,2.3)))];e=egri(u,8);boru(go,e,lambda t:.028*(1-t)+.006,lambda t:(1,1,1),6)
        for _ in range(26):
            m=e[random.randrange(9,len(e))]+V((random.gauss(0,.2),random.gauss(0,.2),random.gauss(.03,.12)));rk=random.choice(KS)
            for _ in range(75):
                p=m+V((random.gauss(0,.13),random.gauss(0,.13),random.gauss(0,.035)));b=R(0,6.3);c=mix(rk,(.9,.12,.08),R(0,.35))
                for w in(-.75,0,.75):
                    d=V((math.cos(b+w),math.sin(b+w),-.35));n_=V((-d.y,d.x,0))*.009;ln=.062 if w==0 else .045;g.poly([p,p+d*ln*.5+n_,p+d*ln,p+d*ln*.5-n_],c)
    return g.yap(False),go.yap(False)
KS=[(.62,.03,.05),(.75,.06,.07),(.45,.02,.03)];AK=akca()
def ladin(ad,h,r,ren,n):
    g=G(ad,yp);dal=[];kt=int(8+h*1.3);q=1 if h<2.6 else 2.4
    for i in range(kt):
        t=i/(kt-1);z=h*(.05+.9*t);say=max(4,int(9*(1-t)+4));L=r*(1-t)**.85+.07*h
        for j in range(say):
            a=j*6.283/say+i*2.1+R(-.2,.2);l=L*R(.72,1.12);d=V((math.cos(a),math.sin(a),.12+.5*t));dal.append((V((0,0,z+R(-.03,.03)*h)),d,l,z))
            for sg in(-1,1):
                for f in(.4,.62,.8):
                    dd=V((math.cos(a+sg*.75),math.sin(a+sg*.75),.1+.4*t));dal.append((V((0,0,z))+d*l*f+V((0,0,-.1*l*f*f)),dd,l*(1-f)*.75+.04*q,z))
    dal.append((V((0,0,h*.9)),V((0,0,1)),h*.14,h));top=sum(x[2] for x in dal);sr=[x[2]/top for x in dal]
    for (p0,d,l,z),w in zip(dal,sr):
        for _ in range(int(n*w)):
            f=R(.05,1);p=p0+d*l*f+V((0,0,-.1*l*f*f));y=V((random.gauss(0,1),random.gauss(0,1),random.gauss(0.25,1))).normalized();e=(d*.55+y).normalized();u=e.cross(Z+V((.01,0,0))).normalized()*.0045*q
            ic=(p.xy.length/(r+.01));c=mix(random.choice(ren),(.01,.03,.02),max(0,.75-ic*1.1));ln=R(.032,.055)*q;g.poly([p-u,p+u,p+e*ln+u*.4,p+e*ln-u*.4],c)
    return g.yap(False)
MS=[(.27,.43,.42),(.36,.53,.51),(.2,.35,.33)]
L1=ladin('mavi',1.75,.95,MS,150000);L2=ladin('mavi2',.8,.62,MS,70000);L3=ladin('cam',7,2.1,[(.035,.09,.04),(.05,.12,.05)],150000)
def cali(ad,ren,n,boy,en,r=.55):s=topk(r,9,.75);return kume(ad,yp,n,boy,en,ren,lambda:s()+V((0,0,r*.8))).yap(False)
C1=cali('c1',YS,7000,.075,.026);C2=cali('c2',[(.13,.05,.035),(.09,.1,.03),(.2,.08,.05)],7000,.06,.02);C3=cali('c3',[(.55,.42,.02),(.4,.4,.03),(.12,.2,.03)],7000,.075,.013);C4=cali('c4',[(.03,.085,.02),(.045,.11,.03)],11000,.07,.026,.8)
ot=G('ot',yp)
for _ in range(70):
    a=R(0,6.3);p=V((R(-.18,.18),R(-.18,.18),0));h=R(.04,.13);d=V((math.cos(a),math.sin(a),0))*h*R(.1,.6);u=V((-math.sin(a),math.cos(a),0))*.006;c=mix((.08,.17,.02),(.2,.24,.06),R(0,1)**2);ot.poly([p-u,p+u,p+d*.4+Z*h*.6+u*.7,p+d+Z*h,p+d*.4+Z*h*.6-u*.7],c)
OT=ot.yap(False)
ty=lambda x,y,z=.1:D@V((x,y,z))
for _ in range(12000):
    x,y=R(-7,7),-7.6+R(0,1)**1.3*22
    q=ty(x,y)
    if park.contains(shapely.Point(q.x,q.y)):koy(OT,q,R(0,6.3),R(.8,1.5))
# kayalar
kym=mat('kaya',(.24,.19,.16),.9,var=.45,vs=4,bump=(14,1,False))
def kaya(sd):
    b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=4,radius=.3)
    for v in b.verts:q=v.co*3+V((sd*9,0,0));v.co*=1+.38*noise.noise(q)+.12*noise.noise(q*3)+.05*noise.noise(q*8);v.co.z*=.7
    m=bpy.data.meshes.new('k');b.to_mesh(m);m.materials.append(kym);m.polygons.foreach_set('use_smooth',[True]*len(m.polygons));return m
KY=[kaya(i) for i in range(4)]
for i in range(17):a=R(0,6.3);koy(KY[i%4],ty(.75+math.cos(a)*R(.3,1.5),-.3+math.sin(a)*R(.25,.9),.12),R(0,6),R(.45,1.05))
def ek(ms,x,y,s=1,z=.08):
    q=ty(x,y,z)
    for m in(ms if isinstance(ms,tuple) else(ms,)):koy(m,q,R(0,6.3) if not isinstance(ms,tuple) else x*7%6.3,s)
ek(L1,2.75,-2.9,.72);ek(L2,-1.7,-4.2,1.0);ek(L2,-.75,-3.9,.75);ek(L2,.55,-3.8,.62);ek(L2,-1.25,-2.9,.8);ek(L2,2.9,-1.0,1.0)
for x,y,s in((-2.7,1.5,1),(-3.6,.6,.85),(1.0,3.0,1.0),(2.6,3.6,1.15),(-1.2,3.4,.9),(4.2,2.6,1.0),(-1.9,2.6,.95)):ek(AK,x,y,s)
for _ in range(230):
    x,y=R(-5.5,5.5),R(-4.6,4.8)
    if abs(x-1.0)<.95 and -1.4<y<.9 or (x-1.95)**2+(y+.6)**2<.6 or y<-1.9 and (abs(x)<R(.2,1.3) or random.random()<.35) or abs(x-1.62)<.75 and -3.6<y<-1.7:continue
    ek(random.choice((C1,C2,C2,C3,C1)),x,y,R(.55,.95) if y>-1.9 else R(.3,.55))
for i in range(26):ek(C4,-9+i*.75,6.2+.3*math.sin(i),R(.95,1.2))
for x,y in((-5.4,5.8),(6.5,9),(-9.5,9)):ek(L3,x,y,R(.85,1.1))
for i,(x,y) in enumerate(((4.9,9.5),(9,9),(-13,10))):ek(A1 if i%2 else A2,x,y,R(.75,1.0))
for r,g in oku('arazi'):
    if g.geom_type=='Point' and g.distance(bak)>14 and g.intersects(cev):koy(A1[0],(g.x,g.y,0),R(0,6));koy(A1[1],(g.x,g.y,0))
# kaldirim agaclari
for r,g in oku('yol'):
    if r['subtype']=='road' and r['class'] in('tertiary','residential') and g.intersects(shapely.box(85,-90,300,150)):
        g=g.intersection(shapely.box(85,-90,300,150))
        for q in getattr(g,'geoms',[g]):
            s=9
            while s<q.length:
                a,b=q.interpolate(s),q.interpolate(s+.5);t=V((b.x-a.x,b.y-a.y,0)).normalized();n=V((-t.y,t.x,0))*random.choice((-1,1))*6.1;p=shapely.Point(a.x+n.x,a.y+n.y)
                if kald.contains(p) and p.distance(bak)>16:
                    for m in random.choice((A1,A2)):koy(m,(p.x,p.y,.1),s,.72)
                s+=R(9,15)
# aydinlatma diregi
lm=G('lamba',mat('galv',(.42,.43,.44),.4,met=.6),True);boru(lm,[V((0,0,0)),V((0,0,4)),V((0,0,8.6))],lambda t:.09-.03*t,lambda t:(1,1,1));lm.yap().matrix_world=D@Matrix.Translation(V((3.1,6.5,0)))
# 34. Sokak agaclari, uydudaki yerlerinde
for x,y,t,sc in((1160,740,L3,1.1),(790,735,L3,.9),(800,810,L3,1),(850,875,A2,.8),(1150,925,A2,.9),(1270,905,A1,.7),(1365,815,A2,.9),(1560,725,A1,.65),(1605,690,A1,.7),(590,1062,A1,.6),(480,1090,A1,.55),(385,1180,A2,.7),(1100,1165,A2,.45)):
    p=_u(x,y)
    if shapely.Point(p).distance(yol)<.5:p=min(((p[0]+dx_*.5,p[1]+dy_*.5) for dx_ in range(-8,9) for dy_ in range(-8,9) if not yol.buffer(.6).contains(shapely.Point(p[0]+dx_*.5,p[1]+dy_*.5))),key=lambda q:(q[0]-p[0])**2+(q[1]-p[1])**2,default=p)
    for m_ in(t if isinstance(t,tuple) else(t,)):koy(m_,(*p,.1),x*7%6.3,sc)
exec(open('sokak.py').read())
# ---------- gok + gunes
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;bg=n['Background']
tc=n.new('ShaderNodeTexCoord');sx=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Generated'],sx.inputs[0])
rp=n.new('ShaderNodeValToRGB');l.new(sx.outputs['Z'],rp.inputs[0]);e=rp.color_ramp.elements;e[0].position=0;e[0].color=(.5,.66,.86,1);e[1].position=.75;e[1].color=(.045,.15,.46,1);q=e.new(.25);q.color=(.16,.36,.74,1)
mx=n.new('ShaderNodeMath');mx.operation='ADD';mx.inputs[1].default_value=.22;l.new(sx.outputs['Z'],mx.inputs[0]);cb=n.new('ShaderNodeCombineXYZ')
for i,k in enumerate('XY'):
    d=n.new('ShaderNodeMath');d.operation='DIVIDE';l.new(sx.outputs[k],d.inputs[0]);l.new(mx.outputs[0],d.inputs[1]);l.new(d.outputs[0],cb.inputs[i])
cb.inputs[2].default_value=3.7;nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.7;nz.inputs['Detail'].default_value=12;nz.inputs['Roughness'].default_value=.56;l.new(cb.outputs[0],nz.inputs['Vector'])
cr2=n.new('ShaderNodeValToRGB');l.new(nz.outputs[0],cr2.inputs[0]);cr2.color_ramp.elements[0].position=.5;cr2.color_ramp.elements[1].position=.66
mm=n.new('ShaderNodeMix');mm.data_type='RGBA';l.new(cr2.outputs[0],mm.inputs[0]);l.new(rp.outputs[0],mm.inputs[6]);mm.inputs[7].default_value=(.95,.96,1,1);l.new(mm.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=.95
su=bpy.data.lights.new('g','SUN');su.energy=4.2;su.angle=.012;su.color=(1,.93,.82);o=bpy.data.objects.new('g',su);C.objects.link(o)
gd=V((-.47,.88,-1.07)) if MOD=='sokak' else D.to_3x3()@V((.62,.95,-.95));  # sokakta gunes uydudaki yonde
o.rotation_euler=gd.to_track_quat('-Z','Y').to_euler()
# ---------- kamera
c=bpy.data.cameras.new('k');k=bpy.data.objects.new('k',c);C.objects.link(k);S.camera=k;c.sensor_fit='VERTICAL';c.sensor_height=36;c.lens=30
k.rotation_euler=(D@V((.12,0,2.75))-KAM).to_track_quat('-Z','Y').to_euler();k.location=KAM;c.dof.use_dof=not HAVA;c.dof.focus_distance=8;c.dof.aperture_fstop=5.6

if HAVA:
    P=V((-34,86,27));k.location=P;c.lens=27;k.rotation_euler=(V((52,6,4))-P).to_track_quat('-Z','Y').to_euler();l3=n.new('ShaderNodeOutputWorld') if 0 else None
if MOD=='sokak':
    P=V(SK[:3]);k.location=P;c.lens=SK[6];k.rotation_euler=(V(SK[3:6])-P).to_track_quat('-Z','Y').to_euler();c.dof.use_dof=False
S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=SPP;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=5;cy.transparent_max_bounces=4;cy.use_adaptive_sampling=True
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.25
S.render.resolution_x=W;S.render.resolution_y=H;S.render.filepath=OUT;bpy.ops.render.render(write_still=True)
