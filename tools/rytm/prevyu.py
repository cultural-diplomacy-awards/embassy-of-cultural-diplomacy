# Превью посилання «РИТМУ» 1200×630 з нинішньої обкладинки. Запуск із кореня репозиторію, потрібен http.server на порту 8134.
import base64,sys
from playwright.sync_api import sync_playwright as P
B='http://localhost:8134/rytm/'
def b64(x): return 'data:image/png;base64,'+base64.b64encode(x).decode()
with P() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);im=[]
    for n in (1,25,5):
        g=b.new_page(viewport={'width':390,'height':620},device_scale_factor=3);g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
        g.goto(f'{B}?lang=uk#p{n}',wait_until='commit');g.wait_for_timeout(2200)
        g.add_style_tag(content='.pg::before,.flip,.under{display:none!important}');g.wait_for_timeout(200)
        r=g.evaluate("()=>{const e=[...document.querySelectorAll('.pg')].filter(e=>{const r=e.getBoundingClientRect();return r.left>-5&&r.left<20&&r.width>200&&e.contains(document.elementFromPoint(195,320))})[0].getBoundingClientRect();return [e.x,e.y,e.width,e.height]}")
        im.append(b64(g.screenshot(clip=dict(x=r[0],y=r[1],width=r[2],height=r[3]))));print(n,r)
        if n==1: mast=g.evaluate("()=>{const m=document.querySelector('.cv .mast');return m?m.outerHTML:''}");face=g.evaluate("()=>[...document.styleSheets].map(s=>{try{return [...s.cssRules].filter(r=>r.type==5).map(r=>r.cssText).join('')}catch(e){return ''}}).join('')")
        g.close()
    print(len(mast),len(face))
    g=b.new_page(viewport={'width':1200,'height':630},device_scale_factor=2)
    g.goto(B,wait_until='commit');g.wait_for_timeout(800)
    g.evaluate("""([a,c,d,mast])=>{document.body.innerHTML=`<style>
    body{margin:0;width:1200px;height:630px;overflow:hidden;position:relative;background:#1c0409}
    .bg{position:absolute;inset:0;background:url(img/cover-live.jpg) 50% 12%/cover;filter:blur(16px) brightness(.5) saturate(1.15);transform:scale(1.08)}
    .sh{position:absolute;inset:0;background:linear-gradient(90deg,rgba(40,2,12,.15),rgba(40,2,12,.55) 50%,rgba(30,2,9,.82))}
    .k{position:absolute;border-radius:4px;box-shadow:0 22px 50px rgba(0,0,0,.65);overflow:hidden}.k img{display:block;height:100%}
    .r{position:absolute;left:590px;right:36px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;color:#fff}
    .r svg{width:520px!important;height:auto!important;position:static!important;fill:url(#zz)!important;filter:drop-shadow(0 3px 0 #7a4408) drop-shadow(0 8px 14px rgba(0,0,0,.7))}
    .l{width:300px;height:3px;margin:26px 0 22px;background:linear-gradient(90deg,transparent,#f3c564,transparent)}
    .t{font:600 46px/1.16 var(--serif);text-shadow:0 2px 12px rgba(0,0,0,.6)}
    .s{font:600 25px/1.3 var(--sans);margin-top:24px;color:#ffe6ae}</style>
    <svg width="0" height="0" style="position:absolute"><linearGradient id="zz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d2"/><stop offset=".38" stop-color="#f6cd6c"/><stop offset=".56" stop-color="#c98a22"/><stop offset=".8" stop-color="#f7d680"/><stop offset="1" stop-color="#d79c34"/></linearGradient></svg>
    <div class="bg"></div><div class="sh"></div>
    <div class="k" style="height:500px;left:52px;top:76px;transform:rotate(-8deg)"><img src="${c}"></div>
    <div class="k" style="height:500px;left:236px;top:76px;transform:rotate(8deg)"><img src="${d}"></div>
    <div class="k" style="height:590px;left:120px;top:20px;outline:2px solid rgba(255,226,160,.75)"><img src="${a}"></div>
    <div class="r">${mast}<div class="l"></div><div class="t">Журнал для жінок,<br>які чують себе</div><div class="s">Зима–весна 2027</div></div>`}""",im+[mast])
    g.wait_for_timeout(1200);g.screenshot(path='/tmp/pv.png')
