# Son Siparis - tum 3D sahneler. env: SAHNE=motor|bina|koridor|el|giris|ayak  W H SPP OUT KARE="0-59" (yoksa tek kare, T=0..1)
import bpy,math,random,os,json
from mathutils import Vector,Matrix
from bpy_extras.object_utils import world_to_camera_view
env=os.environ.get;SC=env('SAHNE','koridor');W,H,SPP=int(env('W','540')),int(env('H','960')),int(env('SPP','48'))
OUT=env('OUT','/tmp/x.jpg');KARE=env('KARE');T0=float(env('T','0'));AYK=env('AYK');YON=float(env('YON','0'));pi=math.pi
random.seed(3);bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
lin=lambda *c:tuple((x/255/12.92 if x<10.3 else ((x/255+.055)/1.055)**2.4) for x in c)
class NT:
    def __init__(s,t):s.t=t
    def n(s,typ,ins=None,**kw):
        x=s.t.nodes.new(typ)
        for k,v in kw.items():setattr(x,k,v)
        for k,v in (ins or {}).items():
            if isinstance(v,bpy.types.NodeSocket):s.t.links.new(v,x.inputs[k])
            else:x.inputs[k].default_value=v
        return x
    def m(s,op,a,b=0.):return s.n('ShaderNodeMath',{0:a,1:b},operation=op).outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        c=lambda v:v if isinstance(v,bpy.types.NodeSocket) else (*v,1)
        return s.n('ShaderNodeMix',{0:f,6:c(a),7:c(b)},data_type='RGBA',blend_type=mode).outputs[2]
    def rg(s,v,a,b,c=0.,d=1.):return s.n('ShaderNodeMapRange',{0:v,1:a,2:b,3:c,4:d}).outputs[0]
    def noise(s,sc,det=5,vec=None,r=.55):
        i={'Scale':sc,'Detail':det,'Roughness':r}
        i['Vector']=vec if vec else s.pos()
        return s.n('ShaderNodeTexNoise',i).outputs[0]
    def pos(s):return s.n('ShaderNodeNewGeometry').outputs['Position']
    def xyz(s):return s.n('ShaderNodeSeparateXYZ',{0:s.pos()}).outputs
MM={}
def mat(name,fn):
    if name in MM:return MM[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;t.nodes.clear();k=NT(t);sh=fn(k)
    o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(sh,o.inputs[0]);MM[name]=m;return m
def bsdf(k,col,rough=.5,metal=0.,bump=None,bs=.2,bd=.004,**kw):
    i={'Base Color':col if isinstance(col,bpy.types.NodeSocket) else (*col,1),'Roughness':rough,'Metallic':metal};i.update(kw)
    if bump is not None:i['Normal']=k.n('ShaderNodeBump',{'Strength':bs,'Distance':bd,'Height':bump}).outputs[0]
    return k.n('ShaderNodeBsdfPrincipled',i).outputs[0]
def duz(name,c,r=.5,m=0.):return mat(name,lambda k:bsdf(k,lin(*c),k.rg(k.noise(14),.3,.7,max(.05,r-.12),min(1,r+.12)),m,k.noise(180,2),.06,.001))
def isik(name,c,g):return mat(name,lambda k:k.n('ShaderNodeEmission',{0:(*lin(*c),1),1:g}).outputs[0])
def duvar(name,alt,ust,h):
    def f(k):
        z=k.xyz()[2];n=k.noise(2.2,7);kir=k.rg(k.noise(5,8),.42,.72);c=k.mix(k.rg(z,h-.002,h+.002),lin(*alt),lin(*ust))
        c=k.mix(k.m('MULTIPLY',kir,.55),c,lin(70,62,48),'MULTIPLY');c=k.mix(k.m('MULTIPLY',k.rg(z,.35,0.),.6),c,lin(60,52,42),'MULTIPLY')
        cat=k.n('ShaderNodeTexVoronoi',{'Scale':1.3,'Vector':k.n('ShaderNodeVectorMath',{0:k.pos(),1:k.n('ShaderNodeTexNoise',{'Scale':3.,'Detail':6}).outputs[1]},operation='ADD').outputs[0]},feature='DISTANCE_TO_EDGE').outputs[0]
        cz=k.m('MULTIPLY',k.rg(cat,.006,.0),k.rg(n,.5,.6));c=k.mix(cz,c,lin(40,36,30))
        return bsdf(k,c,k.mix(k.rg(z,h-.002,h+.002),(.32,)*3,(.8,)*3),0.,k.m('ADD',k.noise(60,4),k.m('MULTIPLY',cz,-2.)),.25,.004)
    return mat(name,f)
def mozaik(k,islak=0.):
    p=k.xyz();v=k.n('ShaderNodeTexVoronoi',{'Scale':75.,'Vector':k.pos()});r=k.n('ShaderNodeSeparateColor',{0:v.outputs[1]}).outputs[0]
    c=k.n('ShaderNodeValToRGB',{0:r});e=c.color_ramp.elements
    for q,(a,b) in zip([e[0],e[1],e.new(.5),e.new(.75)],[(0,(96,90,80)),(1,(196,188,172)),(.4,(140,130,114)),(.7,(60,56,50))]):q.position=a;q.color=(*lin(*b),1)
    g=lambda a:k.m('LESS_THAN',k.m('PINGPONG',a,.2),.0025);d=k.m('MAXIMUM',g(p[0]),g(p[1]))
    co=k.mix(d,c.outputs[0],lin(38,34,30));co=k.mix(k.m('MULTIPLY',k.rg(k.noise(2.5,6),.4,.75),.6),co,lin(66,56,44),'MULTIPLY')
    return bsdf(k,co,k.rg(k.noise(4,6),.35,.65,.16,.42),0.,d,-.3,.003)
def ahsap(name,a,b,ek=0.,r=.35):
    def f(k):
        p=k.n('ShaderNodeVectorMath',{0:k.pos(),1:(14,1.1,14) if ek else (14,14,1.1)},operation='MULTIPLY').outputs[0]
        n=k.noise(1.6,8,p,.6);c=k.mix(k.rg(n,.32,.68),lin(*a),lin(*b));h=n
        if ek:
            q=k.xyz();d=k.m('LESS_THAN',k.m('PINGPONG',q[0],ek/2),.0014);c=k.mix(d,c,lin(14,9,6))
            fl=k.n('ShaderNodeTexWhiteNoise',{'W':k.m('FLOOR',k.m('DIVIDE',q[0],ek))},noise_dimensions='1D').outputs[0];c=k.mix(k.m('MULTIPLY',fl,.45),c,lin(50,30,18),'MULTIPLY')
        return bsdf(k,c,k.rg(n,.3,.7,r-.08,r+.14),0.,h,.12,.002)
    return mat(name,f)
def ob(me,name,mt=None):
    o=bpy.data.objects.new(name,me);C.objects.link(o)
    if mt:me.materials.append(mt)
    return o
def kutu(x,y,z,a,b,c,mt,bev=.004,rot=None,seg=2):
    """merkez x,y,z  boyut a,b,c"""
    v=[(i*a/2,j*b/2,l*c/2) for i in(-1,1) for j in(-1,1) for l in(-1,1)];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new('k');me.from_pydata(v,[],f);o=ob(me,'k',mt);o.location=(x,y,z)
    if rot:o.rotation_euler=rot
    if bev:q=o.modifiers.new('b','BEVEL');q.width=min(bev,min(a,b,c)*.49);q.segments=seg;q.limit_method='NONE';me.shade_smooth();o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def op(fn,mt,loc,rot=(0,0,0),sc=(1,1,1),**kw):
    fn(location=loc,rotation=rot,**kw);o=bpy.context.object;o.scale=sc
    if mt:o.data.materials.append(mt)
    if o.type=='MESH':o.data.shade_smooth()
    return o
sil=lambda mt,loc,r,d,rot=(0,0,0),v=40:op(bpy.ops.mesh.primitive_cylinder_add,mt,loc,rot,radius=r,depth=d,vertices=v)
top=lambda mt,loc,r,sc=(1,1,1),rot=(0,0,0):op(bpy.ops.mesh.primitive_uv_sphere_add,mt,loc,rot,sc,radius=r,segments=40,ring_count=24)
def boru(pts,r,mt,cyc=False):
    cu=bpy.data.curves.new('b','CURVE');cu.dimensions='3D';cu.bevel_depth=r if not isinstance(r,(list,tuple)) else 1;cu.bevel_resolution=8;cu.use_fill_caps=True
    s=cu.splines.new('NURBS');s.points.add(len(pts)-1);s.use_endpoint_u=True;s.order_u=3;s.use_cyclic_u=cyc
    for i,(p,q) in enumerate(zip(s.points,pts)):p.co=(*q,1);p.radius=r[i] if isinstance(r,(list,tuple)) else 1
    return ob(cu,'b',mt)
def yazi(s,loc,rot,size,mt,ex=.001):
    cu=bpy.data.curves.new('y','FONT');cu.body=s;cu.size=size;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=ex;o=ob(cu,'y',mt);o.location=loc;o.rotation_euler=rot;return o
def lamba(typ,loc,e,c,size=.1,rot=(0,0,0),**kw):
    l=bpy.data.lights.new('l',typ);l.energy=e;l.color=lin(*c)
    if typ=='AREA':l.size=size
    elif typ!='SUN':l.shadow_soft_size=size
    for k,v in kw.items():setattr(l,k,v)
    o=ob(l,'l');o.location=loc;o.rotation_euler=rot;return o
def orgu(o):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.convert(target='MESH');o=bpy.context.object;o.data.shade_smooth();return o
def birles(obs,vox,mt,smooth=6):
    """parcalari tek yumusak govdeye cevirir"""
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs:o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0];bpy.ops.object.convert(target='MESH');bpy.ops.object.join();o=bpy.context.object;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m.use_smooth_shade=True;m=o.modifiers.new('s','SMOOTH');m.iterations=smooth;m.factor=.5
    o.data.materials.clear();o.data.materials.append(mt);return o
def kam(loc,hedef,mm=26,roll=0.,f=None,odak=None):
    c=bpy.data.cameras.new('c');c.sensor_fit='VERTICAL';c.sensor_height=36;c.lens=mm;c.clip_start=.01;o=ob(c,'cam');S.camera=o;yon(o,loc,hedef,roll)
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=odak or (Vector(hedef)-Vector(loc)).length
    return o
def yon(o,loc,hedef,roll=0.):
    o.location=loc;q=(Vector(hedef)-Vector(loc)).to_track_quat('-Z','Y');o.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler()
def dunya(c,g):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*lin(*c),1);b.inputs[1].default_value=g
AY=None
def ayakkabi(loc,rz,ayna=False,rx=0.):
    global AY
    if AY is None:
        bpy.ops.import_scene.gltf(filepath=AYK);AY=[o for o in bpy.context.selected_objects if o.type=='MESH'][0]
        bpy.context.view_layer.update();me=AY.data.copy();me.transform(AY.matrix_world);xs=[v.co for v in me.vertices];mn=[min(v[i] for v in xs) for i in range(3)];mx=[max(v[i] for v in xs) for i in range(3)]
        L=max(mx[0]-mn[0],mx[1]-mn[1]);me.transform(Matrix.Scale(.30/L,4)@Matrix.Translation((-(mn[0]+mx[0])/2,-(mn[1]+mx[1])/2,-mn[2])))
        if mx[0]-mn[0]>mx[1]-mn[1]:me.transform(Matrix.Rotation(pi/2,4,'Z'))
        for o in list(bpy.context.selected_objects):bpy.data.objects.remove(o,do_unlink=True)
        AY=me
    o=bpy.data.objects.new('ay',AY);C.objects.link(o);o.location=loc;o.rotation_euler=(rx,0,rz);o.scale=(-1 if ayna else 1,1,1);return o
kumas=lambda name,c,sc=900:mat(name,lambda k:bsdf(k,k.mix(k.rg(k.noise(3,4),.35,.7,0,.5),lin(*c),(0,0,0)),.85,0.,k.m('ADD',k.m('MULTIPLY',k.noise(sc,1),.25),k.noise(9,5)),.7,.012,**{'Sheen Weight':.25}))
siyah=lambda:duz('siyah',(16,16,18),.35);krom=lambda:duz('krom',(180,180,184),.22,1.)
# ---- telefon: ekran (x,z) duzleminde, -y'ye bakar
TW,TH=.074,.158
def telefon(M,isikg=1.6):
    b=kutu(0,0,0,TW,.0085,TH,duz('tel',(22,22,25),.25,.6),.0042,seg=4)
    e=kutu(0,-.0043,0,TW-.005,.0004,TH-.005,isik('ekr',(150,170,190),isikg),0)
    bpy.context.view_layer.update()
    for o in(b,e):o.matrix_world=M@o.matrix_world
    return M
def ekrankose(M):
    w,h=(TW-.0052)/2,(TH-.0052)/2;bpy.context.view_layer.update()
    r=[]
    for x,z in((-w,h),(w,h),(w,-h),(-w,-h)):p=world_to_camera_view(S,S.camera,M@Vector((x,-.0046,z)));r.append([round(p.x*1080,2),round((1-p.y)*1920,2)])
    json.dump(r,open(OUT.rsplit('.',1)[0]+'.json','w'));print('ekran',r)
def eldiven(M):
    """sol el telefonu arkadan kavrar"""
    mt=mat('eld',lambda k:bsdf(k,lin(13,13,15),k.rg(k.noise(60,4),.35,.65,.34,.55),0.,k.m('ADD',k.noise(900,2),k.m('MULTIPLY',k.noise(90,5),.8)),.35,.0012))
    o=[]
    for i,(z,l,r) in enumerate(((.026,.0,.0086),(.006,.003,.0090),(-.0145,.001,.0087),(-.0335,-.004,.0076))):
        o.append(boru([(-.012,.034,z-.012),(.022,.031,z-.004),(.041,.019,z),(.0465+l*.2,.004,z+.002),(.0425+l*.3,-.0065,z+.003),(.036+l,-.0098,z+.004)],[r*1.15,r*1.12,r*1.03,r*1.06,r*.98,r*.88],mt));o.append(top(mt,(.0355+l,-.0098,z+.004),r*.9,(1.25,.9,1)))
    o.append(boru([(-.02,.036,-.07),(-.041,.026,-.045),(-.049,.010,-.016),(-.0462,-.003,.010),(-.0415,-.0095,.028)],[.0165,.0145,.0112,.0104,.0092],mt));o.append(top(mt,(-.0408,-.0098,.030),.0095,(.95,.85,1.35)))
    o.append(top(mt,(0,.036,-.03),.03,(1.35,.5,1.6)));o.append(top(mt,(-.012,.036,-.066),.03,(1.1,.62,1.2)))
    o.append(boru([(-.008,.036,-.07),(-.004,.044,-.12),(0,.056,-.17)],[.03,.029,.031],mt))
    g=birles(o,.0010,mt,4);kol=orgu(boru([(-.002,.05,-.135),(.004,.07,-.2),(.02,.11,-.34)],[.044,.052,.062],kumas('mont',(24,27,34))))
    q=kol.modifiers.new('s','SUBSURF');q.render_levels=2;d=bpy.data.textures.new('kir','CLOUDS');d.noise_scale=.03;q=kol.modifiers.new('d','DISPLACE');q.texture=d;q.strength=.016
    bpy.context.view_layer.update()
    for x in(g,kol):x.matrix_world=M@x.matrix_world
def kaskli(x,y,z,mt,rz=0.):
    """kaskli, sirtinda siparis cantasi olan kurye golgesi, 1.80 m, -y'ye bakar"""
    mo=kumas('mont2',(26,28,34),300);g=[]
    v=birles([boru([(0,.01,1.52),(0,.01,1.44),(0,.0,1.30),(.005,0,1.12),(.01,0,.98),(.01,0,.84)],[.075,.135,.195,.185,.178,.172],mo),boru([(-.175,.01,1.385),(-.08,.01,1.455),(.08,.01,1.45),(.175,.01,1.375)],[.075,.095,.095,.075],mo),
      boru([(-.185,.01,1.40),(-.245,.02,1.24),(-.268,.03,1.08),(-.262,-.03,.93),(-.25,-.07,.82)],[.078,.075,.066,.060,.052],mo),boru([(.185,.01,1.39),(.24,.02,1.22),(.258,.03,1.06),(.245,-.05,.92),(.225,-.10,.81)],[.078,.075,.066,.060,.052],mo),
      top(mo,(-.247,-.085,.775),.045,(.8,1,1.25)),top(mo,(.22,-.115,.765),.045,(.8,1,1.25))],.009,mo,3)
    d=bpy.data.textures.new('kv','CLOUDS');d.noise_scale=.07;q=v.modifiers.new('d','DISPLACE');q.texture=d;q.strength=.03;g.append(v)
    for s,yy in((-1,0),(1,-.07)):
        b=birles([boru([(s*.088,0,.90),(s*.105,yy*.4,.68),(s*.112,yy*.8,.48),(s*.12,yy,.10)],[.105,.092,.074,.066],mo),top(mo,(s*.125,yy-.05,.045),.06,(.8,2.1,.75))],.009,mo,3);q=b.modifiers.new('d','DISPLACE');q.texture=d;q.strength=.02;g.append(b)
    ks=duz('kask',(14,14,16),.18);kx=bpy.data.objects.new('kx',None);C.objects.link(kx);kx.location=(0,0,1.53);kx.rotation_euler=(math.radians(6),math.radians(13),0)
    h=birles([top(ks,(0,.012,.135),.14,(.93,1.08,1.0)),top(ks,(0,-.055,.055),.095,(1.0,1.05,.75)),top(ks,(0,.05,.06),.105,(1.0,1.0,.8))],.006,ks,6)
    vz=top(duz('vizor',(4,4,5),.05),(0,-.03,.135),.128,(.93,1.05,.52))
    for o in(h,vz):o.parent=kx
    ca=kutu(0,.33,1.30,.48,.38,.58,duz('canta',(34,30,28),.55),.03);se=kutu(0,.33,1.595,.49,.39,.02,duz('canta',(34,30,28),.55),.008)
    rf=mat('refl',lambda k:bsdf(k,lin(190,196,190),.3));k4=kutu(0,-.186,1.13,.33,.004,.028,rf,0)
    ob0=bpy.data.objects.new('kurye',None);C.objects.link(ob0)
    for o in g+[kx,ca,se]:o.parent=ob0
    bpy.data.objects.remove(k4,do_unlink=True)
    ob0.location=(x,y,z);ob0.rotation_euler[2]=rz;return ob0
# ================= sahneler
def daire(acik=0.,sensor=1.,ic=1.,golge=None):
    """apartman sahanligi (y<0) + daire holu (y>0). kapi y=0, x 0..0.95"""
    dv=duvar('sahanlik',(96,122,112),(206,200,184),1.35);mz=mat('moz',mozaik);bey=duz('tavan',(196,192,180),.8);kah=ahsap('kapi',(74,40,22),(38,19,11));cer=duz('cerceve',(48,28,18),.4)
    kutu(.475,-3,-.05,2.7,6.2,.1,mz,0);kutu(.475,-3,2.65,2.7,6.2,.1,bey,0)
    kutu(-.925,-3,1.3,.1,6.2,2.7,dv,0);kutu(1.875,-3,1.3,.1,6.2,2.7,dv,0)
    for a,b,z0,z1 in((-.9,-.06,0,2.6),(1.01,1.9,0,2.6),(-.06,1.01,2.13,2.6)):kutu((a+b)/2,.06,(z0+z1)/2,b-a,.12,z1-z0,dv,0)
    # supurgelik
    sm=duz('sup',(58,50,44),.35)
    kutu(-.868,-3,.05,.014,6,.1,sm);kutu(1.818,-3,.05,.014,6,.1,sm);kutu(-.49,-.007,.05,.76,.014,.1,sm);kutu(1.44,-.007,.05,.76,.014,.1,sm)
    for x in(-.03,.98):kutu(x,.05,1.065,.07,.17,2.13,cer,.006)
    kutu(.475,.05,2.115,1.08,.17,.07,cer,.006);kutu(.475,.05,.012,.95,.17,.024,cer,.004)
    # kapi kanadi: mentese x=.005 (sol), iceri acilir
    pv=bpy.data.objects.new('pv',None);C.objects.link(pv);pv.location=(.005,.05,0)
    K=[kutu(.47,0,1.05,.94,.06,2.05,kah,.005)]
    for zc,h in((.42,.56),(1.05,.46),(1.68,.56)):
        K+=[kutu(.47,-.033,zc,.70,.012,h,kah,.006),kutu(.47,-.042,zc,.60,.014,h-.10,kah,.007)]
    pr=duz('pirinc',(176,136,70),.28,1.)
    K+=[kutu(.875,-.035,1.05,.045,.012,.24,pr,.004),sil(pr,(.875,-.06,1.09),.010,.06,(pi/2,0,0)),boru([(.875,-.088,1.09),(.82,-.09,1.092),(.755,-.088,1.088)],.0095,pr),sil(siyah(),(.875,-.043,1.00),.009,.006,(pi/2,0,0)),
        sil(pr,(.47,-.036,1.52),.014,.012,(pi/2,0,0)),sil(siyah(),(.47,-.043,1.52),.008,.003,(pi/2,0,0)),yazi('6',(.47,-.054,1.72),(pi/2,0,0),.11,pr,.003),
        kutu(.47,-.05,1.60,.17,.004,.042,pr,.002),yazi('KEREM A.',(.47,-.0535,1.60),(pi/2,0,0),.025,siyah(),.0004)]
    for o in K:o.parent=pv
    pv.rotation_euler[2]=math.radians(acik)
    # zil, otomat, sayac dolabi, komsu kapisi, paspas, boru
    kutu(1.13,-.008,1.25,.055,.016,.09,duz('zil',(226,222,210),.4),.006);sil(krom(),(1.13,-.018,1.26),.012,.008,(pi/2,0,0))
    kutu(-.862,-1.5,1.25,.02,.09,.09,duz('zil',(226,222,210),.4),.005);op(bpy.ops.mesh.primitive_uv_sphere_add,isik('oto',(255,120,40),3),(-.85,-1.5,1.25),radius=.006)
    dol=duz('dolap',(150,152,150),.45,.3);kutu(1.80,-1.35,1.45,.06,.62,.85,dol,.006);kutu(1.765,-1.35,1.45,.012,.56,.79,dol,.004);sil(siyah(),(1.757,-1.11,1.45),.012,.012,(0,pi/2,0))
    kutu(-.86,-2.9,1.05,.05,1.0,2.1,cer,.006);kutu(-.835,-2.9,1.05,.04,.86,2.0,kah,.006)
    pas=mat('paspas',lambda k:bsdf(k,k.mix(k.rg(k.noise(30,5),.35,.7),lin(92,78,60),lin(48,40,32)),.95,0.,k.noise(420,3),1.,.012));kutu(.475,-.42,.008,.72,.44,.016,pas,.006)
    bo=duz('boru',(188,182,168),.5);sil(bo,(1.74,-.10,1.3),.028,2.6);[sil(bo,(1.74,-.10,z),.036,.05) for z in(.5,1.9)]
    boru([(-.86,-.02,2.45),(-.3,-.02,2.44),(.4,-.02,2.45),(1.13,-.02,2.43),(1.13,-.02,1.30)],.004,duz('kablo',(200,196,186),.5))
    # tavan armaturu
    sil(duz('arm',(210,206,196),.5),(.475,-1.5,2.585),.15,.03);top(isik('kubbe',(255,226,176),9*sensor+.004),(.475,-1.5,2.57),.125,(1,1,.55))
    lamba('POINT',(.475,-1.5,2.38),75*sensor,(255,222,170),.12)
    # ---- hol
    hd=duvar('hol',(150,136,120),(158,146,130),.9);prk=ahsap('parke',(122,78,44),(78,46,24),.09,.3)
    kutu(.475,2.6,-.05,1.45,5.0,.1,prk,0);kutu(.475,2.6,2.65,1.45,5.0,.1,bey,0);kutu(-.30,2.6,1.3,.1,5.0,2.7,hd,0);kutu(1.25,2.6,1.3,.1,5.0,2.7,hd,0)
    # hol sonu: salon kapisi (isikli)
    kutu(-.02,4.6,1.3,.46,.1,2.7,hd,0);kutu(1.05,4.6,1.3,.3,.1,2.7,hd,0);kutu(.55,4.6,2.38,.75,.1,.6,hd,0)
    for x in(.21,.90):kutu(x,4.55,1.04,.05,.16,2.1,cer,.005)
    kutu(.555,4.55,2.09,.74,.16,.05,cer,.005)
    kutu(.55,7.6,1.3,4,.1,2.7,duz('sal',(196,170,130),.9),0);kutu(.55,6.2,-.05,4,3.2,.1,prk,0);kutu(.55,6.2,2.65,4,3.2,.1,bey,0)
    lamba('AREA',(.55,6.2,2.5),150*ic,(255,178,96),.7,(0,0,0));lamba('POINT',(.55,5.2,1.9),16*ic,(255,170,90),.15)
    sup=duz('sup2',(200,190,172),.4);kutu(-.243,2.6,.05,.014,5,.1,sup);kutu(1.193,2.6,.05,.014,5,.1,sup)
    # aski, ayna, sehpa
    kutu(1.185,1.55,1.72,.03,.75,.10,cer,.006);[sil(pr,(1.155,y,1.70),.008,.06,(0,pi/2,0)) for y in(1.28,1.55,1.82)]
    mo=kumas('mont',(24,27,34));g=birles([boru([(1.10,1.55,1.66),(1.08,1.55,1.45),(1.075,1.55,1.15),(1.08,1.55,.9)],[.055,.13,.145,.15],mo),boru([(1.09,1.45,1.56),(1.07,1.38,1.3),(1.07,1.37,.95)],[.06,.06,.05],mo),boru([(1.09,1.65,1.56),(1.07,1.72,1.3),(1.07,1.73,.95)],[.06,.06,.05],mo)],.012,mo,3)
    d=bpy.data.textures.new('kv','CLOUDS');d.noise_scale=.11;q=g.modifiers.new('d','DISPLACE');q.texture=d;q.strength=.05
    kutu(-.235,2.3,1.5,.02,.5,.75,cer,.006);kutu(-.223,2.3,1.5,.004,.43,.68,duz('ayna',(230,230,235),.12,1.),.001)
    kutu(.475,.62,.006,.78,.46,.012,mat('kilim',lambda k:bsdf(k,k.mix(k.m('LESS_THAN',k.m('PINGPONG',k.xyz()[0],.045),.014),lin(92,30,28),lin(170,140,100)),.95,0.,k.noise(380,3),1.,.008)),.004)
    ayakkabi((.40,.63,.012),pi+.10);ayakkabi((.545,.66,.012),pi-.16,True)
    # islak ayak izleri: kapidan salona
    iz=mat('iz',lambda k:k.n('ShaderNodeMixShader',{0:k.rg(k.noise(26,4),.40,.52,0.,.85),1:k.n('ShaderNodeBsdfTransparent').outputs[0],2:bsdf(k,lin(26,15,9),.04)}).outputs[0])
    for i in range(6):
        s=1 if i%2 else -1;y=1.15+i*.52
        for dy,r,sy in((.055,.05,1.55),(-.085,.036,1.25)):op(bpy.ops.mesh.primitive_circle_add,iz,(.5+s*.10,y+dy,.0012),sc=(1,sy,1),radius=r,vertices=40,fill_type='NGON')
    kutu(1.75,7.0,.4,.9,1.6,.8,duz('kol',(92,64,48),.8),.12);kutu(.55,7.53,1.55,.7,.03,.5,cer,.01);kutu(.55,7.51,1.55,.6,.01,.4,duz('tablo',(70,86,80),.6),0)
    if golge is not None:kaskli(.56,golge,0,duz('golge',(9,9,10),.7))
    return pv
if SC=='koridor':
    dunya((20,30,40),.02);daire(0,float(env('SEN','1')),.0)
    c=kam((.45,-4.6,1.62),(.47,0,1.35),25);f0,f1=(.45,-4.6,1.62),(.47,-1.75,1.60)
    def an(t):
        e=t*t*(3-2*t)*.35+t*.65;ad=t*4*pi*1.02;p=[a+(b-a)*e for a,b in zip(f0,f1)];p[2]+=abs(math.sin(ad))*.028-.014;p[0]+=math.sin(ad)*.014;yon(c,p,(.47+math.sin(ad+.5)*.012,0,1.32),math.sin(ad)*.006)
elif SC=='giris':
    dunya((20,30,40),.012);pv=daire(0,float(env('SEN','0')),1.,float(env('GOL')) if env('GOL') else None);lamba('SPOT',(.55,-1.8,1.55),float(env('FEN','70')),(210,225,255),.03,(math.radians(62),0,0),spot_size=1.0,spot_blend=.9)
    c=kam((.47,-1.75,1.60),(.47,0,1.32),25)
    if env('ON'):lamba('SPOT',(.30,-.2,1.9),float(env('ON')),(200,218,255),.02,(math.radians(82),0,math.radians(-4)),spot_size=.42,spot_blend=.9)
    def an(t):
        # 0-.45 kapi aralanir, .5-1 bakis ayakkabiya iner
        k=min(1,t/.5);k=1-(1-k)**2.2;pv.rotation_euler[2]=math.radians(82*k);q=max(0,min(1,(t-.5)/.42));q=q*q*(3-2*q);yon(c,(.47+.01*math.sin(t*9),-1.75+.95*q,1.60-.12*q),(.47,.0+.66*q+ .0,1.32-1.24*q),.01*math.sin(t*7))
elif SC=='ayak':
    dunya((20,30,40),.02);daire(82,0,1.);lamba('SPOT',(.60,-.05,1.45),48,(215,228,255),.03,(math.radians(6),0,0),spot_size=1.35,spot_blend=.8)
    kot=kumas('kot',(38,44,58),600)
    for s in(-1,1):
        ayakkabi((.475+s*.10,-.36+(.03 if s>0 else 0),.016),-s*.08,s>0)
        b=orgu(boru([(.475+s*.10,-.45,.075),(.475+s*.10,-.455,.2),(.475+s*.10,-.50,.46),(.475+s*.10,-.62,.72),(.475+s*.10,-.80,.95)],[.056,.058,.066,.078,.09],kot));q=b.modifiers.new('s','SUBSURF');q.render_levels=3;d=bpy.data.textures.new('kv%d'%s,'CLOUDS');d.noise_scale=.05;q=b.modifiers.new('d','DISPLACE');q.texture=d;q.strength=.02
    c=kam((.475,-.17,1.5),(.475,.10,0),25);an=lambda t:None
elif SC=='el':
    dunya((20,30,40),.02);daire(0,float(env('SEN','1')),0.)
    M=Matrix.Translation((.475,-1.86,1.47))@Matrix.Rotation(math.radians(-14),4,'X')@Matrix.Rotation(.05,4,'Y');telefon(M,2.2);eldiven(M);lamba('AREA',(.475,-1.90,1.48),.35,(170,190,210),.1,(math.radians(-100),0,0));lamba('AREA',(.80,-2.05,1.62),1.0,(255,196,140),.12,(math.radians(20),math.radians(60),0))
    c=kam((.47,-2.17,1.55),(.476,-1.86,1.473),43,f=2.8,odak=.32);an=lambda t:None
elif SC=='motor':
    dunya((14,20,34),.6)
    asf=mat('asf',lambda k:bsdf(k,k.mix(k.noise(60,4),lin(22,22,24),lin(44,44,46)),k.rg(k.noise(1.1,5),.42,.6,.04,.5),0.,k.noise(200,3),.5,.006));kutu(0,30,-.05,60,90,.1,asf,0)
    for i in range(150):
        y=random.uniform(9,48);s=random.choice((-1,1));r=random.choice(((255,150,60),(255,190,110),(255,150,60),(255,60,40),(120,200,255),(255,240,210)));top(isik('i%d'%i,r,random.uniform(10,45)),(s*random.uniform(1.6,3+y*.32),y,random.uniform(.5,7)),random.uniform(.03,.08))
    for x,y in((-3.2,14),(3.4,20),(-3.6,30)):lamba('POINT',(x,y,5.5),900,(255,150,70),.2);top(isik('sl',(255,160,80),60),(x,y,5.5),.16)
    bi=duz('bina',(40,38,40),.9);[kutu(s*(6.5+random.random()),y,5,4,8,random.uniform(9,14),bi,0) for s in(-1,1) for y in range(6,60,9)]
    g=siyah();al=duz('alu',(110,112,118),.35,1.);boru([(-.40,.02,.985),(-.24,.10,1.02),(-.11,.155,1.0),(0,.16,.985),(.11,.155,1.0),(.24,.10,1.02),(.40,.02,.985)],.0115,al)
    las=mat('lastik',lambda k:bsdf(k,lin(17,17,18),.7,0.,k.m('PINGPONG',k.xyz()[0],.004),1.,.004))
    kutu(0,.21,.94,.24,.16,.09,g,.035,seg=6);sil(krom(),(0,.16,.955),.017,.05)
    for s in(-1,1):boru([(s*.24,.10,1.02),(s*.33,.055,1.0),(s*.42,.01,.98)],.0175,las);boru([(s*.20,.15,1.02),(s*.29,.135,1.012),(s*.40,.085,.985)],.0055,al);kutu(s*.205,.115,1.02,.055,.045,.045,g,.012);boru([(s*.21,.13,1.04),(s*.25,.15,1.13),(s*.29,.16,1.19)],.0045,g);op(bpy.ops.mesh.primitive_uv_sphere_add,g,(s*.31,.17,1.235),radius=.055,sc=None or (1,1,1)).scale=(1.15,.35,.75)
    boru([(-.17,.13,1.0),(-.10,.22,.93),(-.03,.26,.86)],.005,g);boru([(.17,.13,1.0),(.09,.22,.92),(.02,.26,.86)],.005,g)
    M=Matrix.Translation((0,.105,1.105))@Matrix.Rotation(math.radians(-14),4,'X');telefon(M,2.);tu=[kutu(0,.010,0,.05,.012,.10,g,.004),kutu(-.041,0,-.02,.010,.022,.03,g,.004),kutu(.041,0,-.02,.010,.022,.03,g,.004),kutu(0,-.001,-.083,.03,.022,.010,g,.003),sil(g,(0,.03,-.03),.013,.05,(pi/2,0,0))]
    bpy.context.view_layer.update()
    for o in tu:o.matrix_world=M@o.matrix_world
    # camda/ekran cevresinde yagmur damlalari
    sud=mat('su',lambda k:bsdf(k,(1,1,1),.02,0.,**{'Transmission Weight':1.,'IOR':1.33}))
    for i in range(140):
        x,z=random.uniform(-.045,.045),random.uniform(-.085,.085)
        if abs(x)<TW/2-.003 and abs(z)<TH/2-.003:continue
        if abs(x)<TW/2 and abs(z)<TH/2:o=top(sud,(x,-.0043,z),random.uniform(.0006,.0014),(1,.5,1));bpy.context.view_layer.update();o.matrix_world=M@o.matrix_world
    for i in range(90):x=random.uniform(-.1,.1);top(sud,(x,.21+random.uniform(-.06,.06),.985),random.uniform(.0008,.002),(1,1,.55))
    lamba('AREA',(-.5,-.4,1.9),14,(150,180,230),.5,(math.radians(35),math.radians(-20),0));lamba('AREA',(.8,.5,1.6),16,(255,160,80),.3,(0,math.radians(65),0))
    c=kam((0,-.225,1.205),(0,.105,1.112),50,f=2.4,odak=.335);an=lambda t:None
elif SC=='bina':
    dunya((16,24,44),.5)
    asf=mat('asf',lambda k:bsdf(k,k.mix(k.noise(30,4),lin(20,20,22),lin(40,40,42)),k.rg(k.noise(.55,6),.42,.58,.03,.55),0.,k.noise(120,3),.4,.008));kutu(0,-8,-.05,40,24,.1,asf,0)
    kal=duz('kaldirim',(92,90,86),.45);kutu(0,1.8,.06,40,3.2,.14,kal,.02);[kutu(-19.5+i*1.0,.18,.065,.97,.2,.15,kal,.015) for i in range(40)]
    def sv(k):
        z=k.xyz();c=k.mix(k.rg(k.noise(.9,7),.35,.7),lin(150,138,118),lin(104,94,80));ak=k.noise(1.,6,k.n('ShaderNodeVectorMath',{0:k.pos(),1:(5,5,.35)},operation='MULTIPLY').outputs[0]);c=k.mix(k.m('MULTIPLY',k.rg(ak,.48,.72),.75),c,lin(54,48,42),'MULTIPLY');return bsdf(k,c,.75,0.,k.noise(40,5),.35,.01)
    dv=mat('siva',sv);bey=duz('dog',(188,186,178),.4);dem=duz('demir',(26,26,28),.5,.4);cam=mat('cam',lambda k:bsdf(k,lin(10,13,18),.06,0.,k.noise(2,2),.03,.02))
    per=mat('perde',lambda k:k.n('ShaderNodeMixShader',{0:.80,1:k.n('ShaderNodeBsdfDiffuse',{0:(*lin(235,205,150),1)}).outputs[0],2:k.n('ShaderNodeBsdfTranslucent',{0:(*lin(250,214,150),1)}).outputs[0]}).outputs[0])
    KT=3.0;Y=3.4;LIT=(0,2)  # sutun, kat
    # cephe: pencere bosluklu parcalar
    XS=[-4.2,0.,4.2];PW,PH=1.7,1.45
    kutu(0,Y+.15,8*KT/2+6*KT,16,.3,KT*7,dv,0) if 0 else None
    for kt in range(6):
        z0=kt*KT+.3;zc=z0+1.65
        if kt==0:
            kutu(-4.6,Y+.15,z0+1.35,6.8,.3,3.3,dv,0);kutu(4.6,Y+.15,z0+1.35,6.8,.3,3.3,dv,0);kutu(0,Y+.15,z0+2.75,2.5,.3,.5,dv,0)
            kutu(0,Y+.3,1.25,2.3,.06,2.6,cam,0);[kutu(x,Y+.24,1.25,.07,.09,2.6,dem) for x in(-1.15,-.55,.05,.65,1.15)];[kutu(0,Y+.24,z,2.3,.09,.07,dem) for z in(.1,1.1,2.1)];kutu(0,Y-.5,2.95,3.2,1.3,.14,dv,.01);continue
        e=[-8]+[v for x in XS for v in(x-PW/2,x+PW/2)]+[8]
        for i in range(0,8,2):kutu((e[i]+e[i+1])/2,Y+.15,z0+KT/2,e[i+1]-e[i],.3,KT,dv,0)
        for i,x in enumerate(XS):
            kutu(x,Y+.15,(z0+zc-PH/2)/2,PW,.3,zc-PH/2-z0,dv,0);kutu(x,Y+.15,(z0+KT+zc+PH/2)/2,PW,.3,z0+KT-zc-PH/2,dv,0)
            kutu(x,Y-.02,zc-PH/2-.03,PW+.2,.42,.06,bey,.01);li=(i-1,kt)==LIT
            for dx in(-PW/2+.035,0,PW/2-.035):kutu(x+dx,Y+.14,zc,.06,.07,PH,bey,.008)
            for dz in(-PH/2+.035,PH/2-.035):kutu(x,Y+.14,zc+dz,PW,.07,.06,bey,.008)
            if li:
                kutu(x,Y+1.9,zc-.1,4,.06,2.7,duz('od',(190,160,118),.9),0);kutu(x,Y+1.1,z0+2.95,4,1.7,.05,duz('ot',(210,200,180),.9),0)
                lamba('AREA',(x+.1,Y+1.8,zc+.25),70,(255,176,90),.16,(math.radians(-90),0,0));LX,LZ=x,zc
                nn=90
                for sx,(a,b) in((0,(-.86,-.20)),(1,(.16,.86))):
                    v=[];f=[]
                    for j in range(nn+1):
                        u=j/nn;px=x+a+(b-a)*u;py=Y+.30+.03*math.sin(u*44)+.012*math.sin(u*97)
                        v+=[(px,py,zc-PH/2-.1),(px,py,zc+PH/2+.1)]
                        if j:q=2*j;f.append((q-2,q,q+1,q-1))
                    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);me.shade_smooth();ob(me,'p',per)
                tl=mat('tul',lambda k:k.n('ShaderNodeMixShader',{0:.55,1:k.n('ShaderNodeBsdfTransparent').outputs[0],2:k.n('ShaderNodeBsdfTranslucent',{0:(*lin(250,220,170),1)}).outputs[0]}).outputs[0]);kutu(x,Y+.36,zc,PW,.004,PH+.2,tl,0)
            else:kutu(x,Y+.19,zc,PW,.01,PH,cam,0);(kutu(x,Y+.17,zc+PH*.28,PW-.1,.03,PH*.42,duz('panjur',(150,146,136),.6),.004) if random.random()<.6 else None)
            if i!=1 and kt%2 and random.random()<.9:kutu(x+1.35,Y-.2,zc-.55,.8,.34,.56,duz('klima',(196,196,190),.5),.03);sil(dem,(x+1.25,Y-.38,zc-.55),.21,.02,(pi/2,0,0))
        # balkon demiri orta sutun disinda
    for x in(-6.6,6.6):sil(duz('oluk',(120,116,108),.5,.3),(x,Y-.08,9),.06,18)
    for kt in(2,3,4):kutu(-7.2,Y-.45,kt*KT+.3,1.4,1.0,.14,dv,.01)
    g=kaskli(LX,Y+.52,LZ-1.32,duz('golge',(9,9,10),.8),float(env('GR','0')))
    # sokak lambasi, agac, park etmis kutular
    sil(dem,(-3.6,-.1,3),.06,6);boru([(-3.6,-.1,5.9),(-3.5,-.35,6.3),(-3.2,-1.1,6.4)],.045,dem);kutu(-3.1,-1.3,6.38,.22,.5,.09,dem,.03);kutu(-3.1,-1.3,6.325,.17,.42,.02,isik('sok',(255,166,84),45),0)
    lamba('SPOT',(-3.1,-1.3,6.3),1500,(255,160,80),.15,(0,0,0),spot_size=2.5,spot_blend=.6);lamba('AREA',(10,-9,12),260,(110,140,220),5,(math.radians(50),0,math.radians(48)))
    for i in range(5):kutu(3.2+i*.02,1.2+.0*i,.0,.01,.01,.01,dem,0)
    kutu(3.4,1.4,.62,.95,.7,.95,duz('cop',(30,56,44),.45),.05);kutu(3.4,1.4,1.13,1.0,.75,.08,duz('cop',(30,56,44),.45),.03)
    c=kam((.5,-9.2,1.55),(.05,3.4,5.7),float(env('MM','37')));yon(c,(.5,-9.2,1.55),(LX*1.+float(env('HX','.05')),3.4,float(env('HZ','5.7'))));S.view_settings.exposure=.45
    def an(t):
        x=float(env('G0','-.62'));y=float(env('G1','.18'));e=min(1,t/.6);e=e*e*(3-2*e);g.location[0]=LX+x+(y-x)*e;g.location[2]=LZ-1.32+.012*abs(math.sin(e*8));g.rotation_euler[2]=math.radians(80*(1-max(0,min(1,(t-.5)/.25)))) 
# ================= cizim
R=S.render;R.engine='CYCLES';y=S.cycles;y.device='CPU';y.samples=SPP;y.use_denoising=True;y.denoiser='OPENIMAGEDENOISE';y.use_adaptive_sampling=True;y.adaptive_threshold=.03;y.max_bounces=int(env("SEK","6"));y.diffuse_bounces=min(3,int(env("SEK","6"))-1);y.transparent_max_bounces=8;y.sample_clamp_indirect=4;y.caustics_reflective=False;y.caustics_refractive=False
R.resolution_x,R.resolution_y=W,H;R.image_settings.file_format='JPEG';R.image_settings.quality=95;R.use_persistent_data=True
S.view_settings.view_transform='AgX';S.view_settings.look=env('LOOK','AgX - Medium High Contrast');S.view_settings.exposure+=float(env('EXP','0'))
if env('KIRP'):a=[float(v) for v in env('KIRP').split(',')];R.use_border=True;R.use_crop_to_border=True;R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=a
if KARE:
    a,b,n=[int(v) for v in KARE.split('-')];ad=int(env('ADIM','1'))
    for i in range(a,b+1,ad):
        p=OUT%i
        if os.path.exists(p):continue
        an(i/(n-1));R.filepath=p;bpy.ops.render.render(write_still=True)
else:
    an(T0);R.filepath=OUT;bpy.ops.render.render(write_still=True)
    if SC in('el','motor'):ekrankose(M)
