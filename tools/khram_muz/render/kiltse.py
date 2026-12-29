# Окремі карти Ордена для дощечки храму: девіз на кільці — литі випуклі літери на темному тлі, тепліше золото
import numpy as np,cv2,json,os
from PIL import Image
R='/home/claude/embassy-of-cultural-diplomacy/';D=R+'order-nine-muses/3d/';O=R+'order-nine-muses/khram/3d/';os.makedirs(O,exist_ok=True)
f=lambda n:np.asarray(Image.open(D+n+'.webp').convert('RGB')).astype('f4')/255
c,h,n=f('c'),f('h'),f('n');H,W=c.shape[:2]
from PIL import ImageFont,ImageDraw
CX,CY=498.0,509.5;RI,RO=164.5,205.5;S=4
F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',400)
def arc(txt,a0,a1,r,cap,out):
    """літери по дузі: кути в градусах (0 праворуч, 90 вгорі); out — верх літер назовні"""
    big=np.zeros((H*S,W*S),'f4');k=cap*S/265.;w=[F.getlength(ch)*k*(1 if ch!=' ' else 1.15) for ch in txt];L=np.radians(abs(a1-a0))*r*S;gap=(L-sum(w))/(len(txt)-1);p=0;sg=1 if a1>a0 else -1
    for ch,q in zip(txt,w):
        t=np.radians(a0)+sg*(p+q/2)/(r*S);p+=q+gap
        if ch==' ': continue
        g=Image.new('L',(700,700));ImageDraw.Draw(g).text((350,480),ch,font=F,fill=255,anchor='ms',stroke_width=6,stroke_fill=255)
        rr=(r-cap/2 if out else r+cap/2)*S;x=CX*S+rr*np.cos(t);y=CY*S-rr*np.sin(t);b=np.pi/2-t if out else -np.pi/2-t # поворот за годинниковою
        co,si=np.cos(b)*k,np.sin(b)*k;M=np.float32([[co,-si,x-co*350+si*480],[si,co,y-si*350-co*480]])
        big=np.maximum(big,cv2.warpAffine(np.asarray(g).astype('f4')/255,M,(W*S,H*S),flags=cv2.INTER_AREA))
    return big
m=np.maximum(arc('ORDO PRO CULTURA',173,7,185,29,True),arc('VITAE MUSAE',208,332,185,29,False))
dt=cv2.distanceTransform((m>.5).astype('u1'),cv2.DIST_L2,5)/S
ls=lambda a:cv2.resize(a.astype('f4'),(W,H),interpolation=cv2.INTER_AREA)
M=ls(m);bev=ls(np.sqrt(np.clip(1-(1-np.clip(dt/2.6,0,1))**2,0,1)))
Y,X=np.mgrid[0:H,0:W].astype('f4');q=np.hypot(X-CX,Y-CY)
Hh=h[...,2]*63.75;band=np.clip((q-RI)/1.5,0,1)*np.clip((RO-q)/1.5,0,1)
# чисті литі ободки кільця (ліхтар поверх внутрішнього не чіпаємо)
lan=((np.abs(X-CX)<27)&(Y<CY))|((np.abs(X-CX)<54)&(Y>CY));lan=cv2.GaussianBlur(lan.astype('f4'),(0,0),1.5)
def rim(a,b,free):
    k=np.clip((q-a)/1.3,0,1)*np.clip((b-q)/1.3,0,1)*free;v=(q-(a+b)/2)/((b-a)/2);return k,30+12*np.sqrt(np.clip(1-v**2,0,1)),v
r1,z1,v1=rim(RO-1,221.5,1);r2,z2,v2=rim(151.5,RI+1,1-lan)
Hn=Hh*(1-band)+(17+27*bev)*band;Hn=Hn*(1-r1)+z1*r1;Hn=Hn*(1-r2)+z2*r2;al=np.maximum(h[...,1],(band>.4).astype('f4'))
# тепліше золото по всьому Ордену, камені й срібло лишаються
mx=c.max(-1);sat=(mx-c.min(-1))/(mx+1e-4);L=c@np.array([.35,.5,.15],'f4');t=np.clip((L-.03)/.62,0,1)**.95;xs=[0,.25,.5,.75,1.]
ramp=lambda t:np.stack([np.interp(t,xs,v) for v in((.10,.55,.93,1.0,1.0),(.03,.29,.62,.84,.96),(.0,.03,.08,.26,.66))],-1).astype('f4')
w=np.clip((sat-.16)/.16,0,1)[...,None]*.62;c=c*(1-w)+ramp(t)*w
gold=ramp(np.clip(.52+.20*(bev-.5)-.06*(Y-CY)/200,0,1));dark=np.array([.085,.045,.022],'f4')*(1-.35*cv2.GaussianBlur(M,(0,0),3)[...,None])
b=band[...,None];mm=np.clip(M*1.15,0,1)[...,None];c=c*(1-b)+(dark*(1-mm)+gold*mm)*b
for k,v in((r1,v1),(r2,v2)):
    ang=np.arctan2(Y-CY,X-CX);tt=.60+.16*np.cos(2*ang+.9)-.20*v**2-.10*v*np.sin(ang+.6);c=c*(1-k[...,None])+ramp(np.clip(tt,0,1))*k[...,None]
al=np.maximum(al,np.clip(np.maximum(r1,r2)+band,0,1))
Hs=cv2.GaussianBlur(Hn,(0,0),.7);gy,gx=np.gradient(Hs);nn=np.dstack([-gx*.9,gy*.9,np.ones_like(Hs)]);nn/=np.linalg.norm(nn,axis=2,keepdims=True)
bb=cv2.GaussianBlur((np.maximum(band,np.maximum(r1,r2))>.05).astype('f4'),(0,0),1)[...,None];N=(n*2-1)*(1-bb)+nn*bb;N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-6
u=lambda a:(np.clip(a,0,1)*255+.5).astype('u1')
mat=h[...,0]*(1-np.clip(band+r1+r2,0,1));hh=np.dstack([mat,al,Hn/63.75])
for d,sz in(('',(W,H)),('s/',Image.open(D+'s/c.webp').size)):
    os.makedirs(O+d,exist_ok=True);rs=lambda a:Image.fromarray(u(a)).resize(sz,Image.LANCZOS)
    rs(c).save(O+d+'c.webp',quality=90,method=6);rs((N+1)/2).save(O+d+'n.webp',quality=92,method=6);rs(hh).save(O+d+'h.webp',lossless=True)
j=json.load(open(D+'order.json'));json.dump(j,open(O+'order.json','w'));print(os.path.exists(D+'s/order.json'))
Image.fromarray(u(np.dstack([c]))).crop((270,280,730,740)).resize((920,920)).save('/tmp/w/y.png')
# плоский варіант того самого Ордена: для альманаха й поки вантажиться об'єм
Ln=np.array([-.45,.60,.66]);li=np.clip((N*Ln).sum(-1),0,1);sp=np.clip((N*np.array([-.25,.35,.90])).sum(-1),0,1)**24
zz=np.clip(np.maximum(band*M,np.maximum(r1,r2)),0,1)[...,None];sd=c*(1-zz)+(c*(.50+.75*li[...,None])+.22*sp[...,None]*np.array([1,.92,.7]))*zz
Image.fromarray(np.dstack([u(sd),u(np.clip((al-.4)/.3,0,1))]),'RGBA').save(R+'order-nine-muses/khram/orden.webp',quality=92,method=6)
