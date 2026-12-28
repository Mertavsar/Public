UX=V((1,0,0));UY=V((0,1,0))
rs=random.Random(11);U=rs.uniform
# ---- araba
boya=lambda c:mat('boya',c,.28,coat=1,met=0)
lastik=mat('lastik',(.012,.012,.013),.8);jant=mat('jant',(.45,.45,.47),.3,met=.9);acam=mat('acam',(.008,.012,.015),.04);siy=mat('siyah',(.015,.015,.016),.5);far=mat('far',(.75,.78,.8),.08,coat=1);stop=mat('stop',(.4,.005,.005),.15,coat=1);plk=mat('plaka',(.8,.8,.8),.5)
def pah(o,w,s=3):
    m=o.modifiers.new('b','BEVEL');m.width=w;m.segments=s;m.limit_method='ANGLE';m.angle_limit=.4;m.harden_normals=False
    o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));return o
def araba(tip,c):
    pr=[];L={'sedan':4.45,'hb':3.95,'van':4.5}[tip];x0=-L/2;x1=L/2
    ust={'sedan':[(x0,.82),(x0+.12,1.0),(x0+.95,1.06),(x1-1.25,1.0),(x1-.2,.84),(x1,.68)],'hb':[(x0,.9),(x0+.06,1.08),(x0+.5,1.1),(x1-1.05,1.02),(x1-.15,.86),(x1,.7)],'van':[(x0,.95),(x0+.03,1.12),(x0+.4,1.14),(x1-1.0,1.08),(x1-.12,.88),(x1,.7)]}[tip]
    tek=(x1-.83,x0+.8);alt=[(x1-.02,.32)]
    for cx in tek:alt+=[(cx+.37*math.cos(a),.3+.37*math.sin(a)) for a in [math.radians(i*20) for i in range(10)]]
    alt+=[(x0+.02,.34)];pr=ust+alt;w=.84
    def lof(ad,m,pts,wf):
        g=G(ad,m);A=[V((x,-wf(x,z),z)) for x,z in pts];B_=[V((x,wf(x,z),z)) for x,z in pts];n=len(pts)
        for i in range(n):j=(i+1)%n;g.poly([A[i],A[j],B_[j],B_[i]][::-1])
        return g,A,B_
    m=boya(c);g,A,B_=lof('kasa',m,pr,lambda x,z:w-.05*max(0,(abs(x)-L/2+.7)/.7)**2-(.03 if z>.9 else 0)-(.02 if z<.4 else 0))
    g.poly(A);g.poly(B_[::-1]);o1=g.yap(False)
    # birlesik koselerde pah icin ayni noktalari kaynat
    b=bmesh.new();b.from_mesh(o1.data);bmesh.ops.remove_doubles(b,verts=b.verts,dist=.001);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o1.data)
    kab={'sedan':((x0+.75,x0+1.35),(x1-1.95,x1-1.2),1.42),'hb':((x0+.12,x0+.45),(x1-1.75,x1-.98),1.47),'van':((x0+.05,x0+.2),(x1-1.6,x1-.9),1.78)}[tip];(a0,a1),(b1,b0),zt=kab;zb=1.03
    q=[(a0,zb),(a1,zt),(b1,zt),(b0,zb)];wt=lambda x,z:.78-.17*(z-zb)/(zt-zb)
    g,A,B_=lof('kabin',acam,q,wt);g.poly(A);g.poly(B_[::-1]);o2=g.yap(False)
    g=G('tavan',m);wx=wt(0,zt)+.012;T_=[V((a1-.03,-wx,zt-.03)),V((b1+.03,-wx,zt-.03)),V((b1+.03,wx,zt-.03)),V((a1-.03,wx,zt-.03))];g.poly([p+Z*.055 for p in T_]);g.poly(T_[::-1])
    for i in range(4):j=(i+1)%4;g.poly([T_[i],T_[j],T_[j]+Z*.055,T_[i]+Z*.055])
    def dir_(xa,za,xb,zb_,k,mm=g):
        for s in(-1,1):
            p=V((xa,s*(wt(0,za)+.008),za));r_=V((xb,s*(wt(0,zb_)+.008),zb_));u=V((k,0,0));f=[p-u,p+u,r_+u,r_-u];mm.poly(f if s<0 else f[::-1]);mm.poly([x_-V((0,s*.05,0)) for x_ in(f[::-1] if s<0 else f)])
    dir_(a0,zb,a1,zt,.07);dir_(b0,zb,b1,zt,.045);mid=(a1+b1)/2;dir_(mid,zb,mid,zt,.045)
    if tip!='sedan':dir_(a1+.35,zb,a1+.3,zt,.05)
    o3=g.yap(False)
    d=G('det',siy);
    for s in(-1,1):
        d.box(V((x0+L/2,s*w*.995,0)),UX,UY,L-1.0,.03,.5,.56);d.box(V((b0-.12,s*(w+.07),0)),UX,UY,.1,.2,1.02,1.15)
        for x in(mid,b0-.12,a0+.5):d.box(V((x,s*(w-.001),0)),UX,UY,.012,.01,.42,.98)
        for x in(mid+.13,a0+.62):d.box(V((x,s*(w-.02),0)),UX,UY,.16,.06,.86,.89)
    d.box(V((x1-.0,0,0)),UX,UY,.05,1.0,.42,.6);d.box(V((0,0,0)),UX,UY,L-.3,1.45,.2,.42)
    o4=d.yap(False);f1=G('far',far);f2=G('stop',stop);p_=G('plk',plk)
    for s in(-1,1):f1.box(V((x1-.03,s*.58,0)),UX,UY,.1,.34,.62,.76);f2.box(V((x0+.04,s*.66,0)),UX,UY,.1,.26,.68,.9)
    for x in(x1+.03,x0-.015):p_.box(V((x,0,0)),UX,UY,.02,.5,.47,.58)
    ob=[pah(o1,.045),pah(o2,.03),pah(o3,.02,2),o4,pah(f1.yap(False),.02,2),pah(f2.yap(False),.02,2),p_.yap(False)]
    t=G('lst',lastik,True);j_=G('jnt',jant)
    for cx in tek:
        for s in(-1,1):
            ks=[(.0,.3-.1),(.02,.3),(.18,.3),(.2,.2)];P=[[V((cx+r_*math.cos(a),s*(w-.02-y),.3+r_*math.sin(a))) for a in [2*math.pi*i/24 for i in range(24)]] for y,r_ in ks];t.grid(P,[[(1,1,1)]*24]*4,kapali=True)
            j_.poly([V((cx+.2*math.cos(a),s*(w-.03),.3+.2*math.sin(a))) for a in [2*math.pi*i/20 for i in range(20)]][::s])
            for i in range(5):
                a=i*1.2566;q_=V((math.cos(a),0,math.sin(a)));d2=G('x',siy);cn=V((cx,s*(w-.026),.3))+q_*.13;e1=V((-q_.z,0,q_.x))*.035;t.poly([cn-e1-q_*.05,cn+e1-q_*.05,cn+e1+q_*.05,cn-e1+q_*.05][::s])
    ob+=[t.yap(False),j_.yap(False)]
    # pahlari uygula: hepsi tek koleksiyon ornegi
    kl=bpy.data.collections.new('araba');[kl.objects.link(o) for o in ob];return kl
RN=[(.72,.72,.72),(.7,.7,.7),(.3,.31,.33),(.03,.03,.035),(.42,.015,.015),(.02,.07,.22),(.5,.48,.42),(.1,.12,.13)]
ARB=[araba(t,c) for t,c in(('sedan',RN[0]),('hb',RN[1]),('van',RN[0]),('sedan',RN[2]),('hb',RN[4]),('sedan',RN[5]),('hb',RN[3]),('sedan',RN[6]),('van',RN[7]),('hb',RN[2]))]
def kk(kl,p,r):
    o=bpy.data.objects.new('ar',None);o.instance_type='COLLECTION';o.instance_collection=kl;o.location=p;o.rotation_euler=(0,0,r);C.objects.link(o)
# ---- sokak esyasi
direk=G('sdirek',mat('sdirek',(.33,.34,.35),.45,met=.5),True);tas=G('bordur',mat('bordur',vc=True,ro=.9,var=.2,vs=3));eh=G('esya',mat('esya',vc=True,ro=.45,var=.1));cz=G('cizgi',mat('cizgi',(.68,.68,.66),.75,var=.35,vs=6));kpk=G('kapak',mat('kapak',(.04,.04,.042),.7,bump=(60,1,False)));yama=G('yama',mat('yama',vc=True,ro=.9,bump=(120,.3,False)));ampul=G('ampul',mat('ampul',(.8,.8,.75),.3));tel=G('tel',siy)
kut=shapely.box(-130,-130,200,170) if HAVA else shapely.box(-60,-150,230,130);dolu=[(V((SK[0],SK[1],0)),3.2),(V((SK[0],SK[1],0))+(V((SK[3]-SK[0],SK[4]-SK[1],0)).normalized()*4.5),1.6)]
def uygun(p,r):
    if any((p-q).length<r+s for q,s in dolu):return False
    dolu.append((p.copy(),r));return True
bin_=shapely.unary_union([g for _,g in oku('bina')])
# bordur taslari
for h in getattr(yol,'geoms',[yol]):
    for c_ in[h.exterior,*h.interiors]:
        c_=c_.intersection(kut)
        for q in getattr(c_,'geoms',[c_]):
            if q.geom_type not in('LineString','LinearRing'):continue
            s=0;i=0
            while s+.95<q.length:
                a,b=q.interpolate(s),q.interpolate(s+.93);a=V((a.x,a.y,0));b=V((b.x,b.y,0));u=(b-a);
                if u.length>.5:u.normalize();n=V((-u.y,u.x,0));k_=.36+.05*math.sin(i*7.7);tas.box((a+b)/2,u,n,(b-a).length,.2,-.02,.155,(k_,k_*.97,k_*.92))
                s+=.95;i+=1
adl=[]
for r,g in oku('yol'):
    if r['subtype']!='road' or not g.intersects(kut):continue
    ad=(r.get('names')or{}).get('primary');cls=r['class'];s34=ad=='34. Sokak';gn=10 if s34 else gen.get(cls,3);g=g.intersection(kut)
    for q in getattr(g,'geoms',[g]):
        if q.length<12:continue
        def yer(s,d):
            a,b=q.interpolate(max(0,s-.4)),q.interpolate(min(q.length,s+.4));u=V((b.x-a.x,b.y-a.y,0)).normalized();p=V(((a.x+b.x)/2,(a.y+b.y)/2,0));return p+V((-u.y,u.x,0))*d,u
        oz=[o for r2,o in oku('yol') if r2['subtype']=='road' and not o.equals(g) and o.distance(q)<1 and r2['id']!=r['id']]
        kav=[shapely.Point(q.coords[0]),shapely.Point(q.coords[-1])]
        for sg in(-1,1):
            s=U(6,9)
            while s<q.length-7:
                p,u=yer(s,sg*(gn/2-1.02));sp_=shapely.Point(p.x,p.y)
                if rs.random()<((.62 if sg>0 else .4) if s34 else .8 if cls=='residential' and sg>0 or cls=='tertiary' else .0) and all(k_.distance(sp_)>8 for k_ in kav) and all(o.distance(sp_)>5.2 for o in oz) and uygun(p,2.35):
                    kk(rs.choice(ARB),p,math.atan2(u.y,u.x)+(0 if sg<0 else math.pi)+U(-.02,.02))
                s+=U(5.0,7.5)
            s=U(4,12)
            while s<q.length-4:   # aydinlatma
                p,u=yer(s,sg*(gn/2+.45));sp_=shapely.Point(p.x,p.y)
                if sg>0 and not yol.contains(sp_) and bin_.distance(sp_)>1 and uygun(p,.3):
                    n=V((u.y,-u.x,0))*sg;boru(direk,[p,p+Z*.35,p+Z*.36,p+Z*4,p+Z*7.4],lambda t:.11 if t<.4 else .075-.025*t,lambda t:(1,1,1),10);boru(direk,egri([p+Z*7.3,p+Z*7.9+n*.4,p+Z*8.1+n*1.5],8),lambda t:.04,lambda t:(1,1,1),8);direk.box(p+n*1.75,n,u,.75,.24,8.05,8.16);ampul.poly([p+n*1.75+n*a_*.33+u*b_*.1+Z*8.045 for a_,b_ in((-1,-1),(-1,1),(1,1),(1,-1))])
                s+=26
            s=U(10,20)
            while s<q.length-6:   # cop, bank, baba
                p,u=yer(s,sg*(gn/2+.7));sp_=shapely.Point(p.x,p.y);n=V((-u.y,u.x,0))*sg;t=rs.random()*(.35 if s34 else 1)
                if not yol.buffer(.2).contains(sp_) and bin_.distance(sp_)>.7 and uygun(p,.8):
                    if t<.35:
                        eh.box(p,u,n,1.25,.95,.25,1.15,(.03,.16,.07));eh.box(p,u,n,1.32,1.02,1.15,1.26,(.02,.1,.045))
                        for a_ in(-.5,.5):eh.box(p+u*a_,u,n,.1,.7,.13,.25,(.02,.02,.02))
                    elif t<.7:
                        for a_ in range(4):eh.box(p+n*(a_*.11-.16),u,n,1.7,.09,.55,.59,(.24,.11,.045))
                        for a_ in range(3):eh.box(p+n*.26,u,n,1.7,.035,.68+a_*.13,.78+a_*.13,(.24,.11,.045))
                        for a_ in(-.65,.65):eh.box(p+u*a_,u,n,.06,.5,.13,.56,(.03,.03,.03));eh.box(p+u*a_+n*.28,u,n,.06,.04,.5,1.08,(.03,.03,.03))
                    else:
                        for a_ in range(3):boru(direk,[p+u*a_*.9+Z*.1,p+u*a_*.9+Z*.8,p+u*a_*.9+Z*.88],lambda t:.055*(1 if t<.9 else .5),lambda t:(1,1,1),10)
                s+=U(13,22)
        s=U(5,10)
        while s<q.length-4:
            p,u=yer(s,U(-1,1)*gn*.25);n=V((-u.y,u.x,0))
            if rs.random()<.5:kpk.poly([p+V((.33*math.cos(a),.33*math.sin(a),.009)) for a in [i*.349 for i in range(18)]])
            else:k_=U(.11,.14);a_,b_=U(.7,2.8),U(.4,1);yama.poly([p+u*x*a_+n*y*b_+Z*.004 for x,y in((-1,-1),(1,-.95),(.97,1),(-1,.93))],(k_,k_,k_*1.03))
            s+=U(5,11)
        # yaya gecidi
        if cls=='tertiary' and q.length>30:
            for s0 in(6.5,):
                for i in range(int(gn/.9)):p,u=yer(s0,-gn/2+.55+i*.9);n=V((-u.y,u.x,0));cz.box(p,u,n,2.9,.48,.004,.011)
        if cls=='tertiary' and not HAVA:
            s=20
            while s<q.length-10:
                if rs.random()<.3:
                    p,u=yer(s,-1.6)
                    if uygun(p,2.4):kk(rs.choice(ARB),p,math.atan2(u.y,u.x))
                s+=18
        if ad and ad not in adl:
            p,u=yer(4.5,-(gn/2+1.2));sp_=shapely.Point(p.x,p.y)
            if not yol.contains(sp_) and bin_.distance(sp_)>.3:
                adl.append(ad);boru(direk,[p,p+Z*1.5,p+Z*2.9],lambda t:.035,lambda t:(1,1,1),8);eh.box(p,u,V((-u.y,u.x,0)),1.5,.03,2.45,2.85,(.02,.07,.3))
                for yy in(0,math.pi):
                    c_=bpy.data.curves.new('lv','FONT');c_.body=ad.replace('Şehit ','Şht. ').replace('Caddesi','Cad.').replace('Bulvarı','Blv.');c_.size=.4;c_.align_x='CENTER';c_.align_y='CENTER';c_.font=ft;c_.materials.append(bpy.data.materials['beyaz']);o=bpy.data.objects.new('lv',c_);C.objects.link(o);bpy.context.view_layer.update();sc=min(.42,1.38/max(.1,o.dimensions.x))
                    o.matrix_world=Matrix.Translation(p+Z*2.65)@Matrix.Rotation(math.atan2(u.y,u.x)+yy,4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Translation(V((0,0,.02)))@Matrix.Scale(sc,4)
# trafik isigi, kavsak
for (x,y) in((88,14),(103,-1),(92,-9)):
    p=V((x,y,0))
    if yol.contains(shapely.Point(x,y)):
        k_=shapely.ops.nearest_points(yol.boundary,shapely.Point(x,y))[0];p=V((k_.x,k_.y,0))
    boru(direk,[p,p+Z*2,p+Z*3.4],lambda t:.055,lambda t:(1,1,1),10);d_=(V((97,3,0))-p).normalized();n=V((-d_.y,d_.x,0))
    eh.box(p+d_*.16,n,d_,.3,.2,2.5,3.35,(.02,.02,.02))
    for i,c_ in enumerate(((.02,.6,.1),(.12,.09,.01),(.14,.01,.01))):kure(eh,p+d_*.27+Z*(2.66+i*.265),.1,c_,(1,1,1),12)
# park citi: alcak calI + demir korkuluk
km2=G('korkuluk',mat('kork',(.02,.05,.03),.45))
for pg in getattr(park,'geoms',[park]):
    q=pg.exterior;s=0
    while s<q.length:
        a,b=q.interpolate(s),q.interpolate(s+2.4);a=V((a.x,a.y,0));b=V((b.x,b.y,0));m_=(a+b)/2;s+=2.4
        if not kut.contains(shapely.Point(m_.x,m_.y)) or (m_-B).length<9 or (a-b).length<1:continue
        u=(b-a).normalized();ic=V((-u.y,u.x,0))*(1 if q.is_ccw else -1);a=a+ic*.25;b=b+ic*.25;m_=(a+b)/2
        for zz in(.3,.95):km2.box(m_,u,ic,(b-a).length,.04,zz,zz+.045)
        for i in range(17):km2.box(a+(b-a)*i/17,u,ic,.02,.02,.13,1.08 if i else 1.15)
        if (m_-(P2 if (P2:=KAM) else KAM)).length>7:
            for t in(.25,.75):koy(C4,a+(b-a)*t+ic*.75+Z*.05,rs.uniform(0,6),rs.uniform(.8,1.05))
# park ici: patika + agac (yerlesim tahmini)
mrk=V((5,5,0));pt=[]
for x,y in((-60,60),(20,40),(80,5),(30,-42),(-25,-55),(-50,0)):
    k_=egri([mrk,(mrk+V((x,y,0)))/2+V((y*.12,-x*.12,0)),V((x,y,0))],8);pt.append(shapely.LineString([(v.x,v.y) for v in k_]).buffer(1.5))
pt.append(shapely.Point(5,5).buffer(9).difference(shapely.Point(5,5).buffer(3.2)));ptk=shapely.unary_union(pt).intersection(park).difference(bin_.buffer(.3)).difference(shapely.Point(B.x,B.y).buffer(9))
duz('patika',ptk,.15,bpy.data.materials['kald'],.04)
for _ in range(70):
    p=shapely.Point(U(-85,95),U(-85,85))
    if park.buffer(-3).contains(p) and ptk.distance(p)>2.2 and bin_.distance(p)>3.5 and p.distance(bak)>13 and p.distance(shapely.Point(KAM.x,KAM.y))>6:
        v=V((p.x,p.y,.05))
        if uygun(v,2.4):
            t=rs.choice((A1,A2,L3,A1,AK));z_=rs.uniform(0,6);sc=rs.uniform(.75,1.15)
            for m_ in(t if isinstance(t,tuple) else(t,)):koy(m_,v,z_,sc*(1.4 if t is AK else 1))
for _ in range(160):
    p=shapely.Point(U(-85,95),U(-85,85))
    if park.buffer(-1.5).contains(p) and .8<ptk.distance(p)<2.2 and bin_.distance(p)>1 and p.distance(bak)>12:koy(rs.choice((C1,C2,C3,C1)),(p.x,p.y,.08),rs.uniform(0,6),rs.uniform(.7,1.2))
for q in(direk,tas,eh,cz,kpk,yama,ampul,km2):q.yap()
