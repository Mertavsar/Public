# Kiz Kulesi - referans fotografa gore. Olcek: fotografta 21.7 px = 1 m, x=490 px -> x=0, su cizgisi y=1062 px -> z=0
# env: W H SPP OUT KARE="0-239" TARZ=kil
import bpy, bmesh, math, random, os
import numpy as np
from mathutils import Vector
random.seed(7); rng=np.random.default_rng(7); pi=math.pi
HERE=os.path.dirname(os.path.abspath(__file__)); env=os.environ.get
W_,H_,SPP=int(env('W','540')),int(env('H','960')),int(env('SPP','64'))
OUT=env('OUT') or os.path.join(HERE,'duz2.png'); KARE=env('KARE'); KIL=env('TARZ')=='kil'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
TH=math.radians(-39.1)
root=bpy.data.objects.new('ada',None); S.collection.objects.link(root); root.rotation_euler[2]=TH; root.location=(-.1,0,0)
def wl(lx,ly): return (math.cos(TH)*lx-math.sin(TH)*ly-.1, math.sin(TH)*lx+math.cos(TH)*ly)
def lin(r,g,b): return tuple((c/255/12.92 if c/255<.04045 else ((c/255+.055)/1.055)**2.4) for c in(r,g,b))

# ================= shader
class NT:
    def __init__(s,t): s.t=t
    def n(s,typ,ins=None,**kw):
        x=s.t.nodes.new(typ)
        for k,v in kw.items(): setattr(x,k,v)
        for k,v in (ins or {}).items():
            if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,x.inputs[k])
            else: x.inputs[k].default_value=v
        return x
    def math(s,op,a,b=0.0): return s.n('ShaderNodeMath',{0:a,1:b},operation=op).outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        c=lambda v:v if isinstance(v,bpy.types.NodeSocket) else (*v,1)
        return s.n('ShaderNodeMix',{0:f,6:c(a),7:c(b)},data_type='RGBA',blend_type=mode).outputs[2]
    def rng(s,v,a,b,c=0.0,d=1.0): return s.n('ShaderNodeMapRange',{0:v,1:a,2:b,3:c,4:d}).outputs[0]
    def noise(s,vec,scale,detail=4): return s.n('ShaderNodeTexNoise',{'Vector':vec,'Scale':scale,'Detail':detail}).outputs[0]
    def scl(s,vec,v): return s.n('ShaderNodeVectorMath',{0:vec,1:v},operation='MULTIPLY').outputs[0]
    def ramp(s,f,stops):
        r=s.n('ShaderNodeValToRGB',{0:f}); e=r.color_ramp.elements
        while len(e)<len(stops): e.new(1.0)
        for q,(p,c) in zip(e,stops): q.position=p
        for q,(p,c) in zip(e,stops): q.color=(*c,1)
        return r.outputs[0]
MATS={}
def mat(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; m.node_tree.nodes.clear(); t=NT(m.node_tree)
    b=t.n('ShaderNodeBsdfPrincipled'); t.n('ShaderNodeOutputMaterial',{0:b.outputs[0]})
    MATS[name]=m; return t,b,t.n('ShaderNodeTexCoord').outputs['Object']
def link(t,s,b,k): t.t.links.new(s,b.inputs[k])
def bump(t,b,h,st,dist): link(t,t.n('ShaderNodeBump',{'Height':h,'Strength':st,'Distance':dist}).outputs[0],b,'Normal')

def rubble(name,tint=1.0):
    """moloz tas orgu: yatay sirali, duzensiz boylu taslar, acik derz"""
    t,b,c=mat(name); s=t.n('ShaderNodeSeparateXYZ',{0:c})
    d1=t.math('MULTIPLY',t.math('SUBTRACT',t.noise(c,1.3,3),.5),.22); d2=t.math('MULTIPLY',t.math('SUBTRACT',t.noise(c,3.1,3),.5),.16)
    u=t.math('ADD',t.math('ADD',s.outputs[0],s.outputs[1]),d1); v=t.math('ADD',s.outputs[2],d2)
    p=t.n('ShaderNodeCombineXYZ',{0:t.math('MULTIPLY',u,4.3),1:t.math('MULTIPLY',v,7.6),2:0.0}).outputs[0]
    edge=t.n('ShaderNodeTexVoronoi',{'Vector':p,'Scale':1.0,'Randomness':.88},feature='DISTANCE_TO_EDGE',voronoi_dimensions='2D').outputs[0]
    cell=t.n('ShaderNodeTexVoronoi',{'Vector':p,'Scale':1.0,'Randomness':.88},feature='F1',voronoi_dimensions='2D').outputs[1]
    k=t.n('ShaderNodeSeparateColor',{0:cell})
    c_=lambda *a:tuple(q*tint for q in a)
    col=t.ramp(k.outputs[0],[(0,c_(.13,.095,.07)),(.25,c_(.24,.18,.13)),(.5,c_(.33,.255,.18)),(.75,c_(.40,.32,.235)),(.93,c_(.27,.15,.10)),(1,c_(.52,.44,.34))])
    mort=t.rng(edge,.03,.11,1,0); col=t.mix(t.math('MULTIPLY',mort,.6),col,c_(.36,.29,.215))
    big=t.noise(c,.33,5); col=t.mix(t.rng(big,.42,.68,0,.5),col,c_(.17,.12,.09))
    st=t.noise(t.scl(c,(1.4,1.4,.15)),1.0,5); col=t.mix(t.rng(st,.52,.75,0,.5),col,c_(.12,.09,.07))
    fine=t.noise(c,9,5); col=t.mix(t.rng(fine,.35,.7,0,.3),col,c_(.14,.10,.075))
    link(t,col,b,'Base Color'); b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.15
    h=t.math('ADD',t.math('ADD',t.rng(edge,.0,.16),t.math('MULTIPLY',k.outputs[1],.7)),t.math('MULTIPLY',fine,.8)); bump(t,b,h,1.0,.036)
rubble('stone',1.22)
def plain(name,col,dark,rough,metal=0,scale=2.,bs=.3,bd=.015,spec=.4):
    t,b,c=mat(name); link(t,t.mix(t.rng(t.noise(c,scale,6),.35,.7),col,dark),b,'Base Color')
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec
    bump(t,b,t.noise(c,scale*4,5),bs,bd)
plain('cap',(.30,.17,.10),(.17,.095,.06),.9)
plain('white',(.78,.74,.70),(.70,.66,.62),.6)
plain('pend',(.58,.47,.38),(.50,.40,.32),.8)
plain('fence',(.72,.66,.62),(.62,.56,.52),.6)
plain('fence2',(.58,.52,.48),(.50,.45,.42),.6)
plain('grey',(.30,.33,.35),(.24,.27,.29),.55)
plain('iron',(.018,.022,.024),(.03,.03,.03),.45,.3)
plain('shutter',(.30,.135,.018),(.22,.095,.012),.55)
plain('woodD',(.10,.05,.02),(.06,.03,.012),.5)
plain('pave',(.32,.28,.24),(.22,.19,.16),.9)
plain('quay',(.09,.085,.07),(.04,.04,.03),.8,0,.8,.8,.1)
plain('red',(.55,.012,.012),(.45,.01,.01),.5)
plain('redroof2',(.4,.03,.02),(.3,.02,.015),.5)
plain('gold',(.95,.48,.10),(.68,.31,.06),.24,1,3,.1)
plain('dark',(.012,.010,.009),(.02,.016,.012),.7)
t,b,c=mat('flag'); b.inputs['Base Color'].default_value=(.2,.004,.004,1); b.inputs['Roughness'].default_value=.8
tr=t.n('ShaderNodeBsdfTranslucent',{0:(.24,.004,.003,1)}); m=t.n('ShaderNodeMixShader',{0:.5,1:b.outputs[0],2:tr.outputs[0]})
t.t.links.new(m.outputs[0],[x for x in t.t.nodes if x.type=='OUTPUT_MATERIAL'][0].inputs[0])
t,b,c=mat('glass'); b.inputs['Base Color'].default_value=(.012,.013,.014,1); b.inputs['Roughness'].default_value=.05
t,b,c=mat('glow'); s=t.n('ShaderNodeSeparateXYZ',{0:c}); st=t.math('GREATER_THAN',t.math('FRACT',t.math('MULTIPLY',s.outputs[2],2.6)),.42)
b.inputs['Base Color'].default_value=(.03,.02,.01,1); link(t,t.mix(st,(.05,.02,.006),(.80,.46,.17)),b,'Emission Color'); b.inputs['Emission Strength'].default_value=1
# kursun kubbe (dikey oluk izleri)
t,b,c=mat('lead'); link(t,t.mix(t.rng(t.noise(t.scl(c,(2.2,2.2,.35)),1.0,6),.35,.7),(.028,.046,.05),(.014,.024,.027)),b,'Base Color')
b.inputs['Roughness'].default_value=.42; b.inputs['Metallic'].default_value=.12; bump(t,b,t.noise(c,3,4),.25,.03)
# ahsap kaplama ev
t,b,c=mat('clap'); s=t.n('ShaderNodeSeparateXYZ',{0:c}); fr=t.math('FRACT',t.math('MULTIPLY',s.outputs[2],5.5))
link(t,t.mix(t.rng(fr,.0,.14,.55,0),(.80,.76,.73),(.38,.34,.32)),b,'Base Color'); b.inputs['Roughness'].default_value=.6; bump(t,b,fr,.5,.03)
# kiremit
t,b,c=mat('tile'); s=t.n('ShaderNodeSeparateXYZ',{0:c})
link(t,t.mix(t.rng(t.noise(c,2.5,6),.35,.68),(.32,.075,.04),(.16,.04,.025)),b,'Base Color'); b.inputs['Roughness'].default_value=.85
bump(t,b,t.math('ADD',t.math('ABSOLUTE',t.math('SINE',t.math('MULTIPLY',s.outputs[0],13))),t.math('FRACT',t.math('MULTIPLY',s.outputs[2],9))),.9,.05)
# yosunlu kaya
t,b,c=mat('rock'); s=t.n('ShaderNodeSeparateXYZ',{0:c}); n=t.noise(c,1.6,6)
col=t.mix(t.rng(n,.38,.62),(.10,.085,.055),(.035,.045,.015)); wet=t.rng(t.math('ADD',s.outputs[2],t.math('MULTIPLY',n,.6)),.35,.75,1,0)
link(t,t.mix(t.math('MULTIPLY',wet,.85),col,(.010,.011,.007)),b,'Base Color'); link(t,t.rng(wet,0,1,.85,.3),b,'Roughness'); bump(t,b,t.noise(c,5,8),.8,.08)
def far(name,col,haze,f):
    t,b,c=mat(name); link(t,t.mix(t.rng(t.noise(c,.06,5),.4,.65),col,tuple(q*.5 for q in col)),b,'Base Color'); b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0
    m=t.n('ShaderNodeMixShader',{0:f,1:b.outputs[0],2:t.n('ShaderNodeEmission',{0:(*haze,1),1:1.0}).outputs[0]})
    t.t.links.new(m.outputs[0],[x for x in t.t.nodes if x.type=='OUTPUT_MATERIAL'][0].inputs[0])
HZ=lin(98,72,60)
far('ftree',(.035,.04,.025),lin(72,58,50),.55); far('fwall',(.13,.08,.06),HZ,.55); far('froof',(.22,.07,.05),lin(80,54,46),.6); far('fwhite',(.75,.68,.6),lin(130,108,92),.5)

# ================= geometri
G={}; KM={}
def add(key,V,F):
    vs,fs=G.setdefault(key,([],[])); o=len(vs); vs.extend(tuple(map(float,v)) for v in V); fs.extend(tuple(o+i for i in f) for f in F)
def mkobj(name,V,F,m,parent=None,smooth=False,recalc=True):
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F)
    if recalc:
        bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    if m: me.materials.append(MATS[m])
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me); S.collection.objects.link(o); o.parent=parent; return o
BF=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def boxv(x0,x1,y0,y1,z0,z1): return [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
def box(k,*a): add(k,boxv(*a),BF)
def lathe(k,cx,cy,prof,seg,off=0):
    V=[(cx+r*math.cos(2*pi*i/seg+off),cy+r*math.sin(2*pi*i/seg+off),z) for r,z in prof for i in range(seg)]
    F=[(j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i) for j in range(len(prof)-1) for i in range(seg)]
    F+=[tuple(range(seg))[::-1],tuple((len(prof)-1)*seg+i for i in range(seg))]; add(k,V,F)
def prism(k,P,d0,d1,fr):
    n=len(P); V=[fr(u,z,d0) for u,z in P]+[fr(u,z,d1) for u,z in P]
    add(k,V,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
def beam(k,a,b,w):
    a,b=Vector(a),Vector(b); d=(b-a).normalized(); u=d.cross(Vector((0,0,1)))
    u=u.normalized() if u.length>.01 else Vector((1,0,0)); v=d.cross(u); w/=2
    P=[(-1,-1),(1,-1),(1,1),(-1,1)]; add(k,[p+u*x*w+v*y*w for p in(a,b) for x,y in P],BF)
def frame(px,py,ang):
    n=(math.cos(ang),math.sin(ang)); u=(-n[1],n[0]); return lambda a,z,d:(px+u[0]*a+n[0]*d,py+u[1]*a+n[1]*d,z)
def rect(a0,a1,z0,z1): return [(a0,z0),(a1,z0),(a1,z1),(a0,z1)]
def arch(w,h,z):
    r=w/2; zc=z+h-r; return [(-r,z)]+[(-r*math.cos(pi*i/10),zc+r*math.sin(pi*i/10)) for i in range(11)]+[(r,z)]
FRONT,RIGHT=-pi/2,0.0
def boolean(o,key):
    V,F=G.pop(key); c=mkobj('cut',V,F,None,root); c.hide_render=True; c.hide_viewport=False
    m=o.modifiers.new('b','BOOLEAN'); m.operation='DIFFERENCE'; m.solver='EXACT'; m.object=c
h=3.68; Q=.7   # kule yari genislik, rihtim kotu

# ---- kule govdesi: pandantif altinda zikzak bitis
ZLO,ZHI,ZO=14.55,15.95,16.4
c4=[(-h,-h),(h,-h),(h,h),(-h,h)]; mid=[(0,-h),(h,0),(0,h),(-h,0)]
V=[(*p,Q-.5) for p in c4]+[(*p,17) for p in c4]; o=mkobj('govde',V,BF,'stone',root)
def slit(ang,a,w,hh,z,ar=False):
    fr=frame(h*math.cos(ang),h*math.sin(ang),ang); P=arch(w,hh,z) if ar else rect(-w/2,w/2,z,z+hh); P=[(u+a,q) for u,q in P]
    prism('cutK',P,.4,-.9,fr); prism('dark',[(a+(u-a)*1.1,q) for u,q in P],-.75,-.8,fr)
slit(FRONT,-1.37,.75,1.15,13.45,True); slit(FRONT,-.88,.2,1.0,11.5); slit(FRONT,-.36,.18,.65,8.8); slit(FRONT,1.5,.16,.6,5.6)
slit(RIGHT,.98,.72,1.15,13.45,True); slit(RIGHT,-1.4,.16,.6,9.6)
boolean(o,'cutK')
# pandantif: sekizgenin koseleri kare koselerine ve yuz ortalarina bakar
R8=5.72; oct_=[(R8*math.cos(i*pi/4-pi/2),R8*math.sin(i*pi/4-pi/2)) for i in range(8)]  # 0: on yuz ortasi, 1: on-sag kose
g=.03; sq=[(0,-h-g),(h+g,-h-g),(h+g,0),(h+g,h+g),(0,h+g),(-h-g,h+g),(-h-g,0),(-h-g,-h-g)]
for i in range(8):
    j=(i+1)%8; zz=lambda k:ZLO if k%2==0 else ZHI
    a,b_,c_,d_=(*sq[i],zz(i)),(*sq[j],zz(j)),(*oct_[j],ZO),(*oct_[i],ZO)
    add('pend',[a,b_,c_,d_],[(0,1,3),(1,2,3)] if i%2==0 else [(0,1,2),(0,2,3)])
KM['pend']='pend'
O=-pi/2
lathe('white',0,0,[(R8-.02,ZO-.02),(R8+.1,ZO+.1),(R8+.1,ZO+.3),(R8-.1,ZO+.36)],8,O)
lathe('iron',0,0,[(R8+.14,ZO+.32),(R8+.14,ZO+.5),(R8,ZO+.52)],8,O); FL=ZO+.52
def rail(R,z,hh,nb,k='iron',th=.035):
    P=[(R*math.cos(i*pi/4+O),R*math.sin(i*pi/4+O)) for i in range(8)]
    for i in range(8):
        a,b_=Vector((*P[i],0)),Vector((*P[(i+1)%8],0)); up=Vector((0,0,1))
        box(k,a.x-.06,a.x+.06,a.y-.06,a.y+.06,z,z+hh+.1)
        for q,w in((.08,.05),(hh*.8,.04),(hh,.08)): beam(k,a+up*(z+q),b_+up*(z+q),w)
        for j in range(nb):
            p,q=a.lerp(b_,j/nb),a.lerp(b_,(j+1)/nb); m=(p+q)/2
            beam(k,p+up*(z+.08),p+up*(z+hh),th)
            # dovme demir motif
            for s,e in((p,m),(m,q)):
                z1,z2=(z+.12,z+hh*.78) if s is p else (z+hh*.78,z+.12); beam(k,s+up*z1,e+up*z2,th*.75)
rail(R8-.05,FL,1.08,14)
# kosk (sekizgen)
r=4.05; ap=r*math.cos(pi/8); ZE=21.15
lathe('white',0,0,[(r-.28,FL-.1),(r-.28,ZE)],8,O)
for i in range(8):
    a=O+pi/8+i*pi/4; fr=frame((ap-.26)*math.cos(a),(ap-.26)*math.sin(a),a); e=r*math.sin(pi/8)
    for s in(-1,1): prism('white',rect(*sorted((s*e,s*(e-.52))),FL-.1,ZE),-.1,.26,fr); prism('white',rect(*sorted((s*(e+.05),s*(e-.6))),ZE-.42,ZE-.22),0,.33,fr); prism('white',rect(*sorted((s*(e+.03),s*(e-.56))),FL,FL+.3),0,.31,fr)
    prism('white',rect(-e,e,ZE-.2,ZE),0,.28,fr)
    w,zt=.66,20.0
    prism('glass',rect(-w,w,FL,zt),0,.03,fr); prism('glow',rect(-w+.1,-.12,FL+1.0,zt-.25),.03,.05,fr)
    for s in(-1,1): prism('white',rect(*sorted((s*w,s*(w+.17))),FL,zt+.17),0,.12,fr); prism('woodD',rect(*sorted((s*(w-.09),s*w)),FL,zt),0,.09,fr)
    prism('white',rect(-w-.17,w+.17,zt,zt+.17),0,.14,fr); prism('white',rect(-w-.24,w+.24,zt+.17,zt+.25),0,.2,fr)
    prism('woodD',rect(-.05,.05,FL,zt),0,.09,fr); prism('woodD',rect(-w,w,zt-.09,zt),0,.09,fr); prism('woodD',rect(-w,w,FL+.9,FL+.98),0,.08,fr)
lathe('white',0,0,[(r+.02,ZE-.02),(r+.12,ZE+.08),(r+.12,ZE+.16),(r+.3,ZE+.28),(r+.34,ZE+.38)],8,O)
# can bicimli kursun kubbe: yuvarlatilmis sekizgen kesit
prof=[(4.42,21.52),(4.3,21.6),(4.0,21.72),(3.86,21.95),(3.82,22.3),(3.74,22.7),(3.58,23.15),(3.34,23.6),(3.02,24.05),(2.7,24.45),(2.42,24.85),(2.2,25.3),(2.05,25.8),(1.97,26.35)]
N=192; V=[]
for k,(rr,z) in enumerate(prof):
    sh=1.0 if k==0 else .75
    for i in range(N):
        a=2*pi*i/N; d=((a+pi/8)%(pi/4))-pi/8   # sekizgen kose hizasinda 0
        octr=math.cos(pi/8)/math.cos(pi/8-abs(d)); rib=.05*max(0,1-abs(((a*32/(2*pi)+.5)%1)-.5)*7) if 1<k else 0
        q=rr*(1-sh+sh*octr)+rib; V.append((q*math.cos(a+O),q*math.sin(a+O),z))
add('leadS',V,[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(len(prof)-1) for i in range(N)]); KM['leadS']='lead'
for i in range(4):  # dormerler
    a=O+pi/8+pi/4+i*pi/2; fr=frame(1.5*math.cos(a),1.5*math.sin(a),a)
    prism('lead',arch(.86,1.02,24.55),0,1.32,fr); prism('dark',arch(.5,.72,24.65),1.3,1.34,fr); prism('leadS',[(u*1.12,z+.05*(z>25)) for u,z in arch(.86,1.02,24.55)],1.16,1.28,fr)
# ust balkon
RU=2.42
lathe('white',0,0,[(1.95,26.25),(2.2,26.36),(RU+.02,26.46),(RU+.08,26.62)],8,O); lathe('iron',0,0,[(RU+.12,26.6),(RU+.12,26.74),(RU,26.76)],8,O); rail(RU,26.75,1.0,7)
for i in range(8):
    a=i*pi/4+O; lathe('iron',2.2*math.cos(a),2.2*math.sin(a),[(.05,26.1),(.08,26.15),(.05,26.35)],8)
# direk
lathe('grey',0,0,[(.78,26.7),(.78,28.15),(.92,28.2),(.92,28.3),(.3,28.8),(.26,29)],8,O)
KM.update(greyS='grey',goldS='gold',ironS='iron',poleS='white')
lathe('greyS',0,0,[(.3,28.9),(.3,29.05),(.19,29.1),(.13,38.3)],20)
lathe('goldS',0,0,[(.14,38.1),(.2,38.25),(.4,38.45),(.47,38.6),(.47,38.68),(.38,38.76),(.42,38.8),(.53,38.95),(.54,39.02),(.5,39.12),(.3,39.3),(.2,39.5),(.2,39.6),(.31,39.68),(.32,39.8),(.27,40.1),(.19,40.8),(.17,40.95),(.1,41.05),(.12,41.1),(.2,41.25),(.18,41.6),(.12,42.6),(.08,42.75),(.12,42.9),(.09,43.05),(.02,43.25)],28)
rx,ry=.42*math.cos(-TH),.42*math.sin(-TH)
beam('iron',(rx,ry,39.1),(rx,ry,43.9),.05); beam('iron',(0,0,41),(rx,ry,41),.04); beam('iron',(0,0,39.1),(rx,ry,39.1),.05)

# ---- kale duvari, mazgallar (besgen kesitli harpusta)
X1=15.5; Y1=11.1; TW=1.25; ZW=6.25
def merlon(axis,p0,p1,o0,z0=ZW,hh=1.0):
    P=[(0,z0-.02),(TW,z0-.02),(TW,z0+hh),(0,z0+hh)]; C=[(-.07,z0+hh),(TW+.07,z0+hh),(TW+.07,z0+hh+.1),(TW/2,z0+hh+.62),(-.07,z0+hh+.1)]
    f=(lambda q,z,d:(d,o0+q,z)) if axis=='x' else (lambda q,z,d:(o0-q,d,z))
    prism('stoneM',P,p0,p1,f); prism('cap',C,p0-.05,p1+.05,f)
KM['stoneM']='stone'
box('stoneW',h-.3,X1,-h-.02,-h+TW,Q-.5,ZW)
o=mkobj('duvarS',boxv(X1-TW,X1+.001,-h-.021,Y1,Q-.5,ZW),BF,'stone',root)
for y in(-1.0,2.3,5.9): 
    fr=frame(X1,y,RIGHT); prism('cutD',rect(-.17,.17,4.85,5.3),.4,-.8,fr); prism('dark',rect(-.2,.2,4.8,5.35),-.65,-.7,fr)
boolean(o,'cutD'); KM['stoneW']='stone'
box('stoneW',-h,X1,Y1-TW,Y1-.01,Q-.5,ZW); box('stoneW',-h+.01,-h+TW,h-.1,Y1-.02,Q-.5,ZW)
x=h+.1
for i in range(6): merlon('x',x,x+1.22,-h-.02); x+=1.86
merlon('x',x-.05,X1,-h-.02)
y=-h+.95
for i in range(6): merlon('y',y+.62,y+1.76,X1) if i<5 else merlon('y',y+.62,Y1,X1); y+=1.76
merlon('y',-h-.02,-h+.95,X1)
for i in range(6): merlon('x',-h+i*3,-h+i*3+1.6,Y1-TW)

# ---- beyaz ahsap ev
hx0,hx1,hy0,hy1=-3.5,15.5,-10.0,-4.5; ym=(hy0+hy1)/2; ZH,ZR=4.9,6.2; ov=.75
o=mkobj('ev',boxv(hx0,hx1,hy0,hy1,Q-.1,ZH),BF,'clap',root)
prism('clapG',[(hy0,ZH-.02),(hy1,ZH-.02),(ym,ZR-.1)],hx1-.25,hx1,lambda a,z,d:(d,a,z)); KM['clapG']='clap'
sl=(ZR-ZH)/(ym-hy0); ze=ZH-sl*ov
L0,L1,Y0,Y2=hx0-ov,hx1+1.0,hy0-ov,hy1+ov
top=[(L0,Y0,ze+.16),(L1,Y0,ze+.16),(L1,Y2,ze+.16),(L0,Y2,ze+.16),(L0+3.2,ym,ZR+.16),(L1,ym,ZR+.16)]
add('tile',top+[(p[0],p[1],p[2]-.1) for p in top],[(0,1,5,4),(2,3,4,5),(3,0,4),(6,7,11,10),(8,9,10,11),(9,6,10),(1,7,11,5),(5,11,8,2),(0,6,7,1),(2,8,9,3),(3,9,6,0)])
bot=[(p[0],p[1],p[2]-.12) for p in top]; add('whiteR',bot,[(0,1,5,4),(2,3,4,5),(3,0,4)]); KM['whiteR']='white'
beam('white',(L0,Y0,ze+.04),(L1,Y0,ze+.04),.2); beam('white',(L0,Y0,ze+.04),(L0,Y2,ze+.04),.2)
beam('white',(L1,Y0-.05,ze+.03),(L1,ym,ZR+.07),.24); beam('white',(L1,Y2+.05,ze+.03),(L1,ym,ZR+.07),.24)
# sundurma alinligi
px,pw,pd=4.35,4.7,2.0; yf=hy0-pd; zr=ZR-.05
A=[(px-pw,yf,ze+.16),(px,yf,zr+.14),(px+pw,yf,ze+.16),(px-pw,ym,ze+.16),(px,ym,zr+.14),(px+pw,ym,ze+.16)]
add('tileP',A+[(p[0],p[1],p[2]-.1) for p in A],[(0,1,4,3),(1,2,5,4),(6,7,10,9),(7,8,11,10),(0,6,7,1),(1,7,8,2)]); KM['tileP']='tile'
add('whiteR',[(p[0],p[1],p[2]-.12) for p in A],[(0,1,4,3),(1,2,5,4)])
beam('white',A[0],A[1],.27); beam('white',A[1],A[2],.27)
add('clapG',[(px-3.4,yf+.75,ze+.4),(px+3.4,yf+.75,ze+.4),(px,yf+.75,zr-.12)],[(0,1,2)])
beam('white',(px-3.6,yf+.7,ze+.35),(px+3.6,yf+.7,ze+.35),.2)
for x in(px-.1-1.0,px+1.9): lathe('greyS',x,yf+.75,[(.2,Q),(.2,Q+.5),(.11,Q+.6),(.11,ze+.2),(.2,ze+.3)],14)
box('grey',px-2.2,px+3,yf-.3,hy0,Q-.1,Q+.25)
fF=lambda x:frame(x,hy0,FRONT); fR=lambda y:frame(hx1,y,RIGHT)
def hood(fr,w):
    a=w/2+.12
    for s in(-1,1): 
        P=[(s*a,4.28),(0,4.62),(0,4.74),(s*(a+.05),4.38)]; prism('shutter',P if s>0 else P[::-1],0,.16,fr)
    prism('white',[(-a,4.2),(a,4.2),(0,4.6)],0,.05,fr)
def shut(fr,a0,a1):
    prism('shutter',rect(a0,a1,2.25,4.15),0,.09,fr); n=9; w=.07
    for s in(a0,a1-w): prism('shutter',rect(s,s+w,2.25,4.15),.09,.13,fr)
    for z in(2.25,3.17,4.07): prism('shutter',rect(a0,a1,z,z+.08),.09,.13,fr)
    for i in range(20): prism('shutter',rect(a0+w,a1-w,2.34+i*.088,2.37+i*.088),.09,.115,fr)
def pane(fr,w):
    prism('glass',rect(-w/2,w/2,2.25,4.15),0,.04,fr)
    for a in(-w/2,-.03,w/2-.06): prism('shutter',rect(a,a+.06,2.25,4.15),.04,.07,fr)
    for z in(2.25,2.87,3.5,4.09): prism('shutter',rect(-w/2,w/2,z,z+.05),.04,.07,fr)
for x in(-2.15,-.35,1.4):
    f=fF(x); pane(f,1.0); hood(f,1.05); shut(f,-.86,-.5); shut(f,.5,.86)
for x in(10.75,12.5,14.2): f=fF(x); shut(f,-.5,-.01); shut(f,.01,.5); hood(f,1.0); prism('white',rect(-.62,.62,2.1,2.22),0,.14,f)
f=fF(6.6); prism('grey',rect(-1.0,1.0,Q+.2,3.95),0,.12,f); prism('dark',rect(-.8,.8,Q+.25,3.75),.1,.14,f); prism('grey',rect(-.05,.05,Q+.25,3.75),.12,.18,f); prism('grey',[(-1.3,4.0),(1.3,4.0),(0,4.6)],0,.25,f)
f=fR(ym-.75); pane(f,.95); hood(f,1.0); shut(f,-.93,-.5); shut(f,.5,.9)
f=fR(ym+.85); shut(f,-.62,-.05); shut(f,-.03,.55); hood(f,1.0)
for x,y in((hx0,hy0),(hx1,hy0),(hx1,hy1)): box('white',x-.07,x+.07,y-.07,y+.07,Q,ZH)
lathe('greyS',hx1+.15,hy1-.1,[(.07,Q),(.07,ZH)],10); lathe('greyS',hx0-.05,hy0-.12,[(.06,Q),(.06,ZH-.3)],10)

# ---- rihtim, beyaz panel korkuluk, kayalar
qx0,qx1,qy0,qy1=-34,25.8,-14.0,12.2
box('quay',qx0,qx1,qy0,qy1,-3,Q-.18); box('pave',qx0-.02,qx1+.1,qy0-.1,qy1,Q-.18,Q)
def fencerun(a,b_,ex):
    a,b_=Vector(a),Vector(b_); L=(b_-a).length; d=(b_-a)/L; n=int(L/1.25); ang=math.atan2(d.y,d.x)-pi/2; fr=frame(a.x,a.y,ang)
    for i in range(n):
        u0,u1=i*L/n,(i+1)*L/n
        if ex and ex[0]<u0<ex[1]:
            for z in(1.05,1.5): prism('redrail',rect(u0,u1,z,z+.05),0,.05,fr)
            prism('redrail',rect(u0,u0+.05,Q,1.55),0,.05,fr); continue
        k='fence' if i%3 else 'fence2'; k2=.0 if i%3 else .05
        prism(k,rect(u0+.012,u1-.012,Q-.12,Q+.88),k2,k2+.06,fr); prism('fence',rect(u0,u1,Q+.88,Q+.95),-.02,.13,fr)
KM['redrail']='redroof2'
fencerun((qx0,qy0),(qx1,qy0),(36.5,42.3)); fencerun((qx1,qy0),(qx1,qy1),None)
def rocks(a,b_,out,dens,hh=.35,sc=1):
    a,b_,out=Vector(a),Vector(b_),Vector(out); L=(b_-a).length
    for j in range(int(L*dens)):
        row=random.random(); s=random.uniform(.25,.62)*sc; q=a+(b_-a)*random.random()+out*(row*1.5); bm=bmesh.new()
        for _ in range(15):
            v=Vector([random.gauss(0,1) for _ in range(3)]).normalized(); bm.verts.new((q.x+v.x*s*1.3,q.y+v.y*s*1.1,hh-row*.5+v.z*s*.6))
        r_=bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.delete(bm,geom=list({g for g in r_['geom_interior'] if isinstance(g,bmesh.types.BMVert)}),context='VERTS')
        bm.verts.index_update(); add('rock',[v.co[:] for v in bm.verts],[[v.index for v in f.verts] for f in bm.faces]); bm.free()
rocks((qx0,qy0),(qx1,qy0),(0,-1),6); rocks((qx1,qy0),(qx1,qy1),(1,0),6)
# fener mendiregi ve kirmizi-beyaz fener (kadrajin saginda; golgesi duvara duser)
fw=Vector((30.2,-.3)); R_i=root.rotation_euler.to_matrix().inverted(); fl=R_i@Vector((fw.x+.1,fw.y,0))
rocks((fl.x-3,fl.y-3),(fl.x+3,fl.y+3),(1.5,-1.5),40,.3,1.3); rocks((fl.x-3,fl.y+3),(fl.x+3,fl.y-3),(1.5,1.5),40,.3,1.3); rocks((qx1,2),(fl.x,fl.y),(-1.5,1.5),14)
bands=[('grey',.4,.75,0),('white',.75,2.1,0),('grey',2.1,3.6,0),('white',3.6,4.9,0),('redroof2',4.9,6.1,0),('white',6.1,7.3,0)]
hw=lambda z:1.8-(z-.6)*.1
for k,z0,z1,_ in bands:
    a,b_=hw(z0),hw(z1); add(k,[(fl.x+sx*q,fl.y+sy*q,z) for q,z in((a,z0),(b_,z1)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))],BF)
for sx in(-1,1):
    for sy in(-1,1): q=hw(7.3); beam('white',(fl.x+sx*q,fl.y+sy*q,7.3),(fl.x+sx*q*.7,fl.y+sy*q*.7,9),.1); beam('white',(fl.x+sx*q,fl.y+sy*q,8.2),(fl.x-sx*q*.0,fl.y+sy*q,7.4),.07)
lathe('white',fl.x,fl.y,[(.1,7.3),(.1,9)],12); lathe('red',fl.x,fl.y,[(.22,9),(.25,9.5),(.05,9.7)],12)
# ---- uzaktaki kucuk insan siluetleri
CL=dict(k1=(.02,.02,.025),k2=(.05,.06,.09),k3=(.45,.42,.40),k4=(.30,.05,.06),k5=(.10,.08,.06),k6=(.12,.14,.13),ten=(.35,.2,.13))
for k_,v_ in CL.items(): plain(k_,v_,tuple(q*.7 for q in v_),.85,0,4,.3,.02,.1); KM[k_+'S']=k_
def person(x,y,z,face):
    k=random.choice(['k1','k1','k2','k3','k4','k5','k6'])+'S'; p=random.choice(['k1','k2','k5'])+'S'; s=random.uniform(.93,1.05); ca,sa=math.cos(face),math.sin(face); lean=random.uniform(0,.12)
    def lim(key,pts,flat=1.0,n=9):
        V=[]; 
        for (u,d,q,rr) in pts:
            for i in range(n): a=2*pi*i/n; e=u+rr*math.cos(a); g_=d+rr*flat*math.sin(a); V.append((x+(-sa*e+ca*g_)*s,y+(ca*e+sa*g_)*s,z+q*s))
        m=len(pts); add(key,V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m-1) for i in range(n)]+[tuple(range(n)),tuple((m-1)*n+i for i in range(n))])
    for q in(-.1,.1): lim(p,[(q*1.2,0,0,.07),(q,0,.45,.075),(q*.9,0,.88,.1)])
    lim(k,[(0,0,.82,.18),(0,lean*.4,1.05,.17),(0,lean*.8,1.32,.215),(0,lean,1.45,.17),(0,lean,1.5,.07)],.6)
    up=random.random()<.25
    for q in(-1,1): lim(k,[(q*.21,lean,1.42,.06),(q*.27,lean+.05,1.15,.05),(q*.2,lean+.28,1.4 if up else 1.05,.04)])
    lim('tenS',[(0,lean,1.48,.05),(0,lean+.01,1.56,.085),(0,lean+.02,1.66,.105),(0,lean+.01,1.74,.075)]); lim('k1S',[(0,lean-.02,1.6,.1),(0,lean-.02,1.7,.115),(0,lean-.01,1.79,.06)])
for i in range(62):
    a=random.uniform(0,2*pi); f=(a-O-pi/8+pi/8)%(pi/4)-pi/8; rr=(R8*math.cos(pi/8)/math.cos(((a-O)%(pi/4))-pi/8))-random.choice([.35,.4,.45,.95])
    person(rr*math.cos(a),rr*math.sin(a),FL,a+random.uniform(-.5,.5))
for i in range(30): person(X1+random.uniform(1.5,8.5),random.uniform(-9,10),Q,random.uniform(0,6.28))
for i in range(12): person(random.gauss(-6.3,1.4),random.uniform(-12.5,-8),Q,random.uniform(0,6.28))
for x in(1.5,8.6,10.2,13): person(x,random.uniform(-13,-12),Q,random.uniform(0,6.28))
def flush(parent):
    for k,(V,F) in list(G.items()): mkobj(k,V,F,KM.get(k,k),parent,smooth=k.endswith('S'),recalc=k!='rock')
    G.clear()
flush(root)

# ---- uzak kiyi (Sarayburnu/Harem yonu) ve Ahirkapi feneri
D=1500; K=(D+320)/320; pz=lambda py:4.6+((1062-py)/21.7-4.6)*K; pxx=lambda p:(p-490)/21.7*K
random.seed(3)
box('fwall',pxx(880),pxx(1700),D,D+40,-3,pz(938)); box('ftree',pxx(885),pxx(1700),D-8,D+4,-3,pz(966))
for i in range(260):
    p=random.uniform(890,1700); q=random.uniform(915,955)+(p<930)*12-(p>1150)*random.uniform(0,18); s=random.uniform(5,12)
    lathe('ftreeS',pxx(p),D-14+random.random()*40,[(s*.4,pz(q)-s*1.6),(s,pz(q)-s*.8),(s*.8,pz(q)-s*.2),(s*.3,pz(q)+s*.2)],9,random.random())
KM.update(ftreeS='ftree',fwhiteS='fwhite')
for i in range(70):
    p=random.uniform(890,1700); q=random.uniform(925,958); w=random.uniform(5,16); x=pxx(p); z=pz(q); y=D-18-random.random()*8; k=random.choice(['fwall','fwall','froof','ftree'])
    box(k,x-w,x+w,y,y+10,-2,z); add('froof',[(x-w-1,y-1,z),(x+w+1,y-1,z),(x+w+1,y+11,z),(x-w-1,y+11,z),(x-w*.6,y+5,z+3),(x+w*.6,y+5,z+3)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)])
box('fwall',pxx(1108),pxx(1500),D+50,D+90,0,pz(890)); box('froof',pxx(1104),pxx(1505),D+46,D+94,pz(890),pz(878))
x=pxx(771); lathe('fwhiteS',x,D,[(1.7,-2),(1.45,pz(872)),(2.1,pz(871)),(2.1,pz(868)),(1.0,pz(867)),(1.0,pz(860)),(1.35,pz(859)),(.2,pz(852))],14)
flush(None)

# ---- bayrak: yarim sarkik, sola ve geriye ucar
nu,nv=40,30; UU,VV=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1)); Fq=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
def flagpos(u,v,t,o=0.0):
    L,Hf=2.7,2.05; sw=.12*math.sin(t*1.1)+.06*math.sin(t*2.3+1)
    out=u*(.42+sw*.5)*(1-.18*v); back=u*.55
    f=np.sin(u*9.5-t*5.2+v*1.6)*.13*u**.6+np.sin(u*17-t*7.4+v*3)*.045*u
    x=-.15-L*out+f*.75; y=L*back+f+o*0; z=37.55-Hf*(1-v)-L*(.10+.42*v-sw*.6)*u**1.35+f*.25
    return np.stack([x-.1,y-o,z],-1)
flag=mkobj('bayrak',[tuple(p) for p in flagpos(UU,VV,0).reshape(-1,3)],Fq,'flag',None,True,False)
def emblem():
    a1,a2=math.radians(32.4),math.radians(42.1); N=40; P=[]; F=[]
    for i in range(N+1):
        q=a1+(2*pi-2*a1)*i/N; p=a2+(2*pi-2*a2)*i/N; P+=[(.5+.25*math.cos(q),.5+.25*math.sin(q)),(.5625+.2*math.cos(p),.5+.2*math.sin(p))]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(N)]; b0=len(P); P.append((.8208,.5))
    for i in range(10): q=.125 if i%2==0 else .0477; P.append((.8208+q*math.cos(pi+i*pi/5),.5+q*math.sin(pi+i*pi/5)))
    return np.array(P),F+[(b0,b0+1+i,b0+1+(i+1)%10) for i in range(10)]
EP,EF=emblem(); emb=mkobj('ayyildiz',[(0,0,0)]*len(EP),EF,'white',None,False,False)

# ================= deniz: kameraya gore izdusum agi
CAMY,CAMZ=-320.,4.6
ny,nx=1500,430; dist=62*np.exp(np.linspace(0,math.log(9000/62),ny)); sx=np.linspace(-.105,.105,nx)
YY=np.repeat((CAMY+dist)[:,None],nx,1).astype('f4'); XX=(dist[:,None]*sx[None]).astype('f4'); cell=(dist*math.log(9000/62)/ny)[:,None].astype('f4')
WV=[]
for i in range(52):
    L=.4*(4.2/.4)**((i+rng.random())/52); a=rng.normal(pi*.56,.62); k=2*pi/L
    lod=np.clip((L/(cell*3)-.6),0,1); WV.append((k*(XX*math.cos(a)+YY*math.sin(a))+rng.random()*6.28+(.7*np.sin(YY*.09*(1+i%3)+XX*.06+i)).astype('f4'),math.sqrt(9.81*k),(.0106*L**.92*lod).astype('f4')))
def sea(t):
    Z=np.zeros_like(XX)
    for ph,w,a in WV:
        s=np.sin(ph-np.float32(w*t)); Z+=a*(s+.45*(s*s-.5))
    return Z
idx=np.arange(nx*ny).reshape(ny,nx); QD=np.stack([idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]],-1).reshape(-1,4)
t,b,co=mat('water'); W4=[]
def n4(vec,sc,det,speed):
    q=t.n('ShaderNodeTexNoise',{'Vector':vec,'Scale':sc,'Detail':det},noise_dimensions='4D'); W4.append((q.inputs['W'],speed)); return q.outputs[0]
s=t.n('ShaderNodeSeparateXYZ',{0:co})
b.inputs['Base Color'].default_value=(.026,.060,.060,1); b.inputs['IOR'].default_value=1.33
link(t,t.rng(s.outputs[1],-250,900,.10,.30),b,'Roughness')
dd=t.math('ADD',s.outputs[1],320.0); scr=t.n('ShaderNodeCombineXYZ',{0:t.math('DIVIDE',s.outputs[0],t.math('MULTIPLY',dd,.0035)),1:t.math('DIVIDE',4.6,t.math('MULTIPLY',dd,.0008)),2:0.0}).outputs[0]
gls=t.rng(n4(scr,1.0,5,.9),.36,.64)   # ufka dogru yatay capak piriltilari
link(t,t.mix(gls,(.012,.032,.034),(.085,.125,.118)),b,'Base Color'); link(t,t.rng(gls,0,1,.12,.62),b,'Specular IOR Level')
bump(t,b,t.math('ADD',t.math('ADD',n4(t.scl(co,(1,1.4,1)),4.2,5,.8),t.math('MULTIPLY',n4(co,1.3,4,.4),1.6)),t.math('MULTIPLY',n4(t.scl(co,(1,.4,1)),.3,6,.12),t.rng(s.outputs[1],-150,500,0,9))),1.0,.2)
if not KIL:
    me=bpy.data.meshes.new('deniz'); me.vertices.add(nx*ny); me.loops.add(QD.size); me.loops.foreach_set('vertex_index',QD.astype('i4').ravel())
    me.polygons.add(len(QD)); me.polygons.foreach_set('loop_start',np.arange(0,QD.size,4,dtype='i4'))
    SEA=np.stack([XX,YY,np.zeros_like(XX)],-1); me.vertices.foreach_set('co',SEA.ravel()); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(QD),bool))
    me.materials.append(MATS['water']); S.collection.objects.link(bpy.data.objects.new('deniz',me))
    mkobj('alt',[(-9000,-600,-1.2),(9000,-600,-1.2),(9000,9000,-1.2),(-9000,9000,-1.2)],[(0,1,2,3)],'water',recalc=False)

# ================= gok ve gunes
w=bpy.data.worlds.new('gok'); S.world=w; w.use_nodes=True; w.node_tree.nodes.clear(); t=NT(w.node_tree)
if KIL:
    lp=t.n('ShaderNodeLightPath').outputs['Is Camera Ray']; bg=t.n('ShaderNodeBackground',{0:t.mix(lp,(.26,.26,.26),(.60,.60,.60)),1:1.0})
else:
    dr=t.n('ShaderNodeTexCoord').outputs['Generated']; s=t.n('ShaderNodeSeparateXYZ',{0:dr}); zz=t.math('MAXIMUM',s.outputs[2],0.0); zf=t.math('MULTIPLY',zz,1.65)
    fr=t.ramp(zf,[(0,lin(217,163,112)),(.05,lin(223,169,115)),(.115,lin(226,178,128)),(.17,lin(220,181,138)),(.22,lin(209,180,149)),(.30,lin(190,170,152)),(.55,lin(130,128,130)),(1,lin(105,112,124))])
    fr=t.mix(t.rng(s.outputs[0],-.15,.15,0,.35),fr,t.mix(1.0,fr,(1.02,.97,.90),'MULTIPLY'))
    hz=t.n('ShaderNodeTexNoise',{'Vector':t.scl(dr,(3,3,16)),'Scale':1.3,'Detail':4}).outputs[0]; fr=t.mix(t.rng(hz,.4,.7,0,.10),fr,lin(205,160,125))
    bk=t.ramp(zz,[(0,lin(104,80,86)),(.25,lin(108,90,100)),(.6,lin(108,106,116)),(1,lin(105,112,124))])
    sky=t.mix(t.rng(s.outputs[1],-.15,.45),bk,fr); gl=t.n('ShaderNodeLightPath').outputs['Is Glossy Ray']
    bg=t.n('ShaderNodeBackground',{0:t.mix(t.math('MULTIPLY',gl,.74),sky,lin(104,124,125)),1:1.0})   # su yansimasi fotograftaki gibi gri-yesil
t.n('ShaderNodeOutputWorld',{0:bg.outputs[0]})
l=bpy.data.lights.new('gunes','SUN'); l.energy=3.6 if KIL else 16; l.color=(1,1,1) if KIL else (1,.41,.105); l.angle=.05 if KIL else .012
lo=bpy.data.objects.new('gunes',l); S.collection.objects.link(lo)
el,az=(math.radians(35),math.radians(75)) if KIL else (math.radians(10.5),math.radians(117))
lo.rotation_euler=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))).to_track_quat('Z','Y').to_euler()

if KIL:
    m=bpy.data.materials.new('kil'); m.use_nodes=True; p=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]; p.inputs['Base Color'].default_value=(.42,.42,.42,1); p.inputs['Roughness'].default_value=.9; p.inputs['Specular IOR Level'].default_value=.1
    mkobj('zemin',[(-20000,-3000,0),(20000,-3000,0),(20000,40000,0),(-20000,40000,0)],[(0,1,2,3)],None,recalc=False)
    for o in list(S.objects):
        if o.type!='MESH': continue
        if o.name.startswith(('ftree','fwall','froof','fwhite')): bpy.data.objects.remove(o); continue
        o.data.materials.clear(); o.data.materials.append(m)

# ================= kamera, render
cam=bpy.data.cameras.new('k'); ob=bpy.data.objects.new('k',cam); S.collection.objects.link(ob); S.camera=ob
FW=float(env('FW','42')); CZ=float(env('CZ','20.5'))
cam.sensor_fit='HORIZONTAL'; cam.sensor_width=36; cam.lens=36*320/FW; cam.shift_y=(CZ-CAMZ)/FW; cam.clip_start=1; cam.clip_end=30000
def settime(t):
    dx=.22*t; ob.location=(dx,CAMY+.10*t,CAMZ); ob.rotation_euler=(pi/2,0,math.atan(dx/320))   # cok yavas yanal kayma, hedef kule
    P=flagpos(UU,VV,t).reshape(-1,3); flag.data.vertices.foreach_set('co',P.astype('f4').ravel()); flag.data.update()
    E=flagpos(EP[:,0]/1.5,EP[:,1],t,.03); emb.data.vertices.foreach_set('co',E.astype('f4').ravel()); emb.data.update()
    if not KIL:
        SEA[...,2]=sea(t); me.vertices.foreach_set('co',SEA.ravel()); me.update()
        for sock,sp in W4: sock.default_value=t*sp
R=S.render; R.engine='CYCLES'; R.resolution_x=W_; R.resolution_y=H_; R.resolution_percentage=100; R.fps=24
c=S.cycles; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=1
c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.sample_clamp_indirect=3; c.caustics_reflective=False; c.caustics_refractive=False
S.view_settings.view_transform='Standard'; S.view_settings.look='None'
if KARE:
    import time
    R.use_persistent_data=True; R.image_settings.file_format='JPEG'; R.image_settings.quality=95
    a,b_=(KARE.split('-')+[KARE])[:2]
    for f in range(int(a),int(b_)+1):
        p=f'{OUT}{f:04d}.jpg'
        if os.path.exists(p): continue
        t0=time.time(); S.frame_set(f); settime(f/24); tmp=f'{OUT}{f:04d}.tmp.jpg'; R.filepath=tmp; bpy.ops.render.render(write_still=True); os.replace(tmp,p); print('KARE',f,round(time.time()-t0,1),'sn',flush=True)
else:
    settime(float(env('T','0'))); R.image_settings.file_format='JPEG' if OUT.lower().endswith(('.jpg','.jpeg')) else 'PNG'; R.filepath=OUT; bpy.ops.render.render(write_still=True)
