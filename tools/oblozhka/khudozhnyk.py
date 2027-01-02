"""Матеріали обкладинок альманахів -> assets/oblozhka/. З кореня: python3 tools/oblozhka/khudozhnyk.py [litery]
Рами, шкіра з тисненням і нижні прикраси — з малюнків Романа (hip.jpg, star.jpg, velich.jpg): вирівняно анфас, золото відділено від шкіри.
Літери — литі золоті, ті самі, що на сайтах (assets/lyti/)."""
import cv2,numpy as np,json,re,sys,os
O='assets/oblozhka/';T='tools/oblozhka/'
W,H=1240,1720
def flat(f,q):
    im=cv2.imread(T+f);b=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
    return cv2.warpPerspective(b,cv2.getPerspectiveTransform(np.float32(q)*2,np.float32([(0,0),(W,0),(W,H),(0,H)])),(W,H),flags=cv2.INTER_CUBIC)
def bl(a,s): return cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
def comps(m,mn):
    n,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8));k=np.zeros(n,np.uint8);k[1:]=s[1:,4]>=mn;return k[l]
def web(n,im,q=86): cv2.imwrite(O+n+'.webp',im.clip(0,255).round().astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,q])
def gold(im,red):
    f=bl(im,1.1);B,G,R=cv2.split(f)
    return ((G>.58*R)&(R-B>34)&(G-B>14)&(R>66)) if red else ((R>B*1.12)&(R>48))
def grain(im,g,seed=1,n=96):
    """Зерно шкіри з найчистішого клаптика малюнка, без повторів (випадковий шум крізь цей клаптик)."""
    f=im.astype(np.float32).mean(2);t=f-bl(f,7);best=None
    for y in range(120,H-220,24):
        for x in range(130,W-230,24):
            if g[y-14:y+n+14,x-14:x+n+14].any(): continue
            v=t[y:y+n,x:x+n].std();c=abs(v-6.);best=min(best or (9e9,0,0),(c,y,x))
    if not best: return grain(im,g,seed,n//2)
    _,y,x=best;q=t[y:y+n,x:x+n];w=np.outer(np.hanning(n),np.hanning(n));k=q*w;k-=k.mean()
    r=np.random.default_rng(seed).normal(0,1,(H,W)).astype(np.float32);o=cv2.filter2D(r,-1,k.astype(np.float32));return o/o.std()*min(q.std(),6.5)
def heal(im,m,tex):
    """Шкіра замість золота: тон — з країв, зерно — з чистого місця."""
    m=cv2.dilate(m.astype(np.uint8),np.ones((13,13),np.uint8));m=np.maximum(m,cv2.warpAffine(m,np.float32([[1,0,6],[0,1,10]]),(W,H)))
    k=.125;lo=cv2.inpaint(cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA),(cv2.resize(m.astype(np.float32),None,fx=k,fy=k,interpolation=cv2.INTER_AREA)>.02).astype(np.uint8),9,cv2.INPAINT_TELEA)
    lo=bl(cv2.resize(lo,(W,H),interpolation=cv2.INTER_CUBIC),16);f=im.astype(np.float32);v=lo/np.maximum(lo.mean(2,keepdims=True),1)
    a=bl(m,4)[:,:,None];return f*(1-a)+(lo+tex[:,:,None]*v)*a
def materials():
    yy,xx=np.mgrid[:H,:W];edge=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy))
    cfg={'hip':dict(f='hip.jpg',q=[(108,163),(692,104),(812,935),(180,1003)],red=1,side=112,cor=318,star=(625,862,356),orn=(170,1070,1325,1610)),
         'star':dict(f='star.jpg',q=[(114,103),(769,103),(769,1060),(114,1060)],red=0,side=118,cor=352,star=(620,822,380),orn=(350,900,1300,1535)),
         'velich':dict(f='velich.jpg',q=[(134,124),(764,124),(764,1036),(134,1036)],red=1,side=112,cor=300,kadr=(274,962,413,1350),keep=[(120,277,500,1260),(957,1115,500,1260)],orn=(320,915,1435,1545))}
    for n,c in cfg.items():
        im=flat(c['f'],c['q']);g=gold(im,c['red']).astype(np.uint8);s,k=c['side'],c['cor']
        # рама: золото, з'єднане з краями
        zone=(edge<s)|((np.minimum(xx,W-1-xx)<k)&(np.minimum(yy,H-1-yy)<k))
        fm=((g>0)&zone).astype(np.uint8);fm=cv2.morphologyEx(cv2.copyMakeBorder(fm,30,30,30,30,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))[30:-30,30:-30]
        fm=comps(fm,30000);inv=comps(1-fm,3000 if n!='star' else 90000);fm=1-inv
        fm=cv2.morphologyEx(fm.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8));a=np.clip(bl(fm,1.2),0,1)
        web('rama-'+n,np.dstack([im,a*255]),88)
        # нижня прикраса
        x0,x1,y0,y1=c['orn'];ox=(edge>s+4)&~((np.minimum(xx,W-1-xx)<k+8)&(np.minimum(yy,H-1-yy)<k-60))
        o=(g>0)&ox
        if n=='velich': o|=(im[:,:,2]>105)&(im[:,:,2]>im[:,:,1]*2.6)&((yy-1480)**2<60**2)   # рубінові ягоди
        om=np.zeros_like(g);om[y0:y1,x0:x1]=o[y0:y1,x0:x1];om=comps(cv2.morphologyEx(om,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),300)
        orn=np.dstack([np.clip(im*1.12,0,255),np.clip(bl(om,1.),0,1)*255])[y0:y1,x0:x1];web('orn-'+n,orn,90)
        if n=='hip':
            L=orn[:,:448].copy();L[:,405:,3]*=0;L[:,:,3]*=comps(L[:,:,3]>90,1500);L=L[:,:410];web('orn-lavr',np.hstack([L,L[:,::-1]]),90)
        # шкіра з тисненням
        if 'star' in c:
            cx,cy,r=c['star'];d=np.hypot(xx-cx,yy-cy);st=((g>0)|(cv2.cvtColor(im,6)>105))&(d<r);st[d<r*.72]=1;st=cv2.morphologyEx(st.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
        else:
            x0,x1,y0,y1=c['kadr'];st=np.zeros_like(g);st[y0:y1,x0:x1]=1
            w=im[y0:y1,x0:x1];hx=(36,(x1-x0)-38);hy=(56,(y1-y0)-50);al=np.ones(w.shape[:2],np.float32)*0
            gm=g[y0:y1,x0:x1].copy();gm[hy[0]:hy[1],hx[0]:hx[1]]=1;gm=cv2.morphologyEx(gm,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8));gm=comps(gm,20000);gm=1-comps(1-gm,200);al=np.clip(bl(gm,1.),0,1);al[hy[0]:hy[1],hx[0]:hx[1]]=0
            web('kadr-velich',np.dstack([w,al*255]),90);print('kadr',w.shape,hx,hy)
        rest=(g>0).astype(np.uint8);rest=cv2.morphologyEx(rest,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));rest=np.maximum(rest,cv2.dilate(om,np.ones((9,9),np.uint8)))
        for x0,x1,y0,y1 in c.get('keep',[]): rest[y0:y1,x0:x1]=0
        if 'star' in c:                                                 # дрібні сузір'я на глобусі лишаються
            tiny=((g>0)&(d<560)&(d>=r)).astype(np.uint8);tiny=tiny&~comps(tiny,900).astype(np.uint8) if n=='star' else tiny*0
            rest[(tiny>0)&(yy>560)&(yy<1200)]=0
        tex=grain(im,cv2.dilate(np.maximum(rest,st),np.ones((9,9),np.uint8)));wall=np.maximum(cv2.dilate(fm,np.ones((31,31),np.uint8)),(edge<s+16).astype(np.uint8))
        sk=heal(im,np.maximum(np.maximum(st,rest),wall),tex)
        web('shkira-'+n,cv2.resize(sk,(720,1000),interpolation=cv2.INTER_AREA),82)
        if n=='star':                                                   # гладка шкіра інших кольорів
            sp=bl(np.random.default_rng(5).normal(0,1,(H//8,W//8)),5);sp=cv2.resize(sp/sp.std(),(W,H),interpolation=cv2.INTER_CUBIC)
            v=np.hypot((xx-W*.5)/W,(yy-H*.42)/H);base=np.clip(1.15-1.0*v,.35,1.2)+.07*sp+tex/80.
            cy=H*.5;ang=np.arctan2(yy-cy,xx-W*.5);ray=(np.cos(ang*24)>.9).astype(np.float32);d2=np.hypot(xx-W*.5,yy-cy);ray=bl(ray*(d2>250)*(d2<620),2.)
            base+=(cv2.warpAffine(ray,np.float32([[1,0,2],[0,1,3]]),(W,H))-ray)*.22+ray*.03
            for key,col in COL.items():
                c3=np.float32(col[::-1]);web('shkira-'+key,cv2.resize(np.clip(base,.18,1.5)[:,:,None]*c3+np.clip(base-1.05,0,1)[:,:,None]*60,(720,1000),interpolation=cv2.INTER_AREA),80)
COL={'mytets':(112,64,24),'akademiia':(134,52,26)}
ONLY=[a for a in sys.argv[1:] if a!='litery']
K=json.loads(re.search(r'window\.LYTI=(\{.*\});?',open('assets/lyti/karta.js',encoding='utf8').read(),re.S)[1])
PIC={}
def ch(c):
    g=K['g'][c];PIC.setdefault(g[0],cv2.imread(f'assets/lyti/{g[0]}.webp',-1));return g,PIC[g[0]][g[2]:g[2]+K['h'],g[1]:g[1]+g[3]].astype(np.float32)
def ln(t): return sum(K['g'][c][5] if c!=' ' else .32 for c in t)
def block(rows,w=1000):
    """rows: [(текст, найбільший кегль, частка ширини)] -> RGBA"""
    y=0;P=[];HI='ЇЙЁҐ'
    ems=[min(e,(w*f-12)/ln(t)) for t,e,f in rows]
    for i,(t,_,_) in enumerate(rows):
        e=ems[i];y+=e*(.98 if any(c in HI for c in t) else .84) if i==0 else e*(.92+(.12 if any(c in HI for c in t) else 0))+ems[i-1]*(.24 if any(c in 'ДЦЩ' for c in rows[i-1][0]) else .16);P.append(y)
    h=int(y+ems[-1]*.36);o=np.zeros((h,w,4),np.float32)
    for (t,_,_),e,b in zip(rows,ems,P):
        k=e/K['em'];x=(w-ln(t)*e)/2
        for c in t:
            if c==' ': x+=.32*e;continue
            g,im=ch(c);im=im.copy();im[:,:,:3]*=im[:,:,3:]/255
            M=np.float32([[k,0,x-g[4]*k],[0,k,b-K['top']*e]]);x+=g[5]*e
            if k<1: im=cv2.GaussianBlur(im,(0,0),max(.01,.32*(1/k-1)+.01))
            s=cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_CUBIC).clip(0,255);o=s+o*(1-s[:,:,3:]/255)
    a=o[:,:,3:];o[:,:,:3]=np.where(a>1,o[:,:,:3]*255/np.maximum(a,1),0);return o
def up(small,*big): return [(s,66,.96) for s in (small if isinstance(small,tuple) else (small,)) if s]+[(b,150,1) for b in big]
def dn(sub,big): return [(big,150,.92)]+([(sub,74,.94)] if sub else [])
UZ='ВСЕСВІТНІЙ ОРДЕН ЗОЛОТОЇ ЗІРКИ';WG='WORLD ORDER OF THE GOLDEN STAR';A,B='АЛЬМАНАХ','ALMANAC'
one=lambda b,s:[(b+' '+s,150,1)]
TXT={
'hip':dict(uk=(up(UZ,'ГІППОКРАТА','«ГРАНД ДОКТОР»'),one(A,'КАВАЛЕРІВ')),en=(up(WG,'OF HIPPOCRATES','“GRAND DOCTOR”'),one(B,'OF THE HOLDERS'))),
'star':dict(uk=(up(UZ,'КУЛЬТУРНОЇ','ДИПЛОМАТІЇ'),one(A,'КАВАЛЕРІВ')),en=(up(WG,'OF CULTURAL','DIPLOMACY'),one(B,'OF THE HOLDERS'))),
'credo':dict(uk=(up(UZ,'«КРЕДО»'),one(A,'КАВАЛЕРІВ')),en=(up(WG,'“CREDO”'),one(B,'OF THE HOLDERS'))),
'cd':dict(uk=(up('МІЖНАРОДНА ПРЕМІЯ','«КУЛЬТУРНА','ДИПЛОМАТІЯ»'),one(A,'ЛАУРЕАТІВ')),en=(up('INTERNATIONAL AWARD','“CULTURAL','DIPLOMACY”'),one(B,'OF THE LAUREATES'))),
'velich':dict(uk=(up('МІЖНАРОДНА ПРЕМІЯ','«ВЕЛИЧ ЖІНКИ','УКРАЇНИ»'),one(A,'ЛАУРЕАТОК')),en=(up('INTERNATIONAL AWARD','“GREATNESS OF THE','WOMAN OF UKRAINE”'),one(B,'OF THE LAUREATES'))),
'vorder':dict(uk=(up('ВСЕСВІТНІЙ ОРДЕН','«ВЕЛИЧ ЖІНКИ','УКРАЇНИ»'),dn('КАВАЛЕРОК',A)),en=(up('WORLD ORDER','“GREATNESS OF THE','WOMAN OF UKRAINE”'),dn('OF THE HOLDERS',B))),
'grandees':dict(uk=(up('ВСЕСВІТНІЙ ОРДЕН','«ГРАНДИ','ОДЕСИ»'),dn('',A)),en=(up('WORLD ORDER','“GRANDEES','OF ODESSA”'),dn('',B))),
'ecoart':dict(uk=(up('ВСЕСВІТНІЙ ОРДЕН','ECOART'),dn('',A)),en=(up('WORLD ORDER OF','ECOART'),dn('',B))),
'mytets':dict(uk=(up('ПОЧЕСНЕ ЗВАННЯ','«ЗАСЛУЖЕНИЙ','МИТЕЦЬ УКРАЇНИ»'),[('ЗОЛОТИЙ',150,1),(A,150,1),('ЛАУРЕАТІВ',86,.6)]),en=(up('HONORARY TITLE','“HONOURED ARTIST','OF UKRAINE”'),[('GOLDEN',150,1),(B,150,1),('OF THE LAUREATES',86,.7)])),
'akademiia':dict(uk=(up('ГРОМАДСЬКА ОРГАНІЗАЦІЯ','АКАДЕМІЯ','АРКАДІЯ'),dn('СУЗІР’Я ЛАУРЕАТІВ',A)),en=(up('PUBLIC ORGANIZATION','ACADEMY','ARCADIA'),dn('OF THE LAUREATES',B))),
'muses':dict(uk=(up('ГЕРАЛЬДИЧНИЙ ОРДЕН','ДЕВ’ЯТИ МУЗ'),dn('',A)),en=(up('HERALDIC ORDER OF THE','NINE MUSES'),dn('',B)),fr=(up('ORDRE HÉRALDIQUE DES','NEUF MUSES'),dn('','ALMANACH')),el=(up('ΕΡΑΛΔΙΚΟ ΤΑΓΜΑ ΤΩΝ','ΕΝΝΕΑ ΜΟΥΣΩΝ'),dn('','ΑΛΜΑΝΑΚ')))}
ORG={'uk':'ГО «ПОСОЛЬСТВО КУЛЬТУРНОЇ ДИПЛОМАТІЇ»','en':'NGO “EMBASSY OF CULTURAL DIPLOMACY”','fr':'ONG «AMBASSADE DE LA DIPLOMATIE CULTURELLE»','el':'ΜΚΟ «ΠΡΕΣΒΕΙΑ ΠΟΛΙΤΙΣΤΙΚΗΣ ΔΙΠΛΩΜΑΤΙΑΣ»'}
# назва організації у два рядки — більша (поле og у K в oblozhka.js)
ORG2={'mytets':{'uk':('ГО «ПОСОЛЬСТВО','КУЛЬТУРНОЇ ДИПЛОМАТІЇ»'),'en':('NGO “EMBASSY OF','CULTURAL DIPLOMACY”')}}
def litery():
    for k,v in TXT.items():
        for l,(u,d) in v.items():
            web(f'{k}-{l}-1',block(u),90);web(f'{k}-{l}-2',block(d),90)
    for k,v in ORG2.items():
        for l,(a,b) in v.items(): web(f'{k}-org-{l}',block([(a,72,1),(b,88,1)]),92)
    for l,t in ORG.items(): web('org-'+l,block([(t,60,1)]),90)
# ---------- малюнки Романа цілком: ART[ключ], усі координати — пікселі знімка ----------
# q — кути рами; t1, t2, org — де стоять написи (стираються, замість них литі літери); band — рядки без оздоб: їх можна розтягнути, щоб книга була вищою;
# c, d — центр і поперечник місця під Орден; clr — що стерти під ним: ("k",радіус) чи ("r",прямокутник); kam — камені, що мерехтять
ART={
'hip':dict(f='hip.jpg',q=[(108,163),(692,104),(812,935),(180,1003)],flat=1,red=1,c=(625,862),d=700,clr=('k',352),t1=(150,195,1090,480),t2=(235,1238,1010,1312),org=None,band=[(185,500),(1225,1325)],kam=[(110,105),(1135,110),(105,1615),(1130,1612),(620,1350)]),
'star':dict(f='star.jpg',q=[(114,103),(769,103),(769,1060),(114,1060)],red=0,c=(441,560),d=392,stars=46,clr=('k',204),t1=(200,232,682,332),t2=(238,776,644,816),org=(272,957,608,985),band=[(215,345),(765,825)],kam=[(166,146),(711,146),(163,1012),(720,1012),(441,842)]),
'velich':dict(f='velich.jpg',q=[(134,124),(764,124),(764,1036),(134,1036)],red=1,c=(449,591),d=300,kadr=1,clr=('r',(268,338,628,842)),t1=(205,215,692,330),t2=(280,842,616,880),org=(300,950,600,975),band=[(200,335),(842,885),(940,980)],
  kam=[(248,505),(255,625),(250,640),(262,520),(247,745),(256,765),(640,505),(645,520),(640,625),(638,745),(330,925),(343,932),(556,925),(570,932)]),
'vorder':dict(f='vorder.jpg',q=[(138,150),(740,150),(740,1014),(138,1014)],red=1,c=(440,578),d=292,clr=('k',84),t1=(262,230,628,452),t2=(320,704,554,792),org=(268,920,606,960),erase=[(265,230,614,331),(246,336,628,398),(320,398,558,450)],band=[(225,400),(700,795)],
  kam=[(166,187),(222,234),(236,186),(174,246),(657,187),(641,184),(712,250),(702,178),(175,910),(178,968),(205,984),(700,912),(696,965),(642,972),(438,808),(405,900),(438,903),(470,900),(376,845),(500,845)]),
'credo':dict(f='credo.jpg',q=[(130,137),(756,137),(756,1022),(130,1022)],red=0,c=(443,570),d=330,clr=None,t1=(212,268,674,426),t2=(254,692,632,728),org=(282,924,604,950),erase=[(212,268,674,352),(292,352,596,426)],band=[(255,430),(655,740)],kam=[(175,182),(711,182),(175,976),(711,976)],stars=90),
'muses':dict(f='muses.jpg',q=[(122,96),(778,96),(778,1062),(122,1062)],red=0,c=(449,588),d=322,clr=None,t1=(232,205,670,362),t2=(344,770,552,808),org=(272,955,626,980),erase=[(244,206,652,278),(232,262,672,338),(232,338,284,362),(636,330,672,352)],band=[(205,335),(748,812),(942,985)],
  kam=[(150,124),(749,124),(150,1032),(749,1032)],zk=[(260,420),(303,393),(347,372),(395,359),(449,352),(502,359),(550,373),(595,394),(637,420)]),
'grandees':dict(f='grandees.jpg',q=[(118,122),(748,122),(748,1034),(118,1034)],red=0,c=(434,583),d=345,clr=None,t1=(212,240,652,372),t2=(318,774,548,820),org=(252,940,614,970),erase=[(260,242,604,312),(212,318,652,372)],band=[(248,400),(768,822)],
  kam=[(163,169),(701,169),(163,985),(701,985)],zkk=.8,zk=[(290,851),(303,868),(327,888),(277,873),(299,908),(318,905),(535,882),(560,848),(575,870),(590,870),(548,905),(570,900)]),
'ecoart':dict(f='ecoart.jpg',q=[(134,122),(730,122),(730,1038),(134,1038)],red=0,c=(432,585),d=378,clr=None,t1=(226,238,638,384),t2=(308,776,556,820),org=(266,938,600,966),erase=[(226,238,638,324),(280,318,586,386)],band=[(245,400),(765,822)],
  kam=[(189,177),(675,177),(189,981),(675,981)],zkk=.75,zk=[(385,858),(402,870),(420,884),(445,884),(463,870),(480,858),(400,912),(432,872),(466,912),(410,895),(455,895)]),
'cd':dict(f='cd.jpg',q=[(134,140),(732,140),(732,980),(134,980)],red=0,c=(431,592),d=250,kadr=1,clr=None,t1=(264,262,600,434),t2=(264,748,600,782),org=(272,932,594,960),erase=[(264,262,600,330),(264,334,600,434)],band=[(440,742)],
  kam=[(161,168),(703,168),(161,949),(703,949)],zkk=.8,zk=[(405,843),(418,834),(448,848),(462,838),(398,885),(430,905),(466,893),(480,857)])}
AW,AH,AM=1240,1720,(24,28)
def art(n,c):
    raw=cv2.imread(T+c['f']);b=cv2.resize(raw,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);mx,my=AM;w,h=AW+2*mx,AH+2*my
    M1=cv2.getPerspectiveTransform(np.float32(c['q']),np.float32([(mx,my),(mx+AW,my),(mx+AW,my+AH),(mx,my+AH)]))
    im=cv2.warpPerspective(b,M1@np.diag([.5,.5,1.]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    fl=c.get('flat')                                             # координати вже в розправленому малюнку
    P=(lambda x,y:(x+mx,y+my)) if fl else (lambda x,y:tuple(cv2.perspectiveTransform(np.float32([[(x,y)]]),M1)[0,0]))
    yy,xx=np.mgrid[:h,:w];g=gold(im,c['red']).astype(np.uint8);m=np.zeros((h,w),np.uint8);R=lambda r:[int(v) for v in (*P(r[0],r[1]),*P(r[2],r[3]))]
    for r in (c.get('erase') or [c['t1']])+[c['t2']]+([c['org']] if c['org'] else []):
        x0,y0,x1,y1=R(r);lum=im.mean(2);loc=bl(im,14).mean(2);z=((g>0)|(lum>loc+16))[y0:y1,x0:x1];m[y0:y1,x0:x1]|=z.astype(np.uint8)
    cx,cy=P(*c['c'])
    if not c['clr']: pass
    elif c['clr'][0]=='k':
        rr=c['clr'][1]*(1 if fl else AW/(c['q'][1][0]-c['q'][0][0]));d=np.hypot(xx-cx,(yy-cy));z=((g>0)|(cv2.cvtColor(im,6)>92))&(d<rr);z=cv2.morphologyEx(z.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((11,11),np.uint8));z[d<rr*(.7 if n!='vorder' else 0)]=1;z=comps(z,2500);m|=z
    else: x0,y0,x1,y1=R(c['clr'][1]);m[y0:y1,x0:x1]=1
    m=cv2.dilate(m,np.ones((9,9),np.uint8));bad=np.maximum(cv2.dilate(g,np.ones((25,25),np.uint8)),m)     # тон беремо лише зі шкіри, не з золота
    global W,H;W,H=w,h
    tex=grain(im,cv2.dilate(g|m,np.ones((5,5),np.uint8)))
    k=.125;f=im.astype(np.float32);sm_=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);bs=(cv2.resize(bad.astype(np.float32),(sm_.shape[1],sm_.shape[0]),interpolation=cv2.INTER_AREA)>.02).astype(np.uint8)
    bs[-1:]=0;ok=(1-bs).astype(np.float32);num=np.zeros(sm_.shape,np.float32);den=np.zeros(bs.shape,np.float32)
    for sg,wt in((5,1.),(14,.05),(40,.002)): num+=bl(sm_*ok[:,:,None],sg)*wt;den+=bl(ok,sg)*wt                 # плавний тон навколишньої шкіри
    lo=bl(cv2.resize(num/np.maximum(den,1e-6)[:,:,None],(w,h),interpolation=cv2.INTER_CUBIC),8)
    m2=np.maximum(m,cv2.warpAffine(m,np.float32([[1,0,5],[0,1,8]]),(w,h)));a=bl(m2,3.5)[:,:,None]
    o=f*(1-a)+(lo+.75*tex[:,:,None]*(lo/np.maximum(lo.mean(2,keepdims=True),1)))*a
    o0=o.copy()
    # вища книга: рядки без оздоб розтягуються більше, з оздобами — ледь
    TH=int(w*1.655);dens=np.zeros(h,np.float32)
    for y0,y1 in c['band']: dens[int(P(449,y0)[1]):int(P(449,y1)[1])]=1
    dens=cv2.GaussianBlur(dens[None,:],(0,0),22)[0];base=1.075;extra=(TH-base*h)/dens.sum();pos=np.cumsum(base+extra*dens);pos*=TH/pos[-1]
    src=np.interp(np.arange(TH),pos,np.arange(h)).astype(np.float32);print(n,'розтяг смуг',round(float(base+extra),2))
    o=cv2.remap(o.astype(np.float32),np.tile(np.arange(w,dtype=np.float32),(TH,1)),np.tile(src[:,None],(1,w)),cv2.INTER_CUBIC)
    web('art-'+n,cv2.resize(o,(900,round(900*TH/w)),interpolation=cv2.INTER_AREA),86)
    pc=lambda x,y:[round(float(x)/w*100,2),round(float(np.interp(y,np.arange(h),pos))/TH*100,2)]
    def box(r):
        x0,y0,x1,y1=R(r);return [round((x1-x0)/w*100,1),*pc((x0+x1)/2,y0),pc(0,y1)[1]]
    sc=1/w*100*(1 if fl else AW/(c['q'][1][0]-c['q'][0][0]))
    zir=[[*pc(*P(*z)),j%8,c.get('zkk',1.7)] for j,z in enumerate(c.get('zk',[]))]
    if c.get('stars'):                                            # зірки сузір'їв: яскраві цятки малюнка, кожна зі справжнім зоряним кольором
        L=o0.mean(2);hp=L-bl(o0,7).mean(2);R0=c['d']/2*(AW/(c['q'][1][0]-c['q'][0][0]))*.97;pk=(hp==cv2.dilate(hp,np.ones((23,23),np.uint8)))&(hp>34)
        pk&=(np.hypot(xx-cx,yy-cy)>R0)&(np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy))>118);y0,y1=int(h*.14),int(h*.86);pk&=~(((np.minimum(xx,w-xx)<330)&(np.minimum(yy,h-yy)<330)))
        if n=='credo': X0,Y0,X1,Y1=R((348,762,538,922));pk[Y0:Y1,X0:X1]=0
        else: pk&=np.hypot(xx-cx,yy-cy)<R0*1.36
        P_=[(hp[y,x],x,y) for y,x in zip(*np.nonzero(pk))];P_.sort(reverse=True);rg=np.random.default_rng(7)
        for v,x,y in P_[:c['stars']]: zir.append([*pc(x,y),int(rg.choice(8,p=[.16,.16,.14,.12,.1,.12,.12,.08])),round(float(np.clip(v/150,.45,1.15)),2)])
        print('зірок',len(zir),'з',len(P_))
    return dict(zir=zir,m=[*pc(cx,cy),round(c['d']*sc,1)],t1=box(c['t1']),t2=box(c['t2']),org=box(c['org']) if c['org'] else None,kam=[pc(*P(*p)) for p in c['kam']],kadr=c.get('kadr',0))
def arts():
    J=O+'karta.js';old={}
    if os.path.exists(J): old=json.loads(open(J,encoding='utf8').read().split('=',1)[1].rstrip(';\n'))
    for n,c in ART.items():
        if ONLY and n not in ONLY: continue
        old[n]=art(n,c)
    open(J,'w',encoding='utf8').write('window.OBKM='+json.dumps(old,separators=(',',':'))+';\n')
if __name__=='__main__':
    if 'litery' not in sys.argv:
        if not ONLY: materials()
        arts()
    litery();print(sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'КБ',len(os.listdir(O)))
