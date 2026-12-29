from muses import *
def calliope(s):
    at,fr,post,X,p=muse(s,'museB',contra(1,**look(.30,.16,.03)),wreath=True)
    c=post([[.115,1.185,.275]])[0];Q=rot(-.62,-.12,-.22)
    s.box((0,0,0),(.095,.125,.008),WOOD,(Q,c));
    for q in(-1,1): s.box((q*.090,0,.008),(.010,.125,.006),GOLD,(Q,c)); s.box((0,q*.118,.008),(.095,.010,.006),GOLD,(Q,c))
    for i in range(6): s.box((-.01+.008*(i%2),.078-.030*i,.0085),(.058-.008*(i%3),.0032,.0025),GOLD,(Q,c))
    a=post([[-.165,1.452,.262],[-.215,1.62,.215]]);s.tube(np.linspace(a[0],a[1],8),[.0015,.004,.006,.006,.006,.006,.007,.009],GOLD)
def clio(s):
    at,fr,post,X,p=muse(s,'museB',contra(1,**look(.42,-.02,-.03)),mir=True,keep=True); drape(s,post,seed=1)
def euterpe(s):
    at,fr,post,X,p=muse(s,'museA',contra(-1,**look(0,.10,.02),uaL=(-.06,0,0),uaR=(-.06,0,0)))
    m=at('hea',(0,1.548,.148))
    for q,h in((1,(.175,1.17,.335)),(-1,(-.155,1.15,.33))):
        e=post([h])[0];d=e-m;L=np.linspace(0,1.22,60)[:,None];r=.0105+.0035*L[:,0];r=r+.004*(np.abs((L[:,0]*7)%1-.5)>.44);r[-6:]+=np.linspace(0,.012,6);r[:4]=[.006,.008,.012,.013];s.tube(m+[q*.006,0,0]+d*L,r,GOLD,seg=16)
def thalia(s):
    at,fr,post,X,p=muse(s,'museC',contra(-1,**look(-.34,.0,.06)))
    c=post([[-.365,1.64,.215]])[0];mask(s,(rot(-.02,-.10,.10),c),False)
def melpomene(s):
    at,fr,post,X,p=muse(s,'museB',contra(1,**look(-.26,.14,-.05)));drape(s,post,seed=3,fold=13)
    c=post([[.115,1.17,.285]])[0];mask(s,(rot(-.12,.10,-.10)*1.02,c),True)
def terpsichore(s):
    muse(s,'museA',contra(1,**look(.36,.10,.05)),keep=True)
def erato(s):
    at,fr,post,X,p=muse(s,'museA',contra(1,**look(.30,.14,.06)),mir=True)
    c=post([[.135,1.13,.33]])[0];Xx=(rot(-.10,.10,.12),c)
    s.box((0,-.045,0),(.090,.055,.022),GOLD,Xx);s.box((0,-.103,0),(.105,.010,.030),GOLD,Xx);s.box((0,.012,.0),(.098,.007,.027),GOLD,Xx)
    for q in(-1,1):
        t=np.linspace(0,1,40);s.tube(tr(np.stack([q*(.075+.045*np.sin(t*np.pi)**1.0-.004*t),.01+.27*t,0*t],1),Xx),.013-.004*t,GOLD,seg=14)
        a=np.linspace(0,4.2*np.pi,60);r=.030*np.exp(-a*.12);s.tube(tr(np.stack([q*(.082+r*np.sin(a)),.275+.030-r*np.cos(a),0*a],1),Xx),.0055,GOLD,seg=8)
        star(s,(q*.045,-.045,.024),.016,Xx)
    s.tube(tr(np.array([[-.105,.235,.0],[0,.235,0],[.105,.235,0]]),Xx),.009,GOLD,seg=12)
    for i in range(7): x=(i-3)*.0165;s.tube(tr(np.array([[x*.8,-.07,.026],[x,.10,.018],[x,.235,.010]]),Xx),.0013,GOLD,seg=6)
def polyhymnia(s):
    at,fr,post,X,p=muse(s,'museB',contra(-1,**look(-.22,.24,-.05)),mir=True,wreath=False);drape(s,post,seed=5,top=1.42,fold=14)
    # покривало: від чола через голову на плечі
    Q=X[B['hea']]; a=np.radians(np.linspace(-62,242,200));t=np.linspace(0,1,80)[:,None]
    n=72;A=np.linspace(0,np.pi,n) # дуга від скроні до скроні
    F=np.linspace(0,1,70)[:,None]
    def shell(f,A):
        # f: 0 край біля чола -> 1 потилиця й спина
        ph=f*2.0;fold=.004*np.sin(A*9)*sm(0,.3,f)
        z=.075-.215*np.sin(np.minimum(ph,1.57))-.02*np.maximum(ph-1.57,0);rad=.120+.012*np.sin(f*3)
        return z,rad+fold
    z,rad=shell(F,A[None]); side=np.linspace(0,1,40)
    H=[];cy=1.605
    for i,f in enumerate(F[:,0]):
        zz=z[i][0] if np.ndim(z[i]) else z[i];r=rad[i]; back=np.sin(min(f*2.0,1.57)); top=.122-.075*max(0,f-.55)**1.2*2-.035*(1-min(1,f*5))**2
        arc=np.stack([.112*np.cos(A)*(1+.05*np.sin(A*8)),cy+top*np.sin(A)**.8,np.full(n,zz)],1)
        dn=[]
        for q,g in((1,0),(-1,-1)):
            t=np.linspace(0,1,34)[1:];x=q*(.112+.115*sm(.25,.95,t)+.008*np.sin(t*9+f*22)*t);y=cy-.235*t;zq=zz+(.055*t**2)*(1-f)+(-.02*t)*f+.010*np.sin(f*28)*t;dn.append(np.stack([x,y,zq],1))
        H.append(np.concatenate([dn[0][::-1],arc,dn[1]]))
    H=np.array(H);R0=Q[:,:3];w=sm(1.36,1.56,H[...,1])[...,None];H2=np.einsum('ij,abj->abi',R0,H)+Q[:,3];H=H*(1-w)+H2*w
    s.grid(post(H),MB);s.tube(post(H[0]),.0045,GOLD,seg=8,caps=False)
def urania(s):
    at,fr,post,X,p=muse(s,'museC',contra(1,**look(.40,-.16,-.04)),mir=True,wreath=False);drape(s,post,seed=8,fold=16)
    c=post([[-.36,1.605,.20]])[0];s.sphere(c,.088,GOLD)
    for Q in(rot(.45,0,.35),rot(1.25,.2,-.5),rot(.2,.4,1.35)):
        t=np.linspace(0,2*np.pi,90);s.tube(tr(np.stack([np.cos(t),0*t,np.sin(t)],1)*.118,(Q,c)),.0048,GOLD,seg=8,caps=False)
    for i in range(26):
        q=(i+.5)/26;ph=i*2.39996;d=np.array([np.sqrt(1-(1-2*q)**2)*np.cos(ph),1-2*q,np.sqrt(1-(1-2*q)**2)*np.sin(ph)]);z=d;x=np.cross([0,1,0],z);x/=np.linalg.norm(x);star(s,(0,0,0),.012,(np.stack([x,np.cross(z,x),z],1),c+d*.088),BR)
    for i in range(9): # вінець із зірок
        a=np.radians(-80+20*i);q=np.array([.096*np.sin(a),1.702-.016*np.cos(a)*0,.012+.105*np.cos(a)]);star(s,(0,.012,0),.021 if i!=4 else .028,(fr('hea')@rot(0,-a if False else a*-1,0),at('hea',q)))
    t=np.linspace(-1.7,1.7,50);s.tube(np.array([at('hea',(.092*np.sin(a),1.692,.010+.101*np.cos(a))) for a in t]),.0055,GOLD,seg=8)
ALL=dict(calliope=calliope,clio=clio,euterpe=euterpe,thalia=thalia,melpomene=melpomene,terpsichore=terpsichore,erato=erato,polyhymnia=polyhymnia,urania=urania)
BASE=[[-1.7,3.3,3.0,.5,9.5,7.0,4.6,0],[2.6,2.4,3.6,.6,3.2,2.5,1.9,0],[-.2,.2,3.2,.6,1.0,.9,1.1,0]]
TORCH=[[q*.90,1.50,.31,.05,.72,.36,.135,1] for q in(-1,1)]+[[-1.15,2.05,1.35,.16,3.3,2.15,1.1,1],[1.5,1.2,1.7,.2,.55,.30,.13,1]]
def shot(k,W,H,spp,mb=4):
    s=S();niche(s);ALL[k](s);t=time.time();a,b,g=render(s,W,H,spp,(0,1.18,6.4),(0,1.18,0),0,BASE+TORCH,(.004,.005,.008)) if 0 else render(s,W,H,spp,(0,1.25,6.2),(0,1.16,0),2*np.degrees(np.arctan(1.47/6.2)),BASE+TORCH,(.01,.012,.018),mb)
    print(k,sum(len(x) for x in s.p),round(time.time()-t,1),flush=True);return a,b,g
if __name__=='__main__':
    W,H,spp=map(int,sys.argv[1:4]);R=[]
    for k in(sys.argv[4:] or ALL):
        a,b,g=shot(k,W,H,spp);np.savez(f'/tmp/w/r/{k}.npz',a=a[...,:3].astype('f2'),b=b.astype('f2'),g=g.astype('f2'));A=den(a,g,2,.22);Bb=den(b,g,2,.22);R.append(np.concatenate([tone(A,.75),tone(A*.7+Bb,1.0)],0))
    Image.fromarray(np.concatenate(R,1)).save('/tmp/w/r/nine.png')
