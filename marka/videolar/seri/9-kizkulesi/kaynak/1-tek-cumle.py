import bpy, bmesh, math, random, os
import numpy as np
from mathutils import Vector
random.seed(7); rng=np.random.default_rng(7)
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'duz.png')
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; pi=math.pi
root=bpy.data.objects.new('ada',None); S.collection.objects.link(root)
root.rotation_euler[2]=math.radians(28)

# ---------- shader yardimcilari
class NT:
    def __init__(s,t): s.t=t
    def n(s,typ,ins=None,**kw):
        x=s.t.nodes.new(typ)
        for k,v in kw.items(): setattr(x,k,v)
        for k,v in (ins or {}).items():
            if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,x.inputs[k])
            else: x.inputs[k].default_value=v
        return x
    def math(s,op,a,b=0.0,clamp=False):
        return s.n('ShaderNodeMath',{0:a,1:b},operation=op,use_clamp=clamp).outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        c=lambda v:v if isinstance(v,bpy.types.NodeSocket) else (*v,1)
        return s.n('ShaderNodeMix',{0:f,6:c(a),7:c(b)},data_type='RGBA',blend_type=mode).outputs[2]
    def rng(s,v,a,b,c=0.0,d=1.0):
        return s.n('ShaderNodeMapRange',{0:v,1:a,2:b,3:c,4:d}).outputs[0]
    def noise(s,vec,scale,detail=4):
        return s.n('ShaderNodeTexNoise',{'Vector':vec,'Scale':scale,'Detail':detail}).outputs[0]
    def scl(s,vec,v): return s.n('ShaderNodeVectorMath',{0:vec,1:v},operation='MULTIPLY').outputs[0]
MATS={}
def mat(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; m.node_tree.nodes.clear(); t=NT(m.node_tree)
    b=t.n('ShaderNodeBsdfPrincipled'); o=t.n('ShaderNodeOutputMaterial',{0:b.outputs[0]})
    c=t.n('ShaderNodeTexCoord').outputs['Object']
    MATS[name]=m; return t,b,c
def link(t,s,b,k): t.t.links.new(s,b.inputs[k])
def bump(t,b,h,st,dist): link(t,t.n('ShaderNodeBump',{'Height':h,'Strength':st,'Distance':dist}).outputs[0],b,'Normal')

def stone(name,c1,c2,mortar,bw,rh,wet=False):
    t,b,c=mat(name); s=t.n('ShaderNodeSeparateXYZ',{0:c})
    uv=t.n('ShaderNodeCombineXYZ',{0:t.math('ADD',s.outputs[0],s.outputs[1]),1:s.outputs[2]}).outputs[0]
    br=t.n('ShaderNodeTexBrick',{'Vector':uv,'Color1':(*c1,1),'Color2':(*c2,1),'Mortar':(*mortar,1),
        'Scale':1.0,'Mortar Size':.018,'Mortar Smooth':.4,'Brick Width':bw,'Row Height':rh})
    big=t.noise(c,.35,5); streak=t.noise(t.scl(c,(1.6,1.6,.12)),1.0,5); fine=t.noise(c,5,6)
    col=t.mix(t.rng(big,.35,.7,0,.45),br.outputs[0],(.42,.34,.25))
    col=t.mix(t.rng(streak,.52,.75,0,.5),col,(.2,.165,.13))
    col=t.mix(t.rng(fine,.3,.7,0,.22),col,(.22,.19,.16))
    if wet:
        z=t.math('ADD',s.outputs[2],t.math('MULTIPLY',big,1.2))
        w=t.rng(z,1.1,1.7,1,0)
        col=t.mix(t.math('MULTIPLY',w,.88),col,(.025,.032,.018))
        link(t,t.rng(w,0,1,.85,.3),b,'Roughness')
    else: b.inputs['Roughness'].default_value=.85
    link(t,col,b,'Base Color')
    h=t.math('ADD',t.math('MULTIPLY',br.outputs[1],-1.0),t.math('MULTIPLY',fine,.7))
    bump(t,b,h,.7,.04)
stone('stone',(.70,.61,.48),(.60,.51,.39),(.42,.36,.28),.95,.42)
stone('quay',(.42,.38,.32),(.33,.30,.26),(.16,.15,.13),1.5,.55,True)
def plain(name,col,dark,rough,metal=0,scale=2.,bs=.4,bd=.02):
    t,b,c=mat(name); n=t.noise(c,scale,6)
    link(t,t.mix(t.rng(n,.35,.7),col,dark),b,'Base Color')
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    bump(t,b,t.noise(c,scale*4,5),bs,bd)
plain('trim',(.74,.66,.54),(.52,.45,.36),.8)
plain('plaster',(.72,.65,.54),(.58,.50,.40),.85)
plain('lead',(.25,.275,.30),(.15,.17,.19),.5,.35,1.2)
plain('pave',(.42,.38,.32),(.28,.25,.21),.9)
plain('iron',(.035,.035,.04),(.05,.045,.04),.5,.5)
plain('wood',(.10,.045,.02),(.05,.022,.01),.6)
plain('white',(.8,.78,.74),(.7,.68,.63),.6)
plain('red',(.62,.012,.018),(.52,.009,.014),.75,0,1.,.1)
plain('gold',(.75,.5,.16),(.55,.35,.1),.3,1)
t,b,c=mat('glass'); b.inputs['Base Color'].default_value=(.012,.016,.02,1); b.inputs['Roughness'].default_value=.06
bump(t,b,t.noise(c,.8,1),.15,.05)
t,b,c=mat('lit'); b.inputs['Base Color'].default_value=(.03,.02,.012,1); b.inputs['Roughness'].default_value=.1
b.inputs['Emission Color'].default_value=(1,.5,.17,1); b.inputs['Emission Strength'].default_value=.55
t,b,c=mat('rock'); s=t.n('ShaderNodeSeparateXYZ',{0:c}); n=t.noise(c,1.1,6)
col=t.mix(t.rng(n,.35,.68),(.30,.27,.23),(.13,.12,.10))
w=t.rng(t.math('ADD',s.outputs[2],n),.8,1.5,1,0)
link(t,t.mix(t.math('MULTIPLY',w,.9),col,(.016,.02,.012)),b,'Base Color'); link(t,t.rng(w,0,1,.9,.28),b,'Roughness')
bump(t,b,t.noise(c,4,8),.8,.1)
t,b,c=mat('tile'); s=t.n('ShaderNodeSeparateXYZ',{0:c}); n=t.noise(c,3,5)
link(t,t.mix(t.rng(n,.3,.7),(.40,.15,.075),(.20,.085,.05)),b,'Base Color'); b.inputs['Roughness'].default_value=.85
wv=t.math('ABSOLUTE',t.math('SINE',t.math('MULTIPLY',s.outputs[0],11)))
rw=t.math('FRACT',t.math('MULTIPLY',s.outputs[2],5))
bump(t,b,t.math('ADD',wv,t.math('MULTIPLY',rw,.5)),.8,.06)
def hazy(name,col,haze,f):
    t,b,c=mat(name); b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=1
    e=t.n('ShaderNodeEmission',{0:(*haze,1),1:1.0}); m=t.n('ShaderNodeMixShader',{0:f,1:b.outputs[0],2:e.outputs[0]})
    o=[x for x in t.t.nodes if x.type=='OUTPUT_MATERIAL'][0]; t.t.links.new(m.outputs[0],o.inputs[0])
H=(.60,.43,.38)
hazy('fwall',(.42,.34,.28),H,.66); hazy('fdome',(.18,.20,.24),(.52,.40,.39),.68)
hazy('ftree',(.05,.075,.04),(.47,.36,.33),.62); hazy('froof',(.35,.17,.11),(.57,.39,.34),.66)

# ---------- geometri toplayici
G={}
def add(key,V,F):
    vs,fs=G.setdefault(key,([],[])); o=len(vs); vs.extend(tuple(map(float,v)) for v in V)
    fs.extend(tuple(o+i for i in f) for f in F)
def mkobj(name,V,F,m,parent=None,smooth=False,recalc=True):
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F)
    if recalc:
        bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    if m: me.materials.append(MATS[m])
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me); S.collection.objects.link(o); o.parent=parent; return o
BF=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def boxv(x0,x1,y0,y1,z0,z1,tp=0):
    return [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0+tp,y0+tp,z1),(x1-tp,y0+tp,z1),(x1-tp,y1-tp,z1),(x0+tp,y1-tp,z1)]
def box(k,*a,tp=0): add(k,boxv(*a,tp=tp),BF)
def lathe(k,cx,cy,prof,seg,off=0):
    V=[(cx+r*math.cos(2*pi*i/seg+off),cy+r*math.sin(2*pi*i/seg+off),z) for r,z in prof for i in range(seg)]
    F=[(j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i) for j in range(len(prof)-1) for i in range(seg)]
    F+=[tuple(range(seg))[::-1],tuple((len(prof)-1)*seg+i for i in range(seg))]
    add(k,V,F)
def prism(k,P,d0,d1,fr):
    n=len(P); V=[fr(u,z,d0) for u,z in P]+[fr(u,z,d1) for u,z in P]
    F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    add(k,V,F)
def arch(w,h,z,g=0):
    r=w/2+g; zc=z+h-w/2
    return [(-r,z)]+[(-r*math.cos(pi*i/12),zc+r*math.sin(pi*i/12)) for i in range(13)]+[(r,z)]
def frame(px,py,ang):
    n=(math.cos(ang),math.sin(ang)); u=(-n[1],n[0])
    return lambda a,z,d:(px+u[0]*a+n[0]*d,py+u[1]*a+n[1]*d,z)
def ring(k,A,B,d0,d1,fr):
    n=len(A); V=[fr(u,z,d) for d in(d0,d1) for P in(A,B) for u,z in P]; F=[]
    for i in range(n-1):
        F+=[(2*n+i,2*n+i+1,3*n+i+1,3*n+i),(n+i,n+i+1,3*n+i+1,3*n+i),(i,i+1,2*n+i+1,2*n+i)]
    F+=[(0,n,3*n,2*n),(n-1,2*n-1,4*n-1,3*n-1)]; add(k,V,F)
def window(cut,fr,w,h,z,pane='glass',door=False,depth=.55):
    prism(cut,arch(w,h,z),.4,-depth,fr)
    prism(pane,arch(w,h,z,.03),-depth+.12,-depth+.06,fr)
    ring('trim',arch(w,h,z),arch(w,h,z,.2),-.05,.1,fr)
    bar=lambda a0,a1,z0,z1:prism('wood' if door else 'iron',[(a0,z0),(a1,z0),(a1,z1),(a0,z1)],-depth+.2,-depth+.1,fr)
    bar(-.04,.04,z,z+h)
    if not door:
        for q in np.arange(z+.6,z+h-w/2+.1,.6): bar(-w/2,w/2,q-.03,q+.03)
        prism('trim',[(-w/2-.3,z-.18),(w/2+.3,z-.18),(w/2+.3,z),(-w/2-.3,z)],-.05,.2,fr)
FRONT,LEFT,RIGHT=-pi/2,pi,0
def walls(name,b,wins,tp=0):
    for w in wins: window('cut_'+name,*w[0],**w[1])
    o=mkobj(name,boxv(*b,tp=tp),BF,'stone',root); V,F=G.pop('cut_'+name)
    c=mkobj('cut',V,F,None,root); c.hide_render=True; bpy.context.view_layer.update()
    m=o.modifiers.new('b','BOOLEAN'); m.operation='DIFFERENCE'; m.solver='EXACT'; m.object=c
def merlons(x0,x1,y0,y1,z):
    d=.42
    for a0,a1,f in((x0,x1,lambda p,q:(p,q,y0,y0+d)),(x0,x1,lambda p,q:(p,q,y1-d,y1)),(y0,y1,lambda p,q:(x0,x0+d,p,q)),(y0,y1,lambda p,q:(x1-d,x1,p,q))):
        box('stoneB',*f(a0,a1),z,z+.55)
        n=max(2,round((a1-a0)/1.45)); st=(a1-a0-.85)/(n-1)
        for i in range(n):
            p=a0+i*st; e=f(p,p+.85); box('stoneB',*e,z+.55,z+1.3); box('trim',e[0]-.05,e[1]+.05,e[2]-.05,e[3]+.05,z+1.3,z+1.42)

# ---------- rihtim
Z=2.2; X,Y,C=16,11,4
def octo(g): return [(-X-g,-Y+C),(-X+C,-Y-g),(X-C,-Y-g),(X+g,-Y+C),(X+g,Y-C),(X-C,Y+g),(-X+C,Y+g),(-X-g,Y-C)]
top=lambda a,z,d:(a,z,d)
prism('quay',octo(.25),-3,Z-.25,top); prism('trim',octo(.4),Z-.25,Z-.02,top); prism('pave',octo(.1),Z-.1,Z,top)
P=octo(-.15)
for i in range(8):
    a,b_=Vector(P[i]),Vector(P[(i+1)%8]); L=(b_-a).length; n=max(2,round(L/1.8)); ang=math.atan2(*(b_-a).yx)
    fr=frame(*((a+b_)/2),ang-pi/2)
    for j in range(n):
        q=a+(b_-a)*j/n; box('iron',q.x-.045,q.x+.045,q.y-.045,q.y+.045,Z,Z+1.05)
    for h in(.4,.72,1.03): prism('iron',[(-L/2,Z+h-.022),(L/2,Z+h-.022),(L/2,Z+h+.022),(-L/2,Z+h+.022)],-.02,.02,fr)
# kayalar
for i in range(8):
    a,b_=Vector(octo(1)[i]),Vector(octo(1)[(i+1)%8]); L=(b_-a).length
    out=Vector(((a+b_)/2)).normalized()
    for j in range(int(L*2.6)):
        row=random.random(); s=random.uniform(.45,1.15); q=a+(b_-a)*random.random()+out*(row*1.9)
        bm=bmesh.new()
        for _ in range(16):
            v=Vector([random.gauss(0,1) for _ in range(3)]).normalized(); bm.verts.new((q.x+v.x*s*1.25,q.y+v.y*s,.55-row*.65+v.z*s*.75))
        r=bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.delete(bm,geom=list({g for g in r['geom_interior'] if isinstance(g,bmesh.types.BMVert)}),context='VERTS')
        bm.verts.index_update(); add('rock',[v.co[:] for v in bm.verts],[[v.index for v in f.verts] for f in bm.faces]); bm.free()

# ---------- alt yapi (kale)
W=[]
for i,x in enumerate((-.2,2.6,5.4,8.2,11,13.3)):
    W.append(((frame(x,-7.5,FRONT),1.15,2.3,Z+3.4),{'pane':'lit' if i in(1,4) else 'glass'}))
    if i==2: W.append(((frame(x,-7.5,FRONT),1.6,2.7,Z+.02),dict(pane='wood',door=True)))
    else: W.append(((frame(x,-7.5,FRONT),.95,1.7,Z+.9),{}))
walls('kale',(-1.9,14.6,-7.5,7.5,Z-.1,8.8),W)
box('trim',-2.1,14.8,-7.7,7.7,8.7,8.98); box('trim',-1.98,14.68,-7.58,7.58,Z+2.95,Z+3.1); box('trim',-2,14.7,-7.6,7.6,Z,Z+.3)
merlons(-2,14.7,-7.6,7.6,8.98)
box('plaster',1.2,12.6,-4.2,5.8,8.9,11.2); box('trim',.8,13,-4.6,6.2,11.1,11.32)
for x in np.arange(2.4,12,1.75):
    fr=frame(x,-4.2,FRONT); prism('glass',arch(.8,1.4,9.5),-.02,.03,fr); ring('trim',arch(.8,1.4,9.5),arch(.8,1.4,9.5,.13),0,.14,fr)
e=(.4,13.4,-5,6.6); add('tile',[(e[0],e[2],11.3),(e[1],e[2],11.3),(e[1],e[3],11.3),(e[0],e[3],11.3),(5.2,.8,14),(8.6,.8,14)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(3,2,1,0)])
box('stoneB',10.4,11.3,2.2,3.1,11.5,14.6); box('trim',10.25,11.45,2.05,3.25,14.6,14.8)
# sol ek
walls('ek',(-13,-9,-4.6,3.4,Z-.1,5.9),[((frame(-13,-2.2,LEFT),.9,1.6,Z+1),{}),((frame(-13,1,LEFT),.9,1.6,Z+1),{}),((frame(-11.5,-4.6,FRONT),1,2.2,Z+.02),dict(pane='wood',door=True))])
box('trim',-13.12,-9,-4.72,3.52,5.8,6); merlons(-13.05,-9,-4.65,3.45,6)

# ---------- kule govdesi
cx,cy,h=-6,-1,3.9; T=19
W=[]
for f,(px,py) in((FRONT,(cx,cy-h)),(LEFT,(cx-h,cy))):
    W.append(((frame(px,py,f),1.15,2.3,8.2),{'pane':'lit'})); W.append(((frame(px,py,f),1.15,2.3,12),{}))
    for s in(-1.55,1.55):
        a=frame(px,py,f); W.append(((lambda u,z,d,a=a,s=s:a(u+s,z,d),.95,1.9,15.6),{}))
W.append(((frame(cx,cy-h,FRONT),1.3,2.5,Z+.02),dict(pane='wood',door=True)))
walls('kule',(cx-h,cx+h,cy-h,cy+h,Z-.1,T),W)
sq=lambda k,g,a,b:box(k,cx-h-g,cx+h+g,cy-h-g,cy+h+g,a,b)
sq('trim',.22,Z,Z+.5); sq('trim',.13,11.05,11.3); sq('trim',.13,14.85,15.1)
for i in range(int((T-Z-1)/.42)):
    l=.85 if i%2 else .5; z=Z+.5+i*.42
    for sx in(-1,1):
        for sy in(-1,1):
            x,y=cx+sx*(h+.05),cy+sy*(h+.05); box('trim',*sorted((x,x-sx*l)),*sorted((y,y-sy*(1.35-l))),z+.015,z+.405)
# konsol, balkon
sq('trim',.15,18.2,18.45); sq('trim',.35,18.9,19.1); sq('trim',1.05,19.45,19.75); sq('trim',.95,19.75,19.85)
for i in range(11):
    p=-h+.15+i*(2*h-.3)/10
    for s in(-1,1):
        for a,(d0,d1,z0) in enumerate(((0,.45,18.6),(0,.9,19.1))):
            q=sorted((s*(h+d0),s*(h+d1)))
            box('trim',cx+p-.14,cx+p+.14,cy+q[0],cy+q[1],z0,z0+.5 if a==0 else 19.46); box('trim',cx+q[0],cx+q[1],cy+p-.14,cy+p+.14,z0,z0+.5 if a==0 else 19.46)
R=h+.85
for s in(-1,1):
    for q in np.linspace(-R,R,27):
        big=abs(q)>R-.01 or abs(q)<.01; w=.17 if big else .06; k=1.2 if big else 1
        box('trim',cx+q-w,cx+q+w,cy+s*R-w,cy+s*R+w,19.8,19.8+k); box('trim',cx+s*R-w,cx+s*R+w,cy+q-w,cy+q+w,19.8,19.8+k)
    box('trim',cx-R-.1,cx+R+.1,cy+s*R-.12,cy+s*R+.12,20.75,20.9); box('trim',cx+s*R-.12,cx+s*R+.12,cy-R-.1,cy+R+.1,20.75,20.9)
# sekizgen kosk
o8=pi/8; r=3.35; ap=r*math.cos(o8)
lathe('plaster',cx,cy,[(r,19.8),(r,24.2)],8,o8)
lathe('trim',cx,cy,[(r+.15,19.8),(r+.15,20.3),(r,20.35)],8,o8)
for i in range(8):
    a=i*pi/4; fr=frame(cx+ap*math.cos(a),cy+ap*math.sin(a),a)
    prism('lit' if i%3==0 else 'glass',arch(1.35,2.9,20.6),-.02,.03,fr); ring('trim',arch(1.35,2.9,20.6),arch(1.35,2.9,20.6,.17),0,.2,fr)
    prism('wood',[(-.045,20.6),(.045,20.6),(.045,23.4),(-.045,23.4)],0,.09,fr)
    for z in(21.3,22,22.75): prism('wood',[(-.67,z-.03),(.67,z-.03),(.67,z+.03),(-.67,z+.03)],0,.08,fr)
    b8=a+o8; lathe('trimS',cx+(r+.05)*math.cos(b8),cy+(r+.05)*math.sin(b8),[(.27,19.85),(.27,20.4),(.18,20.5),(.17,23.5),(.27,23.7),(.27,24.1)],14)
lathe('trim',cx,cy,[(r+.3,24.0),(r+.4,24.25),(r+.75,24.4),(r+.8,24.6)],8,o8)
lathe('leadF',cx,cy,[(r+.95,24.58),(r+.95,24.72),(r-.1,25.25)],8,o8)
# kursun kubbe
dome=[(3.2,25.1),(3.2,25.45)]+[(1.0+2.15*math.cos(q)**.9,25.45+3.0*math.sin(q)) for q in np.linspace(.02,pi/2-.05,16)]+[(.95,28.55)]
lathe('leadS',cx,cy,dome,64)
for i in range(16):
    a=2*pi*i/16; ca,sa=math.cos(a),math.sin(a); V=[]
    for rr,z in dome:
        for s,e in((-.055,-.03),(-.04,.07),(.04,.07),(.055,-.03)): V.append((cx+(rr+e)*ca-s*sa,cy+(rr+e)*sa+s*ca,z+max(0,e)*.6))
    add('leadF',V,[(4*j+k,4*j+k+1,4*j+k+5,4*j+k+4) for j in range(len(dome)-1) for k in range(3)])
lathe('trim',cx,cy,[(1.15,28.4),(1.15,28.65),(.95,28.7)],8,o8); lathe('glass',cx,cy,[(.68,28.6),(.68,30.1)],8,o8)
for i in range(8):
    a=i*pi/4+o8; lathe('trimS',cx+.83*math.cos(a),cy+.83*math.sin(a),[(.1,28.65),(.085,30.1)],10)
lathe('trim',cx,cy,[(1.0,30.05),(1.15,30.25)],8,o8)
lathe('leadS',cx,cy,[(1.2,30.25)]+[(1.05*math.cos(q),30.3+1.15*math.sin(q)) for q in np.linspace(0,pi/2-.08,10)],32)
lathe('goldS',cx,cy,[(.09,31.4),(.2,31.55),(.22,31.7),(.07,31.9),(.14,32.05),(.05,32.2)],16)
lathe('whiteS',cx,cy,[(.055,32),(.04,37.4)],10); lathe('goldS',cx,cy,[(.02,37.38),(.1,37.48),(.02,37.6)],10)
# kucuk fener ve lambalar
lathe('whiteS',-13.8,-6.6,[(.55,Z),(.5,Z+.3),(.33,Z+.35),(.27,Z+2.8),(.45,Z+2.9),(.45,Z+3)],20); lathe('glass',-13.8,-6.6,[(.24,Z+3),(.24,Z+3.5)],12); lathe('red',-13.8,-6.6,[(.36,Z+3.5),(.05,Z+3.85)],16)
for x,y in((-8.5,-9.8),(0,-9.8),(8.5,-9.8),(14.9,-4)):
    lathe('ironS',x,y,[(.12,Z),(.06,Z+.4),(.045,Z+3)],10); lathe('lit',x,y,[(.1,Z+3),(.2,Z+3.4)],6); lathe('ironS',x,y,[(.25,Z+3.4),(.03,Z+3.65)],6)
# kiyi lastikleri/babalar
for x in(-6,-2,2,6,10): lathe('ironS',x,-10.6,[(.16,Z),(.14,Z+.35),(.22,Z+.4),(.2,Z+.52)],12)

KM={'stoneB':'stone','trimS':'trim','leadF':'lead','leadS':'lead','goldS':'gold','whiteS':'white','ironS':'iron'}
def flush(parent):
    for k,(V,F) in G.items(): mkobj(k,V,F,KM.get(k,k),parent,smooth=k.endswith('S'),recalc=k!='rock')
    G.clear()
flush(root)

# ---------- bayrak (dunya koordinati)
bpy.context.view_layer.update(); pw=root.matrix_world@Vector((cx,cy,0)); g=2.6; z0=34.6
def fl(u,v,o=0):  # u: 0..1.5, v: 0..1
    k=min(1,u*1.5); return (pw.x+.05+u*g*.96,pw.y-.0-o+k*.24*math.sin(u*6.2+v*.9),z0+v*g-.10*g*u*u+.04*math.sin(u*7))
n,m=48,28; V=[fl(1.5*i/n,j/m) for j in range(m+1) for i in range(n+1)]
add('redS',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)])
KM['redS']='red'
a1,a2=math.radians(32.4),math.radians(42.1); N=48; V=[]
for i in range(N+1):
    q=a1+(2*pi-2*a1)*i/N; p=a2+(2*pi-2*a2)*i/N
    V+=[fl(.5+.25*math.cos(q),.5+.25*math.sin(q),.025),fl(.5625+.2*math.cos(p),.5+.2*math.sin(p),.025)]
add('white',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(N)])
V=[fl(.8208,.5,.025)]+[fl(.8208+q*math.cos(pi+i*pi/5),.5+q*math.sin(pi+i*pi/5),.025) for i in range(10) for q in((.125 if i%2==0 else .0477),)]
add('white',V,[(0,1+i,1+(i+1)%10) for i in range(10)])
flush(None)

# ---------- tarihi yarimada silueti
D=1500
def hill(x): return 20+11*math.exp(-((x-110)/130)**2)+10*math.exp(-((x+165)/110)**2)+2.5*math.sin(x*.03)
xs=np.arange(-700,701,10.); V=[]
for x in xs: V+=[(x,D-60,-2),(x,D-55,3),(x,D+40,hill(x)),(x,D+200,hill(x)-5)]
add('ftree',V,[(4*i+k,4*i+4+k,4*i+5+k,4*i+1+k) for i in range(len(xs)-1) for k in range(3)])
for _ in range(1100):
    x=random.uniform(-420,420); f=random.random(); y=D-52+f*90; z=3+(hill(x)-3)*(f*90+3)/95
    if random.random()<.5:
        w,d,hh=random.uniform(4,9),6,random.uniform(5,10); box('fwall',x-w,x+w,y-d,y+d,z-6,z+hh)
        add('froof',[(x-w-.5,y-d-.5,z+hh),(x+w+.5,y-d-.5,z+hh),(x+w+.5,y+d,z+hh),(x-w-.5,y+d,z+hh),(x-w*.4,y,z+hh+2.6),(x+w*.4,y,z+hh+2.6)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)])
    else:
        s=random.uniform(3.5,7); lathe('ftreeS',x,y,[(s*.5,z-3),(s,z+s*.5),(s*.85,z+s*1.1),(s*.35,z+s*1.6)],7,random.random())
KM['ftreeS']='ftree'; KM['fdomeS']='fdome'; KM['fwallS']='fwall'
def fd(x,y,z,r,k=.8):
    lathe('fwallS',x,y,[(r*1.03,z-r*.35),(r*1.03,z)],28); lathe('fdomeS',x,y,[(r*math.cos(q),z+r*k*math.sin(q)) for q in np.linspace(0,1.5,9)]+[(.25,z+r*k+.5),(.2,z+r*k+3.5)],28)
def minaret(x,y,z,hh,r=1.7):
    p=[(r*1.6,z-8),(r*1.6,z+hh*.2),(r,z+hh*.25)]
    for q in(.5,.68): p+=[(r*.95,z+hh*q-1.4),(r*1.7,z+hh*q),(r*1.7,z+hh*q+1.3),(r*.9,z+hh*q+1.4)]
    p+=[(r*.85,z+hh*.8),(r*1.1,z+hh*.81)]; lathe('fwallS',x,y,p,12); lathe('fdomeS',x,y,[(r*1.15,z+hh*.81),(.15,z+hh),(.1,z+hh+2.5)],12)
# Sultanahmet
x,y=-165,D+45; z=hill(x)-2
box('fwall',x-27,x+27,y-27,y+27,z-8,z+15); box('fwall',x-19,x+19,y-19,y+19,z+15,z+22); fd(x,y,z+28,12.5)
for sx,sy in((-1,0),(1,0),(0,-1)): fd(x+sx*15,y+sy*15,z+19,10,.75)
for sx in(-1,1):
    fd(x+sx*21,y-21,z+17,5); lathe('fdomeS',x+sx*13,y-13,[(2.2,z+15),(2.2,z+27),(.2,z+31)],10)
    for yy in(-29,29): minaret(x+sx*30,y+yy,z,62)
    minaret(x+sx*31+34,y+70,z,50)
# Ayasofya
x,y=125,D+45; z=hill(x)-2
box('fwall',x-36,x+36,y-30,y+30,z-8,z+17); box('fwall',x-18,x+18,y-18,y+18,z+17,z+33); fd(x,y,z+39,16,.72)
for s in(-1,1):
    fd(x+s*19,y,z+25,14,.75); fd(x+s*29,y-14,z+18,6); box('fwall',x+s*13-3,x+s*13+3,y-29,y-12,z+10,z+31)
    for yy in(-32,32): minaret(x+s*(40+(yy>0)*4),y+yy,z,58,2.3)
flush(None)

# ---------- deniz
c=.26; xs=np.arange(-62,62,c); ys=np.arange(-112,200,c); XX,YY=np.meshgrid(xs,ys); ZZ=np.zeros_like(XX)
for i in range(64):
    L=1.3*(13/1.3)**rng.random(); a=rng.normal(.5,.65); k=2*pi/L; amp=.0052*L**.85
    ph=k*(XX*math.cos(a)+YY*math.sin(a))+rng.random()*2*pi+.6*np.sin(YY*.07+XX*.05+i); s=np.sin(ph); ZZ+=amp*(s+.25*np.cos(2*ph))
ZZ*=np.clip((200-YY)/120,0,1)
th=math.radians(28); lx=XX*math.cos(th)+YY*math.sin(th); ly=-XX*math.sin(th)+YY*math.cos(th)
dx,dy=np.maximum(np.abs(lx)-X-1.4,0),np.maximum(np.abs(ly)-Y-1.4,0); ds=np.maximum(np.hypot(dx,dy),(np.abs(lx)+np.abs(ly)-(X+Y-C+2.6))/1.414)
foam=np.clip(1-ds/3.2,0,1)
ny,nx=XX.shape; idx=np.arange(nx*ny).reshape(ny,nx)
Q=np.stack([idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]],-1).reshape(-1,4)
me=bpy.data.meshes.new('deniz'); me.vertices.add(nx*ny); me.vertices.foreach_set('co',np.stack([XX,YY,ZZ],-1).astype('f4').ravel())
me.loops.add(Q.size); me.loops.foreach_set('vertex_index',Q.astype('i4').ravel())
me.polygons.add(len(Q)); me.polygons.foreach_set('loop_start',np.arange(0,Q.size,4,dtype='i4'))
me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(Q),bool))
me.attributes.new('foam','FLOAT','POINT').data.foreach_set('value',foam.astype('f4').ravel())
t,b,co=mat('water'); s=t.n('ShaderNodeSeparateXYZ',{0:co})
f=t.n('ShaderNodeAttribute',attribute_name='foam').outputs['Fac']; fn=t.noise(co,1.7,8)
fm=t.rng(t.math('ADD',t.math('MULTIPLY',f,.42),fn),.72,.92)
fm=t.math('MULTIPLY',fm,t.rng(f,0,.25))
link(t,t.mix(fm,(.010,.040,.048),(.72,.74,.73)),b,'Base Color')
link(t,t.math('ADD',t.rng(s.outputs[1],-60,500,.05,.24),t.math('MULTIPLY',fm,.6)),b,'Roughness'); b.inputs['IOR'].default_value=1.33
bump(t,b,t.math('ADD',t.noise(t.scl(co,(1,1.4,1)),1.6,5),t.math('MULTIPLY',t.noise(co,.35,3),1.5)),.5,.16)
me.materials.append(MATS['water']); S.collection.objects.link(bpy.data.objects.new('deniz',me))
x0,x1,y1=float(xs[0]),float(xs[-1]),float(ys[-1])
mkobj('ufuk',[(-4000,y1,0),(4000,y1,0),(4000,9000,0),(-4000,9000,0),(-4000,-400,-.1),(x0,-400,-.1),(x0,y1,-.1),(-4000,y1,-.1),(x1,-400,-.1),(4000,-400,-.1),(4000,y1,-.1),(x1,y1,-.1)],[(0,1,2,3),(4,5,6,7),(8,9,10,11)],'water',recalc=False)

# ---------- gokyuzu, gunes
w=bpy.data.worlds.new('gok'); S.world=w; w.use_nodes=True; w.node_tree.nodes.clear(); t=NT(w.node_tree)
dr=t.n('ShaderNodeTexCoord').outputs['Generated']; s=t.n('ShaderNodeSeparateXYZ',{0:dr}); zz=t.math('MAXIMUM',s.outputs[2],0.0)
rp=t.n('ShaderNodeValToRGB',{0:zz}); cr=rp.color_ramp
stops=[(0,(.93,.56,.36)),(.05,(.90,.58,.43)),(.13,(.66,.54,.53)),(.24,(.38,.45,.58)),(.45,(.20,.31,.50)),(1,(.10,.18,.36))]
while len(cr.elements)<len(stops): cr.elements.new(.5)
for e,(p,c_) in zip(cr.elements,stops): e.position=p
for e,(p,c_) in zip(cr.elements,stops): e.color=(*c_,1)
dn=t.math('ADD',zz,.14); uv=t.n('ShaderNodeCombineXYZ',{0:t.math('DIVIDE',s.outputs[0],dn),1:t.math('DIVIDE',s.outputs[1],dn),2:3.7}).outputs[0]
nz=t.n('ShaderNodeTexNoise',{'Vector':t.scl(uv,(1.5,1.1,1)),'Scale':1.5,'Detail':9,'Roughness':.58,'Distortion':.35}).outputs[0]
cf=t.math('MULTIPLY',t.rng(nz,.47,.72,0,.8),t.rng(zz,.015,.09))
cc=t.mix(t.rng(nz,.55,.8),(1.0,.66,.50),(.62,.48,.50))
bg=t.n('ShaderNodeBackground',{0:t.mix(cf,rp.outputs[0],cc),1:.95}); t.n('ShaderNodeOutputWorld',{0:bg.outputs[0]})
l=bpy.data.lights.new('gunes','SUN'); l.energy=4.2; l.color=(1,.70,.44); l.angle=.012
lo=bpy.data.objects.new('gunes',l); S.collection.objects.link(lo); el=math.radians(15)
lo.rotation_euler=Vector((-.55*math.cos(el),-.83*math.cos(el),math.sin(el))).to_track_quat('Z','Y').to_euler()

# ---------- kamera, render
cam=bpy.data.cameras.new('k'); ob=bpy.data.objects.new('k',cam); S.collection.objects.link(ob); S.camera=ob
ob.location=(0,-160,9); ob.rotation_euler=(pi/2,0,0); cam.sensor_fit='HORIZONTAL'; cam.sensor_width=36
FW=45; cam.lens=36*160/FW; cam.shift_y=15.5/FW; cam.clip_start=1; cam.clip_end=20000
R_=S.render; R_.engine='CYCLES'; R_.resolution_x=540; R_.resolution_y=960; R_.resolution_percentage=100
cy_=S.cycles; cy_.device='CPU'; cy_.samples=128; cy_.use_adaptive_sampling=True; cy_.adaptive_threshold=.03; cy_.time_limit=38
cy_.max_bounces=5; cy_.use_denoising=True; cy_.denoiser='OPENIMAGEDENOISE'; cy_.sample_clamp_indirect=4; cy_.caustics_reflective=False
S.view_settings.view_transform='AgX'
try: S.view_settings.look='AgX - Medium High Contrast'
except Exception as e: print(e)
R_.image_settings.file_format='PNG'; R_.filepath=OUT
bpy.ops.render.render(write_still=True)
