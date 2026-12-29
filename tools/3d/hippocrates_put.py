"""Рівний (симетричний) Орден Гіппократа — всюди, де він стоїть картинкою. З кореня, після tools/3d/hippocrates.py:
python3 tools/3d/hippocrates_put.py      (знак береться з карт order-hippocrates/3d/)
Обкладинки й картки: старий знак закрито тканиною самої обкладинки, на його місце стає рівний."""
import cv2,numpy as np
D='order-hippocrates/'
c=cv2.imread(D+'3d/c.webp');h=cv2.imread(D+'3d/h.webp')
Z=np.dstack([c,h[:,:,1]]).astype(np.float32)
Q=lambda q:[cv2.IMWRITE_WEBP_QUALITY,q]
def zn(n):
    p=Z.copy();p[:,:,:3]*=p[:,:,3:]/255;p=cv2.resize(p,(n,n),interpolation=cv2.INTER_AREA);a=p[:,:,3:]
    p[:,:,:3]=np.where(a>0,p[:,:,:3]*255/np.maximum(a,1),0);return p.clip(0,255)
def paste(im,cx,cy,n,shadow=.5):
    s=zn(n);H,W=im.shape[:2];M=np.float32([[1,0,cx-n/2],[0,1,cy-n/2]]);a=s[:,:,3]/255
    pm=cv2.warpAffine(s[:,:,:3]*a[:,:,None],M,(W,H));A=cv2.warpAffine(a,M,(W,H))[:,:,None]
    M[1,2]+=n*.02;sh=cv2.GaussianBlur(cv2.warpAffine(a,M,(W,H)),(0,0),n*.022)[:,:,None]
    return ((im*(1-shadow*sh))*(1-A)+pm).clip(0,255)
def velvet(w,h_):
    y,x=np.mgrid[:h_,:w].astype(np.float32);r=np.hypot((x-w*.5)/w,(y-h_*.42)/h_);t=np.clip(r/.75,0,1)[:,:,None]
    n=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(h_,w)).astype(np.float32),(0,0),1.1)[:,:,None]*4
    return (np.float32([26,10,112])*(1-t)+np.float32([10,2,44])*t+n*np.float32([.4,.3,1])).clip(0,255)
def clean(im,cx,cy,r,dy=0):
    """Тканина замість старого знака: тон — з країв, фактура — з сусіднього місця (dy)."""
    H,W=im.shape[:2];y,x=np.mgrid[:H,:W];d=np.hypot(x-cx,y-cy);m=(d<r).astype(np.uint8)
    k=.25;lo=cv2.inpaint(cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA),cv2.resize(cv2.dilate(m,np.ones((9,9))),None,fx=k,fy=k,interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA)
    lo=cv2.GaussianBlur(cv2.resize(lo,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32),(0,0),max(6,r*.16))
    if dy:
        f=im.astype(np.float32);t=f-cv2.GaussianBlur(f,(0,0),6);x0,x1,y0,y1=dy;p=t[y0:y1,x0:x1]
        p=np.vstack([p,p[::-1]]);p=np.hstack([p,p[:,::-1]]);lo+=np.tile(p,(H//p.shape[0]+1,W//p.shape[1]+1,1))[:H,:W]
    w=1-np.clip((d-(r-6))/6,0,1)[:,:,None];return im*(1-w)+lo*w
if __name__=='__main__':
    # картинки Ордена
    cv2.imwrite(D+'order.jpg',paste(velvet(900,800),450,400,770),[1,92])
    cv2.imwrite(D+'order-square.jpg',paste(velvet(760,760),380,380,716),[1,92])
    cv2.imwrite('assets/nav/hip.webp',paste(velvet(192,192),96,96,182,.4),Q(92))
    cv2.imwrite('planka/i/order-hippocrates/order.jpg',cv2.resize(paste(velvet(192,172),96,86,166,.4),(48,43),interpolation=cv2.INTER_AREA),[1,92])
    cv2.imwrite('planka/i/cut-hip.webp',zn(420),Q(92))
    cv2.imwrite(D+'knyha/img/order-star.webp',zn(760),Q(92));cv2.imwrite(D+'knyha/img/star-icon.png',zn(128).round().astype(np.uint8))
    im=cv2.imread(D+'og-v2.jpg').astype(np.float32);y,x=np.mgrid[:630,:1200];r=np.hypot(x-599.5,y-174.5)
    w=np.clip(142-r,0,1)[:,:,None];v=im.copy();v[29:321,454:746]=velvet(292,292);v=paste(v,599.5,174.5,268,.4);cv2.imwrite(D+'og-v3.jpg',im*(1-w)+v*w,[1,93])
    # обкладинки альманаху (бібліотека) і картки посилань
    for l in('uk','en'):
        p=f'embassy/biblioteka/covers/hippocrates-{l}.webp';cv2.imwrite(p,paste(clean(cv2.imread(p),243,281,146,(100,380,46,88)),243,281,256),Q(92))
        o=D+'knyha/og/'+('en/' if l=='en' else '')
        cv2.imwrite(o+'book.jpg',paste(clean(cv2.imread(o+'book.jpg'),611.5,244,122),611.5,244,220),[1,93])
        for s in('yevhen-markin','nazarii-melnyk'): cv2.imwrite(o+s+'.jpg',paste(clean(cv2.imread(o+s+'.jpg'),874,104,52),874,104,92),[1,93])
