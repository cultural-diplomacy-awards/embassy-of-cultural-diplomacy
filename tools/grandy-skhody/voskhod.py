import cv2,numpy as np,glob,subprocess,math,sys
from PIL import Image,ImageDraw,ImageFont
LANG=sys.argv[1]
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

# ---------- own lettering for uk / en ----------
TX={'uk':[('192  БІЛЯ','ДЮКА'),('4  ЧЕКАЄ','НА ГРАНДА'),('3  ЧЕКАЄ','НА ГРАНДА'),('2  ТУТ БУДЕ','ВАШЕ ІМ’Я')],
'en':[('192  BESIDE','THE DUKE'),('4  AWAITS','A GRANDEE'),('3  AWAITS','A GRANDEE'),('2  YOUR NAME','WILL BE HERE')]}
FACE=[(206,412,514,530),(168,582,552,714),(127,776,594,925),(78,1002,643,1178)]   # x0,y0,x1,y1
TIME=[(4.75,1.0),(3.05,1.25),(1.75,1.2),(.12,1.4)]
def plate():
    A=lambda i:cv2.imread(f'/tmp/fa/{i:04d}.png').astype(np.float32)
    p=q.astype(np.float32).copy();p1=np.median(np.stack([A(i) for i in range(141,147)]),0);p3=A(147)
    qs=q.astype(np.float32)
    def put(src,x0,y0,x1,y1):
        w=np.zeros((H,W),np.float32);w[y0:y1,x0:x1]=1;w=cv2.GaussianBlur(w,(0,0),3)[...,None]
        ring=np.zeros((H,W),bool);ring[y0-1:y1+1,x0-1:x1+1]=1;ring[y0+7:y1-7,x0+7:x1-7]=0
        d=np.median((qs-src)[ring],0);p[:]=p*(1-w)+(src+d)*w
    put(p1,*[FACE[0][i] for i in range(4)]);put(p1,*FACE[1]);put(p3,*FACE[2])
    # lower block: grain of block 3 over its own light, joints carried through
    x0,y0,x1,y1=FACE[3];hs=cv2.cvtColor(q,cv2.COLOR_BGR2HSV)
    g=((hs[...,1]>95)&(hs[...,2]>60)&(hs[...,0]<34)).astype(np.uint8);z=np.zeros_like(g);z[y0+4:y1-2,x0+4:x1-2]=1
    g=cv2.dilate(g*z,np.ones((13,13),np.uint8));ok=((g==0)&(cv2.dilate(z,np.ones((9,9),np.uint8))>0)).astype(np.float32)
    k=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
    low=k(qs*ok[...,None],20)/(k(ok,20)[...,None]+1e-4)
    t=p3[784:912,140:345];t=np.hstack([t,t[:,::-1]]);t=np.vstack([t,t[::-1]]);t=np.hstack([t,t])[:y1-y0,:x1-x0]
    hi=t-k(t,18)
    new=low.copy();new[y0:y1,x0:x1]+=hi
    for jx in (224,489):
        c=slice(jx-9,jx+10);o=ok[y0+6:y1-4,c][...,None];pr=((qs-low)[y0+6:y1-4,c]*o).sum(0)/(o.sum(0)+1e-3)
        win=np.hanning(19)[:,None];new[y0:y1,c]+=np.minimum(pr,0)*np.minimum(1,win*1.6)
    w=k(g.astype(np.float32),2)[...,None];p[:]=p*(1-w)+new*w
    return p
def letters(tx):
    S=4;L=np.zeros((H,W),np.float32);col=np.zeros((H,W,3),np.float32);sh=np.zeros((H,W),np.float32);rows=[]
    for (x0,y0,x1,y1),pair in zip(FACE,tx):
        w,h=x1-x0,y1-y0;big=Image.new('L',(w*S,h*S));gr=np.zeros((h*S,w*S,3),np.float32);R=np.zeros((H,W),np.float32)
        for j,tt in enumerate(pair):
            size=int(h*S*.47)
            while True:
                f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',size)
                if f.getlength(tt)<=w*S*.88:break
                size-=2
            cap=f.getbbox('Н',anchor='ls');ch=-cap[1];yb=int(h*S*(.27 if j==0 else .73)+ch/2)
            ImageDraw.Draw(big).text((w*S/2,yb),tt,font=f,fill=255,anchor='ms')
            u=np.clip((np.arange(h*S)-(yb-ch))/ch,-.1,1.25)
            c=np.stack([np.interp(u,[-.1,0,.5,.56,.62,1,1.25],v) for v in ((130,125,70,28,38,95,70),(215,212,165,105,120,190,160),(248,246,225,175,190,238,215))],1)
            a=(yb-int(ch*1.2));b_=yb+int(ch*.3);a=max(a,0);gr[a:b_]=c[a:b_,None]
        m=np.array(big,np.float32)/255
        dist=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5);ed=np.clip(dist/(S*1.7),0,1)
        gy=cv2.Sobel(cv2.GaussianBlur(ed,(0,0),2),cv2.CV_32F,0,1);gx=cv2.Sobel(cv2.GaussianBlur(ed,(0,0),2),cv2.CV_32F,1,0)
        lit=np.clip((gy*.9+gx*.45)*1.6,-1,1)[...,None]
        c=gr*(1-np.clip(-lit,0,1)*.62)+np.clip(lit,0,1)*np.array((95,105,70))
        d=np.zeros_like(m)   # thickness of the cast letter
        for t in range(1,int(S*2.4)): d=np.maximum(d,np.roll(np.roll(m,t,0),t//2,1))
        A=np.maximum(m,d);C=np.where(m[...,None]>.5,c,np.array((14,62,118))*1.)
        A2=cv2.resize(A,(w,h),interpolation=cv2.INTER_AREA);C2=cv2.resize(C*A[...,None],(w,h),interpolation=cv2.INTER_AREA)
        L[y0:y1,x0:x1]=A2;col[y0:y1,x0:x1]=C2;R[y0:y1,x0:x1]=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA);rows.append(R)
    s_=np.roll(np.roll(L,5,0),4,1);sh=np.clip(cv2.GaussianBlur(s_,(0,0),3)*.75+cv2.GaussianBlur(L,(0,0),1.5)*.25,0,1)
    return L[...,None],col,sh[...,None],rows
if LANG!='ru':
    PL=plate();LA,LC,SH,ROW=letters(TX[LANG])
    FC=PL*(1-SH*.72)*(1-LA)+LC
    FW=np.zeros((H,W),np.float32)
    for x0,y0,x1,y1 in FACE: FW[y0-1:y1+1,x0-1:x1+1]=1
    FW=cv2.GaussianBlur(FW,(0,0),2)[...,None]
    HALO=[cv2.GaussianBlur(r,(0,0),9) for r in ROW]
    cv2.imwrite('/tmp/fc.png',np.clip(q*(1-FW)+FC*FW,0,255).astype(np.uint8))
    rs=np.random.default_rng(5);SP=[]
    for (x0,y0,x1,y1),(ts,d) in zip(FACE,TIME):
        for _ in range(46):
            a=rs.random();SP.append((ts+.1+a*d,x0+20+a*(x1-x0-40)+rs.normal(0,14),rs.uniform(y0+18,y1-18),rs.normal(0,26),rs.uniform(-55,-5),rs.uniform(.35,.95),rs.random()))
def names(f,t):
    f=f*(1-FW)+FC*FW;xx=np.arange(W)[None]
    for (x0,y0,x1,y1),(ts,d),R,Hh in zip(FACE,TIME,ROW,HALO):
        u=(t-ts)/d
        if 0<u<1.3:
            c=x0-10+u*(x1-x0);g_=np.exp(-((xx-c)/((x1-x0)*.16))**2)*min(1,u*5,(1.3-u)*5)
            f+=(R*g_)[...,None]*np.array((130,160,160))+(Hh*g_)[...,None]*np.array((28,82,125))
    for t0,x,y,vx,vy,li,ph in SP:
        u=t-t0
        if 0<=u<li:
            X=x+vx*u;Y=y+vy*u+70*u*u;z=(1-u/li)*(.6+.4*math.sin(ph*6+t*30))
            X0,Y0=X-vx*.03,Y-(vy+140*u)*.03
            r=(slice(max(0,int(Y)-8),int(Y)+9),slice(max(0,int(X)-8),min(W,int(X)+9)));o=np.zeros((H,W,3),np.uint8) if 0 else None
            sub=np.zeros(f[r].shape,np.float32);oy,ox=r[0].start,r[1].start
            cv2.line(sub,(int((X0-ox)*8),int((Y0-oy)*8)),(int((X-ox)*8),int((Y-oy)*8)),(120*z,205*z,255*z),1,cv2.LINE_AA,3)
            f[r]+=sub+cv2.GaussianBlur(sub,(0,0),2)*1.5
    return f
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
    if LANG=='ru' and 1.6<t<4.35:
        a=min(1,(t-1.6)/.15,(4.35-t)/.15);w=np.zeros((H,W),np.float32);w[372:548,190:530]=1;w=cv2.GaussianBlur(w,(0,0),5)[...,None]*a
        f=f*(1-w)+qf*w
    u=(t-1.75)/1.25
    if LANG!='ru': f=names(f,t)
    elif 0<u<1.25:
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
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -an -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -movflags +faststart voskhod-{LANG}.mp4'.split(),stdin=subprocess.PIPE)
for f in fin:p.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait();print(len(fin)/FPS)
cv2.imwrite(f'voskhod-{LANG}.jpg',np.clip(fin[int(8.55*24)],0,255).astype(np.uint8),[1,88])
