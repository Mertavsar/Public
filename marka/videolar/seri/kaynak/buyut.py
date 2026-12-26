import sys;sys.path.insert(0,'/tmp/claude-0/s/446779828826/scratchpad/net/pk')
import ncnn,cv2,numpy as np,time
M='/tmp/claude-0/s/446779828826/scratchpad/net/m/models/realesrgan-x4plus'
def up(im,T=128,P=10):
    n=ncnn.Net();n.opt.use_vulkan_compute=False;n.opt.num_threads=2;n.opt.use_fp16_packed=False;n.opt.use_fp16_storage=False;n.opt.use_fp16_arithmetic=False;n.opt.use_bf16_storage=False;n.load_param(M+'.param');n.load_model(M+'.bin')
    h,w=im.shape[:2];o=np.zeros((h*4,w*4,3),np.float32);x=cv2.copyMakeBorder(im,P,P,P,P,cv2.BORDER_REFLECT)[:,:,::-1].astype(np.float32)/255
    for y in range(0,h,T):
        for z in range(0,w,T):
            b=min(T,h-y);c=min(T,w-z);t=x[y:y+b+2*P,z:z+c+2*P];e=n.create_extractor();e.input('data',ncnn.Mat(np.ascontiguousarray(t.transpose(2,0,1))).clone());_,r=e.extract('output');r=np.array(r).transpose(1,2,0)
            o[y*4:(y+b)*4,z*4:(z+c)*4]=r[P*4:(P+b)*4,P*4:(P+c)*4]
    return (o.clip(0,1)*255)[:,:,::-1].astype('uint8')
im=cv2.imread(sys.argv[1]);W=int(sys.argv[3]);s=cv2.resize(im,(W,round(im.shape[0]*W/im.shape[1])),interpolation=cv2.INTER_AREA);cv2.imwrite(sys.argv[2]+'-kucuk.png',s);t=time.time();cv2.imwrite(sys.argv[2]+'-buyuk.jpg',up(s),[1,95]);print(s.shape,time.time()-t)
