import sys;sys.path.insert(0,'/tmp/w/r')
from rt import *;import json
O='/home/claude/embassy-of-cultural-diplomacy/order-nine-muses/khram/';V='/home/claude/embassy-of-cultural-diplomacy/tools/khram_muz/vohni.json'
fx=json.load(open(V));fx['hai']=[]
for k,n in(('hai','hai'),('haip','hai-m')):
    z=np.load(f'/tmp/w/r/{k}.npz');a,b,g=[z[q].astype('f4') for q in 'abg'];al=np.clip(z['al'].astype('f4'),0,1)
    # край листя: колір без темного ореолу неба
    def out(c,name,ex):
        c=c/np.maximum(al,.25)[...,None];u=tone(c,ex).astype('f4');u=np.clip(u+.4*(u-cv2.GaussianBlur(u,(0,0),1)),0,255)
        w=(al>.05).astype('f4');bl=cv2.GaussianBlur(u*w[...,None],(0,0),2)/np.maximum(cv2.GaussianBlur(w,(0,0),2),1e-3)[...,None];u=np.where(w[...,None]>0,u,bl)
        Image.fromarray(np.dstack([u,al*255]).astype('u1'),'RGBA').save(O+name,quality=72,alpha_quality=80,method=6)
    A=den(a,g,1,.15);B=den(b,g,1,.15);out(A,n+'.webp',1.35);out(A+B,n+'-s.webp',1.35)
    fx['hai'].append(json.load(open(f'/tmp/w/r/{k}.json')))
json.dump(fx,open(V,'w'))
