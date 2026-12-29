import sys;sys.path.insert(0,'/tmp/w/r')
from hall import *;from nine import ALL;import json,os
O='/home/claude/embassy-of-cultural-diplomacy/order-nine-muses/khram/'
def sharp(u,a=.55,s=1.1):
    f=u.astype('f4');return np.clip(f+a*(f-cv2.GaussianBlur(f,(0,0),s)),0,255).astype('u1')
def sv(u,n,q=82,size=None):
    i=Image.fromarray(sharp(u)); i=i.resize(size,Image.LANCZOS) if size and i.size!=size else i; i.save(O+n,quality=q,method=6)
def grade(c): # тепле світло: білий мармур лишається білим
    return c*np.array([1.0,1.02,1.10],'f4')
todo=sys.argv[1:]
hall();FLo=list(FL)
if 'muses' in todo:
    for k in ALL:
        z=np.load(f'/tmp/w/r/{k}.npz');a,b,g=[z[q].astype('f4') for q in 'abg'];A=den(a,g,2,.2);B_=den(b,g,2,.2)
        sv(tone(grade(A),.80),f'{k}.webp',80,(720,900));sv(tone(grade(A*.7+B_),1.0),f'{k}-s.webp',80,(720,900))
if 'door' in todo:
    z=np.load('/tmp/w/r/door.npz');sv(tone(den(z['a'].astype('f4'),z['g'].astype('f4'),2,.2),2.0),'brama.webp',82)
for k,n,ex,sz in(('hall','zala.webp',1.5,(1500,800)),('hallp','zala-m.webp',1.5,(800,1200)),('likh','likhtar.webp',1.2,(840,1050))):
    if k in todo:
        z=np.load(f'/tmp/w/r/{k}.npz');sv(tone(grade(den(z['a'].astype('f4'),z['g'].astype('f4'),2,.2)),ex),n,82,sz)
V=dict(hall=((0,1.75,6.2),(0,2.0,-4.6),43,1.875),hallp=((0,1.75,5.4),(0,2.35,-4.6),50,2/3),likh=((0,2.05,-.35),(0,2.12,-4.6),37,.8))
def pj(k):
    e,l,f,r=V[k];return [[round(float(q),4) for q in proj((x,y,z),e,l,f,r,1)]+[c] for x,y,z,c in FLo+[(0,1.24+.80,-4.6,.1)]]
n=proj((.90,1.395,.30),(0,1.25,6.2),(0,1.16,0),2*np.degrees(np.arctan(1.47/6.2)),.8,1)
json.dump(dict(zala=[pj('hall'),pj('hallp')],likh=pj('likh')[-1][:3],nx=round(float(n[0])-.5,4),ny=round(float(n[1]),4)),open('/home/claude/embassy-of-cultural-diplomacy/tools/khram_muz/vohni.json','w'))
