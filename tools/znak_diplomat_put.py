"""Новий знак «Культурний дипломат» (cultural-diplomat/znak-3d.webp) в усі зображення, де він показаний. З кореня: python3 tools/znak_diplomat_put.py
Видані документи (посвідчення, дипломи) не змінюються."""
import cv2,numpy as np
Z=cv2.imread('cultural-diplomat/znak-3d.webp',-1).astype(np.float32);a=Z[...,3]>128;ys,xs=np.where(a)
z0=((xs.min()+xs.max())/2,(ys.min()+ys.max())/2,(xs.max()-xs.min()+1)/2)
def warp(ch,W,H,cx,cy,R):
    s=R/z0[2]
    if s<1: ch=cv2.GaussianBlur(ch,(0,0),max(.01,.45/s-.35)) if s<.75 else ch
    return cv2.warpAffine(ch,np.float32([[s,0,cx-s*z0[0]],[0,s,cy-s*z0[1]]]),(W,H),flags=cv2.INTER_CUBIC)
def lay(W,H,cx,cy,R):
    al=np.clip(warp(Z[...,3],W,H,cx,cy,R)/255,0,1)[...,None]
    return np.clip(warp(Z[...,:3]*Z[...,3:]/255,W,H,cx,cy,R)/np.maximum(al,1e-3),0,255),al
def put(src,dst,cx,cy,R,case=False,light=1.,q=92):
    im=cv2.imread(src,-1);A=im[...,3:] if im.shape[2]==4 else None;o=im[...,:3].astype(np.float32);H,W=o.shape[:2]
    c,al=lay(W,H,cx,cy,R);Y,X=np.mgrid[:H,:W].astype(np.float32);u=(X-cx)/R;v=(Y-cy)/R;k=R/243
    if case:
        sh=np.zeros((H,W),np.float32);cv2.circle(sh,(round(cx+5*k),round(cy+13*k)),round(R+1),1,-1,cv2.LINE_AA);o*=1-.62*cv2.GaussianBlur(sh,(0,0),9*k)[...,None]
        for j in range(9,0,-1):
            m=np.clip(warp(Z[...,3],W,H,cx+j*.32*k,cy+j*.85*k,R)/255,0,1)[...,None];t=.5+.5*np.sin(np.arctan2(v,u)*5+1);o=o*(1-m)+np.float32([38,96,150])*(.55+.55*t[...,None])*m
        gold=np.clip((c[...,2]-c[...,0])/120,0,1);b=np.exp(-((u*.8+v*.6+.35)/.16)**2)+.6*np.exp(-((u*.8+v*.6-.55)/.1)**2)
        c=c*np.clip(1.02-.05*u-.10*v,.8,1.12)[...,None]*np.float32([.955,.965,.985])*light+(gold*b*c.mean(2)/255*95)[...,None]*np.float32([.62,.9,1])
    o=np.clip(o*(1-al)+np.clip(c,0,255)*al,0,255).astype(np.uint8)
    if A is not None:o=np.dstack([o,A])
    cv2.imwrite(dst,o,[cv2.IMWRITE_WEBP_QUALITY if dst.endswith('webp') else 1,q])
def plain(dst,n,bg=None):
    c,al=lay(n,n,(n-1)/2,(n-1)/2,n/2-.5)
    o=np.dstack([c,al*255]) if bg is None else c*al+np.float32(bg)*(1-al)
    cv2.imwrite(dst,np.clip(o,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92] if dst.endswith('webp') else ([1,92] if dst.endswith('jpg') else [16,9]))
if __name__=='__main__':
    for f,n in [('cultural-diplomat/medal.png',600),('media/cultural-diplomat-badge.png',560),('planka/i/cultural-diplomat/medal.png',360),('assets/nav/sign.webp',192),('assets/icons/badge-cd.png',160),('knyha/img/badge-icon.png',96),('knyha/img/badge.webp',600)]: plain(f,n)
    L='laureates/volodymyr-horianskyi/'
    plain(L+'sign-round.jpg',1080,(22,17,122))
    put(L+'sign.jpg',L+'sign.jpg',443,489,384,True)
    put(L+'og.jpg',L+'og2.jpg',600.5,159.7,141)
    put('laureates/yevheniia-holovachova/badge-case.png','laureates/yevheniia-holovachova/badge-case.png',294.5,731,171,True)
    put('cultural-diplomat/og2.jpg','cultural-diplomat/og3.jpg',599.7,149.7,121)
    put('cultural-diplomat/award-set.jpg','cultural-diplomat/award-set.jpg',1062.3,451.8,64,True,.93)
    for l,dy,ey in(('uk',0,0),('en',3,-2.5)):
        c=f'embassy/biblioteka/covers/cd-{l}.webp';put(c,c,241,237.3+dy,107.5)
        b='knyha/og/'+('en/' if l=='en' else '')+'book.jpg';put(b,b,610,236.8+ey,91.5)
