import sys
P='/tmp/claude-0/s/446779828826/scratchpad/duz/duz.py';s=open(P).read()
tarz,out,W,H,lim=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],sys.argv[5]
s=s.replace('resolution_x=540; R_.resolution_y=960',f'resolution_x={W}; R_.resolution_y={H}').replace('time_limit=38',f'time_limit={lim}').replace('R_.filepath=OUT',f'R_.filepath={out!r}')
if tarz=='tel':
    s=s.replace('bpy.ops.render.render(write_still=True)','''
m=bpy.data.materials.new('kil');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.9
w_=N.new('ShaderNodeWireframe');w_.use_pixel_size=True;w_.inputs[0].default_value=1.1
x_=N.new('ShaderNodeMix');x_.data_type='RGBA';x_.inputs[6].default_value=(.045,.047,.055,1);x_.inputs[7].default_value=(.75,.77,.82,1);L.new(w_.outputs[0],x_.inputs[0]);L.new(x_.outputs[2],b.inputs['Base Color'])
S.view_layers[0].material_override=m;bg.inputs[0].default_value=(.02,.02,.024,1)
for k in list(bg.inputs[0].links): w.node_tree.links.remove(k)
bg.inputs[1].default_value=1
bpy.ops.render.render(write_still=True)''')
exec(compile(s,P,'exec'),{'__name__':'__main__','__file__':P})
