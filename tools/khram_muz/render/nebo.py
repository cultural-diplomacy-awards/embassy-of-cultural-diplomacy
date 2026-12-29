"""Нічне небо над храмом (khram/nebo.webp): Чумацький Шлях, пил, зорі, тепла смуга обрію. З кореня: python3 tools/khram_muz/render/nebo.py"""
import numpy as np,cv2
W,H=1500,1000;r=np.random.default_rng(9)
def fbm(sx,sy,o=6,s=0):
    q=np.random.default_rng(s);a=np.zeros((H,W),np.float32);k=1.;t=0
    for i in range(o):
        g=q.random((int(sy*2**i)+3,int(sx*2**i)+3)).astype(np.float32);a+=k*cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC);t+=k;k*=.55
    return a/t
Y,X=np.mgrid[0:H,0:W].astype(np.float32);y=Y/H;x=X/W
c=lambda *v:np.array(v,np.float32)/255
st=[(0,c(7,11,34)),(.35,c(14,20,58)),(.68,c(38,34,84)),(.88,c(92,52,82)),(1,c(150,84,62))]
im=np.stack([np.interp(y,[a for a,_ in st],[b[i] for _,b in st]) for i in range(3)],-1).astype(np.float32)
# Чумацький Шлях навскіс, зліва знизу вправо вгору
d=((x-.5)*.62+(y-.30)*.95)+(fbm(3,2,5,1)-.5)*.16;al=(x-.5)*.95-(y-.30)*.55
band=np.exp(-(d/.135)**2);core=np.exp(-(d/.055)**2)*np.exp(-((al-.02)/.42)**2)
n=fbm(7,5,7,2);dust=np.clip((fbm(6,5,7,3)-.50)*6.5,0,1)*np.exp(-((d+.012)/.06)**2)
g=band*np.clip((n-.30)*2.1,0,1.4);im+=g[...,None]*c(74,80,128)*.95+(core*np.clip((n-.28)*2.3,0,1.5))[...,None]*c(190,150,132)*.72
im+=(band*np.clip((fbm(5,4,6,5)-.55)*4,0,1))[...,None]*c(120,52,110)*.34
im*=(1-dust*.62)[...,None]
# зорі: дрібний розсип густіший у смузі
L=np.zeros((H*2,W*2,3),np.float32)
for i in range(15000):
    a,b=r.random()*W,r.random()**1.12*H
    if r.random()>.16+.95*band[int(min(b,H-1)),int(a)]:continue
    v=(r.random()**5)*.9+.10;t=r.random();L[int(b*2)%(2*H),int(a*2)%(2*W)]+=v*(c(255,226,190) if t<.25 else c(190,212,255) if t>.7 else c(255,255,255))*3.4
s=cv2.GaussianBlur(L,(0,0),.95);s=cv2.resize(s,(W,H),interpolation=cv2.INTER_AREA)*2.2
im+=s*(1-np.clip((y-.72)/.28,0,1)*.75)[...,None]
# прозорі нічні хмари при обрії
cl=np.clip((fbm(4,9,6,7)-.52)*4.2,0,1)*np.clip((y-.52)/.3,0,1);im=im*(1-cl[...,None]*.45)+cl[...,None]*c(150,92,96)*.42
cv2.imwrite('order-nine-muses/khram/nebo.webp',(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,86])
