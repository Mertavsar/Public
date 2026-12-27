import bpy,math,random,sys
from mathutils import Vector
MOD,OUT,W,H,SPP=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
G=MOD=='gercek'; random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
def mat(n,col,rough=.8,kind=None,emit=None,haze=0,metal=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N.get('Principled BSDF')
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=(*emit[:3],1);b.inputs['Emission Strength'].default_value=emit[3]
    if G and kind:
        tc=N.new('ShaderNodeTexCoord');ge=N.new('ShaderNodeNewGeometry')
        nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.35;nz.inputs['Detail'].default_value=12;L.new(ge.outputs['Position'],nz.inputs['Vector'])
        r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7
        r.color_ramp.elements[0].color=(*[c*.45 for c in col],1);r.color_ramp.elements[1].color=(*[min(1,c*1.15) for c in col],1)
        L.new(nz.outputs[0],r.inputs[0]);base=r.outputs[0]
        bp=N.new('ShaderNodeBump');bp.inputs['Distance'].default_value=.06;bp.inputs['Strength'].default_value=.9
        if kind=='tas':
            # yatay (x+y) ve dusey (z) eksende tas orgu
            sp=N.new('ShaderNodeSeparateXYZ');L.new(ge.outputs['Position'],sp.inputs[0])
            ad=N.new('ShaderNodeMath');L.new(sp.outputs[0],ad.inputs[0]);L.new(sp.outputs[1],ad.inputs[1])
            cb=N.new('ShaderNodeCombineXYZ');L.new(ad.outputs[0],cb.inputs[0]);L.new(sp.outputs[2],cb.inputs[1])
            bk=N.new('ShaderNodeTexBrick');bk.inputs['Scale'].default_value=1;bk.inputs['Brick Width'].default_value=.95;bk.inputs['Row Height'].default_value=.42;bk.inputs['Mortar Size'].default_value=.022
            bk.inputs['Color1'].default_value=(.8,.8,.8,1);bk.inputs['Color2'].default_value=(1.05,1,.95,1);bk.inputs['Mortar'].default_value=(.35,.33,.3,1)
            L.new(cb.outputs[0],bk.inputs['Vector'])
            mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1
            L.new(base,mx.inputs[6]);L.new(bk.outputs[0],mx.inputs[7]);base=mx.outputs[2]
            iv=N.new('ShaderNodeMath');iv.operation='SUBTRACT';L.new(nz.outputs[0],iv.inputs[0]);L.new(bk.outputs[1],iv.inputs[1]);L.new(iv.outputs[0],bp.inputs['Height'])
        elif kind=='kaya':
            n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.6;n2.inputs['Detail'].default_value=12;L.new(ge.outputs['Position'],n2.inputs['Vector']);L.new(n2.outputs[0],bp.inputs['Height']);bp.inputs['Distance'].default_value=.4
        elif kind=='kursun':
            wv=N.new('ShaderNodeTexWave');wv.bands_direction='Z';wv.inputs['Scale'].default_value=.5;L.new(tc.outputs['Object'],wv.inputs['Vector']);L.new(nz.outputs[0],bp.inputs['Height']);bp.inputs['Distance'].default_value=.05
        elif kind=='kiremit':
            wv=N.new('ShaderNodeTexWave');wv.bands_direction='X';wv.inputs['Scale'].default_value=1.3;wv.inputs['Distortion'].default_value=.4;L.new(ge.outputs['Position'],wv.inputs['Vector']);L.new(wv.outputs[1],bp.inputs['Height']);bp.inputs['Distance'].default_value=.12
        L.new(base,b.inputs['Base Color']);L.new(bp.outputs[0],b.inputs['Normal'])
    if G and haze:
        out=N.get('Material Output');em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(.95,.46,.24,1);em.inputs[1].default_value=.5
        ms=N.new('ShaderNodeMixShader');ms.inputs[0].default_value=haze;L.new(b.outputs[0],ms.inputs[1]);L.new(em.outputs[0],ms.inputs[2]);L.new(ms.outputs[0],out.inputs[0])
    return m
if G: C=dict(tas=(.8,.71,.58),kule=(.93,.86,.74),kur=(.17,.19,.21),kir=(.36,.13,.07),kaya=(.12,.11,.1),cam=(.02,.02,.025))
else: C=dict(tas=(.85,.75,.5),kule=(.95,.92,.8),kur=(.25,.45,.8),kir=(.85,.2,.1),kaya=(.5,.5,.5),cam=(.1,.15,.3))
T=mat('tas',C['tas'],.85,'tas');K=mat('kule',C['kule'],.8,'tas');U=mat('kur',C['kur'],.45,'kursun',metal=.3 if G else 0);R=mat('kir',C['kir'],.8,'kiremit');A=mat('kaya',C['kaya'],.6,'kaya')
CAM=mat('cam',C['cam'],.1);ISIK=mat('isik',(.25,.1,.03),.5,emit=(1,.3,.05,1.5)) if G else CAM
def add(o,m): o.data.materials.clear();o.data.materials.append(m);return o
def box(x,y,z,a,b,h,m,rz=0,bev=.06):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z+h/2),rotation=(0,0,rz));o=bpy.context.object;o.scale=(a,b,h);bpy.ops.object.transform_apply(location=False,rotation=False)
    if G and bev: q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=2
    return add(o,m)
def cyl(x,y,z,r1,r2,h,m,n=8,rz=None,sm=False):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r1,radius2=r2,depth=h,location=(x,y,z+h/2),rotation=(0,0,math.pi/n if rz is None else rz));o=bpy.context.object
    if sm and G: bpy.ops.object.shade_smooth_by_angle(angle=.6)
    return add(o,m)
def lathe(prof,z,m,n=48):
    vs=[];fs=[]
    for r,h in prof: vs+=[(r*math.cos(i*2*math.pi/n),r*math.sin(i*2*math.pi/n),z+h) for i in range(n)]
    for j in range(len(prof)-1):
        for i in range(n): fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('l');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('l',me);S.collection.objects.link(o)
    if G:
        for p in me.polygons:p.use_smooth=True
    return add(o,m)
def pen(x,y,z,w,h,yon,m,cerceve=True):
    # yon: 'x' -> duvar -y yuzu ; 'y' -> +x/-x yuzu
    d=.12
    if yon=='x':
        if G and cerceve: box(x,y,z-.18,w+.5,.34,h+.45,K,bev=.03)
        box(x,y-.14,z,w,d,h,m,bev=0)
        if G: box(x,y-.21,z,.07,.06,h,T,bev=0);box(x,y-.21,z+h*.5,w,.06,.07,T,bev=0)
    else:
        s=1 if x>0 else -1
        if G and cerceve: box(x,y,z-.18,.34,w+.5,h+.45,K,bev=.03)
        box(x+s*.14,y,z,d,w,h,m,bev=0)
# ada + rihtim
if G:
    bpy.ops.mesh.primitive_uv_sphere_add(segments=160,ring_count=80,radius=1,location=(0,0,-1.6));o=bpy.context.object;o.scale=(25,18,3.1);add(o,A)
    tx=bpy.data.textures.new('t','CLOUDS');tx.noise_scale=2.2;tx.noise_depth=5
    bpy.ops.object.transform_apply(location=False,rotation=False);q=o.modifiers.new('d','DISPLACE');q.texture=tx;q.strength=3;q.texture_coords='GLOBAL'
    for i in range(230):
        a=random.uniform(0,2*math.pi);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=random.uniform(.4,1.3),location=(22.5*math.cos(a)*random.uniform(.93,1.06),15.8*math.sin(a)*random.uniform(.93,1.06),random.uniform(-.3,.7)),rotation=(random.random()*3,random.random()*3,0))
        o=bpy.context.object;o.scale=(1,random.uniform(.6,1),random.uniform(.5,.8));q=o.modifiers.new('d','DISPLACE');q.texture=tx;q.strength=.9;q.texture_coords='GLOBAL';add(o,A)
else: cyl(0,0,-2,24,22,3,A,8)
box(0,0,.4,40,27,2,T);box(0,0,2.3,40.6,27.6,.3,K)
# kale duvari + kiremit yapi
box(-3,1,2.6,25,17,6.6,T)
for i in range(13):
    x=-3-12+i*2; 
    for y in (-7.3,9.3): box(x,y,9.2,1.1,.6,1.1,T)
for i in range(9):
    for x in (-15.2,9.2): box(x,-7+i*2,9.2,.6,1.1,1.1,T)
box(-3,1,9.1,25.6,17.6,.25,K)
for i,x in enumerate((-13.2,-10,-6.8,-3.6,-.4,2.8,6)):
    pen(x,-7.55,6,1.15,1.9,'x',ISIK if i in(1,4,5) else CAM)
    if i!=3: pen(x,-7.55,3.3,.9,1.2,'x',CAM)
pen(-3.6,-7.55,2.6,1.9,2.9,'x',ISIK)
for i,y in enumerate((-4.5,-1,2.5,6)): pen(9.55,y,6,1.1,1.8,'y',ISIK if i==1 else CAM)
# yan yapi: kirma cati
box(13.5,1.5,2.6,8,13,4.2,K)
me=bpy.data.meshes.new('c');a,b,z0,z1=4.6,7.1,6.8,9.2;me.from_pydata([(-a,-b,z0),(a,-b,z0),(a,b,z0),(-a,b,z0),(0,-b+3.5,z1),(0,b-3.5,z1)],[],[(0,1,4),(1,2,5,4),(2,3,5),(3,0,4,5),(0,3,2,1)]);o=bpy.data.objects.new('c',me);o.location=(13.5,1.5,0);S.collection.objects.link(o);add(o,R)
for i,x in enumerate((11.3,13.5,15.7)): pen(x,-5.05,3.8,.95,1.7,'x',ISIK if i!=1 else CAM)
# kule: kare govde
box(0,1.5,9,8.6,8.6,10.5,K)
for z in(12.2,16): 
    box(0,1.5,z-.9,8.95,8.95,.28,T)
    for i,x in enumerate((-2.2,0,2.2)): pen(x,-2.85,z,.95,1.9,'x',ISIK if (i==1) else CAM)
    for y in(-.7,1.5,3.7): pen(4.35,y,z,.95,1.9,'y',CAM)
bpy.ops.object.empty_add(location=(0,1.5,0));e=bpy.context.object
P=lambda o:setattr(o,'location',(o.location.x,o.location.y+1.5,o.location.z)) or o
# balkon, camli kosk, kubbe, alem
box(0,1.5,19.5,9.6,9.6,.35,T);box(0,1.5,19.85,10.6,10.6,.4,K)
def korkuluk(r,z,n,h=1.05):
    for i in range(n):
        a=2*math.pi*i/n;cyl(r*math.cos(a),1.5+r*math.sin(a),z,.06,.06,h,T,8)
    P(lathe([(r-.1,h),(r+.1,h),(r+.1,h+.14),(r-.1,h+.14),(r-.1,h)],z,T,48))
def kork_kare(r,z):
    n=14
    for i in range(n+1):
        t=-r+2*r*i/n
        for p in((t,-r),(t,r),(-r,t),(r,t)): cyl(p[0],1.5+p[1],z,.08,.08,1.05,T,8)
    for p in((0,-r,2*r,.2),(0,r,2*r,.2),(-r,0,.2,2*r),(r,0,.2,2*r)): box(p[0],1.5+p[1],z+1.05,p[2]+.1,p[3]+.1,.16,K,bev=.02)
kork_kare(5.05,20.25)
cyl(0,1.5,20.25,3.55,3.55,4.6,K,8)
for i in range(8):
    a=math.pi/4*i+0; ap=3.55*math.cos(math.pi/8)
    o=box(ap*math.cos(a),1.5+ap*math.sin(a),21.1,.16,1.55,2.9,ISIK if G else CAM,rz=a,bev=0)
    if G:
        for s in(-.5,0,.5):
            px=(ap+.1)*math.cos(a)-s*math.sin(a);py=1.5+(ap+.1)*math.sin(a)+s*math.cos(a);box(px,py,21.1,.07,.07,2.9,T,rz=a,bev=0)
cyl(0,1.5,24.85,4.3,4.5,.4,T,8);
P(lathe([(4.2,0),(4.1,.5),(3.7,1.3),(3,2.2),(2.1,2.9),(1.35,3.3),(1.3,4.6),(1.45,4.7),(1.4,4.9),(1.1,5.5),(.6,6.1),(.18,6.6),(.12,9.4),(.02,11.5)] if G else [(4.3,0),(.1,5),(.1,8)],25.2,U,56 if G else 8))
if G:
    for i in range(24):
        a=2*math.pi*i/24;pts=[(4.22,0),(4.12,.5),(3.72,1.3),(3.02,2.2),(2.12,2.9),(1.37,3.3)]
        cu=bpy.data.curves.new('k','CURVE');cu.dimensions='3D';cu.bevel_depth=.045;s=cu.splines.new('POLY');s.points.add(5)
        for j,(r,h) in enumerate(pts): s.points[j].co=(r*math.cos(a),1.5+r*math.sin(a),25.2+h,1)
        o=bpy.data.objects.new('k',cu);S.collection.objects.link(o);cu.materials.append(U)
# deniz
if G:
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,0,0));o=bpy.context.object
    q=o.modifiers.new('o','OCEAN');q.geometry_mode='GENERATE';q.resolution=22;q.viewport_resolution=22;q.spatial_size=90;q.size=1;q.repeat_x=4;q.repeat_y=14;q.wave_scale=.75;q.choppiness=1.0;q.wind_velocity=6;q.wave_scale_min=.01;q.random_seed=3;q.wave_alignment=.2
    o.location=(-90,-330,0)
    w=mat('su',(.006,.022,.028),.06);N=w.node_tree.nodes;L=w.node_tree.links;bb=N['Principled BSDF'];bb.inputs['IOR'].default_value=1.33
    ge=N.new('ShaderNodeNewGeometry');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.4;n.inputs['Detail'].default_value=8;L.new(ge.outputs['Position'],n.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Distance'].default_value=.12;bp.inputs['Strength'].default_value=.6;L.new(n.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],bb.inputs['Normal'])
    for p in o.data.polygons:p.use_smooth=True
    add(o,w)
    bpy.ops.mesh.primitive_plane_add(size=9000,location=(0,4500+1100,-.3));add(bpy.context.object,w)
else:
    bpy.ops.mesh.primitive_plane_add(size=6000);add(bpy.context.object,mat('su',(.08,.4,.85),.9))
# karsi kiyi: tarihi yarimada silueti
YK=1750;h1=mat('sehir',(.1,.08,.08) if G else (.45,.75,.4),1,haze=.72);h2=mat('sehir2',(.1,.08,.08) if G else (.4,.7,.35),1,haze=.8)
tepe=lambda x:18+34*math.exp(-((x-5)/110)**2)+22*math.exp(-((x-240)/90)**2)
if G:
    n=160;vs=[];X=[-1300+2600*i/n for i in range(n+1)]
    vs=[(x,YK+30,-2) for x in X]+[(x,YK+30,tepe(x)*.8+random.uniform(-1,2)) for x in X];me=bpy.data.meshes.new('t');me.from_pydata(vs,[],[(i,i+1,n+2+i,n+1+i) for i in range(n)]);o=bpy.data.objects.new('t',me);S.collection.objects.link(o);add(o,h2)
    for i in range(420):
        x=random.uniform(-330,560);k=random.random();a=random.uniform(8,20);b=random.uniform(7,14)
        box(x,YK-k*20,k*tepe(x)*.72,a,8,b,random.choice((h1,h2)),bev=0)
        if random.random()<.12: bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=random.uniform(5,10),location=(x,YK-25,k*tepe(x)*.6));add(bpy.context.object,h1)
    def cami(x,s,n):
        z=tepe(x)*.78;m=h1;box(x,YK-30,z-6,46*s,20,20*s+6,m,bev=0)
        for dx,r,dz in((0,17,20),(-19,8,17),(19,8,17),(-10,6,20),(10,6,20)):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=r*s,location=(x+dx*s,YK-30,z+dz*s));add(bpy.context.object,m)
        cyl(x,YK-30,z+36*s,.6*s,.1,8*s,m)
        for dx in n:
            cyl(x+dx*s,YK-32,z-5,1.7*s,1.4*s,58*s+5,m,12);cyl(x+dx*s,YK-32,z+42*s,2.6*s,2.6*s,1.6*s,m,12);cyl(x+dx*s,YK-32,z+58*s,1.7*s,.05,12*s,m,12)
    cami(8,1.15,(-34,-26,26,34));cami(228,1.0,(-46,-32,-22,22,32,46))
else:
    for i in range(9): cyl(-300+i*110,YK,-5,130,10,random.uniform(60,110),h1,6)
# isik
wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;bg=wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground')
az=math.radians(15)
if G:
    sk=wd.node_tree.nodes.new('ShaderNodeTexSky');sk.sky_type='MULTIPLE_SCATTERING';sk.sun_elevation=math.radians(2.6);sk.sun_rotation=az;sk.sun_size=math.radians(.9);sk.sun_intensity=.35;sk.aerosol_density=2.2;sk.air_density=1.2
    N=wd.node_tree.nodes;L=wd.node_tree.links;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.6,1.6,9);nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.5;nz.inputs['Detail'].default_value=13;nz.inputs['Roughness'].default_value=.6;nz.inputs['Distortion'].default_value=.5
    L.new(tc.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],nz.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.48;r.color_ramp.elements[1].position=.78;r.color_ramp.elements[1].color=(.55,.55,.55,1);L.new(nz.outputs[0],r.inputs[0])
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(r.outputs[0],mx.inputs[0]);L.new(sk.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(5.5,2.5,1.7,1);L.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=.16
    L.new(bg.outputs[0],(N.get('World Output') or N.new('ShaderNodeOutputWorld')).inputs[0])
    # on yuzu dolduran yumusak gok isigi
    bpy.ops.object.light_add(type='SUN',rotation=(math.radians(62),0,math.radians(-38)));l=bpy.context.object.data;l.energy=2.6;l.angle=1.2;l.color=(1,.72,.55)
else:
    bg.inputs[0].default_value=(.45,.75,1,1);bg.inputs[1].default_value=.9
    bpy.ops.object.light_add(type='SUN',rotation=(math.radians(45),0,math.radians(-30)));bpy.context.object.data.energy=2.5
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
co.location=(-20,-300,5);hd=Vector((0,0,16.5))-co.location;co.rotation_euler=hd.to_track_quat('-Z','Y').to_euler();c.sensor_fit='HORIZONTAL';c.lens=205;c.clip_end=20000
if G: c.dof.use_dof=True;c.dof.focus_distance=hd.length;c.dof.aperture_fstop=2
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=6 if G else 2
S.render.resolution_x=W;S.render.resolution_y=H;S.render.resolution_percentage=100
S.view_settings.view_transform='AgX' if G else 'Standard'
if G: S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(sys.argv[6]) if len(sys.argv)>6 else 0
S.render.filepath=OUT;S.render.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True)
