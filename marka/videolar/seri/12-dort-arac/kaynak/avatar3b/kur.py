import bpy,numpy as np,sys,math,addon_utils,json
from scipy.spatial import cKDTree
from scipy.interpolate import interp1d
addon_utils.enable('cycles');bpy.ops.wm.read_factory_settings(use_empty=True);addon_utils.enable('cycles')
z=np.load('ict.npz');X0=np.load('noktalar.npy');E=z['E'];en=[str(x) for x in z['en']];F=z['f'];FT=z['ft'];VT=z['vt'];rng=np.random.default_rng(4)
L68=[1225,1888,1052,367,1719,1722,2199,1447,966,3661,4390,3927,3924,2608,3272,4088,3443,268,493,1914,2044,1401,3615,4240,4114,2734,2509,978,4527,4942,4857,1140,2075,1147,4269,3360,1507,1542,1537,1528,1518,1511,3742,3751,3756,3721,3725,3732,5708,5695,2081,0,4275,6200,6213,6346,6461,5518,5957,5841,5702,5711,5533,6216,6207,6470,5517,5966]
_l=X0[L68];_ym=_l[62,1];_ye=_l[36:48,1].mean();_g=lambda y,c,s_:np.exp(-((y-c)/s_)**2)
_on=np.clip((X0[:,2]-_l[0,2]+4)/6,0,1);X0=X0.copy();X0[:,0]*=1+.045*_g(X0[:,1],_ym+.5,4.5)*np.clip(np.abs(X0[:,0])/4,0,1)+.05*np.clip((_l[8,1]+1-X0[:,1])/4,0,1)
_n=_l[30];_w=np.exp(-((X0[:,1]-_n[1]+.5)/1.3)**2)*np.exp(-(X0[:,0]/2.6)**2)*np.clip((X0[:,2]-_l[27,2]+1.5)/2,0,1);X0[:,0]*=1+.13*_w;X0[:,2]+=.12*_w
_yk=np.exp(-((np.abs(X0[:,0])-5.2)/2.2)**2-((X0[:,1]-_ym-.4)/2.6)**2)*_on;X0[:,0]+=np.sign(X0[:,0])*.42*_yk;X0[:,2]+=.35*_yk
lm=X0[L68];bl=lambda a:np.c_[a[...,0].ravel(),-a[...,2].ravel(),a[...,1].ravel()].reshape(a.shape)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
ye=lm[36:48,1].mean();yn=lm[33,1];ym=lm[[62,66],1].mean();yc=lm[8,1];xm=abs(lm[[48,54],0]).mean();xe=abs(lm[[0,16],0]).mean();yb=lm[17:27,1].max()
print('goz',ye,'burun',yn,'agiz',ym,'cene',yc,'kas',yb,'agizx',xm,'yuzx',xe,'z',lm[30,2],lm[0,2])
sc=bpy.context.scene;col=sc.collection
def lin(h):
    c=np.array([int(h[i:i+2],16) for i in (1,3,5)])/255;return tuple(np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4))
def mesh(ad,V,f,mat,uv=None,sub=0):
    m=bpy.data.meshes.new(ad);m.from_pydata(V.tolist(),[],[[int(a) for a in q if a>=0] for q in f]);
    if uv is not None:
        u=m.uv_layers.new(name='uv');u.data.foreach_set('uv',np.concatenate([VT[[a for a in q if a>=0]] for q in uv]).ravel())
    m.polygons.foreach_set('use_smooth',[True]*len(m.polygons));m.update();o=bpy.data.objects.new(ad,m);col.objects.link(o);m.materials.append(mat)
    if sub:s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=sub
    return o
class M:
    def __init__(s,ad):
        s.m=bpy.data.materials.new(ad);s.m.use_nodes=True;s.t=s.m.node_tree;s.t.nodes.clear();s.o=s.n('OutputMaterial')
    def n(s,tip,**k):
        d=s.t.nodes.new('ShaderNode'+tip)
        for a,b in k.items():
            if a[0]=='_':setattr(d,a[1:],b)
            else:
                i=d.inputs[int(a[1:])] if a[0]=='i' and a[1:].isdigit() else d.inputs[a.replace('_',' ')]
                if isinstance(b,bpy.types.NodeSocket):s.t.links.new(b,i)
                else:i.default_value=b
        return d
    def bagla(s,a,b):s.t.links.new(a,b)
    def P(s,**k):
        p=s.n('BsdfPrincipled',**k);s.bagla(p.outputs[0],s.o.inputs[0]);return p
    def tex(s,tip,olc,**k):return s.n('Tex'+tip,Scale=olc,Vector=s.n('TexCoord').outputs['Object'],**k)
    def mix(s,f,a,b,mod='MIX'):
        d=s.n('MixRGB',_blend_type=mod);
        for i,v in zip(d.inputs,(f,a,b)):
            if isinstance(v,bpy.types.NodeSocket):s.bagla(v,i)
            else:i.default_value=(*v,1) if isinstance(v,tuple) and len(v)==3 else v
        return d.outputs[0]
    def bump(s,g,h,uz=.05,n=None):
        d=s.n('Bump',Strength=g,Distance=uz,Height=h)
        if n:s.bagla(n,d.inputs['Normal'])
        return d.outputs[0]
# ---- ten
t=M('ten');vc=t.n('Attribute',_attribute_name='renk').outputs['Color'];ben=t.tex('Noise',2.2,Detail=6.).outputs[0];r=t.mix(.22,vc,t.n('ValToRGB',Fac=ben).outputs[0],'SOFT_LIGHT')
ince=t.tex('Noise',14.,Detail=4.).outputs[0];rr=t.n('ValToRGB',Fac=ince);rr.color_ramp.elements[0].position=.35;rr.color_ramp.elements[1].position=.7;rr.color_ramp.elements[0].color=(.26,.2,.18,1);rr.color_ramp.elements[1].color=(.66,.66,.66,1);r=t.mix(.6,r,rr.outputs[0],'SOFT_LIGHT')
por=t.tex('Voronoi',11.);b1=t.bump(.55,por.outputs[0],.05);b2=t.bump(.5,t.tex('Noise',26.,Detail=5.).outputs[0],.05,b1);b3=t.bump(.3,t.tex('Noise',3.5,Detail=3.).outputs[0],.09,b2)
pr=t.n('MapRange',Value=t.tex('Noise',5.,Detail=3.).outputs[0]);pr.inputs[3].default_value=.40;pr.inputs[4].default_value=.58
ten=t.P(Base_Color=r,Roughness=pr.outputs[0],Normal=b3,Subsurface_Weight=.55,Subsurface_Radius=(1.,.32,.16),Subsurface_Scale=.32,Specular_IOR_Level=.45)
# bolgesel renk
def gau(p,s):return np.exp(-(((X0-p)/s)**2).sum(1))
A=np.array(lin('#bf8a6b'))[None].repeat(len(X0),0);k=lambda w,c,g:A.__iadd__(((np.array(lin(c))-A)*(np.clip(w,0,1)*g)[:,None]))
on=ss(1,5,X0[:,2])
k(gau(lm[30],[1.6,1.3,2]),'#b0664f',.75)
for s in(-1,1):k(gau([s*4.6,yn+.8,lm[30,2]-4],[2.3,1.7,4]),'#b46c56',.6);k(gau([s*3.3,ye-1.2,lm[28,2]-1.5],[1.5,.55,3]),'#774636',.75);k(gau([s*xe*1.05,yn+1,lm[0,2]-1.5],[1.6,3,3]),'#c27b66',.5)
k(ss(yb,yb+3,X0[:,1]),'#b98464',.6)
kd=cKDTree(X0[:9409]);dud=lm[48:60];ic=lm[60:68];pol=np.r_[dud,dud[:1]]
def poly(P,G):
    c=np.zeros(len(P),bool)
    for a,b in zip(G,np.roll(G,-1,0)):
        k_=((a[1]>P[:,1])!=(b[1]>P[:,1]))&(P[:,0]<(b[0]-a[0])*(P[:,1]-a[1])/(b[1]-a[1]+1e-12)+a[0]);c^=k_
    return c
seg=np.concatenate([np.linspace(a,b,12) for a,b in zip(dud,np.roll(dud,-1,0))]);dl=cKDTree(seg[:,:2]).query(X0[:,:2])[0]*np.where(poly(X0,dud[:,:2]),1,-1)
lip=ss(-.12,.14,dl)*(X0[:,2]>lm[48,2]-1.5);k(lip,'#9a6151',.7)
ag=np.zeros(len(X0),bool);ag[11248:13294]=1;A[ag]=lin('#6e2c28')
# ---- sakal yogunlugu (cephe koordinatinda)
def sakal(P):
    x=np.abs(P[:,0]);y=P[:,1];zz=P[:,2];cz=interp1d([0,xm,xm+1.0,xm+2.4,xe-1.6,xe-.7,xe+2],[ym-.9,ym-.1,ym-.3,ym-.1,ym+1.5,ye+1.6,ye+3.5],fill_value='extrapolate')(x)
    cz=cz+.28*np.sin(P[:,2]*3.1+y*2.3)*np.sin(y*4.7);yan=1-ss(cz-.75,cz+.65,y);alt=interp1d([0,3,6,xe+3],[yc-1.6,yc-1.3,yc+.1,yc+2.2],fill_value='extrapolate')(x);yan*=ss(alt-.7,alt+.5,y)
    kul=ss(lm[0,2]-1.0,lm[0,2]+.5,zz)*np.where(y>yn-1,1-ss(xe+.1,xe+.5,x),1)
    yan*=kul
    by=ss(ym+.16,ym+.34,y)*(1-ss(-.35,.1,y-(yn-.12-.28*np.clip(x-.4,0,9)**1.25)))*(1-ss(xm+.1,xm+1.1,x))*(1-.25*np.exp(-(x/.22)**2));kos=ss(xm-.05,xm+.35,x)*(1-ss(xm+.75,xm+1.25,x))*(1-ss(ym+.1,ym+.7,y))*ss(ym-2.2,ym-1.4,y)
    dal=ym-1.0;sp=np.exp(-(x/.75)**2)*(1-ss(dal,dal+.3,y))*ss(dal-1.2,dal-.7,y);bos=np.exp(-(((x-1.5)/.75)**2+((y-(ym-1.15))/.5)**2))
    c=np.maximum.reduce([yan*(1-.85*bos),by,kos*.95,sp])
    c*=ss(-1.4,-1.0,-ss(0,1,dl_at(P))*2)if 0 else 1
    kir=(1-ss(cz-.1,cz+2.6,y))*ss(alt-1.4,alt,y)*(1-ss(yn-.1,yn+.3,y)*(x<xm+1.2))*kul
    return np.clip(c,0,1),np.clip(kir,0,1)
for cx_ in(-.62,.62):k(np.exp(-((X0[:,0]-cx_-.12*np.sign(cx_)*(X0[:,1]-ye-1.5))/.17)**2-((X0[:,1]-ye-1.7)/.8)**2)*(X0[:,2]>5),'#6f4231',.8)
s1,s2=sakal(X0);yz=np.zeros(len(X0),bool);yz[:11248]=1
k(np.maximum(s1*.8,s2*.42)*yz*(1-lip),'#4a3228',.8)
# sac dipleri (tirasli yan)
def sac(P):
    x=np.abs(P[:,0]);sin=interp1d([-12,lm[0,2]-3,lm[0,2]-.4,lm[0,2]+1.3,lm[0,2]+3],[ye-4.5,ye-2.2,ye+.2,ye+1.6,yb+3.2],fill_value='extrapolate')(P[:,2]);return ss(sin-.3,sin+.5,P[:,1])*(P[:,1]<yb+2.6)*(1-ss(lm[0,2]+2.2,lm[0,2]+4.2,P[:,2]))
hs=sac(X0)*yz;k(hs,'#3a2a24',.72)
SK=(np.arange(len(F))<14034)&~((np.abs(X0[F[:,0],0])>10.2)&(X0[F[:,0],1]<yc-2.6))&~(X0[F[:,0],1]>yb+3.6)
def alt(m):
    f=F[m];u=np.unique(f[f>=0]);y=np.full(len(X0)+1,-1);y[u]=np.arange(len(u));return u,np.where(f>=0,y[f],-1),FT[m]
O={}
def parca(ad,m,mat,sub=0):
    u,f,ft=alt(m);o=mesh(ad,bl(X0[u]),f,mat,ft,sub);O[ad]=(o,u);return o,u
o,u=parca('ten',SK,t.m,1);a=o.data.color_attributes.new('renk','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[A[u],np.ones(len(u))].ravel())
i=np.arange(len(F))
g=M('dis');g.P(Base_Color=(*lin('#d8ccb8'),1),Roughness=.22,Subsurface_Weight=.3,Subsurface_Radius=(.5,.4,.3),Subsurface_Scale=.1);parca('dis',(i>=17006)&(i<21496),g.m)
g=M('dil');g.P(Base_Color=(*lin('#9a4a44'),1),Roughness=.3,Subsurface_Weight=.4,Subsurface_Scale=.2);parca('dil',(i>=14034)&(i<17006),g.m)
# goz: sklera + saydam kornea + iris
def gozmat(ad,sol):
    g=M(ad);uv=g.n('UVMap').outputs[0];us=np.concatenate([VT[[a for a in q if a>=0]] for q in FT[(i>=(21496 if sol else 23094))&(i<(22296 if sol else 23894))]]);c=(us.min(0)+us.max(0))/2;R_=(us.max(0)-us.min(0))[0]/2
    d=g.n('VectorMath',_operation='DISTANCE',i0=uv,i1=(*c,0)).outputs['Value'];d=g.n('Math',_operation='DIVIDE',i0=d,i1=float(R_)).outputs[0]
    return g,d
for sol,a0,a1,a2 in((1,21496,22296,23094),(0,23094,23894,24692)):
    g,d=gozmat('skl%d'%sol,sol);da=g.tex('Noise',5.,Detail=6.,Distortion=1.5).outputs[0];rm=g.n('ValToRGB',Fac=da);rm.color_ramp.elements[0].position=.36;rm.color_ramp.elements[1].position=.5;rm.color_ramp.elements[0].color=(*lin('#b98078'),1);rm.color_ramp.elements[1].color=(*lin('#ab9e93'),1)
    p=g.n('BsdfPrincipled',Base_Color=rm.outputs[0],Roughness=.12,Subsurface_Weight=.2,Subsurface_Scale=.1);tr=g.n('BsdfTransparent');gl=g.n('BsdfGlossy',Roughness=.02);fr=g.n('Fresnel',IOR=1.38);ko=g.n('MixShader',i0=fr.outputs[0],i1=tr.outputs[0],i2=gl.outputs[0]);mr=g.n('MapRange',Value=d);mr.inputs[1].default_value=.205;mr.inputs[2].default_value=.245
    ms=g.n('MixShader',i0=mr.outputs[0],i1=ko.outputs[0],i2=p.outputs[0]);g.bagla(ms.outputs[0],g.o.inputs[0]);SKLD=(g,mr);parca('skl%d'%sol,(i>=a0)&(i<a1),g.m,1)
    g=M('iris%d'%sol);m=(i>=a1)&(i<a2);uu=np.unique(F[m][F[m]>=0]);ce=bl(X0[uu]).mean(0);ra=np.linalg.norm(bl(X0[uu])-ce,axis=1).max();pc=g.n('Attribute',_attribute_name='rr').outputs['Fac'];rm=g.n('ValToRGB',Fac=pc);cr=rm.color_ramp;cr.elements[0].position=.36;cr.elements[0].color=(.002,.001,.001,1);cr.elements[1].position=1;cr.elements[1].color=(.006,.004,.003,1)
    for ps,h in((.42,'#6b431f'),(.62,'#4d2f17'),(.85,'#24140b')):e=cr.elements.new(ps);e.color=(*lin(h),1)
    ot=g.mix(.5,rm.outputs[0],g.tex('Noise',22.,Detail=5.).outputs[0],'OVERLAY');g.P(Base_Color=ot,Roughness=.4);o,u=parca('iris%d'%sol,m,g.m);at=o.data.attributes.new('rr','FLOAT','POINT');rd=np.linalg.norm(bl(X0[u])-ce,axis=1)/ra;at.data.foreach_set('value',rd);print('iris r',ra,'min',rd.min())
g=M('yas');tr=g.n('BsdfTransparent');gl=g.n('BsdfGlossy',Roughness=.05);g.bagla(g.n('MixShader',i0=.12,i1=tr.outputs[0],i2=gl.outputs[0]).outputs[0],g.o.inputs[0]);parca('yas',(i>=24692)&(i<25018),g.m)
# ---- kil
T=np.concatenate([F[:11144][:,:3],F[:11144][F[:11144][:,3]>=0][:,[0,2,3]]]);p0,p1,p2=X0[T[:,0]],X0[T[:,1]],X0[T[:,2]];cr_=np.cross(p1-p0,p2-p0);al=np.linalg.norm(cr_,axis=1);nr=cr_/al[:,None]
VN=np.zeros_like(X0)
for j in range(3):np.add.at(VN,T[:,j],cr_)
VN/=np.linalg.norm(VN,axis=1)[:,None]+1e-9
def kok(n):
    t_=rng.choice(len(T),n,p=al/al.sum());a,b=rng.random((2,n));m=a+b>1;a[m],b[m]=1-a[m],1-b[m];w=np.c_[1-a-b,a,b];return T[t_],w
KIL=[]
def kil(ad,t_,w,yon,boy,r0,mel,kiv,adim=6,kiz=.5):
    P=(X0[t_]*w[:,:,None]).sum(1);Nn=(VN[t_]*w[:,:,None]).sum(1);n=len(P);d=yon(P,Nn);d/=np.linalg.norm(d,axis=1)[:,None];s=np.linspace(0,1,adim)[None,:,None];b=boy(P)[:,None,None];rv=rng.normal(size=(n,3));rv-=(rv*d).sum(1)[:,None]*d
    q=P[:,None]+Nn[:,None]*(-.02)+d[:,None]*s*b+rv[:,None]*(s**2)*b*kiv+Nn[:,None]*(s*(1-s))*b*.35
    h=bpy.data.hair_curves.new(ad);h.add_curves([adim]*n);h.attributes['position'].data.foreach_set('vector',bl(q).astype('f4').ravel())
    ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',(r0*rng.uniform(.75,1.25,(n,1))*(1-.75*s[0,:,0]**2)[None]).astype('f4').ravel())
    g=M(ad);hb=g.n('BsdfHairPrincipled');hb.parametrization='MELANIN'
    for i_,v_ in(('Melanin',mel),('Melanin Redness',kiz),('Roughness',.32),('Radial Roughness',.45),('Random Color',.35)):hb.inputs[i_].default_value=v_
    g.bagla(hb.outputs[0],g.o.inputs[0]);h.materials.append(g.m);ob=bpy.data.objects.new(ad,h);col.objects.link(ob);KIL.append((ob,q,t_,w));print(ad,n)
def sec(n,yog):
    t_,w=kok(n);P=(X0[t_]*w[:,:,None]).sum(1);k_=rng.random(n)<yog(P);return t_[k_],w[k_]
LX=lambda P:cKDTree(seg[:,:2]).query(P[:,:2])[0]*np.where(poly(P,dud[:,:2]),1,-1)
ND=int(sys.argv[2]) if len(sys.argv)>2 else 1
yogs=lambda P:sakal(P)[0]*(LX(P)<-.06)
def sy(P,N):
    d=np.zeros_like(P);x=P[:,0];by=ss(ym+.1,ym+.3,P[:,1])*(np.abs(x)<xm+.8);d[:,1]=-1;d[:,0]=np.sign(x)*by*np.minimum(1.1,np.abs(x)*.5+.05);d[:,2]=.05;al_=ss(yc+1.2,yc-1,P[:,1]);d[:,2]+=al_*.35
    return d+N*(.42+.1*by)[:,None]+rng.normal(size=P.shape)*.3
def sb(P):
    x=np.abs(P[:,0]);u_=.5+.75*(1-ss(ym-1.5,yc+.3,P[:,1]))*(1-ss(4,7,x)*.45);by=(P[:,1]>ym+.1)&(x<xm+.8);u_=np.where(by,.86,u_);cz=ss(xe-2,xe-.5,x)*ss(ym,yn+1,P[:,1]);return u_*(1-.68*cz)*(1-.3*ss(3.5,6.5,x))*rng.uniform(.6,1.2,len(P))
kil('sakal',*sec(420000//ND,yogs),sy,sb,.0058,.9,.45,6,.5)
kil('kirli',*sec(330000//ND,lambda P:sakal(P)[1]**1.6*.75*(LX(P)<-.1)*(1-sakal(P)[0])),sy,lambda P:rng.uniform(.08,.2,len(P)),.0045,.88,.2,3)
kil('sac',*sec(260000//ND,sac),lambda P,N:N+np.array([0,-.6,-.4])+rng.normal(size=P.shape)*.25,lambda P:rng.uniform(.12,.3,len(P)),.005,.9,.2,3)
# kas
def kasyog(P):
    r_=0
    for s_ in(range(17,22),range(22,27)):
        q=lm[list(s_)].copy();q[:,1]=q[:,1]*.62+q[:,1].mean()*.38-.52;f=interp1d(np.linspace(0,1,5),q,axis=0,kind='quadratic')(np.linspace(0,1,40));dd,ii=cKDTree(f[:,:2]).query(P[:,:2]);ic_=ii/39 if s_[0]==22 else 1-ii/39;gen=.56-.24*ic_;r_=np.maximum(r_,(1-ss(gen*.35,gen*1.1,dd))*ss(-.05,.22,ic_)*(1-.5*ss(.75,1,ic_))*(P[:,2]>4))
    return r_
kil('kas',*sec(760000//ND,kasyog),lambda P,N:np.c_[np.sign(P[:,0])*(.35+.3*np.abs(P[:,0])),np.clip(1.0-.33*np.abs(P[:,0]),-.6,.8),np.zeros(len(P))]+N*.3+rng.normal(size=P.shape)*.2,lambda P:rng.uniform(.35,.7,len(P)),.0052,.86,.25,5,.5)
def kirpik(ad,ids,n,boy,yk):
    q=X0[[L68[a] for a in ids]];ce_=X0[13294:25000];u_=rng.random(n)
    vt_=cKDTree(X0[:9409]);f=interp1d(np.linspace(0,1,len(ids)),q,axis=0,kind='quadratic')(u_);_,vi_=vt_.query(f);t_=np.c_[vi_,vi_,vi_];w=np.tile([1.,0,0],(n,1));mx=q[:,0].mean()
    kil(ad,t_,w,lambda P,N:np.c_[(P[:,0]-mx)*.35,np.full(n,yk),np.ones(n)]+rng.normal(size=(n,3))*.12,lambda P:np.full(n,boy)*rng.uniform(.7,1.1,n),.0042,.97,.12,5,.4)
for a_ in((36,37,38,39),(42,43,44,45)):kirpik('kirp%d'%a_[0],a_,150,.55,.35)
for a_ in((36,41,40,39),(42,47,46,45)):kirpik('kira%d'%a_[0],a_,45,.26,-.45)
# ---- sapka
kc=np.array([0,yb+1.2,lm[0,2]+.2]);BH=X0[:11248];dv=BH-kc
az=np.linspace(-np.pi,np.pi,97)[:-1];nh=30
top=BH[:,1].max();hy=float(BH[BH[:,1]>yb,0].max());zo=BH[BH[:,1]>yb][:,2];zc=(zo.max()+zo.min())/2;rz=(zo.max()-zo.min())/2
H=min(top-yb,11.5)-.9;print('kafa',hy,rz,zc,top-yb)
rx,rzz=hy+.55,rz+.6
def kenar(a):return yb+1.45*np.clip(np.cos(a),0,1)**.8+.55-(3.4*np.clip(-np.cos(a),0,1))-.25*np.abs(np.sin(a))**2
def tac(a,u):
    ko=kenar(a);e=2.35;c_=(1-u**e)**(1/e);y=ko+(yb+H-ko)*u;on_=np.clip(np.cos(a),0,1)**2
    return np.stack([rx*np.sin(a)*c_,y,zc+rzz*np.cos(a)*(c_+on_*.10*np.sin(np.pi*u)**1)],-1)
UU=np.linspace(0,1,nh)**.9*.995;Vv=np.array([tac(az,u_) for u_ in UU]);nA=len(az);pt=Vv.reshape(-1,3);fc=[[j*nA+i_,j*nA+(i_+1)%nA,(j+1)*nA+(i_+1)%nA,(j+1)*nA+i_] for j in range(nh-1) for i_ in range(nA)];fc.append([(nh-1)*nA+i_ for i_ in range(nA)])
def kumas(ad,h,olc,gu=.35,pur=.85):
    g=M(ad);w1=g.n('TexWave',Scale=olc,Vector=g.n('TexCoord').outputs['Object'],_bands_direction='DIAGONAL');n1=g.tex('Noise',olc*.9,Detail=5.);n2=g.tex('Noise',.35,Detail=4.);b_=g.bump(gu,w1.outputs[1],.02);b_=g.bump(gu,n1.outputs[0],.03,b_);b_=g.bump(.5,n2.outputs[0],.5,b_);re=g.mix(.5,lin(h),n2.outputs[0],'SOFT_LIGHT');g.P(Base_Color=re,Roughness=pur,Normal=b_,Sheen_Weight=.12,Sheen_Roughness=.4,Specular_IOR_Level=.25);return g.m
ks=kumas('sapka','#0f1013',9.);sp=mesh('sapka',bl(pt),fc,ks,None,1);so=sp.modifiers.new('k','SOLIDIFY');so.thickness=.28;so.offset=-1
nb=41;nr_=14;ab=np.linspace(-.98,.98,nb);SP=[]
for j in range(nr_):
    v_=j/(nr_-1);k0=tac(ab,np.full(nb,.03));uz=6.7*np.sqrt(np.clip(1-(ab/1.0)**2,0,1))**.75;q=k0.copy();q[:,2]+=uz*v_-.1;q[:,0]*=1+.03*v_;q[:,1]+=-.75*v_*uz/6.7-.55*v_**2*uz/6.7-2.0*(q[:,0]/rx)**2*v_**.7+.35*v_;SP.append(q)
SP=np.array(SP);fb=[[j*nb+i_,j*nb+i_+1,(j+1)*nb+i_+1,(j+1)*nb+i_] for j in range(nr_-1) for i_ in range(nb-1)];si=mesh('siper',bl(SP.reshape(-1,3)),fb,ks,None,1);so=si.modifiers.new('k','SOLIDIFY');so.thickness=.32;so.offset=0
dk=M('dikis');dk.P(Base_Color=(*lin('#3b3f46'),1),Roughness=.7)
def boru(ad,p,r_,mt):
    c=bpy.data.curves.new(ad,'CURVE');c.dimensions='3D';c.bevel_depth=r_;s=c.splines.new('POLY');s.points.add(len(p)-1);s.points.foreach_set('co',np.c_[bl(np.array(p)),np.ones(len(p))].ravel());o=bpy.data.objects.new(ad,c);c.materials.append(mt);col.objects.link(o)
for a_ in(0,np.pi/3,-np.pi/3,2*np.pi/3,-2*np.pi/3,np.pi):
    for da in(-.018,.018):q=np.array([tac(np.array([a_+da]),u_)[0] for u_ in np.linspace(.02,.97,40)]);q+= (q-np.array([0,yb,zc]))/np.linalg.norm(q-np.array([0,yb,zc]),axis=1)[:,None]*.05;boru('d',q,.022,dk.m)
for v_ in(3,5,7,9,11):q=SP[v_,2:-2].copy();q[:,1]+=.17;boru('d',q,.02,dk.m);q=q.copy();q[:,1]-=.35;boru('d',q,.02,dk.m)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.75,location=tuple(bl(np.array([[0,yb+H,zc]]))[0]));dg=bpy.context.object;dg.scale=(1,1,.4);dg.data.materials.append(ks)
# ---- tisort
nz=lm[8,2];bas=BH[(BH[:,1]<yc-3)];by_=yc-3.4;kt=kumas('tisort','#1d1f23',7.,.3,.9);HA=[]
kes=lambda y:BH[np.abs(BH[:,1]-y)<.9]
kk=kes(by_-1.2);cx=np.abs(kk[:,0]).max();cz1,cz0=kk[:,2].max(),kk[:,2].min();print('boyun',cx,cz0,cz1)
pf=[(min(cx,8.6)+.25,-.2,0,0),(8.8,.35,.1,.0),(9.8,.55,.8,.2),(12.5,.15,2.2,.5),(17,-1.9,3.4,1.),(21.5,-4.9,4.2,1.6),(24.5,-8.2,4.8,2.4),(26,-13,5.6,3.2),(26.5,-20,6.6,4),(26.5,-32,7,4.4)]
ns=96;an=np.linspace(-np.pi,np.pi,ns+1)[:-1];zm=(cz0+cz1)/2-.4;rz0=(cz1-cz0)/2+.35
for w_,dy,dz,_ in pf:
    on_=np.cos(an);HA.append(np.c_[w_*np.sign(np.sin(an))*np.abs(np.sin(an))**.9,by_-.6+dy-1.9*np.clip(on_,0,1)**1.5*(1 if dy>-3 else .6),zm+(rz0+dz)*on_])
HA=np.array(HA);fs=[[j*ns+i_,(j+1)*ns+i_,(j+1)*ns+(i_+1)%ns,j*ns+(i_+1)%ns] for j in range(len(pf)-1) for i_ in range(ns)];ts=mesh('tisort',bl(HA.reshape(-1,3)),fs,kt,None,3)
tx=bpy.data.textures.new('kiv','CLOUDS');tx.noise_scale=8;tx.noise_depth=1;dm=ts.modifiers.new('d','DISPLACE');dm.texture=tx;dm.strength=.75;dm.mid_level=.5
boru('yaka',np.r_[HA[0],HA[0][:1]]+[0,.1,0],.38,kt)
# ---- isik, kamera
def isik(ad,p,he,g,boy,renk):
    l=bpy.data.lights.new(ad,'AREA');l.energy=g;l.size=boy;l.color=renk;o=bpy.data.objects.new(ad,l);o.location=p;o.visible_glossy=ad in('ana','kenar','kenar2');col.objects.link(o);from mathutils import Vector as Vc;o.rotation_euler=(Vc(he)-Vc(p)).to_track_quat('-Z','Y').to_euler()
hd=(0,-5,float(ye-1))
isik('ana',(-34,-48,16),hd,47000,14,(1,.82,.64));isik('dolgu',(42,-46,2),hd,6500,45,(.72,.88,1));isik('kenar',(38,36,22),hd,9000,16,(.6,1,.88));isik('kenar2',(-40,34,16),hd,11000,18,(1,.75,.5));isik('alt',(0,-50,-30),hd,5000,40,(1,.9,.82))
wo=bpy.data.worlds.new('w');sc.world=wo;wo.use_nodes=True;wo.node_tree.nodes['Background'].inputs[0].default_value=(.05,.07,.07,1);wo.node_tree.nodes['Background'].inputs[1].default_value=.7
cam=bpy.data.cameras.new('c');cam.lens=85;co=bpy.data.objects.new('c',cam);col.objects.link(co);sc.camera=co;co.location=(0,-112,float(ye-2.5));co.rotation_euler=(math.pi/2,0,0);cam.clip_end=1000
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=6;cy.transparent_max_bounces=12;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;sc.render.film_transparent=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
TEMEL={'PupilDilate_L':.16,'PupilDilate_R':.16,'browDown_L':.3,'browDown_R':.3,'eyeLookOut_R':.24,'eyeLookIn_L':.24,'eyeLookUp_L':.12,'eyeLookUp_R':.12,'eyeSquint_L':.62,'eyeSquint_R':.62,'eyeBlink_L':.17,'eyeBlink_R':.17,'mouthSmile_L':.34,'mouthSmile_R':.34,'cheekSquint_L':.25,'cheekSquint_R':.25}
def poz(w):
    w={k_:w.get(k_,0)+TEMEL.get(k_,0) for k_ in {**w,**TEMEL}}
    D=sum((v*E[en.index(k_)] for k_,v in w.items()),np.zeros_like(X0));X=X0+D
    for o,u in O.values():o.data.vertices.foreach_set('co',bl(X[u]).ravel());o.data.update()
    for ob,q,t_,w_ in KIL:ob.data.attributes['position'].data.foreach_set('vector',bl(q+(D[t_]*w_[:,:,None]).sum(1)[:,None]).astype('f4').ravel());ob.data.update_tag()
def cek(yol,W,H_,orn):
    sc.render.resolution_x,sc.render.resolution_y=W,H_;cy.samples=orn;sc.render.filepath=yol;bpy.ops.render.render(write_still=True)

REF=co.location.copy()
def don(a,e=0):
    a,e=math.radians(a),math.radians(e);h=-1.1;co.location=(112*math.sin(a)*math.cos(e),-112*math.cos(a)*math.cos(e),h+112*math.sin(e));co.rotation_euler=(math.pi/2-e,0,a)
don(-7,4)

sc.view_settings.exposure=.45
