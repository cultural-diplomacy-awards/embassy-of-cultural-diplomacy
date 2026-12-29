# Альманах із рисунка Романа: вирізає книгу, ставить справжній Орден у медальйон і литий золотий напис трьома мовами
import sys;sys.path.insert(0,'/tmp/w/r')
import numpy as np,cv2
from PIL import Image
R='/home/claude/embassy-of-cultural-diplomacy/';O=R+'order-nine-muses/khram/'
TX=dict(uk=('АЛЬМАНАХ','ОРДЕН ДЕВ’ЯТИ МУЗ'),en=('ALMANAC','ORDER OF THE NINE MUSES'),fr=('ALMANACH','ORDRE DES NEUF MUSES'),el=('ΑΛΜΑΝΑΚ','ΤΑΓΜΑ ΤΩΝ ΕΝΝΕΑ ΜΟΥΣΩΝ'))
def letters():
    from playwright.sync_api import sync_playwright
    t=open('/tmp/w/lyt.html').read().replace('TXT',''.join(f'<div><h1 data-lyti data-lyti-max="120" data-lyti-mob="120" id="{l}{i}">{x}</h1></div>' for l,v in TX.items() for i,x in enumerate(v)))
    open(R+'_l.html','w').write(t)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox']);g=b.new_page(viewport={'width':2600,'height':1800});g.goto('http://localhost:8765/_l.html');g.wait_for_timeout(2500)
        for l in TX:
            for i in(0,1): g.locator(f'#{l}{i} + .lyt').screenshot(path=f'/tmp/w/al/{l}{i}.png',omit_background=True)
        b.close()
    import os;os.remove(R+'_l.html')
def alpha():
    a=cv2.imread(R+'tools/khram_muz/malunky/almanakh.jpg');H,W=a.shape[:2];m=np.full((H,W),cv2.GC_BGD,'u1')
    out=[(130,168),(664,140),(740,158),(738,340),(752,345),(752,440),(740,440),(740,738),(752,740),(752,832),(738,832),(738,1022),(664,1052),(130,1012)]
    cv2.fillPoly(m,[np.int32(out)],cv2.GC_PR_FGD);inn=[(144,184),(655,158),(727,176),(727,1006),(660,1016),(655,1034),(144,998)];cv2.fillPoly(m,[np.int32(inn)],cv2.GC_FGD);cv2.rectangle(m,(650,356),(738,424),cv2.GC_FGD,-1);cv2.rectangle(m,(650,756),(738,816),cv2.GC_FGD,-1)
    for p in([(667,1023),(732,1013),(762,1013),(762,1070),(667,1070)],[(667,130),(745,130),(745,165),(667,164)]): cv2.fillPoly(m,[np.int32(p)],cv2.GC_BGD)
    b=np.zeros((1,65));f=np.zeros((1,65));cv2.grabCut(a,m,None,b,f,6,cv2.GC_INIT_WITH_MASK);k=((m==1)|(m==3)).astype('u1');k=cv2.medianBlur(cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5))),7)
    return cv2.cvtColor(a,cv2.COLOR_BGR2RGB),k
S=1.6
Q=np.float32([[165,178],[662,150],[662,1043],[165,1005]]);FW,FH=570,860  # площина обкладинки
HM=cv2.getPerspectiveTransform(np.float32([[0,0],[FW,0],[FW,FH],[0,FH]]),Q)
flat=lambda x,y:cv2.perspectiveTransform(np.float32([[[x,y]]]),np.linalg.inv(HM))[0,0]
def put(base,im,cx,cy,w,sh=(3,5,4,.75),gain=1.):
    """im RGBA, центр (cx,cy) на рисунку, ширина w у площині обкладинки"""
    im=np.asarray(im).astype('f4')/255;ih,iw=im.shape[:2];c=flat(cx,cy);k=w/iw
    A=np.float32([[k,0,c[0]-w/2],[0,k,c[1]-ih*k/2],[0,0,1]]);M=np.diag([S,S,1.])@HM@A;H,W=base.shape[:2]
    pm=im.copy();pm[...,:3]*=pm[...,3:];r=max(1,1/(k*S)/1.0)
    if r>1.3: pm=cv2.GaussianBlur(pm,(0,0),r*.38)
    g=cv2.warpPerspective(pm,M,(W,H),flags=cv2.INTER_AREA if r>2 else cv2.INTER_CUBIC);g=np.clip(g,0,1);al=g[...,3:]
    d=cv2.GaussianBlur(cv2.warpAffine(al[...,0],np.float32([[1,0,sh[0]*S],[0,1,sh[1]*S]]),(W,H)),(0,0),sh[2]*S)[...,None]*sh[3]
    return base*(1-d*(1-al))*(1-al)+g[...,:3]*gain
def build():
    a,k=alpha();H,W=int(a.shape[0]*S),int(a.shape[1]*S);b=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC).astype('f4')/255
    al=np.clip((cv2.GaussianBlur(cv2.resize(k.astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),1.6)-.5)/.4,0,1)
    g=(b-.5)*1.06+.5;b=np.clip(g*np.array([1.05,1.01,1.0]),0,1)
    o=Image.open(R+'order-nine-muses/khram/orden.webp').convert('RGBA');bb=o.getbbox();o=o.crop(bb)
    # Орден: яскраве тепле золото; білі камені й срібні ключі лишаються білими
    q=np.asarray(o).astype('f4')/255;c=q[...,:3];mx=c.max(-1);mn=c.min(-1);sat=(mx-mn)/(mx+1e-4);L=c@np.array([.35,.5,.15],'f4')
    t=np.clip((L-.03)/.62,0,1)**.98;xs=[0,.25,.5,.75,1.];ramp=np.stack([np.interp(t,xs,v) for v in((.10,.55,.93,1.0,1.0),(.03,.29,.62,.84,.96),(.0,.03,.08,.26,.66))],-1)
    w=np.clip((sat-.16)/.16,0,1)[...,None]*.25;q[...,:3]=np.clip(np.clip(c*1.02,0,1)*(1-w)+ramp*w,0,1);o=Image.fromarray((q*255).astype('u1'),'RGBA')
    # медальйон під Орденом темніший, синій оксамит — щоб золото сяяло
    Y,X=np.mgrid[0:H,0:W].astype('f4');d=np.sqrt(((X/S-405)/97)**2+((Y/S-503)/115)**2);sh=np.clip((1.02-d)/.10,0,1)[...,None];b=b*(1-sh)+(b.mean(-1,keepdims=True)*np.array([.16,.24,.62])+np.array([.004,.012,.05]))*sh
    base=put(b,o,405,503,OW,sh=(3,6,5,.95),gain=1.05)
    for l in TX:
        c=base
        for i,(y,w) in enumerate(((781,1),(866,1))):
            t=Image.open(f'/tmp/w/al/{l}{i}.png');t=t.crop(t.getbbox());w=min(330 if i==0 else 322,(74 if i==0 else 34)*t.width/t.height);c=put(c,t,409,y,w,sh=(2,3,2.2,.9))
        x0,y0,x1,y1=[int(v*S) for v in(124,132,760,1060)];u=(np.clip(c,0,1)*255+.5).astype('u1');Image.fromarray(np.dstack([u,(al*255).astype('u1')])[y0:y1,x0:x1]).save(O+f'almanakh-{l}.webp',quality=86,method=6)
OW=272
if __name__=='__main__':
    if '-l' in sys.argv: letters()
    build()
