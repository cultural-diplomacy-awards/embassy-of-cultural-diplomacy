# Окремі карти Ордена для дощечки храму: девіз на кільці — литі випуклі літери на темному тлі, тепліше золото
import numpy as np,cv2,json,os
from PIL import Image
R='/home/claude/embassy-of-cultural-diplomacy/';D=R+'order-nine-muses/3d/';O=R+'order-nine-muses/khram/3d/';os.makedirs(O,exist_ok=True)
f=lambda n:np.asarray(Image.open(D+n+'.webp').convert('RGB')).astype('f4')/255
c,h,n=f('c'),f('h'),f('n');H,W=c.shape[:2]
from PIL import ImageFont,ImageDraw
CX,CY=498.0,509.5;RI,RO=164.5,205.5;S=4
F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',400)
def arc(txt,a0,a1,out):
    """літера натягнута між ободками: висота — вся смуга, ширина — за кроком"""
    big=np.zeros((H*S,W*S),'f4');r=185.;hh=(RO-RI+5)*S;L=np.radians(abs(a1-a0))*r*S;wd=[F.getlength(ch)+24 if ch!=' ' else 130 for ch in txt];gp=20;k=L/(sum(wd)+gp*(len(txt)-1));p=0;sg=1 if a1>a0 else -1
    for ch,q in zip(txt,wd):
        t=np.radians(a0)+sg*(p+q*k/2)/(r*S);p+=(q+gp)*k
        if ch==' ': continue
        g=Image.new('L',(800,700));ImageDraw.Draw(g).text((400,480),ch,font=F,fill=255,anchor='ms',stroke_width=15,stroke_fill=255);g=np.asarray(g).astype('f4')/255
        ys=np.nonzero(g.max(1)>.5)[0];y0,y1=ys[0],ys[-1];ky=hh/(y1-y0);x=CX*S+r*S*np.cos(t);y=CY*S-r*S*np.sin(t);b=np.pi/2-t if out else -np.pi/2-t;co,si=np.cos(b),np.sin(b)
        A=np.float32([[co*k,-si*ky],[si*k,co*ky]]);c0=np.array([400,(y0+y1)/2]);M=np.dstack([A[None]])[0];T=np.array([x,y])-A@c0
        big=np.maximum(big,cv2.warpAffine(g,np.float32(np.c_[A,T]),(W*S,H*S),flags=cv2.INTER_AREA))
    return big
m=np.maximum(arc('ORDO PRO CULTURA',176,4,True),arc('VITAE MUSAE',207,333,False))
dt=cv2.distanceTransform((m>.5).astype('u1'),cv2.DIST_L2,5)/S
ls=lambda a:cv2.resize(a.astype('f4'),(W,H),interpolation=cv2.INTER_AREA)
M=ls(m);bev=ls(np.sqrt(np.clip(1-(1-np.clip(dt/2.2,0,1))**2,0,1)))
Y,X=np.mgrid[0:H,0:W].astype('f4');q=np.hypot(X-CX,Y-CY)
Hh=h[...,2]*63.75;band=np.clip((q-RI)/1.5,0,1)*np.clip((RO-q)/1.5,0,1)
# чисті литі ободки кільця (ліхтар поверх внутрішнього не чіпаємо)
lan=((np.abs(X-CX)<27)&(Y<CY))|((np.abs(X-CX)<54)&(Y>CY));lan=cv2.GaussianBlur(lan.astype('f4'),(0,0),1.5)
def rim(a,b,free):
    k=np.clip((q-a)/1.3,0,1)*np.clip((b-q)/1.3,0,1)*free;v=(q-(a+b)/2)/((b-a)/2);return k,30+12*np.sqrt(np.clip(1-v**2,0,1)),v
r1,z1,v1=rim(RO-1,221.5,1);r2,z2,v2=rim(151.5,RI+1,1-lan)
Hn=Hh*(1-band)+(26+18*bev)*band;Hn=Hn*(1-r1)+z1*r1;Hn=Hn*(1-r2)+z2*r2;al=h[...,1]*(1-band)+band*M
# тепліше золото по всьому Ордену, камені й срібло лишаються
mx=c.max(-1);sat=(mx-c.min(-1))/(mx+1e-4);L=c@np.array([.35,.5,.15],'f4');t=np.clip((L-.03)/.62,0,1)**.95;xs=[0,.25,.5,.75,1.]
ramp=lambda t:np.stack([np.interp(t,xs,v) for v in((.10,.55,.93,1.0,1.0),(.03,.29,.62,.84,.96),(.0,.03,.08,.26,.66))],-1).astype('f4')
w=np.clip((sat-.16)/.16,0,1)[...,None]*.62;c=c*(1-w)+ramp(t)*w
js=json.load(open(D+'order.json'));st=np.float32([[x*W,y*H] for x,y,*_ in js['stones'][:9]]);mo=np.float32([[232,25],[374,74],[452,200],[432,341],[319,437],[177,437],[58,344],[29,203],[95,76]])
im=cv2.imread(R+'tools/khram_muz/malunky/model-promeni.jpg');im=cv2.fastNlMeansDenoisingColored(im,None,3,3,5,11);g=im.astype('f4').mean(-1)/255;HM,_=cv2.findHomography(mo,st);print('похибка',np.abs(cv2.perspectiveTransform(mo[None],HM)[0]-st).mean())
gr=lambda a:(lambda x:cv2.magnitude(cv2.Sobel(x,5,1,0),cv2.Sobel(x,5,0,1)))(cv2.GaussianBlur(a.astype('f4'),(0,0),2.2))
A_=gr(L);A_/=A_.std();ma=((q>228)&(h[...,1]>.5)).astype('u1')
try:
    g1=cv2.warpPerspective(g,HM,(W,H),borderValue=1.);B_=gr(g1);B_/=B_.std();cc,D2=cv2.findTransformECC(A_,B_,np.eye(3,dtype='f4'),cv2.MOTION_HOMOGRAPHY,(3,120,1e-6),ma,5);print('збіг',cc);HM=HM@np.eye(3) if cc<.2 else np.linalg.inv(D2.astype('f8'))@HM
except cv2.error as e: print('ecc',e.code)
g=cv2.warpPerspective(g,HM,(W,H),flags=cv2.INTER_CUBIC,borderValue=1.);wh=cv2.warpPerspective((im.min(-1)>200).astype('f4'),HM,(W,H),borderValue=1.);g=np.where(wh>.3,.42,g);g=g+.9*(g-cv2.GaussianBlur(g,(0,0),1.6));lo=cv2.GaussianBlur(g,(0,0),40)
gm=np.clip((g-lo)*3.1+.50,0,1);ph=np.clip(t0:=np.clip((L-.03)/.62,0,1),0,1);tt=np.clip(.40*gm+.60*np.clip(ph*1.12-.02,0,1),0,1)
star=np.clip((q-220)/3,0,1)*np.clip(w[...,0]*3,0,1);
for x,y in st: star*=np.clip((np.hypot(X-x,Y-y)-15)/3,0,1)
c=c*(1-star[...,None])+ramp(tt)*star[...,None];n=(n*2-1);sn=np.dstack([cv2.GaussianBlur(n[...,i],(0,0),1.5) for i in range(3)]);gy2,gx2=np.gradient(cv2.GaussianBlur(g,(0,0),1.1));n=n*(1-star[...,None])+sn*star[...,None];n=n/(np.linalg.norm(n,axis=2,keepdims=True)+1e-6);n=(n+1)/2
gold=ramp(np.clip(.60+.22*(bev-.6)-.04*(Y-CY)/200,0,1));dark=np.array([.085,.045,.022],'f4')*(1-.35*cv2.GaussianBlur(M,(0,0),3)[...,None])
b=band[...,None];c=c*(1-b)+gold*b
for k,v in((r1,v1),(r2,v2)):
    ang=np.arctan2(Y-CY,X-CX);tt=.60+.16*np.cos(2*ang+.9)-.20*v**2-.10*v*np.sin(ang+.6);c=c*(1-k[...,None])+ramp(np.clip(tt,0,1))*k[...,None]
al=np.maximum(al,np.clip(np.maximum(r1,r2),0,1))
Hs=cv2.GaussianBlur(Hn,(0,0),.7);gy,gx=np.gradient(Hs);nn=np.dstack([-gx*.9,gy*.9,np.ones_like(Hs)]);nn/=np.linalg.norm(nn,axis=2,keepdims=True)
bb=cv2.GaussianBlur((np.maximum(band,np.maximum(r1,r2))>.05).astype('f4'),(0,0),1)[...,None];N=(n*2-1)*(1-bb)+nn*bb;N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-6
u=lambda a:(np.clip(a,0,1)*255+.5).astype('u1')
mat=h[...,0]*(1-np.clip(band+r1+r2,0,1));hh=np.dstack([mat,al,Hn/63.75])
for d,sz in(('',(W,H)),('s/',Image.open(D+'s/c.webp').size)):
    os.makedirs(O+d,exist_ok=True);rs=lambda a:Image.fromarray(u(a)).resize(sz,Image.LANCZOS)
    rs(c*(1-np.clip(w,0,.62)/.62*np.array([.08,.13,.06]))).save(O+d+'c.webp',quality=90,method=6);rs((N+1)/2).save(O+d+'n.webp',quality=92,method=6);rs(hh).save(O+d+'h.webp',lossless=True)
j=json.load(open(D+'order.json'));json.dump(j,open(O+'order.json','w'));print(os.path.exists(D+'s/order.json'))
Image.fromarray(u(np.dstack([c]))).crop((270,280,730,740)).resize((920,920)).save('/tmp/w/y.png')
# плоский варіант того самого Ордена: для альманаха й поки вантажиться об'єм
Ln=np.array([-.45,.60,.66]);li=np.clip((N*Ln).sum(-1),0,1);sp=np.clip((N*np.array([-.25,.35,.90])).sum(-1),0,1)**24
zz=np.clip(np.maximum(band*M,np.maximum(r1,r2)),0,1)[...,None];sd=c*(1-zz)+(c*(.50+.75*li[...,None])+.22*sp[...,None]*np.array([1,.92,.7]))*zz
Image.fromarray(np.dstack([u(sd),u(np.clip((al-.4)/.3,0,1))]),'RGBA').save(R+'order-nine-muses/khram/orden.webp',quality=92,method=6)
