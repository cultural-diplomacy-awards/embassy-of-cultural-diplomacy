import numpy as np,cv2,sys
from PIL import Image
def cut(path,box,plinth,fg=[],bg=[],it=8,up=1,fp=[],bp=[]):
    """box: x0 y0 x1 y1 статуї; plinth: (cx,cy,rx,ry) верх плити; fg/bg: підказки-лінії"""
    a=cv2.imread(path)
    if up>1 and __import__('os').path.exists('/tmp/w/up.png'): a=cv2.imread('/tmp/w/up.png')
    elif up>1:
        a=cv2.resize(cv2.fastNlMeansDenoisingColored(a,None,2,2,5,15),None,fx=up,fy=up,interpolation=cv2.INTER_LANCZOS4);b0=cv2.GaussianBlur(a,(0,0),2.2);a=cv2.addWeighted(a,1.9,b0,-.9,0);cv2.imwrite('/tmp/w/up.png',a)
    H,W=a.shape[:2];x0,y0,x1,y1=box
    m=np.full((H,W),cv2.GC_BGD,'u1');m[y0:y1,x0:x1]=cv2.GC_PR_BGD
    for p,w in fg: cv2.polylines(m,[np.int32(p)],False,cv2.GC_FGD,w)
    for p,w in bg: cv2.polylines(m,[np.int32(p)],False,cv2.GC_BGD,w)
    hull=np.zeros((H,W),'u1');cv2.fillConvexPoly(hull,cv2.convexHull(np.int32(np.concatenate([np.array(p) for p,_ in fg]))),1);m[(m==cv2.GC_PR_BGD)&(hull>0)]=cv2.GC_PR_FGD
    for p in fp: cv2.fillPoly(m,[np.int32(p)],cv2.GC_FGD)
    for p in bp: cv2.fillPoly(m,[np.int32(p)],cv2.GC_BGD)
    hint=(m==cv2.GC_BGD).astype('u1')
    lab=cv2.cvtColor(a,cv2.COLOR_BGR2LAB);lab[...,1:]=np.clip((lab[...,1:].astype('f4')-128)*4+128,0,255);b=np.zeros((1,65));f=np.zeros((1,65));cv2.grabCut(lab,m,None,b,f,it,cv2.GC_INIT_WITH_MASK)
    k=((m==1)|(m==3)).astype('u1');n,lb,st,_=cv2.connectedComponentsWithStats(k);k=(lb==1+np.argmax(st[1:,4])).astype('u1');k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((3,3)));k=cv2.medianBlur(k,5)
    n,lb,st,_=cv2.connectedComponentsWithStats(1-k)
    for i in range(1,n): # дірки всередині статуї, крім навмисних просвітів
        if not (hint[lb==i].any()): k[lb==i]=1
    return a,k
if __name__=='__main__0':
    a,k=cut('/mnt/user-data/uploads/b7249097-image.jpg',(545,55,805,712),None,
      fg=[([(668,80),(668,170),(660,230),(690,330),(665,420),(690,520),(660,600),(680,650)],36),([(585,285),(650,268)],16),([(765,320),(755,420),(760,520)],14),([(590,684),(764,684)],24),([(610,380),(612,470),(625,560)],16),([(770,235),(735,280)],12),([(630,110),(632,165)],6),([(600,200),(600,240)],10),([(620,640),(740,640)],20)],
      bg=[([(550,60),(600,60),(600,150),(560,180),(550,240)],8),([(720,60),(740,150),(800,190)],8),([(800,300),(800,650)],6),([(550,320),(560,500),(570,640)],8)])
    g=a.copy();g[k==0]=(90,40,160);cv2.imwrite('cal_cut.png',g[50:720,530:820]);cv2.imwrite('cal_k.png',k*255)
