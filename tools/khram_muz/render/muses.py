import sys;sys.path.insert(0,'/tmp/w/r')
from ppl import *;from rt import *;import time,os
GOLD,BR,MB,WALL,STONE,WOOD=2,3,0,1,6,7
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def niche(s,mirror=False):
    R=.66;sp=1.74;n=64
    # передня стіна з аркою
    th=np.linspace(0,np.pi,n+1); arc=np.stack([R*np.cos(th),sp+R*np.sin(th)],1); inner=np.concatenate([[[R,0.]],arc,[[-R,0.]]])
    ang=lambda p:p
    X0,X1,Y0,Y1=-3,3,-3,5
    def out(p):
        x,y=p; 
        if y<=sp: return [X1 if x>0 else X0,y]
        d=np.array([x,y-sp]); d/=np.abs(d).max(); return [np.clip(d[0]*3.26,X0,X1),sp+d[1]*3.26]
    o=np.array([out(p) for p in inner]); s.grid(np.stack([np.c_[inner,np.zeros(len(inner))],np.c_[o,np.zeros(len(o))]]),WALL,flat=True)
    s.box((0,-1.5,-.5),(3,1.5,.5),WALL)
    # ниша: півциліндр і мушля
    a=np.linspace(0,np.pi,97); y=np.linspace(0,sp,30); D=.62
    s.grid(np.stack([np.repeat((R*np.cos(a))[None],30,0),np.repeat(y[:,None],97,1),np.repeat((-D*np.sin(a))[None],30,0)],-1),WALL)
    a=np.linspace(0,np.pi,241); e=np.linspace(0,np.pi/2,60); rib=1-.055*np.abs(np.cos(a*6.5))**1.5*np.ones((60,1)); f=sm(.12,.35,e)[:,None]; rib=rib*f+(1-f); fr=sm(0,.12,np.minimum(a,np.pi-a))[None]; rib=rib*fr+(1-fr)
    s.grid(np.stack([rib*R*np.cos(e)[:,None]*np.cos(a),sp+rib*R*np.sin(e)[:,None],-rib*D*np.cos(e)[:,None]*np.sin(a)],-1),STONE)
    # архівольт і пілястри
    prof=[(0,0),(0,.05),(.03,.075),(.05,.055),(.10,.055),(.12,.09),(.16,.09),(.17,0)]
    pth=np.concatenate([np.stack([np.full(8,R),np.linspace(.0,sp,8)],1),arc[1:],np.stack([np.full(7,-R),np.linspace(sp,0,8)[1:]],1)]); nr=np.concatenate([np.tile([1.,0],(8,1)),np.stack([np.cos(th),np.sin(th)],1)[1:],np.tile([-1.,0],(7,1))])
    for (r0,z0),(r1,z1) in zip(prof[:-1],prof[1:]): s.grid(np.stack([np.c_[pth+nr*r0,np.full(len(pth),z0)],np.c_[pth+nr*r1,np.full(len(pth),z1)]]),STONE)
    # наріжний камінь
    v=np.array([[-.07,sp+R-.03,0],[.07,sp+R-.03,0],[.11,sp+R+.27,0],[-.11,sp+R+.27,0]]);w=v+[0,0,.15];w[2:]+=[0,0,.03]
    V=np.concatenate([v,w]);s.mesh(V,[[4,5,6],[4,6,7],[0,1,5],[0,5,4],[1,2,6],[1,6,5],[2,3,7],[2,7,6],[3,0,4],[3,4,7]],STONE,flat=True)
    # полиця-карниз під нішею
    for y,h,z in((-.035,.035,.20),(-.10,.035,.15),(-.17,.04,.10)): s.box((0,y,0),(3,h,z),STONE)
    # постамент
    for y,h,r in((.03,.03,.40),(.075,.02,.37),(.16,.07,.335),(.245,.02,.37),(.28,.02,.40)): s.lathe([(1e-4,y+h),(r-.012,y+h),(r,y+h-.012),(r,y-h+.01),(r-.01,y-h)],STONE,([[1,0,0],[0,1,0],[0,0,.86]],(0,0,-.17)),seg=72)
    # бронзові світильники обабіч
    for q in(-1,1):
        X=(np.eye(3),(q*.90,1.36,.30))
        s.lathe([(1e-4,-.16),(.02,-.155),(.028,-.13),(.018,-.11),(.03,-.085),(.075,-.06),(.12,-.025),(.138,.015),(.142,.028),(.13,.03),(.115,.012),(.07,-.012),(1e-4,-.018)],BR,X,seg=56)
        t=np.linspace(0,1,24); s.tube(np.stack([np.full(24,q*.90),1.10+.13*t+.05*np.sin(t*np.pi),.02+.28*sm(0,1,t)],1),.017,BR,seg=12)
        s.sphere((q*.90,1.10,.0),(.055,.085,.03),BR); s.lathe([(1e-4,-.012),(.10,-.012),(.10,.012),(1e-4,.012)],5,X,seg=30)
def strands(s,p,X,step=2):
    for kd,w,a in p['hair']:
        if kd: continue
        n,K,_=a.shape;b=a[::step] if n>500 else a; v=b.reshape(-1,3); bi=np.zeros((len(v),4),int);bi[:,0]=4;bw=np.zeros((len(v),4));bw[:,0]=1
        q=skin(p,X,v,bi,bw).reshape(b.shape)
        for h in q: s.tube(p['post'](h),np.linspace(.0034,.0022,K),0,seg=5,caps=False)
def muse(s,k,R={},root=(0,0,0),mir=False,keep=False,wreath=True,hair=True,sx=.94):
    p=load(k);BB={B[a]:b for a,b in R.items()};X=pal(p,BB,root);v=skin(p,X,p['pos'],p['bi'],p['bw']);n=skin(p,np.concatenate([X[:,:,:3],np.zeros((25,3,1))],2),p['nr'],p['bi'],p['bw'])
    g=-1 if mir else 1
    def post(a): a=np.array(a,float);a=a*[g*sx,1,1]; return a*1.09+[0,.30,-.17]
    p['post']=post;P_=p['pos'];mt=p['mt'];f=p['ix'];fm=mt[f[:,0]]; fy=P_[f[:,0]][:,1]
    prop=((fm==5)&(fy>.5))|(fm==8)|(fm==9)
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as CC
    nv=len(P_);_,uq=np.unique(P_.round(5),axis=0,return_inverse=True);uq=uq.ravel();e=uq[f];_,lb=CC(coo_matrix((np.ones(2*len(f)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,2]])),shape=(nv,nv)),False);cp=lb[e[:,0]]
    for c_ in np.unique(cp[fm==1]):
        q=P_[f[cp==c_]].reshape(-1,3).mean(0)
        if (q[2]>.2 or abs(q[0])>.28) and q[1]<1.68 and (cp==c_).sum()<3000: prop|=cp==c_
    crown=(fm==1)&(fy>1.5)
    M=np.zeros(len(f),int);M[prop]=GOLD;M[crown]=GOLD;ok=np.ones(len(f),bool)
    if not keep: ok&=~prop
    if not wreath: ok&=~crown
    s.mesh(post(v),f[ok],M[ok],n=n*[g/sx,1,1])
    if hair: strands(s,p,X)
    def at(b,q): # точка тіла в позі -> світ
        return post((X[B[b]][:,:3]@np.array(q)+X[B[b]][:,3])[None])[0]
    def fr(b): 
        Q=X[B[b]][:,:3]; D=np.diag([g,1,1]); return D@Q@D
    return at,fr,post,X,p
def drape(s,post,a0=-20,a1=200,top=1.40,bot=.035,r0=.17,r1=.36,seed=0,fold=15):
    """плащ за спиною: падає складками від плечей"""
    a=np.radians(np.linspace(a0,a1,260));t=np.linspace(0,1,90)[:,None];rx=r0+.045+(r1-r0)*t**.75;rz=.10+.16*t**.8
    fo=(.012+.030*t)*np.sin(a*fold+1.2*np.sin(a*3+seed)+t*1.3)+(.006+.012*t)*np.sin(a*fold*2.3+seed*2+t*2)
    y=top-(top-bot)*t+.05*np.cos((a-np.pi/2)*1.0)*(1-t)-.03*np.sin(a*fold*.5)*t
    s.grid(post(np.stack([(rx+fo)*np.cos(a),y*np.ones_like(a),-.0-(rz+fo)*np.sin(a)],-1)),MB)
def mask(s,X,trag):
    """театральна маска з отворами очей і вуст"""
    n=170;u=np.linspace(-1,1,n);x,y=np.meshgrid(u,u);
    w=.76+.16*sm(-1,.3,y);r=np.sqrt((x/w)**2+(y/1.0)**2);z=.62*np.sqrt(np.clip(1-r**2,0,1))
    z+=.24*np.exp(-(x/.12)**2)*np.exp(-((y+.02)/.26)**2)                                     # ніс
    e=1 if trag else -1
    br=np.exp(-((y-(.42-(np.abs(x)-.32)*.55 if trag else .50-(np.abs(x)-.34)**2*2.6))/.075)**2)*np.exp(-((np.abs(x)-.32)/.24)**4);z+=.13*br    # брови
    z+=(.05 if trag else .16)*np.exp(-((np.abs(x)-.42)/.16)**2-((y+.12)/.17)**2)               # щоки
    ex=(np.abs(x)-.32);ey=y-(.19-(ex*.32 if trag else -.05+ex**2*3));eye=(ex/.17)**2+(ey/.09)**2
    mc=-.50+(-1 if trag else 1)*(x**2*1.15-.09);hw=(.17 if trag else .155)*np.sqrt(np.clip(1-(x/.42)**2,0,1));mo=np.where(np.abs(x)<.42,np.abs(y-mc)/(hw+1e-3),9)
    z+=.07*np.exp(-((np.clip(mo,0,9)-1.25)/.22)**2)+.05*np.exp(-((np.sqrt(eye)-1.2)/.15)**2)
    z+=.20*sm(.78,.95,r)*(y>.25)*(.75+.25*np.cos(np.arctan2(x,y)*22))                          # завитки волосся
    ok=(r<1)&(eye>1)&(mo>1);V=np.stack([x*.98,y,z],-1).reshape(-1,3)*.135
    i,j=np.nonzero(ok[:-1,:-1]&ok[1:,:-1]&ok[:-1,1:]&ok[1:,1:]);q=lambda a,b:a*n+b
    f=np.concatenate([np.stack([q(i,j),q(i,j+1),q(i+1,j+1)],1),np.stack([q(i,j),q(i+1,j+1),q(i+1,j)],1)]);s.mesh(tr(V,X),f,8)
    t=np.linspace(0,2*np.pi,60);s.tube(tr(np.stack([.76*np.sin(t)*.135*1.02*(1+.16*np.cos(t)*.6),np.cos(t)*.135,0*t],1),X),.006,8,seg=8,caps=False)
def star(s,c,r,X=None,m=GOLD):
    a=np.arange(10)*np.pi/5+np.pi/2;q=np.where(np.arange(10)%2,.42,1)*r;V=np.concatenate([[[0,0,r*.3]],np.stack([np.cos(a)*q,np.sin(a)*q,0*a],1),[[0,0,-r*.3]]])+c
    s.mesh(tr(V,X),[[0,1+i,1+(i+1)%10] for i in range(10)]+[[11,1+(i+1)%10,1+i] for i in range(10)],m,flat=True)
def look(yaw,pit=0,tilt=0): return dict(nec=(pit*.4,yaw*.4,tilt*.4),hea=(pit*.6,yaw*.6,tilt*.6))
def contra(q,**k): # легкий рух стегна, як у класичній пластиці
    d=dict(pel=(0,.05*q,.035*q),spi=(0,-.03*q,-.055*q),che=(0,-.04*q,-.012*q),ulL=(0,0,-.035*q),ulR=(0,0,-.035*q));d.update(k);return d
