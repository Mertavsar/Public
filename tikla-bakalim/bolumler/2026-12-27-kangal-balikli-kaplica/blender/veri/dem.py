import numpy as np, math, sys; from PIL import Image
D=sys.argv[1]; la,lo=39.31145668,37.47110367
def mos(z,R):
    n=2**z; fx=(lo+180)/360*n; fy=(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n; X,Y=int(fx),int(fy); M=np.vstack([np.hstack([(lambda a:a[...,0]*256.+a[...,1]+a[...,2]/256-32768)(np.asarray(Image.open(f'e_{z}_{x}_{y}.png').convert('RGB'),np.float32)) for x in range(X-3,X+4)]) for y in range(Y-3,Y+4)]); return M,(fx-X+3)*256,(fy-Y+3)*256,40075016.7*math.cos(math.radians(la))/n/256
for z in (14,9): M,px,py,m=mos(z,3); np.savez(f'{D}/tex/dem{z}.npz',H=M.astype(np.float32),px=px,py=py,m=m); print(z,M.shape,m,'merkez',M[int(py),int(px)],M.min(),M.max())
M,px,py,m=mos(14,3); r=int(900/m); a=M[int(py)-r:int(py)+r,int(px)-r:int(px)+r]; gy,gx=np.gradient(a,m); s=np.clip(.6+.5*(gx-gy),0,1); print('yerel',a.min(),a.max()); Image.fromarray((s*255).astype(np.uint8)).resize((900,900)).save('dem.png')
