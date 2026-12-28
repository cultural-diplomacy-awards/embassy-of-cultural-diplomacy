"""Золоті нитки для статті про Івана Марчука: власні ілюстрації, не копії картин.
python3 nyty.py tlo.png (оксамит із променями) вихідна_тека  →  svit.jpg (куля з ниток), derevo.jpg (дерево з ниток)"""
import sys,math,numpy as np,cv2
BG,OUT=sys.argv[1:3]; K=2
bg=cv2.imread(BG)[:,:,:3]; H,W=bg.shape[:2]
R=np.random.default_rng(12)
LV=np.array([-.45,-.62,.64]); LV/=np.linalg.norm(LV)
ST=[(0,(14,26,52)),(.3,(26,84,150)),(.58,(58,150,222)),(.8,(120,205,250)),(1,(215,246,255))]
def gold(v):
    v=min(1,max(0,v))
    for (a,c),(b,d) in zip(ST,ST[1:]):
        if v<=b: k=(v-a)/(b-a); return tuple(c[i]+(d[i]-c[i])*k for i in range(3))
def draw(strands,shade):
    im=cv2.resize(bg,(W*K,H*K),interpolation=cv2.INTER_CUBIC); mask=np.zeros((H*K,W*K),np.uint8); jobs=[]
    for s,(P,w,tone) in enumerate(strands):
        for i in range(2,len(P)-1): jobs.append((P[i][2],s,i))
    jobs.sort(); F=16
    pt=lambda p,dx=0,dy=0:(int((p[0]+dx)*K*F),int((p[1]+dy)*K*F))
    # м'яка тінь під золотом
    for P,w,_ in strands:
        cv2.polylines(mask,[np.array([pt(p,10,20) for p in P],np.int32)],False,150,int(w[0]*K*1.5) if len(w)<2 else int(np.mean(w)*K*1.5),cv2.LINE_AA,4)
    sh=cv2.GaussianBlur(cv2.resize(mask,(W//2,H//2),interpolation=cv2.INTER_AREA),(0,0),9)
    sh=cv2.resize(sh,(W*K,H*K)); im=cv2.multiply(im,cv2.cvtColor(255-sh,cv2.COLOR_GRAY2BGR),scale=1/255)
    for z,s,i in jobs:
        P,w,tone=strands[s]; ww=w[min(i,len(w)-1)]; a,b,c=P[i-2],P[i],P[i+1]
        cv2.line(im,pt(b),pt(c),(8,10,22),max(1,int(ww*K*1.5)),cv2.LINE_AA,4)
        d=c-a; d=d/(np.linalg.norm(d)+1e-6); lit=math.sqrt(max(0,1-float(d@LV)**2)); v=shade(b,lit)+tone
        q=np.array([pt(P[i-2]),pt(P[i-1]),pt(b),pt(c)],np.int32)
        cv2.polylines(im,[q],False,gold(v-.34),max(1,int(ww*K)),cv2.LINE_AA,4)
        for o,f,dv in((-.10,.66,0),(-.2,.30,.26)):
            cv2.polylines(im,[q+np.array([int(o*ww*K*F),int(o*ww*K*F)],np.int32)],False,gold(v+dv),max(1,int(ww*K*f)),cv2.LINE_AA,4)
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)
    g=cv2.GaussianBlur(cv2.resize(cv2.subtract(im,(110,110,110)),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),10)
    return cv2.addWeighted(im,1,cv2.resize(g,(W,H)),.55,0)
def smooth(P,n):
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=np.linspace(0,d[-1],n)
    Q=np.c_[[np.interp(t,d,P[:,k]) for k in range(P.shape[1])]].T; k=np.hanning(23); k/=k.sum()
    return np.c_[[np.convolve(np.pad(Q[:,j],11,'edge'),k,'valid') for j in range(P.shape[1])]].T
def orb():
    cx,cy,r=W/2,770,425; S=[]
    for n in range(96):
        a=R.normal(size=3); a/=np.linalg.norm(a); u=np.cross(a,[.3,.5,.8]); u/=np.linalg.norm(u); v=np.cross(a,u)
        off=R.uniform(-.45,.45); ph=R.uniform(0,6.28); m=R.integers(2,5); t=np.linspace(0,2*math.pi,300)
        q=off+.09*np.sin(m*t+ph); rr=r*(1+R.uniform(-.045,.02)+.012*np.sin(7*t+ph)); c=np.sqrt(1-q*q)
        P=np.outer(np.cos(t)*c,u)+np.outer(np.sin(t)*c,v)+np.outer(q,a); P=P*rr[:,None]
        P[:,0]+=cx; P[:,1]+=cy; S.append((P,[R.uniform(9,17)],R.uniform(-.06,.08)))
    def sh(p,lit):
        n=np.array([p[0]-cx,p[1]-cy,p[2]])/r; return .30+.30*lit+.40*max(0,float(n@LV)) if p[2]>-60 else .16
    return draw(S,sh)
def tree():
    B=[]
    def grow(p,ang,ln,dep,path):
        q=p+ln*np.array([math.cos(ang),math.sin(ang)]); path=path+[q]
        if dep==0: B.append(path); return
        for k in((-1,1) if dep<5 else (-1,0,1)):
            grow(q,ang+k*R.uniform(.30,.52)+R.uniform(-.10,.10)-.10*math.sin(ang+math.pi/2),ln*R.uniform(.74,.88),dep-1,path)
    base=np.array([W/2,1130.]); grow(base,-math.pi/2,205,5,[base]); S=[]
    # скільки ниток іде через кожен вузол
    from collections import Counter
    C=Counter(tuple(q) for b in B for q in b)
    for i,b in enumerate(B):
        ra=[]; root=np.array([W/2+(i/(len(B)-1)-.5)*760,1262+R.uniform(-22,34)-abs(i/(len(B)-1)-.5)*70])
        mid=np.array([W/2+(i/(len(B)-1)-.5)*210,1195.]); pts=[root,(root+mid)/2+[0,-12],mid]+b
        rad=[3,10,30]+[6.0*math.sqrt(C[tuple(q)]) for q in b]
        rad[-1]=0
        Q=smooth(np.c_[np.array(pts),rad],170); d=np.gradient(Q[:,:2],axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-6
        ph=R.uniform(0,6.28)+np.linspace(0,R.choice([-1,1])*R.uniform(7,11),170); e=R.uniform(.55,1)
        n=np.c_[-d[:,1],d[:,0]]; P=np.c_[Q[:,:2]+n*(Q[:,2]*e*np.cos(ph))[:,None],Q[:,2]*np.sin(ph)*e]
        w=np.interp(np.linspace(0,1,170),[0,.2,.55,1],[5,12,9,3.4]); S.append((P,w,R.uniform(-.05,.09)))
    return draw(S,lambda p,lit:.34+.32*lit+.004*max(-30,min(30,p[2]))+.10*(W/2-p[0])/W)
for n,f in(('svit',orb),('derevo',tree)): cv2.imwrite(f'{OUT}/{n}.jpg',f(),[cv2.IMWRITE_JPEG_QUALITY,87,cv2.IMWRITE_JPEG_PROGRESSIVE,1])
