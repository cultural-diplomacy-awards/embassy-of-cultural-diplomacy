"""Обкладинки бібліотеки (embassy/biblioteka/covers, akademiia/almanakh-*) і картки посилань knyha/og/book.jpg — знімки самих книг.
З кореня, при запущеному  python3 -m http.server 8123:  python3 tools/oblozhka/znimky.py [ключі]"""
import sys,io,os
from PIL import Image
from playwright.sync_api import sync_playwright as PW
B='http://127.0.0.1:8123/';D={'cd':('knyha','cd'),'star':('order-golden-star/knyha','golden-star'),'credo':('order-credo/knyha','credo'),'hip':('order-hippocrates/knyha','hippocrates'),'velich':('velich-zhinky-ukrainy/knyha','velich'),'vorder':('velich-zhinky-ukrainy/orden-knyha','velich-order'),'grandees':('grandy-odesy/knyha','grandees'),'ecoart':('order-ecoart/knyha','ecoart'),'mytets':('zasluzhenyi/knyha','mytets'),'akademiia':('akademiia/knyha','akademiia'),'muses':('order-nine-muses/knyha','muses')}
STOP="*,*::before,*::after{animation-play-state:paused!important;transition:none!important}.fvp,.viewport{transform:none!important}.fhint,.hint,.gdust,.bar,.fbar{display:none!important}.fbook{transform-origin:0 0}"
def book(cov):
    """Рівна обкладинка й золотий блок сторінок праворуч і знизу (прозоре тло)."""
    from PIL import ImageDraw,ImageFilter
    W,H,a,b=690,1150,30,24;o=Image.new('RGBA',(W,H),(0,0,0,0));st=[(255,241,184),(243,201,95),(217,153,47),(255,232,158),(224,164,58),(255,240,180),(201,138,40)]
    g=Image.new('RGBA',(W,H));d=ImageDraw.Draw(g)
    def col(t):
        t*=len(st)-1;i=min(int(t),len(st)-2);f=t-i;return tuple(int(st[i][k]*(1-f)+st[i+1][k]*f) for k in range(3))
    for y in range(H): d.line([(0,y),(W,y)],fill=col(y/H)+(255,))
    for x in range(W-a,W,4): d.line([(x,0),(x,H)],fill=(150,92,14,255))
    for y in range(H-b,H,4): d.line([(0,y),(W-a,y)],fill=(150,92,14,255))
    g=Image.blend(g,g.filter(ImageFilter.GaussianBlur(1.2)),.5);m=Image.new('L',(W,H),0);ImageDraw.Draw(m).rounded_rectangle((22,14,W-1,H-1),10,fill=255);o.paste(g,(0,0),m)
    sh=Image.new('RGBA',(W,H));ImageDraw.Draw(sh).rectangle((0,0,W-a+5,H-b+5),fill=(40,20,0,120));sh=sh.filter(ImageFilter.GaussianBlur(4));sh.putalpha(Image.composite(sh.split()[3],Image.new('L',(W,H),0),m));o=Image.alpha_composite(o,sh)
    cm=Image.new('L',(W-a,H-b),0);ImageDraw.Draw(cm).rounded_rectangle((-20,0,W-a-1,H-b-1),9,fill=255);o.paste(cov.resize((W-a,H-b),Image.LANCZOS),(0,0),cm);return o
with PW() as p:
    b=p.chromium.launch()
    for k in sys.argv[1:] or D:
        d,cv=D[k]
        for l in ('uk','en'):
            c=b.new_context(viewport={'width':468,'height':1000},device_scale_factor=1.6);c.route('**/fonts.g*',lambda r:r.abort());g=c.new_page()
            g.goto(f'{B}{d}/?lang={l}',wait_until='domcontentloaded');g.wait_for_timeout(2600);g.add_style_tag(content=STOP);g.evaluate("document.querySelectorAll('.tilt').forEach(e=>e.classList.remove('tilt'))");g.wait_for_timeout(1100)
            r=g.evaluate("(()=>{const r=(document.querySelector('.obkm')||document.querySelector('.cover.front')).getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
            im=Image.open(io.BytesIO(g.screenshot(clip=dict(x=r[0],y=r[1],width=r[2],height=r[3])))).convert('RGB');c.close()
            im=book(im);im.save(f'embassy/biblioteka/covers/{cv}-{l}.webp',quality=88,method=6)
            if k=='akademiia': im.resize((690,1167),Image.LANCZOS).save(f'akademiia/almanakh-{l}.webp',quality=88,method=6)
            print(k,l,[round(x) for x in r],flush=True)
            o=f'{d}/og/'+('en/' if l=='en' else '')+'book.jpg'
            if os.path.exists(o):
                c=b.new_context(viewport={'width':1200,'height':630});c.route('**/fonts.g*',lambda r:r.abort());g=c.new_page();g.goto(f'{B}{d}/?lang={l}',wait_until='domcontentloaded');g.wait_for_timeout(2600)
                g.add_style_tag(content='.bar,.nav,.hint{display:none!important}*{animation-play-state:paused!important}');g.wait_for_timeout(200)
                Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(o,quality=88);c.close()
