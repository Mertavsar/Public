import sys,time;A='/tmp/claude-0/s/864549638012/scratchpad/ad/AnimatedDrawings';M='/tmp/claude-0/s/864549638012/scratchpad/mar/'
sys.path[:0]=[A,A+'/examples']
import json,cv2,numpy as np,requests
from mmdet.apis import init_detector,inference_detector
from mmpose.apis import init_pose_model,inference_top_down_pose_model
import image_to_annotations as I
D=init_detector(M+'detector/config.py',M+'detector/latest.pth','cpu');P=init_pose_model(M+'pose_estimator/config.py',M+'pose_estimator/best_AP_epoch_72.pth','cpu')
class R: status_code=200
def post(u,files,verify):
    im=cv2.imdecode(np.frombuffer(files['data'],np.uint8),1);r=R()
    if 'detector' in u:
        o=inference_detector(D,im);o=o[0] if isinstance(o,tuple) else o
        x=[{'class_name':D.CLASSES[i],'bbox':b[:-1].tolist(),'score':float(b[-1])} for i,c in enumerate(o) for b in c if b[-1]>=.5];print(x)
    else: x=[{'keypoints':p['keypoints'].tolist()} for p in inference_top_down_pose_model(P,im,person_results=None)[0]]
    r.content=json.dumps(x);return r
I.requests.post=post
for a in sys.argv[1:]:
    i,o=a.split('=');t=time.time();I.image_to_annotations(i,o);print(o,round(time.time()-t,1),'sn')
