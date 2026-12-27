# YouTube ust kapagi icin genis cephe, her pencerede ayri hikaye. env: OUT W H SPP
# Yardimcilar 1. bolumun sahne3d.py dosyasindan gelir.
import os,math,random
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../videolar/hikaye/1-son-siparis/kaynak/sahne3d.py')
os.environ['SAHNE']='yok';KY=open(K).read();exec(KY.split("if SC=='koridor'")[0])
HAL='golge';random.seed(11)
# kaskli kuryeden kasksiz insan: bas, sac, istege bagli sapka
f=KY[KY.index('def kaskli('):KY.index('# ================= sahneler')].replace('def kaskli(x,y,z,mt,rz=0.)','def insan(x,y,z,mt,rz=0.,tip="erkek")')
a=f.index("    h=birles([top(ks");b=f.index("    for o in(h,vz)")
f=f[:a]+'''    p=[top(ks,(0,.01,.10),.098,(.82,.98,1.2)),top(ks,(0,-.092,.088),.017,(.7,1.3,1.2)),top(ks,(0,-.026,.018),.062,(.85,1.,.75)),sil(ks,(0,.02,-.03),.055,.14)]
    if tip=="kadin":p+=[top(ks,(0,.045,.13),.105,(.95,1.,1.05)),top(ks,(0,.085,.0),.085,(1.,.7,1.7)),top(ks,(0,.10,-.12),.07,(1.05,.6,1.6))]
    elif tip=="sapka":p+=[sil(ks,(0,.0,.16),.155,.014),sil(ks,(0,.012,.20),.10,.085)]
    elif tip=="astronot":p+=[top(ks,(0,.03,.145),.10,(.9,1.,.95)),boru([(0,.205*math.cos(q*pi/14),.10+.205*math.sin(q*pi/14)) for q in range(28)],.013,ks,True),sil(ks,(0,.0,-.085),.16,.05)]
    else:p+=[top(ks,(0,.032,.142),.108,(.88,1.,.95))]
    h=birles(p,.006,ks,3);vz=h;kx.rotation_euler=(math.radians(4),0,0)
'''+f[b:]
f=f.replace("duz('kask',(14,14,16),.18)","duz('sac',(9,9,10),.95)").replace("for o in g+[kx,ca,se]:o.parent=ob0","bpy.data.objects.remove(se,do_unlink=True)\n    if tip=='astronot':ca.scale=(.8,.55,1.1);ca.location=(0,.25,1.22);g.append(ca)\n    else:bpy.data.objects.remove(ca,do_unlink=True)\n    for o in g+[kx]:o.parent=ob0")
exec(f)
dunya((16,24,44),.35)
def sv(k):
    z=k.xyz();c=k.mix(k.rg(k.noise(.9,7),.35,.7),lin(120,112,98),lin(88,80,70));ak=k.noise(1.,6,k.n('ShaderNodeVectorMath',{0:k.pos(),1:(5,5,.35)},operation='MULTIPLY').outputs[0]);c=k.mix(k.m('MULTIPLY',k.rg(ak,.48,.72),.7),c,lin(54,48,42),'MULTIPLY');return bsdf(k,c,.8,0.,k.noise(40,5),.35,.01)
dv=mat('siva',sv);bey=duz('dog',(170,166,156),.45);dem=duz('demir',(26,26,28),.5,.4);cam=mat('cam',lambda k:bsdf(k,lin(10,13,18),.06,0.,k.noise(2,2),.03,.02))
per=mat('perde',lambda k:k.n('ShaderNodeMixShader',{0:.80,1:k.n('ShaderNodeBsdfDiffuse',{0:(*lin(235,205,150),1)}).outputs[0],2:k.n('ShaderNodeBsdfTranslucent',{0:(*lin(250,214,150),1)}).outputs[0]}).outputs[0])
tl=mat('tul',lambda k:k.n('ShaderNodeMixShader',{0:.55,1:k.n('ShaderNodeBsdfTransparent').outputs[0],2:k.n('ShaderNodeBsdfTranslucent',{0:(*lin(250,220,170),1)}).outputs[0]}).outputs[0])
KT,PW,PH=3.,1.7,1.45;XS=[3.9*i for i in range(-4,5)]
YAN={(-3.9,0):58,(3.9,0):66,(0.,1):46,(-7.8,-1):50,(7.8,1):40,(3.9,-1):30}  # yanan pencereler
BOS=(0.,0)  # yazinin durdugu duvar
SAHNE={(-3.9,0),(3.9,0),(0.,1)}  # icinde biri gorunen pencereler
g=None
for r in range(-2,3):
    zc=r*KT;z0=zc-1.65
    e=[-18]+[v for x in XS for v in(x-PW/2,x+PW/2)]+[18]
    for i in range(0,len(e),2):kutu((e[i]+e[i+1])/2,.15,z0+KT/2,e[i+1]-e[i],.3,KT,dv,0)
    kutu(0,-.03,z0+.06,36,.1,.09,dv,.01)
    for x in XS:
        x=round(x,2)
        if (x,r)==BOS:kutu(x,.15,z0+KT/2,PW,.3,KT,dv,0);continue
        kutu(x,.15,(z0+zc-PH/2)/2,PW,.3,zc-PH/2-z0,dv,0);kutu(x,.15,(z0+KT+zc+PH/2)/2,PW,.3,z0+KT-zc-PH/2,dv,0)
        kutu(x,-.02,zc-PH/2-.03,PW+.2,.42,.06,bey,.01)
        for dx in(-PW/2+.035,0,PW/2-.035):kutu(x+dx,.14,zc,.06,.07,PH,bey,.008)
        for dz in(-PH/2+.035,PH/2-.035):kutu(x,.14,zc+dz,PW,.07,.06,bey,.008)
        w=YAN.get((x,r))
        if w:
            od=duz('od',(190,160,118),.9)
            kutu(x,1.9,zc-.1,4,.06,2.9,od,0);kutu(x,1.1,z0+2.95,4,1.7,.05,od,0);kutu(x,1.1,z0+.05,4,1.7,.05,od,0)
            for q in(-1.95,1.95):kutu(x+q,1.1,zc,.05,1.7,2.9,od,0)
            if HAL!='sonuk':lamba('AREA',(x+.1,1.8,zc+.25),w,(255,176,90),.16,(math.radians(-90),0,0))
            a=random.uniform(-.25,.1) if (x,r) not in SAHNE else -.62
            for i0,i1 in((-.86,a),(random.uniform(.12,.4) if (x,r) not in SAHNE else .62,.86)):
                v=[];f=[];nn=90;fa=random.random()*6
                for j in range(nn+1):
                    u=j/nn;px=x+i0+(i1-i0)*u;py=.30+.03*math.sin(u*44*(i1-i0)/.68+fa)+.012*math.sin(u*97+fa)
                    v+=[(px,py,zc-PH/2-.1),(px,py,zc+PH/2+.1)]
                    if j:q=2*j;f.append((q-2,q,q+1,q-1))
                me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);me.shade_smooth();ob(me,'p',per)
            if (x,r) not in SAHNE:kutu(x,.36,zc,PW,.004,PH+.2,tl,0)
            sy=duz('golge',(9,9,10),.8)
            if (x,r) in SAHNE:kutu(x,1.84,zc-.1,3.9,.02,2.8,mat('fon',lambda k:k.n('ShaderNodeEmission',{0:(*lin(255,176,96),1),1:k.rg(k.noise(.6,2),.3,.7,1.5,2.3)}).outputs[0]),0)
            B=lambda o:setattr(o,'scale',(1.14,)*3)
            if (x,r)==(3.9,0):B(insan(x-.31,.75,zc-1.58,sy,math.radians(86),'astronot'))
            if (x,r)==(-3.9,0):B(insan(x-.27,.75,zc-1.50,sy,math.radians(90),'erkek'));B(insan(x+.25,.75,zc-1.60,sy,math.radians(-90),'kadin'))
            if (x,r)==(0.,1):B(insan(x+.36,.75,zc-1.56,sy,math.radians(-80),'sapka'))
        else:
            kutu(x,.19,zc,PW,.01,PH,cam,0)
            if random.random()<.6:h=random.choice((.3,.42,.7));kutu(x,.17,zc+PH*(.5-h/2),PW-.1,.03,PH*h,duz('panjur',(120,116,106),.6),.004)
        if random.random()<.25 and x not in(0.,3.9,-3.9):kutu(x+1.4,-.2,zc-.55,.8,.34,.56,duz('klima',(170,170,164),.5),.03);sil(dem,(x+1.3,-.38,zc-.55),.21,.02,(pi/2,0,0))
# yandan siyiran sokak lambasi: siva dokusunu cikarir
lamba('SPOT',(-13,-2.6,-6.5),2600,(255,160,80),.2,(math.radians(105),0,math.radians(-68)),spot_size=1.9,spot_blend=1.)
lamba('AREA',(10,-14,12),330,(110,140,220),5,(math.radians(50),0,math.radians(36)))
kam((0,-22,0),(0,0,0),88);S.view_settings.exposure=.45
an=lambda t:None
if env('BAK'):
    bpy.context.view_layer.update()
    for o in S.objects:
        p=o.matrix_world.translation
        if o.type=='MESH' and abs(p.x)<1 and abs(p.z)<.9 and p.y<.4 and max(o.dimensions)<1:print('ORTA',o.name,tuple(p),tuple(o.dimensions),o.parent)
exec('# ===='+open(K).read().split('# ================= cizim')[1])
