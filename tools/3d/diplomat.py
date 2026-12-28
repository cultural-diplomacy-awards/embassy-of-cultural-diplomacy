"""Почесний знак «Культурний дипломат», відлитий заново: опуклі літери, лавр, глобус-півсфера і скульптурний Гермес
(постать — із власного знака премії, assets/3d-premiia/c.webp). З кореня: python3 tools/3d/diplomat.py"""
import cv2,numpy as np,sys,os
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
W=h=w=1120;C=(560.,560.);cx,cy=C;DR=556.;FR=376.
yy,xx=np.mgrid[:h,:w].astype(np.float32);R=np.hypot(xx-cx,yy-cy);S4=4
rgb=lambda *c:np.float32(c[::-1])
def ramp(t):
    """Чисте золото: від темної бронзи до світлого відблиску."""
    t=np.clip(t,0,1);k=[0,.25,.5,.75,1.];c=[(48,24,6),(122,74,20),(196,138,48),(238,196,104),(255,240,190)]
    return np.dstack([np.interp(t,k,[q[i] for q in c]) for i in(2,1,0)]).astype(np.float32)
def big(draw):
    m=Image.new('L',(W*2,W*2),0);draw(m);return np.asarray(m.resize((W,W),Image.LANCZOS),np.float32)/255
# --- літери по дузі
FT=ImageFont.truetype(FONT:=next(f for f in ['/usr/share/fonts/truetype/google-fonts/ofl/oswald/Oswald[wght].ttf','/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf','/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf'] if os.path.exists(f)),196)
try: FT.set_variation_by_axes([600] if 'Oswald' in FONT else [{b'Weight':700,b'Width':75}.get(x['name'],0) for x in FT.get_variation_axes()])
except Exception as e: print('font',e)
def letters(m):
    s='CULTURAL DIPLOMAT';ad=[FT.getlength(c)*(1 if c!=' ' else 1.35)+15 for c in s];r=452*2;tot=sum(ad)/r;a=-tot/2
    asc=FT.getbbox('H');mid=(asc[1]+asc[3])/2
    for c,d in zip(s,ad):
        t=a+d/2/r;a+=d/r;g=Image.new('L',(400,400),0);ImageDraw.Draw(g).text((200-FT.getlength(c)/2,200-mid),c,255,font=FT)
        g=g.rotate(-np.degrees(t),Image.BICUBIC);x=cx*2+r*np.sin(t);y=cy*2-r*np.cos(t);m.paste(255,(round(x-200),round(y-200)),g)
    print('дуга літер',round(np.degrees(tot)))
let=big(letters)
# --- лавр: дві гілки, листя парами
rib=np.zeros((h,w),np.float32)
def laurel(m):
    d=ImageDraw.Draw(m)
    def leaf(x,y,a,L,wd):
        t=np.linspace(0,1,30);p=wd*np.sin(np.pi*t**.8)**1.1;b=.06*L*np.sin(np.pi*t);u=np.array([np.cos(a),np.sin(a)]);v=np.array([-u[1],u[0]])
        q=[np.array([x,y])+u*L*k+v*(z+e) for k,z,e in zip(t,p,b)]+[np.array([x,y])+u*L*k+v*(z*-1+e) for k,z,e in zip(t[::-1],p[::-1],b[::-1])]
        d.polygon([(float(i[0]*2),float(i[1]*2)) for i in q],255)
        ribs.append([np.array([x,y])+u*L*k+v*e for k,e in zip(t[:-3],b[:-3])])
    for s in(1,-1):
        pt=lambda th,r:(cx+s*r*np.sin(np.radians(180-th)),cy-r*np.cos(np.radians(180-th)))
        stem=[pt(th,466-6*np.sin(th/20)) for th in np.linspace(5,108,60)]
        d.line([(x*2,y*2) for x,y in stem],255,9,joint='curve')
        for i in range(10):
            th=13+i*10.4;x,y=pt(th,466);T=np.array(pt(th+1,466))-np.array(pt(th,466));base=np.arctan2(T[1],T[0]);L=(88 if i else 78)-i*1.8;wd=14.5-i*.35
            leaf(x,y,base+s*.50,L,wd);leaf(x,y,base-s*.50,L,wd)
        x,y=pt(116,466);X,Y=pt(108,466);leaf(X,Y,np.arctan2(y-Y,x-X),62,10)
        q=[pt(t_,r_) for t_,r_ in [(5,466),(1,470),(-3,484),(-6,508),(-7.5,528)]]              # стрічка внизу
        d.line([(x*2,y*2) for x,y in q],255,17,joint='curve')
ribs=[];leaf=big(laurel);rib=lines((h,w),ribs,2,.9)
gold=np.maximum(let,leaf)
# --- глобус: сітка на опуклій кулі
G=[];r0=FR-6
for ph in(-48,-24,0,24,48):
    p=np.radians(ph);l=np.linspace(-np.pi/2,np.pi/2,60);G.append([(cx+r0*np.cos(p)*np.sin(q),cy-r0*np.sin(p)+.20*r0*np.sin(p)*np.cos(q)) for q in l])
for lo in(-62,-30,0,30,62):
    p=np.linspace(-np.pi/2,np.pi/2,80);G.append([(cx+r0*np.sin(np.radians(lo))*np.cos(q),cy-r0*np.sin(q)) for q in p])
wire=lines((h,w),G,7,1.1)*(R<FR)
# --- Гермес
src=cv2.imread('assets/3d-premiia/c.webp');Z=lambda p:np.int32([[(320+x/2.4)*16,(120+y/2.4)*16] for x,y in p])
body=[(495,95),(530,60),(600,55),(680,75),(740,110),(800,145),(838,184),(812,198),(809,214),(830,240),(813,246),(819,256),(811,264),(815,280),(795,296),(778,302),(790,345),(830,372),(858,335),(885,312),(930,314),(978,340),(988,385),(1000,455),(985,508),(940,508),(880,487),(830,492),(760,502),(715,540),(695,590),(700,640),(745,680),(790,720),(824,745),(815,792),(760,797),(680,808),(600,828),(520,858),(480,888),(455,930),(430,988),(405,965),(400,910),(395,885),(330,915),(280,945),(232,975),(212,1010),(207,1060),(196,1120),(186,1170),(172,1225),(150,1242),(118,1232),(112,1195),(122,1140),(126,1070),(136,1010),(160,960),(200,930),(240,888),(286,850),(290,812),(340,768),(385,710),(378,660),(376,590),(430,548),(480,480),(455,400),(470,352),(520,328),(600,300),(640,285),(612,250),(622,205),(560,150)]
arm=[(292,525),(370,478),(430,452),(480,430),(560,440),(545,475),(430,552),(330,588),(290,592)]
cad=[(60,228),(110,235),(130,203),(195,203),(218,250),(210,330),(245,385),(272,405),(278,500),(302,530),(325,585),(330,625),(350,650),(300,700),(258,665),(258,590),(240,532),(180,492),(174,420),(150,372),(90,388),(38,382),(45,285)]
pm=np.zeros(src.shape[:2],np.uint8)
for p in(body,arm): cv2.fillPoly(pm,[Z(p)],255,cv2.LINE_AA,4)
hsv=cv2.cvtColor(src,cv2.COLOR_BGR2HSV);sb=bl(((hsv[:,:,0]>95)&(hsv[:,:,0]<130)&(hsv[:,:,1]>110)).astype(np.float32),.8)
hole=np.zeros_like(pm);cv2.fillPoly(hole,[Z([(318,585),(380,560),(384,650),(350,655)])],1)
sb=np.where(hole>0,sb,sb*(cv2.erode(pm,np.ones((13,13),np.uint8))==0))
pmf=(pm/255.)*(1-sm(.35,.65,sb))
KF=FR/277*.955;Mx=np.float32([[KF,0,cx+4-527*KF],[0,KF,cy-4-393*KF]])
wp=lambda a:cv2.warpAffine(a,Mx,(w,h),flags=cv2.INTER_LANCZOS4)
g0=cv2.cvtColor(src,cv2.COLOR_BGR2GRAY)
g0=cv2.fastNlMeansDenoising(g0,None,9,5,15);L=wp(g0.astype(np.float32)/255)
L=cv2.bilateralFilter(L.astype(np.float32),9,.10,4)
fig=sm(.38,.62,bl(np.clip(wp(pmf.astype(np.float32)),0,1),1.3));fig=bl(comps(fig>.5,1500)*1.,.9)
loc=bl(L*fig,45)/np.maximum(bl(fig,45),.02);tone=np.clip(.55+1.05*(L-loc)+.35*(L-bl(L,3)),0,1)          # вирівняне світло
d=cv2.distanceTransform((fig>.5).astype(np.uint8),cv2.DIST_L2,5)
TX=lambda x,y:(KF*(320+x/2.4)+Mx[0,2],KF*(120+y/2.4)+Mx[1,2]);KZ=KF/2.4
def cap(a,b,ra,rb,z):
    """М'яз: заокруглена форма між двома точками."""
    A=np.array(TX(*a));B=np.array(TX(*b));v=B-A;t=np.clip(((xx-A[0])*v[0]+(yy-A[1])*v[1])/(v@v),0,1)
    q=np.hypot(xx-A[0]-t*v[0],yy-A[1]-t*v[1])/((ra+(rb-ra)*t)*KZ);return z*np.sqrt(np.clip(1-q*q,0,1))
parts=[((745,225),(735,240),92,80,22),((735,290),(700,350),62,62,15),((690,360),(570,600),135,105,20),
 ((545,385),(440,490),66,48,21),((440,490),(300,560),48,28,18),((770,385),(955,480),66,46,20),((955,470),(905,345),46,48,24),
 ((590,690),(790,755),100,60,25),((790,770),(520,835),50,34,17),((500,840),(425,960),42,24,17),
 ((480,740),(320,860),92,56,19),((320,860),(195,975),56,34,17),((175,985),(148,1210),42,30,18)]
vol=np.zeros((h,w),np.float32)
for q in parts: vol=np.maximum(vol,cap(*q))
vol=bl(vol,2.2)
limb=np.zeros((h,w),np.float32)
for q in [((450,480),(300,560),48,34,1),((840,400),(955,480),60,52,1),((955,470),(905,345),50,50,1),((690,730),(800,760),66,56,1),((800,770),(560,826),46,34,1),((420,800),(320,860),70,60,1),((320,860),(195,975),60,40,1),((175,985),(148,1210),60,50,1),((790,235),(800,270),34,34,1)]: limb=np.maximum(limb,cap(*q)>0)
limb=bl(limb,9)*fig;keep=1-.84*limb                                    # тіло гладке, складки лишаються на хітоні
det=(bl(L,3.)-bl(L,18))*keep;fine=(bl(L,1.5)-bl(L,6))*keep
figH=(19+.45*bl(18*np.sqrt(np.clip(1-(1-np.clip(d/30,0,1))**2,0,1)),2.)+vol+13*det+3*fine)
face=lines((h,w),[[TX(*p) for p in q] for q in [[(772,222),(792,218),(804,222)],[(796,263),(812,261)],[(800,241),(812,246)],[(700,190),(760,186),(832,190)],[(745,300),(778,300)]]],3,.9)
figH-=4.5*face
crease=lines((h,w),[[TX(*p) for p in q] for q in [[(800,778),(730,778),(660,775),(590,762)],[(560,800),(610,740),(640,690)],[(455,700),(440,745),(400,790)],[(775,372),(800,400),(790,440)],[(500,400),(520,440),(505,480)],[(905,395),(925,420),(960,425)],[(900,350),(925,372),(965,378)],[(200,985),(170,1000),(128,1000)],[(196,1040),(160,1050),(126,1046)],[(192,1090),(155,1098),(122,1092)]]],4,1.4)
figH-=3.6*crease
tex=np.clip(.5+(.6*(bl(L,1.4)-loc))*keep,0,1)
# --- промальоване: кадуцей зі зміями і крилами, пір'я на сандалії
ex=np.zeros((h,w),np.float32);exH=ex.copy()
def add(m,z,hh,rm):
    global ex,exH
    v=z+inflate(m,hh,rm,.8);k=m;exH=np.maximum(exH,np.where(k>.02,v,0));ex=np.maximum(ex,k)
def feather(x,y,ang,LL,wd,z):
    t=np.linspace(0,1,30);p=wd*np.sin(np.pi*t**.62)**.8;u=np.array([np.cos(ang),np.sin(ang)]);v=np.array([-u[1],u[0]]);o=np.array([x,y])
    q=np.array([o+u*LL*k+v*e for k,e in zip(t,p)]+[o+u*LL*k-v*e for k,e in zip(t[::-1],p[::-1])])
    m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.int32(np.round(q*16))],255,cv2.LINE_AA,4);m=bl(m/255.,.7)
    add(m,z,8,7);rr=lines((h,w),[[o+u*LL*.08,o+u*LL*.85]],2,.8)*m;exH[:]=exH-2.2*rr
T0=np.array(TX(118,262));T1=np.array(TX(345,700));u=T1-T0;LN=np.hypot(*u);u/=LN;v=np.array([-u[1],u[0]])
for sg in(1,-1):                                                      # крила розкриті вгору від вершини жезла
    for i,(a_,l_) in enumerate([(100,62),(78,70),(56,66)]):
        an=np.arctan2(-u[1],-u[0])+sg*np.radians(a_);o=T0+u*20;feather(o[0],o[1],an,l_,10.5,22+i*3)
add(lines((h,w),[[T0,T1]],9,.8),24,8,5)
tt=np.linspace(0,1,90)
for sg in(1,-1):
    q=[T0+u*(26+(LN*.60)*k)+v*sg*np.cos(k*np.pi*3.5)*(21-11*k) for k in tt]
    m=lines((h,w),[q],10,.8);wv=sum(np.exp(-(((xx-(T0+u*(26+LN*.6*k))[0])*u[0]+(yy-(T0+u*(26+LN*.6*k))[1])*u[1])/9)**2) for k in [(sg>0)*1/7+n_*2/7*2+ .0 for n_ in range(3)])
    add(m,25+3*np.clip(wv,0,1),9,6)
    hd=q[0]+v*(-sg)*0;mm=1-sm(7,8.5,np.hypot(xx-hd[0],yy-hd[1]));add(bl(mm,.6),27,9,8)
q=np.hypot(xx-T0[0],yy-T0[1]);add(bl(1-sm(11,12.5,q),.6),27,13,11)
AN=TX(178,1000)
for a_,l_ in[(-150,46),(-128,64),(-107,74)]: feather(AN[0],AN[1],np.radians(a_),l_,9.5,24)
hand=np.maximum(cap((330,545),(296,568),34,30,1),0);hand=sm(.1,.4,hand)*fig   # кисть поверх жезла
ex=ex*(1-hand)
figH=np.where(hand>.05,figH*1+9*hand,figH)
figH=figH*(1-ex)+ex*np.maximum(exH,0);tex=tex*(1-ex)+.55*ex;fig=np.maximum(fig,ex)
figH=bl(figH,.6);d=cv2.distanceTransform((fig>.5).astype(np.uint8),cv2.DIST_L2,5)
nx=cv2.Sobel(bl(figH,1.),cv2.CV_32F,1,0)/8;ny=cv2.Sobel(bl(figH,1.),cv2.CV_32F,0,1)/8;nn=np.sqrt(1+nx*nx+ny*ny)
shd=np.clip((nx*.45+ny*.75+.55)/nn,-.3,1.3)                               # ліпне світло згори ліворуч
occ=np.clip((bl(figH,9)-figH)*.045,0,.35)                              # темрява в заглибинах
tone=np.clip(.20+.72*shd+.55*(tex-.5)-occ,0,1)
# --- висоти
ld=cv2.distanceTransform((let>.5).astype(np.uint8),cv2.DIST_L2,5);fd=cv2.distanceTransform((leaf>.5).astype(np.uint8),cv2.DIST_L2,5)
ring=12+bl(12*sm(0,5.5,ld),.7)+bl(11*np.sqrt(np.clip(1-(1-np.clip(fd/13,0,1))**2,0,1)),.8)-2.6*rib
ring=np.maximum(ring,torus(R,DR-10,11,12,27));ring=np.maximum(ring,torus(R,FR+6,9,12,27))
dome=5+17*np.sqrt(np.clip(1-(R/(FR+30))**2,0,1))
field=dome+5*wire;field=field*(1-fig)+fig*np.maximum(figH,dome+4)
fm=1-sm(-1.5,1.5,R-FR+2);H=ring*(1-fm)+fm*field
H=bl(H,.7);H=np.where(R>DR-2,9,H)
# --- колір
ena=np.ones((h,w,3),np.float32)*rgb(250,246,236)
sh=1-.30*np.clip(bl(np.roll(gold,(4,3),(0,1)),4)-gold,0,1)
col=ena*sh[:,:,None]
gx=cv2.Sobel(bl(H,1.2),cv2.CV_32F,1,0)/8;gy=cv2.Sobel(bl(H,1.2),cv2.CV_32F,0,1)/8
lgt=np.clip(.62+.17*(gx*.5+gy*.85)*(R<DR-3),0,1)
gc=ramp(np.clip(lgt-.16*rib,.12,1))
gt=ramp(np.clip(lgt*.86,.12,1))                                        # літери трохи темніші — чітко читаються на білому
col=col*(1-leaf[:,:,None])+gc*leaf[:,:,None];col=col*(1-let[:,:,None])+gt*let[:,:,None]
edge=bl(gold,1.6)*(1-gold);col*=(1-.45*edge)[:,:,None]
rim=np.maximum(1-sm(9.5,11.5,abs(R-(DR-10))),1-sm(7.5,9.5,abs(R-(FR+6))));rim=np.where(R>DR-10,1,rim);col=col*(1-rim[:,:,None])+gc*rim[:,:,None]
u=np.clip(R/FR,0,1);sea=(1-u**2)[:,:,None]*rgb(38,150,226)+(u**2)[:,:,None]*rgb(8,72,150)
sea*=(1-.55*np.clip(bl(np.roll(fig,(11,8),(0,1)),8),0,1))[:,:,None]    # тінь від постаті
sea=sea*(1-wire[:,:,None])+ramp(.72+0*wire)*wire[:,:,None]
fc=ramp(tone*(.55+.45*sm(0,5,d)))
sea=sea*(1-fig[:,:,None])+fc*fig[:,:,None]
col=col*(1-fm[:,:,None])+sea*fm[:,:,None];im=np.clip(col,0,255).astype(np.uint8)
alpha=bl(np.clip(DR-R+.5,0,1),.8)
MAT=bl(np.where(R<FR-2,(1-fig)*(1-wire),(1-gold)*(1-rim)),.6)
P=[(330,205),(560,104),(790,205),(155,600),(965,600),(560,1050)]
save('cultural-diplomat/3d',im,alpha,H,MAT,(0,0,w,h),C,[[*p,.075,3.+i*.45,round(i*.37%1,2),'g'] for i,p in enumerate(P)],
     depth=34,rings=[],side=round(DR+.4,1),lift=8,metal=[.86,.63,.28],back=[.84,.64,.34])
o=np.dstack([im,(alpha*255).astype(np.uint8)]);cv2.imwrite('cultural-diplomat/znak-3d.webp',cv2.resize(o,(800,800),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,90])
cv2.imwrite('/tmp/p.png',np.hstack([im,cv2.cvtColor((H*4).clip(0,255).astype(np.uint8),8)]))
