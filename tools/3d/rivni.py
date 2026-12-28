"""Рівні (симетричні) Ордени для дощечок Академії. З кореня: python3 tools/3d/rivni.py
Знімки «Велич Жінки України» й «Гранд Доктор» зроблено під кутом, тому промені різні. Найчіткіша
восьма частина зірки розгортається дзеркально на всі вісім; диск із написом і портретом — без змін.
Рельєф рахують ті самі velich_order.py і hippocrates.py, лише з рівною зіркою."""
import cv2,numpy as np,sys,os
sys.path.insert(0,'tools/3d')
from common import sm,bl
def kal(src,A,B,C0,Ra,Rb,N,c):
    M=cv2.getAffineTransform(np.float32([[0,0],[Ra,0],[Rb*.70710678,Rb*.70710678]]),np.float32([C0,A,B]))
    yy,xx=np.mgrid[:N,:N].astype(np.float32);x=np.abs(xx-c);y=np.abs(yy-c);a=np.maximum(x,y);b=np.minimum(x,y)
    return cv2.remap(src,(M[0,0]*a+M[0,1]*b+M[0,2]).astype(np.float32),(M[1,0]*a+M[1,1]*b+M[1,2]).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
def run(name,subs):
    t=open(f'tools/3d/{name}.py',encoding='utf-8').read()
    for a,b in subs:
        assert t.count(a)==1,(name,t.count(a),a);t=t.replace(a,b)
    exec(compile(t,name,'exec'),{'__name__':'x','__file__':os.path.abspath(f'tools/3d/{name}.py'),'kal':kal,'V':globals().get('V')})
# ---------- «Гранд Доктор» ----------
run('hippocrates',[
 ("d=cv2.distanceTransform((alpha>.5).astype(np.uint8),cv2.DIST_L2,5)\ndet","""pt=lambda k:(450+430*np.sin(np.pi/4*k),450-430*np.cos(np.pi/4*k))
RG=kal(np.dstack([im.astype(np.float32),alpha*255]).astype(np.float32),pt(0),pt(-1),(450,450),430,430,900,450.)
kd=1-sm(203,206,R);im0=im.copy();im=np.clip(RG[...,:3]*(1-kd[...,None])+im*kd[...,None],0,255).astype(np.uint8);alpha=np.maximum(np.clip(RG[...,3]/255,0,1),kd)
f=im.astype(np.float32);b,g,r=cv2.split(f);lum=f.mean(2)/255
d=cv2.distanceTransform((alpha>.5).astype(np.uint8),cv2.DIST_L2,5)
det"""),
 ("STN=[back(*p) for p in STN]\n","""STN=[back(*p) for p in STN];sx,sy=STN[0];rs=450-sy;STN=[(450,450-rs),(450+rs,450),(450,450+rs),(450-rs,450)]
for x,y in STN:                                               # камінь цілим, рівно на осі променя
    pa=cv2.getRectSubPix(im0,(41,41),(float(sx),float(sy))).astype(np.float32);x0,y0=int(round(x))-20,int(round(y))-20
    q=np.hypot(*np.mgrid[-20:21,-20:21]);kk=(1-sm(14,18,q))[...,None];im[y0:y0+41,x0:x0+41]=(im[y0:y0+41,x0:x0+41]*(1-kk)+pa*kk).astype(np.uint8)
f=im.astype(np.float32);b,g,r=cv2.split(f);lum=f.mean(2)/255;det=bl(lum,1.)-bl(lum,9)
"""),
 ("save('order-hippocrates/3d'","save('akademiia/ordeny/3d-hippocrates'")])
# ---------- «Велич Жінки України» ----------
o=cv2.imread('velich-zhinky-ukrainy/orden-knyha/img/order-star.webp',-1);N=900;c=450.
of=o.astype(np.float32);col=of[...,:3]
gd=((of[...,2]-of[...,0])>46)&(o[...,3]>128);gd=cv2.morphologyEx(gd.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));gd=cv2.morphologyEx(gd,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
sil=o[...,:3].copy();sil=cv2.inpaint(sil,cv2.dilate(gd,np.ones((5,5),np.uint8)),4,cv2.INPAINT_TELEA)
SS=np.dstack([sil.astype(np.float32),of[...,3]])
S1=kal(SS,(800,360),(690,118),(423,364),376,346,N,c);S2=kal(SS,(800,362),(655,630),(423,362),376,350,N,c)   # біля прямих променів листя чистіше нижче осі, біля скісних — вище
G=kal(np.dstack([col,of[...,3]]),(91,345),(188,140),(421,348),331,305,N,c)
yy,xx=np.mgrid[:N,:N].astype(np.float32);x=np.abs(xx-c);y=np.abs(yy-c);a=np.maximum(x,y);b=np.minimum(x,y);R=np.hypot(x,y)
wa=sm(17.,21.,np.degrees(np.arctan2(b,a)))[...,None];S=S1*wa+S2*(1-wa)
# золота зірка: увігнуті боки між вістрями
def ray(U,Sx,L,W,base=190.):
    u=np.clip((L-U)/(L-base),0,1.3);return np.where(U<L,W*u**1.35-Sx,-9)
e=np.maximum(ray(a,b,331+3,66),ray((a+b)*.70710678,np.abs(a-b)*.70710678,305+3,64));gm=np.maximum(sm(-1.,1.,e)*(R>150),(R<195)*1.)
sg=S[...,:3];gy=sg.mean(2,keepdims=True);S[...,:3]=np.clip((sg*.35+gy*.65-128)*1.28+128,0,255)   # срібло чистіше й контрастніше
im=S[...,:3]*(1-gm[...,None])+G[...,:3]*gm[...,None];al=np.maximum(S[...,3],gm*255)
sh=np.clip(1-np.clip(-e,0,9)/9,0,1)*(gm<.5);im*=1-.45*sh[...,None]          # тінь зірки на срібному листі
D=cv2.warpAffine(of,np.float32([[1,0,c-421],[0,1,c-337]]),(N,N),flags=cv2.INTER_CUBIC);kd=(1-sm(201,204,R))[...,None]
im=im*(1-kd)+D[...,:3]*kd;V=np.dstack([np.clip(im,0,255),np.maximum(np.clip(al,0,255),kd[...,0]*255)]).astype(np.uint8)
t=lambda r,k:(round(421+r*np.sin(np.pi/4*k),1),round(337-r*np.cos(np.pi/4*k),1))
tips=repr([(*t(331 if k%2==0 else 305,k),66 if k%2==0 else 64) for k in range(8)]);st=repr([t(368 if k%2==0 else 338,k) for k in(0,2,6,4,1,7,3,5)])
run('velich_order',[
 ("src=cv2.imread('velich-zhinky-ukrainy/orden-knyha/img/order-star.webp',-1)","src=V"),
 ("P=lambda x,y:(x+6,y+6)","P=lambda x,y:(x+35,y+119)"),
 ("[(420,68,58),(650,140,62),(752,343,72),(656,568,66),(420,672,62),(188,568,66),(91,345,72),(188,140,62)]",tips),
 ("[(422,24),(800,360),(50,362),(422,735),(690,118),(152,122),(655,630),(200,625)]",st),
 ("save('velich-zhinky-ukrainy/orden-3d',im,alpha,H,MAT,(0,0,w,h)","save('akademiia/ordeny/3d-velich',im,alpha,H,MAT,(20,20,892,892)")])
# ---------- прості картинки, поки вантажиться об'єм ----------
for n,f in(('3d-hippocrates','order-hippocrates'),('3d-velich','velich-zhinky-ukrainy')):
    k=cv2.imread(f'akademiia/ordeny/{n}/c.webp');h=cv2.imread(f'akademiia/ordeny/{n}/h.webp');cv2.imwrite(f'akademiia/ordeny/{f}.webp',cv2.resize(np.dstack([k,h[...,1]]),(640,640),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,84])
