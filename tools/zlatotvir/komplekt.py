"""Комплект лауреата «Заслужений митець України»: грамота + медаль у футлярі + посвідчення на оксамиті.
python3 komplekt.py грамота.jpg velvet.jpg вихід.jpg [сторінка_посвідчення_з_портретом.png]   (з кореня репозиторію; футляр — зі світлини zasluzhenyi/nabir.jpg)"""
import sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
G,V,OUT=sys.argv[1:4]; PV=sys.argv[4] if len(sys.argv)>4 else 'zasluzhenyi/posvidchennia.webp'; Z='zasluzhenyi/'; LZ=Image.LANCZOS
# футляр
c=Image.open(Z+'nabir.jpg').convert('RGB').crop((790,30,1150,610)).resize((1080,1740),LZ)
a=cv2.bilateralFilter(np.array(c),15,28,9)
m=np.zeros(a.shape[:2],np.uint8); cv2.rectangle(m,(330,805),(800,1606),255,-1)
s=cv2.resize(a,(270,435),interpolation=cv2.INTER_AREA); s=cv2.inpaint(s,cv2.resize(m,(270,435),interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA)
s=cv2.resize(cv2.GaussianBlur(s,(0,0),4),(1080,1740)); k=cv2.GaussianBlur(m,(0,0),7)[...,None]/255.
c=Image.fromarray((a*(1-k)+s*k).astype(np.uint8))
P=[(56,235),(62,170),(100,112),(165,90),(500,78),(880,74),(945,92),(990,135),(1007,190),(1008,260),(972,450),(935,640),(900,738),(908,775),(925,1100),(941,1600),(930,1640),(905,1676),(880,1682),(195,1682),(162,1655),(142,1600),(150,1100),(152,770),(140,742),(110,560),(70,360)]
M=Image.new('L',(1080,1740)); ImageDraw.Draw(M).polygon(P,fill=255); M=M.filter(ImageFilter.GaussianBlur(9)).point(lambda v:max(0,min(255,(v-128)*5+90)))
c=c.convert('RGBA'); c.putalpha(M)
def shadow(im,r,dx,dy,o):
    p=r*3; w=Image.new('RGBA',(im.width+2*p,im.height+2*p)); al=Image.new('L',w.size); al.paste(im.getchannel('A').point(lambda v:int(v*o)),(p+dx,p+dy)); w.putalpha(al.filter(ImageFilter.GaussianBlur(r))); return w,p
md=Image.open(Z+'medal-2.webp').convert('RGBA'); md=md.crop(md.getbbox()); h=775; md=md.resize((round(md.width*h/md.height),h),LZ)
x,y=562-md.width//2,822; sh,p=shadow(md,12,10,14,.5); c.alpha_composite(sh,(x-p,y-p)); c.alpha_composite(md,(x,y)); c=c.crop(c.getbbox())
# сцена
W,H=1248,2071; b=Image.open(V).convert('RGBA').resize((W,H),LZ)
def put(im,w,cx,cy,rot,r=26):
    im=im.resize((w,round(im.height*w/im.width)),LZ); pad=Image.new('RGBA',(im.width+8,im.height+8)); pad.paste(im,(4,4)); im=pad.rotate(rot,Image.BICUBIC,expand=True)
    s,p=shadow(im,r,10,24,.75); X,Y=cx-im.width//2,cy-im.height//2; full=Image.new('RGBA',(W,H)); full.paste(s,(X-p,Y-p)); b.alpha_composite(full); full=Image.new('RGBA',(W,H)); full.paste(im,(X,Y)); b.alpha_composite(full)
put(Image.open(PV).convert('RGBA'),362,950,372,-6)
put(Image.open(G).convert('RGBA'),670,464,640,2.5)
put(c,404,952,885,0,22)
b.convert('RGB').save(OUT,quality=88,progressive=True)
