"""Медаль «Заслужений митець України»: чітка відливка за світлиною власника. З кореня: python3 tools/3d/zasluzhenyi.py
zasluzhenyi/3d — медаль зі стрічкою (квадратний кадр), zasluzhenyi/3d-disk — сама медаль (планка, «Наші нагороди»)."""
import cv2,numpy as np,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
import zasluzhenyi_svg as Z
from playwright.sync_api import sync_playwright
pw=sync_playwright().start();br=pw.chromium.launch();pg=br.new_page()
def ramp(t):
    t=np.clip(t,0,1);k=[0,.22,.48,.74,1.];c=[(62,32,6),(138,86,20),(210,152,52),(247,208,112),(255,246,204)]
    return np.dstack([np.interp(t,k,[q[i] for q in c]) for i in(2,1,0)]).astype(np.float32)
def make(out,N,M,rad,cx,cy,full):
    k=rad/Z.R
    def m(svg,raw=False):
        body=svg if raw else f'<g transform="translate({cx-Z.CX*k} {cy-Z.CY*k}) scale({k})">{svg}</g>'
        pg.set_viewport_size({'width':N,'height':M});pg.set_content(f'<body style="margin:0;background:#000"><svg width="{N}" height="{M}" style="display:block">{body}</svg>');pg.wait_for_timeout(150)
        return cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),0).astype(np.float32)/255
    I=lambda s:m(Z.inside(s,738))
    yy,xx=np.mgrid[:M,:N].astype(np.float32);Rr=np.hypot(xx-cx,yy-cy);q=rad/594
    disk=np.clip(rad-Rr+.5,0,1)
    lin=I(Z.col(Z.ear_lines()+Z.bars()));pan=I(Z.col('<path fill="#fff" d="M202 0H572V1400H202Z"/>'))
    txt=I(Z.text());blue=I(Z.paths(Z.BLUE));yel=I(Z.paths(Z.YEL));wir=I(Z.wires())
    en=np.clip(blue+yel,0,1)*(1-wir)
    dt=lambda a:cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5)
    rim=1-sm(0,2,(rad-30*q)-Rr);
    H=11-3*pan*1.
    H=H+bl(8*sm(0,4*q,dt(lin)),.7)+bl(11*sm(0,5*q,dt(txt)),.7)
    H=np.where(np.clip(blue+yel,0,1)>.5,12+1.5*en,H)+0
    H=np.maximum(H,17*(wir>.4)+(5*(wir>.4) if full else 0));H=np.maximum(H,torus(Rr,rad-15*q,16*q,9,40 if full else 26)*(rim>.02))
    H=bl(H,.8)*(disk>.3);gold=np.clip(lin+txt+wir+rim,0,1)
    A=disk;MAT=en*(1-rim);tex=np.zeros((M,N),np.float32)
    rng=np.random.default_rng(4);grain=bl(rng.standard_normal((M,N)),1.1)
    if full:
        X=lambda v:cx+v*rad;Y=lambda v:cy+v*rad
        rb=m(f'<rect x="{X(-.8)}" y="{Y(-2.76)}" width="{1.6*rad}" height="{1.06*rad}" fill="#fff"/>',1)
        fr=m(f'<g fill="none" stroke="#fff" stroke-linejoin="round" stroke-width="{.075*rad}">'+''.join(f'<path d="M{X(-.835)} {Y(a)}V{Y(b)}H{X(.835)}V{Y(a)}"/>' for a,b in((-1.86,-1.68),(-2.6,-2.78)))+'</g>',1)
        yk=m(f'<path fill="#fff" fill-rule="evenodd" d="M{X(-.30)} {Y(-1.67)}C{X(-.15)} {Y(-1.6)} {X(-.16)} {Y(-1.45)} {X(-.14)} {Y(-1.37)}A{.14*rad} {.14*rad} 0 0 0 {X(.14)} {Y(-1.37)}C{X(.16)} {Y(-1.45)} {X(.15)} {Y(-1.6)} {X(.30)} {Y(-1.67)}ZM{X(-.055)} {Y(-1.37)}a{.055*rad} {.055*rad} 0 1 0 {.11*rad} 0a{.055*rad} {.055*rad} 0 1 0 {-.11*rad} 0Z"/>',1)
        lp=m(f'<circle cx="{X(0)}" cy="{Y(-1.06)}" r="{.085*rad}" fill="none" stroke="#fff" stroke-width="{.062*rad}"/>',1)*(1-disk)
        lk=m(f'<ellipse cx="{X(0)}" cy="{Y(-1.215)}" rx="{.052*rad}" ry="{.165*rad}" fill="none" stroke="#fff" stroke-width="{.045*rad}"/>',1)
        rb2=rb*(1-fr);rib=np.sin((yy-Y(-2.76))/(.036*rad)*2*np.pi)
        H=np.where(rb2>.5,12+2*rib,H)
        for a,z in((fr,34),(yk,26),(lp,32),(lk,42)): H=np.maximum(H,bl(inflate(a,z,20,.8),.5)*(a>.2))
        A=np.maximum.reduce([A,rb,fr,yk,lp,lk]);g2=np.maximum.reduce([fr,yk,lp,lk]);gold=np.maximum(gold,g2);MAT=np.maximum(MAT*(1-g2),rb2)
    HH=bl(H,1.);gx=cv2.Sobel(HH,cv2.CV_32F,1,0)/8;gy=cv2.Sobel(HH,cv2.CV_32F,0,1)/8
    l=.60+.16*(gx*.55+gy*.85)
    ang=(xx-cx)*.6+(yy-cy)*.8;field=.385+.12*np.cos(ang/rad*2.6+.6)+.012*grain
    base=np.where(gold>.5,.74+.16*(gx*.55+gy*.85),field+.14*(gx*.55+gy*.85))-.15*pan*(1-np.clip(lin,0,1))*(disk>0)
    occ=np.clip(bl(gold,3.5*q)-gold,0,1);base-=.34*occ*(gold<.5)
    col=ramp(np.clip(base,.03,1))
    def put(c,mask):
        nonlocal col;col=col*(1-mask[:,:,None])+np.float32(c[::-1])[None,None]*mask[:,:,None]
    sh=(1-.0*rim)
    put((22,142,222),blue*(1-wir)*(1-rim)*disk);put((255,200,20),yel*(1-blue)*(1-wir)*(1-rim)*disk)
    if full:
        half=sm(-1,1,xx-cx)[:,:,None];c=np.float32([200,104,16])*(1-half)+np.float32([26,184,252])*half
        c=c*(.90+.13*rib+.035*np.sin(xx/(.022*rad)*2*np.pi)+.02*grain)[:,:,None]
        c*=(1-.35*np.clip(bl(fr,7)-fr*.0,0,1))[:,:,None];col=col*(1-rb2[:,:,None])+c*rb2[:,:,None]
    im=np.clip(col,0,255).astype(np.uint8);A=bl(A,.6)
    P=[(-.62,-.72),(.80,-.55),(.93,.36),(-.86,.42),(.02,-.955)]
    st=[[cx+x*rad,cy+y*rad,.10 if full else .08,3.1+i*.5,round(i*.37%1,2),'g'] for i,(x,y) in enumerate(P)]
    cfg=dict(depth=66 if full else 32,rings=[],metal=[.88,.64,.24],back=[.84,.64,.3])
    if not full: cfg.update(side=round(rad+.4,1),lift=8)
    save(out,im,A,H,MAT,(0,0,N,M),(N/2,M/2) if full else (cx,cy),st,k=1.9 if full else 1.1,**cfg)
    if full:  # чіткість: нормалі без втрат, а висота для сітки згладжена — краї літер без зубців
        nx=cv2.Sobel(H,cv2.CV_32F,1,0)/8;ny=cv2.Sobel(H,cv2.CV_32F,0,1)/8;n=np.dstack([-nx*1.9,ny*1.9,np.ones_like(H)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
        cv2.imwrite(out+'/n.webp',((n*.5+.5)*255).round().astype(np.uint8)[:,:,::-1],[cv2.IMWRITE_WEBP_QUALITY,101])
        h=cv2.imread(out+'/h.webp');h[:,:,0]=np.clip(bl(np.where(A>.5,H,9),3.)*4,0,255).round();cv2.imwrite(out+'/h.webp',h,[cv2.IMWRITE_WEBP_QUALITY,101])
        cv2.imwrite(out+'/c.webp',im,[cv2.IMWRITE_WEBP_QUALITY,96])
    return np.dstack([im,(A*255).astype(np.uint8)])
d=make('zasluzhenyi/3d-disk',1200,1200,594,600,600,False)
f=make('zasluzhenyi/3d',1260,2340,600,630,1722,True)
W=[cv2.IMWRITE_WEBP_QUALITY,92];rs=lambda a,s:cv2.resize(a,s,interpolation=cv2.INTER_AREA)
cv2.imwrite('zasluzhenyi/medal-disk.webp',rs(d,(900,900)),W);cv2.imwrite('zasluzhenyi/medal-2.webp',f,W)
cv2.imwrite('/tmp/disk.png',d);cv2.imwrite('/tmp/full.png',f)
b=lambda a:(a[:,:,:3]*(a[:,:,3:]/255.)+np.float32([60,24,14])*(1-a[:,:,3:]/255.)).astype(np.uint8)
cv2.imwrite('/tmp/prev.png',np.hstack([rs(b(d),(1000,1000)),rs(b(f),(538,1000))]));br.close();pw.stop()
