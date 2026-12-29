# Готує малюнки Романа (зала, брама) для храму: вечірнє світло, Ліхтар, дев'ятипроменева зоря
import numpy as np,cv2,json,sys
from PIL import Image
U='/mnt/user-data/uploads/';R='/home/claude/embassy-of-cultural-diplomacy/';O=R+'order-nine-muses/khram/'
lin=lambda u:(u.astype('f4')/255)**2.2
enc=lambda c:(np.clip(c,0,1)**(1/2.2)*255+.5).astype('u1')
def hall():
    im=np.asarray(Image.open(U+'a286e3a3-image.jpg').convert('RGB').resize((1728,1296),Image.LANCZOS));k=1.5
    c=lin(im);H,W=c.shape[:2];Y,X=np.mgrid[0:H,0:W].astype('f4');X/=k;Y/=k
    def poly(ps):
        z=np.zeros((H*2,W*2),'u1')
        for p in ps: cv2.fillPoly(z,[np.int32(np.array(p)*k*2)],255,cv2.LINE_AA)
        return cv2.GaussianBlur(cv2.resize(z,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255,(0,0),.8)[...,None]
    m=poly([[(461.6,400),(466.5,389),(504.5,389),(502.5,479),(461.6,479)],[(647.5,389),(686.5,389),(690.4,400),(690.4,479),(649.6,479)],[(65,250),(73.5,261),(73.2,417),(65,414)],[(1078.5,258),(1085.6,250),(1085.6,413),(1078.8,415)]])
    ou=poly([[(65.5,230),(87.5,240),(84.6,420),(65.5,415)],[(167.5,283),(190,296),(186.4,443),(168.5,440)],[(209.6,310),(223.5,318),(221.5,451),(209.6,447)],[(927.8,316),(937.5,310),(937.8,446),(930,449)],[(963.8,300),(985,281),(984.6,438),(964.3,442)],[(1064,243),(1085.6,230),(1085.6,415),(1066.6,419)],[(1129.6,205),(1152,198),(1152,400),(1130,405)]])*(1-m)
    sky=np.stack([.012+.030*(Y/480)**2,.016+.018*(Y/480)**2,.075+.01*(Y/480)],-1);c=c*(1-m)+sky*m
    g=np.array([1.,.56,.24]);amb=np.array([.30,.24,.27]);light=np.zeros((H,W,1),'f4')
    for x,y,r,i in((208,480,190,2.3),(942,480,190,2.3),(370,500,110,1.5),(782,500,110,1.5),(576,470,210,2.6)):
        d=((X-x)/r)**2+((Y-y)/(r*1.15))**2;light[...,0]+=i/(1+d*1.6)**1.5
    c=c*(1-m)*(1-ou)*(amb+light*g*1.05)+c*ou*np.array([.075,.095,.17])+c*m
    c=c+(1-ou)*(1-m)*.018*light*g*np.exp(-((Y-470)/260)**2)[...,None]
    c=c/(1+.22*c.max(-1,keepdims=True));u=enc(c*1.12)
    im=Image.fromarray(u).convert('RGBA')
    L=Image.open('/tmp/w/r/likcut.png');w=int(138*k);h=int(w*L.height/L.width);L=L.resize((w,h),Image.LANCZOS);x0=int(576*k-w/2);y0=int(563*k-h*.968)
    sh=np.zeros((H,W),'f4');cv2.ellipse(sh,(int(576*k),int(562*k)),(int(50*k),int(8*k)),0,0,360,.75,-1);sh=cv2.GaussianBlur(sh,(0,0),7);im=Image.fromarray(np.dstack([(np.asarray(im)[...,:3]*(1-sh[...,None])).astype('u1'),np.full((H,W),255,'u1')]))
    # дев'ять малих світильників на сходинці
    a=np.asarray(im).copy();F=[]
    for i in range(9):
        t=np.radians(166-i*19);x=576+103*np.cos(t);y=633+17*np.sin(t);F.append((x,y-6));cx,cy=int(x*k),int(y*k)
        cv2.ellipse(a,(cx,cy+3),(11,4),0,0,360,(38,20,10,255),-1,cv2.LINE_AA);cv2.ellipse(a,(cx,cy-4),(10,7),0,0,180,(150,92,36,255),-1,cv2.LINE_AA);cv2.ellipse(a,(cx,cy-4),(10,3),0,0,360,(236,178,92,255),-1,cv2.LINE_AA)
    im=Image.fromarray(a);im.alpha_composite(L,(x0,y0));im=im.convert('RGB');im.save(O+'zala.webp',quality=84,method=6)
    x1=288;im.crop((int(x1*k),0,int((x1+576)*k),H)).save(O+'zala-m.webp',quality=86,method=6)
    fl=[(x,y,.030*1.0,.1) for x,y in F]+[(208,511,.120,.3),(942,511,.120,.3),(370,520,.064,.3),(782,520,.064,.3),(576,(y0+h*.600)/k,138/700*1180*.4542/864,.1)]
    fx=json.load(open(R+'tools/khram_muz/vohni.json'));fx['zala']=[[[round(x/1152,4),round(y/864,4),round(s,4),r] for x,y,s,r in fl],[[round((x-x1)/576,4),round(y/864,4),round(s,4),r] for x,y,s,r in fl]];json.dump(fx,open(R+'tools/khram_muz/vohni.json','w'))
def door():
    a=np.asarray(Image.open(U+'31a4c9d4-image.jpg').convert('RGB')).copy();src=a.copy()
    for cx,cy in((241,913),(622,913)):
        m=np.zeros(a.shape[:2],'u1')
        for i in range(8):
            t=np.radians(i*45);p=np.array([cx+97*np.sin(t),cy-97*np.cos(t)]);n=np.array([np.cos(t),np.sin(t)])*17;q=np.array([cx,cy])
            cv2.fillConvexPoly(m,np.int32([q-n*1.3,q+n*1.3,p+n*.35,p-n*.35]),255)
        cv2.circle(m,(cx,cy),34,255,-1);sh=np.roll(m,(7,5),(0,1));m=cv2.dilate(m|sh,np.ones((3,3)))
        bg=cv2.inpaint(a,m,6,cv2.INPAINT_TELEA);rng=np.random.default_rng(3);nz=cv2.GaussianBlur(rng.normal(size=m.shape).astype('f4'),(0,0),1.1)*16+cv2.GaussianBlur(rng.normal(size=m.shape).astype('f4'),(0,0),4)*26
        bg=np.where(m[...,None]>0,np.clip(bg+nz[...,None],0,255),bg).astype('f4')
        # промінь: верхній, найчистіший
        S=4;ray=np.zeros(m.shape,'f4');big=np.zeros((m.shape[0]*S,m.shape[1]*S),'u1');cv2.fillConvexPoly(big,np.int32(np.array([[cx,cy-91],[cx+13,cy-26],[cx,cy-12],[cx-13,cy-26]])*S),255);ray=cv2.resize(big,(m.shape[1],m.shape[0]),interpolation=cv2.INTER_AREA).astype('f4')/255
        shd=np.zeros(m.shape,'f4');layers=[]
        for i in range(9):
            M=cv2.getRotationMatrix2D((cx,cy),-i*40,1);r=cv2.warpAffine(src,M,(m.shape[1],m.shape[0]),flags=cv2.INTER_CUBIC).astype('f4');w=cv2.warpAffine(ray,M,(m.shape[1],m.shape[0]));layers.append((r,w));shd=np.maximum(shd,w)
        s=cv2.GaussianBlur(np.roll(shd,(6,4),(0,1)),(0,0),3)[...,None]*.6;bg*=1-s
        for r,w in layers: bg=bg*(1-w[...,None])+r*w[...,None]
        hub=np.zeros(m.shape,'f4');cv2.circle(hub,(cx,cy),21,1,-1,cv2.LINE_AA);hub=cv2.GaussianBlur(hub,(0,0),.8)[...,None];bg=bg*(1-hub)+src*hub;a=np.clip(bg,0,255).astype('u1')
    Image.fromarray(a).save('/tmp/w/door9.png')
    c=lin(a);c=c*np.array([1.22,.98,.80])*1.12;u=enc(c)
    for n,x0,x1 in(('l',53,438),('r',438,811)): Image.fromarray(u[37:1130,x0:x1]).resize((560,1540),Image.LANCZOS).save(O+f'brama-{n}.webp',quality=84,method=6)
hall();door()
