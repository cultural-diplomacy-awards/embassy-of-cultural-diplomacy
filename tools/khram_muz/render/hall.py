from muses import *
import rt
def hexring(r,y): 
    a=np.arange(6)*np.pi/3+np.pi/6; return np.stack([r*np.cos(a),np.full(6,y),r*np.sin(a)],1)
def hexl(s,pr,m,X): s.grid(tr(np.stack([hexring(r,y) for r,y in pr]),X),m,cv=True,flat=True)
def lantern(s,X):
    """Ліхтар Ордена: чаша-основа, шість колонок, свічка, білий камінь у полум'ї, купол і шишка. Висота ≈ 2.02"""
    G=GOLD
    s.lathe([(1e-4,0),(.36,0),(.38,.02),(.37,.05),(.27,.075),(.24,.11),(.27,.135),(.25,.16),(.20,.18),(.22,.21),(.33,.26),(.44,.33),(.47,.37)],G,X,seg=96)
    hexl(s,[(.47,.36),(.54,.38),(.56,.41),(.56,.445),(.52,.47),(.50,.49),(1e-4,.49)],G,X)
    for i in range(6):
        a=i*np.pi/3+np.pi/6;c=np.array([.455*np.cos(a),0,.455*np.sin(a)]);XX=(X[0],np.asarray(X[0])@c+X[1])
        s.lathe([(.045,.49),(.05,.51),(.036,.53),(.030,.55),(.028,.80),(.029,1.13),(.036,1.16),(.052,1.19),(.05,1.21)],G,XX,seg=36,flute=lambda t,y:1+.10*np.cos(t*9)*((y>.55)&(y<1.14)))
        b=a+np.pi/6 # лавровий рельєф у нижній частині граней
        ap=.455*np.cos(np.pi/6);n=np.array([np.cos(b),0,np.sin(b)]);t=np.array([-np.sin(b),0,np.cos(b)]);o=n*ap
        u=np.linspace(-.2,.2,30);s.tube(tr(o+t*u[:,None]+np.array([0,1,0])*(.60+.012*np.cos(u*30))[:,None],X),.009,G,seg=8);s.tube(tr(o+t*u[:,None]+np.array([0,.505,0]),X),.012,G,seg=8);s.tube(tr(o+t*u[:,None]+np.array([0,1.13,0]),X),.012,G,seg=8)
        for k in range(7): x=(k-3)*.055;s.sphere(tr((o+t*x+[0,.552,0])[None],X)[0],(.016,.030,.016),G,seg=12)
        z=np.linspace(0,np.pi,24);s.tube(tr(o+t*(.18*np.cos(z))[:,None]+np.array([0,1,0])*(1.13-.10*np.sin(z))[:,None]*0+np.array([0,1,0])*(1.02+.10*np.sin(z))[:,None],X),.009,G,seg=8)
    hexl(s,[(1e-4,1.205),(.50,1.205),(.52,1.215),(.58,1.235),(.60,1.265),(.57,1.29),(.545,1.30),(.36,1.43),(.21,1.52),(.20,1.55),(.23,1.565),(.23,1.585),(.17,1.60)],G,X)
    for i in range(6):
        a=i*np.pi/3+np.pi/6;p=np.array([[r*np.cos(a),y,r*np.sin(a)] for r,y in((.55,1.30),(.36,1.435),(.21,1.525))]);s.tube(tr(p,X),.014,G,seg=8)
    s.lathe([(.16,1.58),(.13,1.62),(.15,1.64),(.15,1.66),(.10,1.68)],G,X,seg=60)
    # шишка: луски двома спіралями
    N=210;h=.36
    prof=lambda t:.155*np.sin(np.pi*np.clip(.16+.84*t,0,1))**.8+.004
    s.lathe([(prof(t)*.93,1.665+h*t) for t in np.linspace(0,.995,30)],G,X,seg=48)
    for i in range(N):
        t=(i+.5)/N;t=t**.9;a=i*2.399963;r=prof(t)*.95;d=np.array([np.cos(a),.35-.2*(1-t)*0+.8*t,np.sin(a)]);d/=np.linalg.norm(d);sz=.033*(1-.45*t)
        s.sphere(tr(np.array([[r*np.cos(a),1.665+h*t,r*np.sin(a)]]),X)[0],(sz*.95,sz*.95,sz*.95),G,seg=8)
    # свічка в золотій чаші й камінь
    s.lathe([(1e-4,.49),(.17,.49),(.18,.51),(.13,.53)],G,X,seg=48);s.lathe([(.115,.52),(.118,.56),(.115,.76),(.108,.785),(.09,.79),(1e-4,.775)],5,X,seg=48,flute=lambda t,y:1+.012*np.sin(t*5+y*9))
def column(s,x,z,h=5.2,r=.36,seg=96,cap=True):
    X=(np.eye(3),(x,0,z));s.box((x,.08,z),(r*1.42,.08,r*1.42),STONE)
    s.lathe([(r*1.36,.16),(r*1.42,.20),(r*1.40,.27),(r*1.18,.30),(r*1.15,.35),(r*1.26,.39),(r*1.24,.44),(r*1.05,.48)],STONE,X,seg=64)
    y=np.linspace(.48,h-.55,40);k=(y-.48)/(h-1.03);s.lathe(list(zip(r*(1-.15*k**1.6),y)),STONE,X,seg=20*12,flute=lambda t,y:1-.085*np.abs(np.sin(t*10))**.8)
    t=h-.55;s.lathe([(r*.88,t),(r*.95,t+.03),(r*.88,t+.06),(r*1.12,t+.15),(r*1.0,t+.18)],STONE,X,seg=64)
    a=np.linspace(0,5.2*np.pi,150);R=r*.50*np.exp(-a*.105)
    for q in(-1,1):
        for zz in(-1,1): s.tube(np.stack([x+q*(r*1.08+R*np.sin(a)),t+.10+0*a+R*np.cos(a)*1.0-.02,np.full(150,z+zz*r*.98)],1),.034*np.exp(-a*.05),STONE,seg=8)
        s.lathe([(1e-4,-r*.97),(r*.47,-r*.97),(r*.34,0),(r*.47,r*.97),(1e-4,r*.97)],STONE,(np.array([[1,0,0],[0,0,-1],[0,1,0]]),(x+q*r*1.08,t+.08,z)),seg=40)
    s.box((x,t+.27,z),(r*1.15,.06,r*1.0),STONE);s.box((x,t+.38,z),(r*1.5,.06,r*1.25),STONE)
FL=[]
def hall():
    """внутрішній зал: дві колонади, стіна з нішею, Ліхтар на постаменті"""
    s=S();FL.clear()
    s.grid(np.array([[[-9,0,-14.],[9,0,-14]],[[-9,0,14],[9,0,14]]])[:, :],4,flat=True)
    H=5.2
    for i in range(6):
        z=2.6-i*2.5
        for q in(-1,1): column(s,q*3.05,z)
    for q in(-1,1):
        s.box((q*3.05,H+.22,-4),(.46,.22,9.5),STONE);s.box((q*3.05,H+.62,-4),(.42,.20,9.5),STONE);s.box((q*3.05,H+.90,-4),(.62,.08,9.5),STONE)
        for z in np.arange(4.5,-13,-.28): s.box((q*2.60,H+.76,z),(.06,.055,.08),STONE)
        s.box((q*5.6,3.5,-4),(.3,3.6,10),WALL)
    # кесонна стеля
    for i in range(-3,4):
        s.box((i*.98,H+1.02,-4),(.10,.12,9.5),WOOD)
    for z in np.arange(4.5,-13,-1.05): s.box((0,H+1.06,z),(6,.12,.10),WOOD)
    s.box((0,H+1.35,-4),(6,.08,10),WOOD)
    for i in range(-3,3):
        for z in np.arange(4,-12.5,-1.05): 
            if z>-12.4: s.sphere((i*.98+.49,H+1.27,z-.02),(.10,.04,.10),GOLD,seg=10)
    # стіна з аркою в глибині
    s.box((0,3.5,-12.9),(6,3.6,.3),WALL)
    th=np.linspace(0,np.pi,60);
    for r0,z0,m in((1.75,.16,STONE),(1.62,.10,GOLD)):
        pth=np.concatenate([[[r0,0,-12.5]],np.stack([r0*np.cos(th),2.9+r0*np.sin(th),0*th-12.5],1),[[-r0,0,-12.5]]]);s.tube(pth,z0,m,seg=16)
    # сходинки й постамент Ліхтаря
    z0=-4.6
    for r,y,h in((2.05,.07,.07),(1.68,.21,.07),(1.32,.35,.07)): s.lathe([(1e-4,y+h),(r-.02,y+h),(r,y+h-.02),(r,y-h)],STONE,(np.eye(3),(0,0,z0)),seg=120)
    s.lathe([(.62,.42),(.66,.46),(.64,.52),(.52,.57),(.48,.62),(.45,1.05),(.48,1.10),(.60,1.16),(.63,1.20),(.62,1.24),(1e-4,1.24)],STONE,(np.eye(3),(0,0,z0)),seg=96,flute=lambda t,y:1-.05*np.abs(np.sin(t*12))*((y>.62)&(y<1.05)))
    lantern(s,(rot(0,np.pi/6,0),(0,1.24,z0)))
    # дев'ять світильників півколом довкола
    for i in range(9):
        a=np.radians(200+i*17.5) if 0 else np.radians(-8+i*24.5); x=1.52*np.cos(a);z=z0-1.52*np.sin(a)*.9 
        X=(np.eye(3)*.9,(x,.42*0+.28,z)) 
        s.lathe([(1e-4,0),(.13,0),(.12,.025),(.03,.05),(.022,.09),(.02,.55),(.035,.58),(.03,.61),(.09,.66),(.125,.71),(.115,.71),(1e-4,.67)],BR,X,seg=36);FL.append((x,.28+.9*.72,z,.10))
    # великі чаші між колонами
    for q in(-1,1):
        for z in(1.35,-3.65+0,-8.65):
            X=(np.eye(3),(q*2.55,0,z+0.0));s.lathe([(1e-4,.0),(.26,0),(.25,.05),(.09,.10),(.05,.2),(.04,.8),(.07,.9),(.05,1.0),(.08,1.12),(.26,1.24),(.36,1.36),(.38,1.42),(.35,1.42),(.22,1.33),(1e-4,1.30)],BR,X,seg=56);FL.append((q*2.55,1.40,z,.30))
    return s,z0
def proj(p,eye,look,fov,W,H):
    eye=np.array(eye,float);f=np.array(look,float)-eye;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f);k=np.tan(np.radians(fov)/2);d=np.array(p)-eye;z=d@f;return (.5+d@r/z/k/2*H/W,.5-d@u/z/k/2,1/z/k/2)
def lights(z0):
    L=[[0,1.24+.95,z0+.0,.10,3.2,1.75,.75,0],[0,2.2,z0+1.1,.2,2.4,1.35,.6,0]]
    for x,y,z,r in FL:
        if r<.2: continue
        w=1
        L.append([x,y+.17*(r/.3),z,.09*(r/.3),3.3*w,1.65*w,.62*w,0])
    L+= [[0,4.9,3.4,.5,3.6,2.4,1.3,0]]
    return L

def door():
    """стулка бронзових воріт 1.0 x 2.75"""
    s=S();W,H=1.0,2.75;s.box((W/2,H/2,-.05),(W/2,H/2,.05),BR)
    def frame(x0,y0,x1,y1,r,z,m): s.tube(np.array([[x0,y0,z],[x1,y0,z],[x1,y1,z],[x0,y1,z],[x0,y0,z]]),r,m,seg=10,caps=False)
    P=[(.11,.12,.89,.80),(.11,.94,.89,1.62),(.11,1.76,.89,2.63)]
    for q in P:
        x0,y0,x1,y1=q;frame(x0,y0,x1,y1,.017,.0,GOLD);frame(x0+.045,y0+.045,x1-.045,y1-.045,.011,.0,BR);frame(x0+.10,y0+.10,x1-.10,y1-.10,.007,0,GOLD)
    for y in(.055,.87,1.69,2.695):
        for i in range(9): s.sphere((.06+.88*i/8,y,0),(.026,.026,.020),GOLD,seg=16)
    for x in(.05,.95):
        for y in np.arange(.16,2.62,.1367):
            if min(abs(y-k) for k in(.87,1.69))>.08: s.sphere((x,y,0),(.018,.018,.014),GOLD,seg=14)
    # верх: ліра в лавровому вінку; середина: кільце; низ: дев'ятипроменева зоря
    def leaf(c,a,l,m=GOLD): 
        t=np.linspace(0,1,14)[:,None];w=.30*np.sin(np.pi*t**.8);u=np.linspace(-1,1,7)[None];x=l*t+0*u;y=l*w*u;z=.016*(1-u**2)*np.sin(np.pi*t)+.010-.006*np.abs(u)*0;V=np.stack([x*np.cos(a)-y*np.sin(a),x*np.sin(a)+y*np.cos(a),z],-1)+np.array(c);s.grid(V,m)
    cx,cy=.5,2.19
    for q in(-1,1):
        for i in range(11):
            a=-np.pi/2+q*(.16+i*.255);c=(cx+.265*np.cos(a),cy+.30*np.sin(a),0);d=a+q*np.pi/2;[leaf(c,d+o,.105) for o in(-.5,.5)]
        t=np.linspace(.08,2.95,60);s.tube(np.stack([cx+.265*np.cos(-np.pi/2+q*t),cy+.30*np.sin(-np.pi/2+q*t),0*t+.004],1),.007,GOLD,seg=8)
        t=np.linspace(0,1,50);s.tube(np.stack([cx+q*(.055+.075*np.sin(t*np.pi*.9)+.02*t),cy-.12+.30*t,0*t+.012],1),.017-.004*t,GOLD,seg=12)
        a=np.linspace(0,4*np.pi,50);r=.028*np.exp(-a*.1);s.tube(np.stack([cx+q*(.099+r*np.sin(a)),cy+.18+.026-r*np.cos(a),0*a+.012],1),.007,GOLD,seg=8)
    s.sphere((cx,cy-.14,.0),(.095,.065,.040),GOLD,seg=40);s.tube([[cx-.115,cy+.13,.014],[cx+.115,cy+.13,.014]],.011,GOLD)
    for i in range(5): x=(i-2)*.022;s.tube([[cx+x*.8,cy-.13,.04],[cx+x,cy+.13,.024]],.0028,GOLD,seg=6)
    cy=1.28;s.sphere((cx,cy+.10,0),(.105,.105,.045),GOLD,seg=48);s.sphere((cx,cy+.10,.035),(.05,.05,.04),BR,seg=30)
    for i in range(18): a=i*np.pi/9;leaf((cx+.10*np.cos(a),cy+.10+.10*np.sin(a),0),a,.062)
    t=np.linspace(0,2*np.pi,90);s.tube(np.stack([cx+.135*np.sin(t),cy-.055+.135*np.cos(t),.062+.012*np.cos(t)],1),.0165,GOLD,seg=16,caps=False)
    cy=.46;s.sphere((cx,cy,0),(.075,.075,.04),GOLD,seg=40)
    for i in range(9):
        a=np.pi/2+i*2*np.pi/9;e=np.array([np.cos(a),np.sin(a),0]);n=np.array([-e[1],e[0],0]);c=np.array([cx,cy,0]);V=np.array([c+e*.08+n*.034,c+e*.225,c+e*.08-n*.034,c+e*.09+[0,0,.045]]);s.mesh(V,[[0,3,1],[1,3,2]],GOLD,flat=True);s.sphere(c+e*.232,(.013,.013,.012),GOLD,seg=12)
        a+=np.pi/9;leaf((cx+.075*np.cos(a),cy+.075*np.sin(a),0),a,.10)
    s.box((.5,1.4,9.6),(9,9,.02),STONE);s.box((0,-1.5,3),(6,.05,4),STONE);s.box((0,5,3),(6,.05,4),WOOD) # щоб золоту було що відбивати
    return s
if __name__=='__main__':
    k=sys.argv[1];W,H,spp=map(int,sys.argv[2:5]);t=time.time()
    if k=='door':
        s=door();L=[[-1.2,3.2,2.2,.25,7,4.6,2.3,0],[2.4,1.2,2.4,.25,2.6,1.5,.65,0],[.4,-.6,2.6,.3,1.2,.8,.5,0]]
        a,b,g=render(s,W,H,spp,(.5,1.375,9),(.5,1.375,0),2*np.degrees(np.arctan(1.375/9)),L,(0,0,0),4);ex=1.25;pj=None
    else:
        s,z0=hall();L=lights(z0)
        eye,look,fov={'hall':((0,1.75,6.2),(0,2.0,-4.6),43),'hallp':((0,1.75,5.4),(0,2.35,-4.6),50),'likh':((0,2.05,-.35),(0,2.12,-4.6),37)}[k]
        if k=='likh': L=L+[[1.8,3.4,-1.6,.3,2.2,1.7,1.1,0],[-2.0,2.4,-1.4,.3,1.0,.75,.5,0]]
        a,b,g=render(s,W,H,spp,eye,look,fov,L,(0,0,0),4);ex=1.5 if k!='likh' else 1.15
        pj=[[round(float(q),4) for q in proj((x,y,z),eye,look,fov,W,H)]+[r] for x,y,z,r in FL]+[[round(float(q),4) for q in proj((0,1.24+.80,z0),eye,look,fov,W,H)]+[.1]]
        import json;json.dump(pj,open(f'/tmp/w/r/{k}.json','w'))
    np.savez(f'/tmp/w/r/{k}.npz',a=a[...,:3].astype('f2'),g=g.astype('f2'),al=a[...,3].astype('f2'))
    Image.fromarray(tone(den(a,g,2,.25),ex)).save(f'/tmp/w/r/{k}.png');print(k,time.time()-t,flush=True)
