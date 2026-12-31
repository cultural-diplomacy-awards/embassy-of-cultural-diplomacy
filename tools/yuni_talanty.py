"""Рубрика «Юні таланти»: полотна класиків (суспільне надбання, grandy-odesy/n*.jpg) у золотій рамі на тлі кожного журналу.
python3 tools/yuni_talanty.py  →  <журнал>/img/yuni.jpg. Прийде більше фото чи відео власника — замінити img / додати video у content.js."""
import numpy as np,cv2
R=np.random.default_rng(7); W,H=1200,2000
def up(n,x0,x1,w,y0=2,y1=343):
    a=cv2.imread(f'grandy-odesy/n{n}.jpg')[y0:y1,x0:x1]
    a=cv2.fastNlMeansDenoisingColored(a,None,2,3,5,15); h=round(w*a.shape[0]/a.shape[1])
    for k in (.5,1): 
        a=cv2.resize(a,(round(w*k),round(h*k)),interpolation=cv2.INTER_LANCZOS4); a=cv2.addWeighted(a,1.55,cv2.GaussianBlur(a,(0,0),2.2),-.55,0)
    g=cv2.GaussianBlur(R.normal(0,1,a.shape[:2]),(0,0),.8)*7   # фактура полотна
    return np.clip(a+g[...,None],0,255).astype(np.uint8)
def grad(w,h,a,b): return a+(b-a)*np.linspace(0,1,h)[:,None,None]*np.ones((1,w,1))
def bg(c0,c1):
    y,x=np.mgrid[0:H,0:W]; d=np.clip(np.hypot((x-600)/900,(y-760)/1150),0,1)[...,None]**.9
    b=np.array(c0[::-1],float)*(1-d)+np.array(c1[::-1],float)*d
    s=np.zeros((H,W),np.float32)
    for _ in range(260): cv2.circle(s,(int(R.integers(W)),int(R.integers(H))),int(R.choice([1,1,1,2])),float(R.uniform(.3,1)),-1,cv2.LINE_AA)
    return b+(s+cv2.GaussianBlur(s,(0,0),3))[...,None]*np.array([170,215,250])
def frame(b,p,top):
    h,w=p.shape[:2]; F=40; x,y=(W-w)//2,top; X,Y=x-F,y-F; fw,fh=w+2*F,h+2*F
    sh=np.zeros((H,W),np.float32); sh[Y+30:Y+fh+44,X-6:X+fw+6]=1; b=b*(1-.72*cv2.GaussianBlur(sh,(0,0),30)[...,None])
    # профіль рами: висота по відстані від краю, світло згори зліва
    yy,xx=np.mgrid[0:fh,0:fw]; e=np.stack([yy,xx,fh-1-yy,fw-1-xx]); d=e.min(0).astype(float); side=e.argmin(0)
    prof=lambda t:np.interp(t,[0,4,9,15,24,31,34,40],[0,.9,1,.55,.85,.75,.3,.1])
    sl=(prof(d+1)-prof(d-1))*5; lit=np.array([.95,.6,-.75,-.5])[side]
    v=np.clip(.56+sl*lit*.5+.10*prof(d)+.10*np.sin((xx+yy)/210),0,1)
    bead=(np.abs(d-19)<4); v=np.where(bead,np.clip(v+.28*np.sin(np.where(side%2==0,xx,yy)/3.6),0,1),v)
    ks=[0,.3,.55,.8,1]; g=np.stack([np.interp(v,ks,q) for q in ((10,38,70,150,225),(28,98,165,220,250),(52,150,218,250,255))],-1)
    b[Y:Y+fh,X:X+fw]=g; b[y:y+h,x:x+w]=p
    hi=np.clip(b-205,0,255).astype(np.float32); return b+cv2.GaussianBlur(hi,(0,0),12)*.35
for m,n,a,z,y0,y1,c0,c1 in (('rytm',2,2,342,38,343,(132,18,46),(36,3,14)),('kulturna-dyplomatiia',6,8,432,2,343,(24,60,140),(3,10,38)),('zlatotvir',3,112,452,2,312,(38,34,140),(6,6,40))):
    b=frame(bg(c0,c1),up(n,a,z,1010,y0,y1),84)
    cv2.imwrite(f'{m}/img/yuni.jpg',np.clip(b,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,87,cv2.IMWRITE_JPEG_PROGRESSIVE,1])
cv2.imwrite('zhurnal-grandy-odesy/img/yuni.jpg',up(3,2,458,1480),[cv2.IMWRITE_JPEG_QUALITY,86,cv2.IMWRITE_JPEG_PROGRESSIVE,1])
