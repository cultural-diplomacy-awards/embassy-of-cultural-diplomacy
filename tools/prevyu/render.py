"""Картка-прев'ю премії «Культурна дипломатія»: og4.jpg (картка посилання) і ролик для месенджерів.
Запуск з кореня репозиторію: python3 tools/prevyu/render.py <тека для кадрів>  (потрібні playwright, ffmpeg)"""
import sys,json,subprocess,threading,functools,http.server,pathlib
from playwright.sync_api import sync_playwright
out=pathlib.Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True); still="still" in sys.argv
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),H); threading.Thread(target=s.serve_forever,daemon=True).start()
cfg=json.load(open("assets/3d-embassy/order.json"))
for i,x in enumerate(cfg["stones"]): x[3]=[2,3,1.5][i%3]   # періоди кратні 6 с: ролик замкнений у коло
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    g=b.new_page(viewport={"width":1200,"height":630}); g.on("console",lambda m:print(m.text))
    g.route("**/order.json",lambda r:r.fulfill(json=cfg))
    g.goto(f"http://127.0.0.1:{s.server_port}/tools/prevyu/card.html"); g.wait_for_function("jewel3d.items.length>0",timeout=60000); g.evaluate("document.fonts.ready")
    def shot(t,f): g.evaluate("t=>frame(t)",t); g.screenshot(path=str(f),type="jpeg",quality=95)
    shot(3.3,out/"og.jpg")
    for i,t in enumerate([0,1.3,2.6,4.6]): shot(t,out/f"s{i}.jpg")
    if not still:
        for i in range(180): shot(i/30,out/f"f{i:03}.jpg")
        subprocess.run(["ffmpeg","-v","error","-y","-stream_loop","1","-framerate","30","-i",str(out/"f%03d.jpg"),"-c:v","libx264","-crf","19","-preset","slow","-pix_fmt","yuv420p","-movflags","+faststart",str(out/"prevyu.mp4")],check=True)
    b.close()
