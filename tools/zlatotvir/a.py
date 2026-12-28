import sys,numpy as np,cv2
sys.path.insert(0,'/home/claude/embassy-of-cultural-diplomacy/tools')
import lyti_litery as L
from PIL import Image,ImageDraw,ImageFont
def word(t,out,W=2280,tr=.03):
    SS=L.SS; e=400*SS
    f=ImageFont.truetype(L.DJ,e); p=24*SS
    kern={'ЛА':-.03,'АТ':-.09,'ТО':-.03,'ОТ':-.03,'ТВ':-.02,'LA':-.02,'AT':-.09}
    x=0;pos=[]
    for i,c in enumerate(t):
        pos.append(x); x+=f.getlength(c)+(tr+kern.get(t[i:i+2],0))*e
    im=Image.new('L',(int(x+2*p),int(1.05*e)));d=ImageDraw.Draw(im)
    for c,q in zip(t,pos): d.text((p+q,.84*e),c,font=f,fill=255,anchor='ls')
    a=np.asarray(im).astype(np.float32)/255
    g=Image.fromarray(L.cast(a,e)); g=g.crop(g.getbbox()); print(g.size)
    g.resize((W,int(g.height*W/g.width)),Image.LANCZOS).save(out)
word('ЗЛАТОТВІР','uk.png'); word('ZLATOTVIR','en.png')
# оксамит
w,h=624,1036
y,x=np.mgrid[0:h,0:w].astype(np.float32); u=x/w; v=y/h
rng=np.random.default_rng(4)
def nz(s): 
    n=cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),s); return n/n.std()
q=u*7.5+.55*np.sin(v*2.1+u*2)+.32*nz(70)+.05*nz(22)
z=np.sin(q*2*np.pi)*.6+np.sin(q*4.7+1)*.25+.08*nz(14)
s=np.clip(.5+.5*z,0,1)**1.7
gl=np.exp(-(((u-.5)/.42)**2+((v-.47)/.34)**2))
s=(.16+.5*s)*(.35+.95*gl)
A=np.array([4,9,38.]);B=np.array([24,66,176.]);C=np.array([120,160,235.])
rgb=A+(B-A)*np.clip(s*1.5,0,1)[...,None]+(C-B)*np.clip(s-.62,0,1)[...,None]
rgb=cv2.resize(rgb.astype(np.float32),(1248*2,2071*2),interpolation=cv2.INTER_CUBIC)
rgb+=np.random.default_rng(1).normal(0,2.2,rgb.shape[:2])[...,None]
Image.fromarray(np.clip(rgb,0,255).astype(np.uint8)).save('velvet.jpg',quality=93)
