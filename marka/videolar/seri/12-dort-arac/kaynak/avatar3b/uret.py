import sys,os,time
sys.argv=['x','x','1'];exec(open('kur.py').read());os.makedirs('k',exist_ok=True);R=sc.render
def kare(ad,w,b=None,orn=80):
    R.use_border=bool(b)
    if b:R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=b
    poz(w);t0=time.time();cek(os.path.abspath('k/%s.png'%ad),1080,720,orn);print('KARE',ad,round(time.time()-t0,1),flush=True)
AG=(.32,.68,.20,.58);GZ=(.33,.67,.44,.68)
kare('temel',{},None,96)
if len(sys.argv)>9:pass
# derinlik
g=M('der');cd=g.n('CameraData').outputs['View Z Depth'];mr=g.n('MapRange',Value=cd);mr.inputs[1].default_value=90;mr.inputs[2].default_value=130;g.bagla(g.n('Emission',Color=mr.outputs[0]).outputs[0],g.o.inputs[0]);vl=bpy.context.view_layer;vl.material_override=g.m;cy.use_denoising=False;vt_=sc.view_settings.view_transform;lk=sc.view_settings.look;sc.view_settings.look='None';sc.view_settings.view_transform='Raw';sc.view_settings.exposure=0;R.image_settings.color_depth='16';kare('derin',{},None,8);vl.material_override=None;cy.use_denoising=True;sc.view_settings.view_transform=vt_;sc.view_settings.look=lk;sc.view_settings.exposure=.45;R.image_settings.color_depth='8'
SEK={'n':{},'g':{'mouthStretch_L':.35,'mouthStretch_R':.35,'mouthSmile_L':.16,'mouthSmile_R':.16},'y':{'mouthFunnel':.45,'mouthPucker':.42,'mouthSmile_L':-.2,'mouthSmile_R':-.2}}
for j_,a in enumerate((0,.06,.13,.21,.30)):
    for s_,w in SEK.items():
        w=dict(w,jawOpen=a);
        if a:w.update(mouthLowerDown_L=.15+a*.6,mouthLowerDown_R=.15+a*.6,mouthUpperUp_L=.12+a*.4,mouthUpperUp_R=.12+a*.4)
        kare('a%d%s'%(j_,s_),w,AG,52)
kare('mbp',{'mouthPress_L':.45,'mouthPress_R':.45,'mouthRollLower':.25,'mouthRollUpper':.2},AG,52)
for i_,v_ in enumerate((.4,.7,.95)):kare('k%d'%i_,{'eyeBlink_L':v_-.17,'eyeBlink_R':v_-.17},GZ,52)
kare('kas',{'browInnerUp_L':.5,'browInnerUp_R':.5,'browOuterUp_L':.6,'browOuterUp_R':.6,'browDown_L':-.4,'browDown_R':-.4,'eyeSquint_L':-.35,'eyeSquint_R':-.35},GZ,52)
kare('ust',{'eyeLookUp_L':.45,'eyeLookUp_R':.45,'browInnerUp_L':.2,'browInnerUp_R':.2},GZ,52)
print('BITTI',flush=True)
