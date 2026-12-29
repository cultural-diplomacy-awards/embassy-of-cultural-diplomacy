# Литий золотий напис на дощечці (ті самі літери, що на альманасі): napys-uk/en/fr.webp
import os
from PIL import Image
from playwright.sync_api import sync_playwright
R='/home/claude/embassy-of-cultural-diplomacy/';O=R+'order-nine-muses/khram/'
T=dict(uk=('ОРДЕН В ІМ’Я КУЛЬТУРИ','МУЗИ ЖИТТЯ'),en=('ORDER IN THE NAME OF CULTURE','MUSES OF LIFE'),fr=('ORDRE AU NOM DE LA CULTURE','MUSES DE LA VIE'),el=('ΤΑΓΜΑ ΣΤΟ ΟΝΟΜΑ ΤΟΥ ΠΟΛΙΤΙΣΜΟΥ','ΜΟΥΣΕΣ ΤΗΣ ΖΩΗΣ'))
L=dict(a='ORDO PRO CULTURA',b='VITAE MUSAE',**{l+str(i):v[i] for l,v in T.items() for i in(0,1)})
h='<!DOCTYPE html><meta charset="utf-8"><body style="margin:0;background:none;width:2600px">'+''.join(f'<div><h1 id="{k}" data-lyti data-lyti-max="110" style="margin:0;font-size:100px">{v}</h1></div>' for k,v in L.items())+'<script src="/assets/lyti/karta.js"></script><script src="/assets/lyti/lyti.js"></script>'
open(R+'_n.html','w').write(h);G={}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']);g=b.new_page(viewport={'width':2700,'height':2200});g.goto('http://localhost:8765/_n.html');g.wait_for_timeout(2500)
    for k in L: g.locator(f'#{k} + .lyt').screenshot(path='/tmp/_n.png',omit_background=True);i=Image.open('/tmp/_n.png').convert('RGBA');G[k]=i.crop(i.getbbox())
    b.close()
os.remove(R+'_n.html')
fit=lambda i,w,hh:(lambda k:i.resize((int(i.width*k),int(i.height*k)),Image.LANCZOS))(min(w/i.width,hh/i.height))
for l in T:
    c=Image.new('RGBA',(1000,430));y=0
    for k,w,hh,gap in(('a',1000,92,14),(l+'0',900,58,38),('b',760,92,14),(l+'1',640,58,0)):
        i=fit(G[k],w,hh);c.alpha_composite(i,((1000-i.width)//2,y));y+=i.height+gap
    c=c.crop((0,0,1000,y));c.save(O+f'napys-{l}.webp',quality=90,method=6);print(l,c.size)
