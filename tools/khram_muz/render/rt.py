import ctypes,numpy as np,cv2
from PIL import Image
L_=ctypes.CDLL(__import__('os').environ.get('PT','/tmp/w/r/pt.so')); F=np.ctypeslib.ndpointer('f4',flags='C'); I=np.ctypeslib.ndpointer('i4',flags='C')
L_.scene.argtypes=[ctypes.c_int,F,F,I,F,ctypes.c_int,ctypes.c_int]; L_.render.argtypes=[ctypes.c_int]*4+[F,F,ctypes.c_int,F,F,F,F]
T=np.asarray(Image.open('/home/claude/embassy-of-cultural-diplomacy/akademiia/stina.webp').convert('RGB')).astype('f4')/255; T=np.ascontiguousarray(T**2.2)
class S:
    def __init__(s): s.p=[];s.n=[];s.m=[]
    def tri(s,p,n,m):
        s.p.append(np.asarray(p,'f4').reshape(-1,9)); s.n.append(np.asarray(n,'f4').reshape(-1,9)); s.m.append(np.full(len(s.p[-1]),m,'i4') if np.isscalar(m) else np.asarray(m,'i4'))
    def mesh(s,v,f,m,n=None,flat=False):
        v=np.asarray(v,float); f=np.asarray(f); a=v[f]; g=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0])
        if flat: N=np.repeat(g[:,None],3,1)
        else:
            if n is None:
                n=np.zeros_like(v); [np.add.at(n,f[:,k],g) for k in range(3)]
            N=n[f]
        N=N/(np.linalg.norm(N,axis=-1,keepdims=True)+1e-12); s.tri(a,N,m)
    def grid(s,V,m,flat=False,cu=False,cv=False):
        """V: (a,b,3) — поверхня; cu, cv — замкнена"""
        a,b,_=V.shape; v=V.reshape(-1,3); A=np.arange(a if cu else a-1); B=np.arange(b if cv else b-1); i,j=np.meshgrid(A,B,indexing='ij'); q=lambda i,j:(i%a)*b+(j%b)
        f=np.concatenate([np.stack([q(i,j),q(i+1,j),q(i+1,j+1)],-1).reshape(-1,3),np.stack([q(i,j),q(i+1,j+1),q(i,j+1)],-1).reshape(-1,3)])
        s.mesh(v,f,m,flat=flat)
    def lathe(s,pr,m,X=None,seg=96,flute=None,flat=False):
        """pr: [(r,y)]"""
        pr=np.asarray(pr,float); t=np.linspace(0,2*np.pi,seg,endpoint=False); r=pr[:,0][:,None]*np.ones(seg)
        if flute is not None: r=r*flute(t[None],pr[:,1][:,None])
        V=np.stack([r*np.cos(t),np.repeat(pr[:,1][:,None],seg,1),r*np.sin(t)],-1); s.grid(tr(V,X),m,cv=True,flat=flat)
    def tube(s,pts,r,m,seg=10,X=None,caps=True):
        P=np.asarray(pts,float); r=np.broadcast_to(np.asarray(r,float),(len(P),)).copy()
        if caps: P=np.concatenate([P[:1],P,P[-1:]]); r=np.concatenate([[1e-5],r,[1e-5]])
        d=np.gradient(P if not caps else np.concatenate([P[1:2]-(P[2:3]-P[1:2])*1e-3,P[1:-1],P[-2:-1]+(P[-2:-1]-P[-3:-2])*1e-3]),axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-12
        u=np.cross(d[0],[0,1,0] if abs(d[0][1])<.9 else [1,0,0]); u/=np.linalg.norm(u); U=[]
        for q in d: u=u-q*(u@q); u/=np.linalg.norm(u); U.append(u)
        U=np.array(U); W=np.cross(d,U); t=np.linspace(0,2*np.pi,seg,endpoint=False)
        s.grid(tr(P[:,None]+r[:,None,None]*(U[:,None]*np.cos(t)[None,:,None]+W[:,None]*np.sin(t)[None,:,None]),X),m,cv=True)
    def box(s,c,h,m,X=None):
        c=np.array(c,float);h=np.array(h,float); v=np.array([[a,b,d] for a in(-1,1) for b in(-1,1) for d in(-1,1)])*h+c
        f=[[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]]; s.mesh(tr(v,X),f,m,flat=True)
    def sphere(s,c,r,m,X=None,seg=40,fn=None):
        t=np.linspace(0,np.pi,seg); p=np.linspace(0,2*np.pi,seg*2,endpoint=False); d=np.stack([np.sin(t)[:,None]*np.cos(p),np.cos(t)[:,None]*np.ones(len(p)),np.sin(t)[:,None]*np.sin(p)],-1); R=np.asarray(r,float) if fn is None else r*fn(d)[...,None]
        s.grid(tr(d*R+np.array(c),X),m,cv=True)
def rot(a=0,b=0,c=0):
    sa,ca,sb,cb,sc,cc=np.sin(a),np.cos(a),np.sin(b),np.cos(b),np.sin(c),np.cos(c); return np.array([[cb*cc+sb*sa*sc,-cb*sc+sb*sa*cc,sb*ca],[ca*sc,ca*cc,-sa],[-sb*cc+cb*sa*sc,sb*sc+cb*sa*cc,cb*ca]])
def tr(v,X):
    if X is None: return v
    R,t=X; return np.einsum('ij,...j->...i',np.asarray(R),v)+np.asarray(t)
def render(s,W,H,spp,eye,look,fov,lights,sky=(0,0,0),mb=5,shift=(0,0)):
    p=np.ascontiguousarray(np.concatenate(s.p)); n=np.ascontiguousarray(np.concatenate(s.n)); m=np.ascontiguousarray(np.concatenate(s.m))
    L_.scene(len(p),p,n,m,T,T.shape[1],T.shape[0]); eye=np.array(eye,float); f=np.array(look,float)-eye; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); k=np.tan(np.radians(fov)/2)
    f=f+r*k*W/H*shift[0]+u*k*shift[1]
    cam=np.concatenate([eye,r*k*W/H,u*k,f]).astype('f4'); li=np.asarray(lights,'f4').reshape(-1,8); li=np.ascontiguousarray(li); a=np.zeros((H,W,4),'f4'); b=np.zeros((H,W,3),'f4'); g=np.zeros((H,W,4),'f4')
    L_.render(W,H,spp,mb,cam,li,len(li),np.array(sky,'f4'),a,b,g); s.keep=(p,n,m); return a,b,g
def den(c,g,it=3,sl=.35):
    """à-trous за нормалями, глибиною й яскравістю"""
    x=np.log1p(c[...,:3]*4); N=g[...,:3]; Z=g[...,3]
    K=[1/16,1/4,3/8,1/4,1/16]
    for i in range(it):
        st=2**i; o=np.zeros_like(x); w=np.zeros(x.shape[:2],'f4'); lum=cv2.GaussianBlur(x.mean(-1),(0,0),1.2)
        for a in range(-2,3):
            for b in range(-2,3):
                q=lambda A:np.roll(A,(a*st,b*st),(0,1)); k=K[a+2]*K[b+2]*np.maximum(0,(N*q(N)).sum(-1))**60*np.exp(-np.abs(Z-q(Z))/(.012*st))*np.exp(-np.abs(lum-q(lum))/(sl/(i+1)))+(1e-6 if a==b==0 else 0)
                o+=q(x)*k[...,None]; w+=k
        x=o/w[...,None]
    return np.expm1(x)/4
def tone(c,ex=1.):
    x=np.maximum(c*ex,0); y=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14); return (np.clip(y,0,1)**(1/2.2)*255+.5).astype('u1')
