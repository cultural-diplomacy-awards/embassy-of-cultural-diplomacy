# Превью посилання «РИТМУ» 1200×630 з нинішньої обкладинки. Запуск із кореня репозиторію, потрібен http.server на порту 8134.
import base64,sys
from playwright.sync_api import sync_playwright as P
B='http://localhost:8134/rytm/'
def b64(x): return 'data:image/png;base64,'+base64.b64encode(x).decode()
with P() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);im=[]
    for n in (1,2,4):
        g=b.new_page(viewport={'width':390,'height':620},device_scale_factor=3);g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
        g.goto(f'{B}?lang=uk#p{n}',wait_until='commit');g.wait_for_timeout(2200)
        g.add_style_tag(content='.pg::before,.flip,.under{display:none!important}');g.wait_for_timeout(200)
        r=g.evaluate("()=>{const e=[...document.querySelectorAll('.pg')].filter(e=>{const r=e.getBoundingClientRect();return r.left>-5&&r.left<20&&r.width>200&&e.contains(document.elementFromPoint(195,320))})[0].getBoundingClientRect();return [e.x,e.y,e.width,e.height]}")
        im.append(b64(g.screenshot(clip=dict(x=r[0],y=r[1],width=r[2],height=r[3]))));print(n,r)
        if n==1: mast=g.evaluate("()=>{const m=document.querySelector('.cv .mast');return m?m.outerHTML:''}");face=g.evaluate("()=>[...document.styleSheets].map(s=>{try{return [...s.cssRules].filter(r=>r.type==5).map(r=>r.cssText).join('')}catch(e){return ''}}).join('')")
        g.close()
    print(len(mast),len(face))
    # Усе головне в середньому квадраті 630×630: месенджери обрізають боки.
    for (w,h,ch,out) in ((1200,630,578,'/tmp/pv.png'),(1080,1350,1250,'/tmp/pv45.png')):
        g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2);g.goto(B,wait_until='commit');g.wait_for_timeout(800)
        g.evaluate("""([a,c,d,w,h,ch])=>{const sh=ch*.84,cw=ch*382/571,sw=sh*382/571,o=w>h?cw*.62:cw*.14;document.body.innerHTML=`<style>
        body{margin:0;width:${w}px;height:${h}px;overflow:hidden;position:relative;background:#1c0409}
        .bg{position:absolute;inset:0;background:url(img/cover-live.jpg) 50% 14%/cover;filter:blur(18px) brightness(.62) saturate(1.2);transform:scale(1.1)}
        .k{position:absolute;left:50%;top:50%;border-radius:4px;box-shadow:0 18px 50px rgba(0,0,0,.7);overflow:hidden}.k img{display:block;width:100%;height:100%}</style>
        <div class="bg"></div>
        <div class="k" style="width:${sw}px;height:${sh}px;transform:translate(-50%,-50%) translateX(${-o}px) rotate(-7deg)"><img src="${c}"></div>
        <div class="k" style="width:${sw}px;height:${sh}px;transform:translate(-50%,-50%) translateX(${o}px) rotate(7deg)"><img src="${d}"></div>
        <div class="k" style="width:${cw}px;height:${ch}px;transform:translate(-50%,-50%);outline:2px solid rgba(255,226,160,.85)"><img src="${a}"></div>`}""",im+[w,h,ch])
        g.wait_for_timeout(900);g.screenshot(path=out);g.close()
