import shapely.ops,bpy,bmesh,math,random,sys,numpy as np,shapely,pyarrow.parquet as pq
from mathutils import Vector as V,Matrix,Euler,noise
MOD=sys.argv[5];HAVA=MOD=='hava'
OUT,W,H,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
random.seed(7);R=random.uniform
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
# ---------- malzeme
def mat(ad,renk=(.5,.5,.5),ro=.6,vc=False,bump=None,met=0,var=0,vs=3,coat=0,trans=0):
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=met
    b.inputs['Coat Weight'].default_value=coat;src=None
    if vc:
        a=n.new('ShaderNodeVertexColor');a.layer_name='Col';src=a.outputs['Color']
    if var:
        t=n.new('ShaderNodeTexCoord');z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=vs;z.inputs['Detail'].default_value=8;l.new(t.outputs['Object'],z.inputs['Vector'])
        r=n.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.3;r.inputs['From Max'].default_value=.7;r.inputs['To Min'].default_value=1-var;r.inputs['To Max'].default_value=1+var*.5;l.new(z.outputs[0],r.inputs[0])
        h=n.new('ShaderNodeVectorMath');h.operation='SCALE';h.inputs[0].default_value=renk
        if src:l.new(src,h.inputs[0])
        l.new(r.outputs[0],h.inputs['Scale']);src=h.outputs[0]
    if src:l.new(src,b.inputs['Base Color'])
    if bump:
        sc,st,uv=bump;t=n.new('ShaderNodeTexCoord')
        if uv:z=n.new('ShaderNodeTexWave');z.inputs['Scale'].default_value=sc;z.bands_direction='DIAGONAL';z.inputs['Distortion'].default_value=1.2;l.new(t.outputs['UV'],z.inputs['Vector'])
        else:z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=sc;z.inputs['Detail'].default_value=6;l.new(t.outputs['Object'],z.inputs['Vector'])
        u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=st;u.inputs['Distance'].default_value=.02;l.new(z.outputs[-1 if not uv else 1] if False else z.outputs[0],u.inputs['Height']);l.new(u.outputs[0],b.inputs['Normal'])
    if trans:
        b.inputs['Transmission Weight'].default_value=0;tr=n.new('ShaderNodeBsdfTranslucent');mx=n.new('ShaderNodeMixShader');mx.inputs[0].default_value=trans
        tr.inputs[0].default_value=(*[min(1,c*1.5) for c in renk],1)
        if src:l.new(src,tr.inputs[0])
        l.new(b.outputs[0],mx.inputs[1]);l.new(tr.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],n['Material Output'].inputs[0])
    return m
class G:
    def __init__(s,ad,m,sm=False):s.v=[];s.f=[];s.c=[];s.uv=[];s.ad=ad;s.m=m;s.sm=sm
    def poly(s,p,c=(1,1,1),uv=None):
        i=len(s.v);s.v+=[tuple(q) for q in p];s.f.append(tuple(range(i,i+len(p))));s.c+=[c]*len(p);s.uv+=uv or [(0,0)]*len(p)
    def grid(s,P,Cc,UV=None,kapali=False):
        i=len(s.v);a=len(P);b=len(P[0])
        for r in range(a):
            for k in range(b):s.v.append(tuple(P[r][k]));s.c.append(Cc[r][k]);s.uv.append(UV[r][k] if UV else (k/b,r/a))
        for r in range(a-1):
            for k in range(b if kapali else b-1):
                q=(k+1)%b;s.f.append((i+r*b+k,i+r*b+q,i+(r+1)*b+q,i+(r+1)*b+k))
    def box(s,o,ux,uy,sx,sy,z0,z1,c=(1,1,1)):
        # o merkez, ux yatay eksen, uy derinlik ekseni
        p=[o+ux*a*sx/2+uy*b*sy/2 for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
        lo=[V((q.x,q.y,z0)) for q in p];hi=[V((q.x,q.y,z1)) for q in p]
        s.poly(lo[::-1],c);s.poly(hi,c)
        for k in range(4):q=(k+1)%4;s.poly([lo[k],lo[q],hi[q],hi[k]],c)
    def yap(s,link=True):
        me=bpy.data.meshes.new(s.ad);me.from_pydata(s.v,[],s.f);a=me.color_attributes.new('Col','FLOAT_COLOR','CORNER');u=me.uv_layers.new()
        li=np.zeros(len(me.loops),'i');me.loops.foreach_get('vertex_index',li);cc=np.array(s.c,'f');cc=np.c_[cc,np.ones(len(cc))][li];a.data.foreach_set('color',cc.astype('f').ravel())
        u.data.foreach_set('uv',np.array(s.uv,'f')[li].ravel());me.materials.append(s.m)
        if s.sm:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        o=bpy.data.objects.new(s.ad,me)
        if link:C.objects.link(o)
        return o
def koy(me,p,r=0,s=1,rx=0):
    o=bpy.data.objects.new('i',me.data if hasattr(me,'data') else me);o.location=p;o.rotation_euler=(rx,0,r);o.scale=(s,s,s) if not hasattr(s,'__len__') else s;C.objects.link(o);return o
def mix(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b))
def ramp(st,t):
    for (p,c),(q,d) in zip(st,st[1:]):
        if t<=q:return mix(c,d,max(0,(t-p)/(q-p)))
    return st[-1][1]
def boru(g,pts,rad,col,seg=14):
    P=[];K=[];n=len(pts);up=V((0,1,.01))
    for i,p in enumerate(pts):
        t=(pts[min(n-1,i+1)]-pts[max(0,i-1)]).normalized();a=t.cross(up).normalized();b=t.cross(a).normalized();r=rad(i/(n-1));P.append([p+a*math.cos(2*math.pi*k/seg)*r+b*math.sin(2*math.pi*k/seg)*r for k in range(seg)]);K.append([col(i/(n-1))]*seg)
    g.grid(P,K,kapali=True)
def egri(k,n=24):
    k=[k[0]*2-k[1]]+list(k)+[k[-1]*2-k[-2]];o=[]
    for i in range(1,len(k)-2):
        for j in range(n):
            t=j/n;a,b,c,d=k[i-1:i+3];o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[k[-2]]
# ---------- ANKA KUSU (yerel: x sag, y kameradan uzaga, z yukari)
KIR=(.33,.006,.018);SARI=(.85,.36,.02);YES=(.02,.38,.22);MAVI=(.008,.13,.45);KOYU=(.006,.05,.25)
mk=mat('tuy',vc=True,ro=.38,coat=.35,bump=(11,.3,True),var=.12,vs=5);mg=mat('govde',vc=True,ro=.38,coat=.3,bump=(26,.35,False),var=.1,vs=6)
kus=G('kanat',mk,True);gv=G('govde',mg,True)
def tuy(k,yon,nrm,L,w,st,kiv=.12,uc=.55,n=16,m=7):
    yon=yon.normalized();yan=yon.cross(nrm).normalized();nr=yan.cross(yon).normalized();P=[];K=[];U=[]
    for i in range(n+1):
        t=i/n;g=w*(math.sin(math.pi*min(1,t/uc)/2)**.7 if t<uc else math.cos((t-uc)/(1-uc)*math.pi/2)**.8)+.004;a=[];c=[];u=[]
        for j in range(m):
            s=j/(m-1)*2-1;p=k+yon*L*t+yan*g*s-nr*(kiv*L*t*t)-nr*(abs(s)*g*.38)+nr*.012*(1-abs(s))
            a.append(p);c.append(ramp(st,min(1,t+abs(s)*.09)));u.append((t*L*1.0+abs(s)*.25,abs(s)*.3))
        P.append(a);K.append(c);U.append(u)
    kus.grid(P,K,U)
onr=V((0,-1,0))
for sg in(-1,1):
    kemik=egri([V((sg*.22,.02,2.62)),V((sg*.75,.1,2.78)),V((sg*1.25,.0,3.12)),V((sg*1.72,-.12,3.62))],20)
    def al(t):return kemik[int(t*(len(kemik)-1))]
    N=19
    for katman,(boy0,boy1,w,yy,st) in enumerate([
        (1.15,1.55,.135,.06,[(0,YES),(.35,YES),(.55,SARI),(.7,KIR),(1,KIR)]),
        (.82,1.12,.125,.02,[(0,MAVI),(.3,YES),(.62,YES),(.82,SARI),(1,SARI)]),
        (.5,.72,.11,-.03,[(0,MAVI),(.45,MAVI),(.8,YES),(1,YES)]),
        (.28,.4,.09,-.08,[(0,KOYU),(.5,MAVI),(1,(.02,.3,.42))])]):
        for i in range(N):
            t=(i+(.5 if katman%2 else 0))/N;p=al(min(1,t));a=math.radians(-98+t**1.25*158);L=boy0+(boy1-boy0)*math.sin(t*2.4)
            d=V((sg*math.cos(a),.05+.06*math.sin(i*3.1),math.sin(a)));tuy(p+V((0,yy+.004*(i%3),0)),d,onr*1+V((sg*-.25,0,0)),L*R(.96,1.04),w,st,kiv=.1)
    boru(kus,kemik,lambda t:.1*(1-t)+.045,lambda t:mix(KOYU,MAVI,t))
# kuyruk
for i in range(9):
    s=(i-4)/4;yo=V((s*1.45+.1,.16,-1.0-.1*(1-abs(s))));L=1.75+.12*math.sin(i*2.6)
    k=V((.1+s*.12,.3,1.95));tuy(k+V((0,.012*(i%2)+.05*abs(s),0)),yo,onr,L,.255,[(0,KOYU),(.42,MAVI),(.6,YES),(.8,YES),(.87,SARI),(.93,KIR),(1,KIR)],kiv=-.14,uc=.74,n=26,m=9)
    e=yo.normalized();tuy(k+e*L*.66+V((0,-.03,0))+V((0,.012*(i%2)+.05*abs(s)-.1*0-.03,0)),yo,onr,L*.17,.1,[(0,(.5,.55,.56)),(1,(.5,.55,.56))],kiv=-.02,uc=.6,n=10,m=5)
# govde
gov=egri([V((.12,.16,1.62)),V((.06,.06,1.85)),V((0,-.02,2.15)),V((-.03,.0,2.45)),V((-.08,.0,2.72)),V((-.14,-.03,3.0)),V((-.14,-.05,3.24)),V((-.06,-.1,3.4))],12)
rb=[(0,.05),(.12,.2),(.3,.31),(.45,.27),(.57,.15),(.72,.088),(.88,.085),(.95,.12),(1,.1)]
def rr(t):
    for (a,b),(c,d) in zip(rb,rb[1:]):
        if t<=c:u=(t-a)/(c-a);u=u*u*(3-2*u);return b+(d-b)*u
    return rb[-1][1]
boru(gv,gov,rr,lambda t:ramp([(0,(.8,.25,.01)),(.42,SARI),(.55,(.1,.42,.2)),(.72,(.02,.35,.36)),(.85,MAVI),(1,MAVI)],t),28)
def kure(g,c,r,k,sc=(1,1,1),n=16):
    g.grid([[c+V((math.sin(a)*math.cos(b)*r*sc[0],math.sin(a)*math.sin(b)*r*sc[1],math.cos(a)*r*sc[2])) for b in [2*math.pi*j/n for j in range(n)]] for a in [math.pi*i/10 for i in range(11)]],[[k]*n]*11,kapali=True)
bas=V((-.03,-.13,3.42));kure(gv,bas,.135,MAVI,(1.15,1,.95))
boru(gv,egri([bas+V((.1,-.03,.0)),bas+V((.24,-.06,.01)),bas+V((.37,-.08,-.07))]),lambda t:.06*(1-t)+.006,lambda t:(.8,.4,.02))
kure(gv,bas+V((.075,-.105,.04)),.032,(.8,.6,.1));kure(gv,bas+V((.085,-.13,.042)),.016,(.005,.005,.005))
# gogus tuyleri
for i in range(20):
    for j in range(17):
        t=.14+i*.0235;p=gov[int(t*(len(gov)-1))];a=math.radians(-175+j*10.5+(i%2)*5+(i*i%3));r=rr(t);n=V((math.cos(a),math.sin(a),0))
        sl=(rr(min(1,t+.03))-rr(max(0,t-.03)))/(.06*2.0);tuy(p+n*(r-.002)+V((0,0,.0)),V((-n.x*sl,-n.y*sl,-1)),n,.15,.036,[(0,mix(q_:=ramp([(0,(.8,.25,.01)),(.42,SARI),(.55,(.1,.42,.2)),(.72,(.02,.35,.36))],t),(.5,.15,.01),.15)),(1,q_)],kiv=.0,n=6,m=5) if t<0 else None
# tepelik
for i in range(9):
    a=math.radians(65+i*13);u=.45+.1*math.sin(i*2);d=V((math.cos(a),R(-.15,.15),math.sin(a)));e=egri([bas,bas+d*u*.6+V((0,0,.08)),bas+d*u+V((-.12,0,-.02))]);boru(gv,e,lambda t:.012*(1-t)+.004,lambda t:MAVI,6)
for (x,z) in((.62,3.25),(.95,3.12),(.5,2.88),(-.42,2.75)):
    q=V((x-.05,-.2,z));boru(gv,egri([bas+V((0,0,-.03)),(bas+q)/2+V((0,-.08,.13)),q]),lambda t:.011,lambda t:MAVI,6);tuy(q,V((.7 if x>0 else -.3,0,.5 if x>.9 or x<.6 and x>0 and z>3 else -.6)),onr,.34,.075,[(0,MAVI),(.5,YES),(.8,SARI),(1,KIR)],n=10,m=5)
# bacak
dal=lambda x:None
for sx in(-.02,.17):
    b=[V((sx,.02,1.85)),V((sx+.03,.0,1.62)),V((sx,-.02,1.43))];boru(gv,egri(b),lambda t:.085*(1-t)+.028,lambda t:(.85,.42,.02))
    for a in(-60,-95,-130,90):
        d=V((math.cos(math.radians(a)),math.sin(math.radians(a)),0));o=b[2];boru(gv,egri([o,o+d*.11+V((0,0,.02)),o+d*.19+V((0,0,-.08))],8),lambda t:.027*(1-t)+.007,lambda t:mix((.85,.42,.02),(.1,.06,.02),max(0,t*2-1)),8)
odun=mat('odun',(.17,.075,.035),.75,var=.45,vs=9,bump=(18,1,False))
g=G('dal',odun,True);boru(g,egri([V((-1.05,-.05,1.28)),V((-.6,0,1.37)),V((-.02,0,1.38)),V((.55,0,1.24)),V((1.0,0,.72)),V((1.22,0,.1)),V((1.26,0,-.5))]),lambda t:.085+.1*t+.012*math.sin(t*40),lambda t:(1,1,1),18)
B=V((84,-1,0));yaw=math.radians(-72)   # kus yerel -> dunya : yerel +y = bakis yonu
yaw=math.atan2(.18,1)-math.pi/2
D=Matrix.Translation(B)@Matrix.Rotation(yaw,4,'Z')
for o in(kus.yap(),gv.yap(),g.yap()):o.matrix_world=D
# elma tabela
el=G('elma',mat('elma',(.42,.004,.012),.22,coat=.8,var=.08),True);P=[]
for i in range(25):
    a=math.pi*i/24;r=.72*math.sin(a)*(1+.14*math.cos(a));z=.62*math.cos(a)-.17*math.exp(-(a/.45)**2)+.05*math.exp(-((math.pi-a)/.3)**2);P.append([V((r*math.cos(2*math.pi*k/40),r*.42*math.sin(2*math.pi*k/40),z)) for k in range(40)])
el.grid(P,[[(1,1,1)]*40]*25,kapali=True)
sp=G('sap',mg,True);boru(sp,egri([V((0,0,.42)),V((-.03,0,.62)),V((-.14,0,.78))]),lambda t:.035+.012*t,lambda t:(.16,.07,.03));kt=G('ytx',mk,True)
eski=kus;kus=kt;tuy(V((-.02,0,.6)),V((1,0,.75)),onr,.62,.13,[(0,(.02,.3,.03)),(1,(.05,.5,.05))],uc=.45);kus=eski
boru(sp,egri([V((-.52,-.12,.32)),V((-.6,-.2,.55)),V((-.78,-.22,.68)),V((-.95,-.24,.66))]),lambda t:.075+.02*math.sin(t*70)*.3,lambda t:(.8,.38,.03))
for x in(-1.0,-.86):kure(sp,V((x,-.31,.76)),.06,(.75,.62,.4));kure(sp,V((x,-.36,.76)),.028,(.01,.01,.01))
E2=D@Matrix.Translation(V((1.62,-2.05,1.0)))@Matrix.Rotation(math.radians(-4),4,'Z')@Matrix.Scale(.72,4)
for o in(el.yap(),sp.yap(),kt.yap()):o.matrix_world=E2
dk=G('direk',mat('direk',(.5,.5,.5),.4));dk.box(V((0,.05,0)),V((1,0,0)),V((0,1,0)),.1,.1,-1.8,-.4);dk.yap().matrix_world=E2
ft=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf')
for tx,z in(('Anka Kuşu',.1),('Masal Adası',-.16)):
    q=bpy.data.curves.new('y','FONT');q.body=tx;q.size=.205;q.align_x='CENTER';q.extrude=.01;q.font=ft;q.materials.append(mat('beyaz',(.85,.85,.85),.5));o=bpy.data.objects.new('y',q);C.objects.link(o)
    o.matrix_world=E2@Matrix.Translation(V((0,-.325,z)))@Matrix.Rotation(math.pi/2,4,'X')
exec(open('cevre.py').read())
