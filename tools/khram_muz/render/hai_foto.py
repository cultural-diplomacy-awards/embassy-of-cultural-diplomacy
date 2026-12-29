"""Оливковий гай з рисунка Романа (malunky/hai.jpg): рівно дев'ять вогнів, темна й освітлена версії, карта руху.
З кореня: python3 tools/khram_muz/render/hai_foto.py"""
import cv2,numpy as np,json
O='order-nine-muses/khram/';K=1.5
a=cv2.imread('tools/khram_muz/malunky/hai.jpg')
H,W=a.shape[:2]
# два зайві дальні світильники закриваємо сусідньою травою й темрявою
def lat(a,x0,y0,x1,y1,dx,dy=0,f=5):
    m=np.zeros((H,W),np.float32);m[y0:y1,x0:x1]=1;m=cv2.GaussianBlur(m,(0,0),f/2)[...,None]
    s=np.roll(a,(-dy,-dx),(0,1)).astype(np.float32);return (a*(1-m)+s*m).astype(np.uint8)
a=lat(a,286,634,311,730,-23,5,4)
a=lat(a,357,632,386,704,24,-4,6)
F=[(118,843,70),(649,839,70),(274,791,44),(584,770,36),(319,754,29),(488.7,739,26),(247.5,713,22),(396,712,20),(442,654.5,12)]
b=a.astype(np.float32)/255
# полум'я прибрати, щоб чаша спершу була темною
m=np.zeros((H,W),np.uint8)
for x,y,s in F: cv2.ellipse(m,(int(x),int(y-s*.52)),(int(s*.36+2),int(s*.66+2)),0,0,360,255,-1);cv2.rectangle(m,(int(x-s*.33),int(y-s*.5)),(int(x+s*.33),int(y)),255,-1)
for x,y,s in F: m[int(y)+1:int(y)+6,int(x-s*.4):int(x+s*.4)]=0
n=cv2.inpaint(a,m,5,cv2.INPAINT_TELEA);n=cv2.GaussianBlur(n,(0,0),2)*(cv2.GaussianBlur(m,(0,0),1.5)[...,None]/255.)+n*(1-cv2.GaussianBlur(m,(0,0),1.5)[...,None]/255.)
n=n.astype(np.float32)/255
g=n@np.array([.2,.6,.2],np.float32);warm=np.clip((n[...,2]-n[...,0])*2.2,0,1)
cool=g[...,None]*np.array([1.30,.92,.70],np.float32)          # місячне світло
d=(n*(1-warm[...,None])+cool*warm[...,None])*(1-.55*warm[...,None])*.82
def sh(i,s=.55):
    i=cv2.resize(i,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4);return np.clip(i+s*(i-cv2.GaussianBlur(i,(0,0),1.5)),0,1)
cv2.imwrite(O+'hai-s.webp',sh(b)*255,[cv2.IMWRITE_WEBP_QUALITY,84]);cv2.imwrite(O+'hai.webp',sh(d,.3)*255,[cv2.IMWRITE_WEBP_QUALITY,74])
# карта руху: R листя, G туман, B небо
def pol(ps,bl):
    q=np.zeros((H,W),np.float32)
    for p in ps: cv2.fillPoly(q,[np.array(p,np.int32)],1.)
    return cv2.GaussianBlur(q,(0,0),bl)
R=pol([[(0,70),(180,70),(320,170),(450,250),(440,420),(400,480),(300,430),(200,420),(120,440),(60,420),(0,450)],[(455,-40),(800,-40),(800,360),(690,330),(560,230),(455,150)],[(540,400),(660,340),(800,360),(800,560),(690,530),(590,620),(560,520)],[(110,480),(330,470),(335,600),(250,620),(130,620)],[(330,540),(425,540),(425,650),(330,650)]],14)
G=pol([[(0,600),(240,620),(300,760),(260,960),(0,990)],[(480,700),(756,690),(756,960),(620,980),(500,860)]],45)
hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);sk=np.zeros((H,W),np.float32)
bl=cv2.GaussianBlur(a,(0,0),2).astype(int);tex=cv2.GaussianBlur(np.abs(a.astype(np.float32)-cv2.GaussianBlur(a,(0,0),3)).sum(2),(0,0),4)
sk[(bl[...,0]>bl[...,2]+8)&(tex<5)]=1
lim=np.zeros((H,W),np.uint8);cv2.fillPoly(lim,[np.array([(0,0),(756,0),(756,290),(640,320),(560,360),(430,385),(0,385)])],1);sk*=lim
sk=cv2.medianBlur(cv2.morphologyEx(sk,cv2.MORPH_CLOSE,np.ones((15,15))),5);sk=cv2.GaussianBlur(cv2.erode(sk,np.ones((5,5))),(0,0),2)
cv2.imwrite(O+'hai-k.webp',(cv2.resize(np.dstack([sk,G,R]),(504,896))*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,85])
v=json.load(open('tools/khram_muz/vohni.json'));v['hai']=[[round(x/W,4),round(y/H,4),round(s/H,4)] for x,y,s in F];json.dump(v,open('tools/khram_muz/vohni.json','w'))
