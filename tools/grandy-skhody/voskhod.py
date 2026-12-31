import cv2,numpy as np,glob,subprocess,math
F=[cv2.imread(f) for f in sorted(glob.glob('/tmp/fr/*.png'))]
H,W=F[0].shape[:2];FPS=24
q=np.median(np.stack(F[100:112]),0).astype(np.uint8)
# --- gold letters of step 3
hsv=cv2.cvtColor(q,cv2.COLOR_BGR2HSV)
m=((hsv[...,1]>115)&(hsv[...,2]>80)&(hsv[...,0]<32)).astype(np.uint8)*255
r=np.zeros_like(m);r[785:920,135:585]=255;m&=r
L3=cv2.GaussianBlur(m,(0,0),.8)/255.
halo3=cv2.GaussianBlur(m,(0,0),9)/255.
# --- sky mask
b,g,rr=[q[...,i].astype(int) for i in range(3)]
s=((b>rr*1.7)&(b>g*1.2)&(b>35)).astype(np.uint8)*255;s[262:]=0
s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((7,7)));s=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((3,3)))
n,l,st,_=cv2.connectedComponentsWithStats(s);k=1+np.argmax(st[1:,4]);s=(l==k).astype(np.uint8)*255
s[118:200,338:378]=np.where(True,cv2.bitwise_and(s[118:200,338:378],s[118:200,338:378]),0)
sky=cv2.GaussianBlur(s,(0,0),1)/255.
cv2.imwrite('/tmp/sky.png',np.hstack([q[:300],cv2.cvtColor(s[:300],cv2.COLOR_GRAY2BGR)]))
# --- timeline: 240 frames + 2.6 s of ending
N=240;EX=62;T=N+EX
def base(i):
    if i<N: return F[i]
    j=(i-N)%28; j=j if j<14 else 27-j
    return F[N-1-j]
# --- bursts: time, x, y, radius, colour(BGR)
C=dict(gold=(90,195,255),white=(225,240,255),blue=(255,170,80),rose=(130,110,255),em=(150,235,120))
B=[(6.55,262,118,46,'gold'),(6.85,462,112,46,'gold'),(7.35,300,62,54,'blue'),(7.65,425,60,54,'rose'),(8.15,240,95,48,'white'),(8.4,362,48,62,'gold'),(8.75,487,92,48,'em'),(9.2,300,88,54,'rose'),(9.45,424,86,54,'blue'),(9.95,362,52,66,'gold'),(10.3,255,75,52,'gold'),(10.45,470,72,52,'gold')]
S=3;rng=np.random.default_rng(7)
P=[]
for t0,x,y,R,c in B:
    n=int(rng.integers(44,56));a=np.linspace(0,2*np.pi,n,endpoint=False)+rng.normal(0,.04,n);v=1.18*R*np.where(np.arange(n)%3>0,rng.uniform(.88,1,n),rng.uniform(.4,.65,n))
    P.append((t0,x,y,R,np.array(C[c],float),a,v,rng.uniform(1.15,1.6,n),rng.random(n)<.4,rng.random((n,40))))
def pos(p,u): # u sec after burst
    k=1-np.exp(-3.2*u);return p[1]+np.cos(p[5])*p[6]*k,p[2]+np.sin(p[5])*p[6]*k+13*u*u
def fire(t):
    im=np.zeros((270*S,W*S,3),np.float32);amb=np.zeros(3)
    for p in P:
        u=t-p[0]
        if -.42<u<0:  # rising rocket
            e=1-(1-(u+.42)/.42)**2;x0=p[1]+(360-p[1])*.25
            for d in range(7):
                e2=max(0,e-d*.035);X=x0+(p[1]-x0)*e2;Y=255+(p[2]-255)*e2
                cv2.circle(im,(int(X*S),int(Y*S)),2,tuple(float(z) for z in np.array((150,215,255))*(1-d/7)*.8),-1,cv2.LINE_AA)
        if 0<=u<1.65:
            life=np.clip(1-u/p[7],0,1)
            for d in range(8):
                x1,y1=pos(p,max(0,u-d*.028));x2,y2=pos(p,max(0,u-(d+1)*.028))
                w=(1-d/8)**1.3
                for i in np.nonzero(life>0)[0]:
                    z=min(1.25,1.7*life[i]**.6)*w
                    if p[8][i] and life[i]<.55: z*=.25+1.1*p[9][i,int(u*24)%40]
                    c=p[4]*(1-max(0,.35-u)*1.6)+255*max(0,.35-u)*1.6
                    cv2.line(im,(int(x1[i]*S),int(y1[i]*S)),(int(x2[i]*S),int(y2[i]*S)),tuple(float(v) for v in c*z),4,cv2.LINE_AA)
            if u<.3: cv2.circle(im,(int(p[1]*S),int(p[2]*S)),int(5*S*(1-u/.3))+1,(230,245,255),-1,cv2.LINE_AA)
            amb+=p[4]/255*max(0,1-u/.9)*min(1,u*12+.3)
    im=cv2.resize(im,(W,270),interpolation=cv2.INTER_AREA)
    im=im+cv2.GaussianBlur(im,(0,0),3)*.9+cv2.GaussianBlur(im,(0,0),12)*.8
    return im,amb
# where burst light falls: Duke, upper stairs, roofs
yy=np.arange(H)[:,None];fall=np.clip(1-(yy-120)/330.,0,1)*(1-0)
light=(np.repeat(fall,W,1)*np.exp(-((np.arange(W)-360)/230.)**2)[None])[...,None]
qf=q.astype(np.float32)
out=[]
for i in range(T):
    t=i/FPS;f=base(i).astype(np.float32)
    # step 192 waits for its turn (it lit too early), step 3 takes its place in the ascent
    if 1.6<t<4.35:
        a=min(1,(t-1.6)/.15,(4.35-t)/.15);w=np.zeros((H,W),np.float32);w[372:548,190:530]=1;w=cv2.GaussianBlur(w,(0,0),5)[...,None]*a
        f=f*(1-w)+qf*w
    u=(t-1.75)/1.25
    if 0<u<1.25:
        x=np.arange(W)[None];c=130+u*470;g_=np.exp(-((x-c)/75.)**2)*min(1,u*6,(1.25-u)*5)
        f+=(L3*g_)[...,None]*np.array((120,150,150))+(halo3*g_)[...,None]*np.array((25,75,115))
    fi,amb=fire(t)
    if fi.max()>0:
        f[:270]=255-(255-f[:270])*(1-np.clip(fi/255,0,1)*sky[:270,:,None])
        f*=1+light*(1-sky[...,None])*np.minimum(amb,1.6)*.33
    out.append(f)
# seamless circle: last .7 s melts into the start
K=17;res=out[K:T-K] if 0 else None
fin=out[:T-K]
for j in range(K):
    a=(j+1)/(K+1);a=a*a*(3-2*a);fin[j]=out[T-K+j]*(1-a)+out[j]*a
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -an -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -movflags +faststart skhody.mp4'.split(),stdin=subprocess.PIPE)
for f in fin:p.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait();print(len(fin)/FPS)
cv2.imwrite('skhody.jpg',np.clip(fin[int(8.55*24)],0,255).astype(np.uint8),[1,88])
