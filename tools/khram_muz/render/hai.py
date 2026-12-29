from muses import *;import json
from hall import proj
LEAF,BARK,GRASS=9,10,11
rng=np.random.default_rng(9)
def ground(x,z): return .10*np.sin(x*.55+1)*np.cos(z*.42)+.05*np.sin(x*1.7+z*1.1)+.16*sm(1.2,5,np.abs(x-path(z)))+.045*np.maximum(0,-z-3)
def path(z): return .85*np.sin(z*.23+.5)-.4
def quad(s,C,U,V,m):
    """багато листків: центр, пів-довжина, пів-ширина (ромбом)"""
    a,b,c,d=C-U,C+V,C+U,C-V;n=np.cross(U,V);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;nn=n+.35*V/(np.linalg.norm(V,axis=1,keepdims=True)+1e-9)
    s.tri(np.concatenate([np.stack([a,b,c],1),np.stack([a,c,d],1)]),np.concatenate([np.stack([n,nn,n],1),np.stack([n,n,n-(nn-n)],1)]),m)
def olive(s,x,z,H=3.6,seed=0,leaves=26000,sc=1.):
    r=np.random.default_rng(seed);y0=ground(x,z)-.12;base=np.array([x,y0,z]);tips=[]
    def limb(p,d,L,r0,r1,lev,tw):
        n=22 if lev==0 else 14;P=[p];q=d/np.linalg.norm(d);w=r.normal(size=3)
        for i in range(n-1):
            w=.75*w+.25*r.normal(size=3)*1.6;q=q+w*.10*(1 if lev else .8)+np.array([0,.035 if lev<2 else -.03,0]);q/=np.linalg.norm(q);P.append(P[-1]+q*L/(n-1))
        P=np.array(P);R=np.linspace(r0,r1,n)
        if lev==0: # кручений старий стовбур із ребрами
            t=np.linspace(0,2*np.pi,72,endpoint=False);k=np.linspace(0,1,60);Pi=np.stack([np.interp(k,np.linspace(0,1,n),P[:,j]) for j in range(3)],1);Ri=np.interp(k,np.linspace(0,1,n),R)*(1+1.0*np.exp(-k*9))
            a=t[None]+k[:,None]*tw;rad=Ri[:,None]*(1+.20*np.sin(a*3+1)+.12*np.sin(a*5+k[:,None]*3)+.06*np.sin(a*11)+.05*np.sin(k[:,None]*23+t[None]*2))
            s.grid(np.stack([Pi[:,0:1]+rad*np.cos(t),np.repeat(Pi[:,1:2],72,1),Pi[:,2:3]+rad*np.sin(t)],-1),BARK,cv=True)
        else: s.tube(P,R,BARK,seg=10 if lev<3 else 5,caps=False)
        return P,q
    P,q=limb(base,np.array([r.normal()*.22,1,r.normal()*.18]),H*.36,.27*sc,.17*sc,0,2.6*r.choice([-1,1]))
    a0=r.uniform(0,6.28);L1=[]
    for i in range(5):
        a=a0+i*1.257+r.normal()*.25;p,q=limb(P[-1-(i%2)*1],np.array([np.cos(a)*.95,.95+.3*r.random(),np.sin(a)*.95]),H*(.30+.07*r.random()),.125*sc,.06*sc,1,0)
        for j in range(5):
            b=a+(j-2)*.62+r.normal()*.2;k=p[int(len(p)*(.45+.13*j))-1];p2,_=limb(k,np.array([np.cos(b),.75*r.random()+.15,np.sin(b)]),H*(.19+.07*r.random()),.045*sc,.018*sc,2,0)
            for l in range(6):
                c=b+r.uniform(-1.5,1.5);k2=p2[r.integers(5,14)];p3,_=limb(k2,np.array([np.cos(c),r.uniform(-.3,.9),np.sin(c)]),H*(.10+.06*r.random()),.014*sc,.005,3,0);tips.append(p3)
    T=np.concatenate(tips);n=leaves;i=r.integers(0,len(T),n);C=T[i]+np.clip(r.normal(size=(n,3)),-1.5,1.5)*np.array([.15,.12,.15])*H/3.6
    U=r.normal(size=(n,3))+[0,-.35,0];U/=np.linalg.norm(U,axis=1,keepdims=True);V=np.cross(U,r.normal(size=(n,3)));V/=np.linalg.norm(V,axis=1,keepdims=True)
    l=r.uniform(.040,.062,n)[:,None]*(26000/leaves)**.45;quad(s,C,U*l,V*l*.21,LEAF)
def grove(por):
    s=S();LP=[]
    g=np.linspace(-1,1,260);X=np.sign(g)*np.abs(g)**1.5*30;Zz=6-np.linspace(0,1,260)**1.8*46;x,z=np.meshgrid(X,Zz);s.grid(np.stack([x,ground(x,z),z],-1),GRASS)
    # пагорби на обрії
    a=np.linspace(-60,60,200)
    for zz,h,q in((-46,4.6,0),(-60,8.5,2)): y=h*(.55+.25*np.sin(a*.09+q)+.12*np.sin(a*.23+q*2)+.03*np.sin(a*.9));s.grid(np.stack([np.stack([a,0*a-3,0*a+zz],1),np.stack([a,y,0*a+zz-3],1)]),GRASS)
    # трава
    n=230000;zg=5.2-rng.random(n)**1.6*15;xg=path(zg)+rng.choice([-1,1],n)*(.62+rng.random(n)**1.3*6.5);h=rng.uniform(.05,.17,n)*(1+.6*np.sin(xg*2.1)*np.sin(zg*1.7));b=np.stack([xg,ground(xg,zg)-.01,zg],1);d=rng.normal(size=(n,3))*.045;d[:,1]=h;t=rng.uniform(0,6.28,n);w=np.stack([np.cos(t),0*t,np.sin(t)],1)*.0065;N_=np.cross(w,d);N_/=np.linalg.norm(N_,axis=1,keepdims=True);N_=N_*.5+[0,.8,0];N_/=np.linalg.norm(N_,axis=1,keepdims=True)
    s.tri(np.stack([b-w,b+w,b+d],1),np.stack([N_]*3,1),GRASS)
    # стежка з плит
    zz=5.0;k=0
    while zz>-13:
        for q in(-1,1):
            c=np.array([path(zz)+q*.29+rng.normal()*.03,0,zz+rng.normal()*.06+q*.10]);m=11;a=np.linspace(0,2*np.pi,m,endpoint=False)+rng.random();r=rng.uniform(.20,.29,m);p=np.stack([c[0]+np.cos(a)*r*1.05,0*a,c[2]+np.sin(a)*r*.92],1);y=ground(c[0],c[2])+.045
            e=[];[e.append(c*[1,0,1]+(p-c*[1,0,1])*f+[0,y+o,0]) for f,o in((.001,0),(.93,0),(1,-.02),(1.02,-.08))];s.grid(np.array(e),STONE,cv=True)
        zz-=.55
    # оливи обабіч
    TR=[(-2.75,1.2,4.3),(3.0,.1,4.5),(-4.1,-3.6,3.9),(3.0,-4.2,3.8),(-4.2,-7.8,3.9),(3.2,-8.4,3.7),(-6.6,-1.2,4.4),(6.8,-1.8,4.4),(-6.9,-6.2,4.2),(6.6,-6.6,4.1),(-3.2,-12,3.9),(3.6,-12.8,3.9),(-8.5,-11,4.3),(8.2,-12,4.3),(-5.5,-17,4),(5.5,-17.5,4),(0.6,-20,3.8),(-12,-8,4.5),(12,-9,4.5),(-13,-16,4.5),(13,-17,4.5)]
    for i,(x,z,h) in enumerate(TR): olive(s,path(z)*.6+x,z,h,seed=40+i,leaves=80000 if i<4 else 42000 if i<10 else 18000)
    # дев'ять світильників уздовж стежки
    for i in range(9):
        z=3.0-i*1.62;q=1 if i%2 else -1;x=path(z)+q*.86;y=ground(x,z);X=(np.eye(3)*1.05,(x,y-.02,z))
        s.lathe([(1e-4,0),(.13,0),(.12,.025),(.03,.05),(.022,.09),(.02,.55),(.035,.58),(.03,.61),(.09,.66),(.125,.71),(.115,.71),(1e-4,.67)],BR,X,seg=36);LP.append((x,y-.02+1.05*.715,z,.12))
    return s,LP
if __name__=='__main__':
    k=sys.argv[1];W,H,spp=map(int,sys.argv[2:5]);por=k=='haip';s,LP=grove(por)
    eye,look,fov=((-.3,1.6,8.2),(-.1,2.2,-4),58) if por else ((-.3,1.45,7.2),(-.1,2.2,-4),46)
    L=[[-17,25,9,1.4,820,960,1230,0],[16,16,-14,2,240,290,390,0]]+[[x,y+.14,z,.05,2.6,1.3,.46,1] for x,y,z,_ in LP]
    t=time.time();a,b,g=render(s,W,H,spp,eye,look,fov,L,(.03,.042,.085),4);print(k,sum(len(x) for x in s.p),time.time()-t,flush=True)
    np.savez(f'/tmp/w/r/{k}.npz',a=a[...,:3].astype('f2'),b=b.astype('f2'),g=g.astype('f2'),al=a[...,3].astype('f2'));json.dump([[round(float(v),4) for v in proj(p[:3],eye,look,fov,W,H)] for p in LP],open(f'/tmp/w/r/{k}.json','w'))
    c=a[...,:3]+b;u=tone(c,1.4).astype('f4');al=np.clip(a[...,3:],0,1);Image.fromarray((u*al+np.array([18,22,58])*(1-al)).astype('u1')).save(f'/tmp/w/r/{k}.png')
