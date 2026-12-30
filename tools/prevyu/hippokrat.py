"""Прев'ю журналу «ГІППОКРАТ» для месенджерів: hippokrat/img/preview.jpg, 1200×630.
Месенджери обрізають картинку до центрального квадрата 630×630, тому обкладинка й напис стоять лише в ньому.
Запуск з кореня репозиторію: python3 tools/prevyu/hippokrat.py <вихідний файл.jpg>  (потрібен playwright)"""
import sys,base64,threading,http.server
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),H); threading.Thread(target=s.serve_forever,daemon=True).start()
U=f"http://127.0.0.1:{s.server_port}/"
CARD="""<!DOCTYPE html><meta charset="utf-8"><base href="%shippokrat/"><style>
*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;overflow:hidden;position:relative;background:radial-gradient(ellipse 60%% 95%% at 50%% 46%%,#0b6480 0,#063c52 48%%,#02141f 100%%)}
.p{position:absolute;left:50%%;top:44px;width:310px;height:490px;margin-left:-155px;border-radius:4px;object-fit:cover;box-shadow:0 16px 40px rgba(0,8,16,.6);transform-origin:50%% 100%%}
.g{position:absolute;top:-40px;width:420px;height:710px;object-fit:cover;opacity:.3;filter:blur(5px)}.g.l{left:-60px;-webkit-mask:linear-gradient(90deg,#000 35%%,transparent)}.g.r{right:-60px;transform:scaleX(-1);-webkit-mask:linear-gradient(90deg,#000 35%%,transparent)}
.c{position:absolute;left:50%%;top:12px;width:%dpx;height:%dpx;transform:translateX(-50%%);border-radius:3px;box-shadow:0 18px 50px rgba(0,6,12,.75),0 0 0 1px rgba(244,207,131,.35)}
.b{position:absolute;left:50%%;bottom:16px;transform:translateX(-50%%);white-space:nowrap;padding:0 38px;font:700 29px/62px Montserrat;color:#04202e;border-radius:31px;background:linear-gradient(#fae3a6,#d9a441);box-shadow:0 8px 26px rgba(0,6,12,.6)}
</style><img class="g l" src="img/neurons.jpg"><img class="g r" src="img/neurons.jpg">
<img class="p" style="transform:rotate(-15deg)" src="img/neurons.jpg"><img class="p" style="transform:rotate(15deg)" src="img/temple.jpg">
<img class="c" src="data:image/png;base64,%s"><div class="b">Гортайте онлайн</div>"""
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={"width":412,"height":780},device_scale_factor=3)
    g.route(lambda u:not u.startswith(U),lambda r:r.abort())
    g.goto(U+"hippokrat/"); g.wait_for_selector(".cv"); g.add_style_tag(content=".cv .flip,.cv .gl,.cv canvas,.cv svg.spk{display:none!important}"); g.wait_for_timeout(1500)
    e=g.locator(".cv").first; x=e.bounding_box(); png=base64.b64encode(e.screenshot()).decode()
    h=536; w=round(h*x["width"]/x["height"]); print("cover",x,w,h)
    k=b.new_page(viewport={"width":1200,"height":630}); k.route("**/card",lambda r:r.fulfill(content_type="text/html",body=CARD%(U,w,h,png))); k.goto(U+"card"); k.evaluate("document.fonts.ready")
    k.screenshot(path=sys.argv[1],type="jpeg",quality=90); b.close()
