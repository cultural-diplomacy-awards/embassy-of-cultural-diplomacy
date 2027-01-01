"""Знак, іконка, живі обкладинки бібліотеки (embassy/zhurnaly/covers/chas-*) і картка посилання журналу «ЧАС НАСТАВ».
З кореня, при запущеному  python3 -m http.server 8123:  python3 tools/chas-nastav/obkladynky.py"""
import subprocess, io
from PIL import Image, ImageDraw, ImageFilter
from playwright.sync_api import sync_playwright as PW
J = "chas-nastav/"; C = "embassy/zhurnaly/covers/"
# знак: годинник без тла (на першому кадрі він стоїть рівно лицем)
m = Image.open(J + "img/clock.jpg").convert("RGB"); W, H = m.size
x, y, r = W * .5, H * .5363, W * .4685
r = int(r); cut = m.crop((int(x - r), int(y - r), int(x + r), int(y + r))); M = Image.new("L", (4 * r, 4 * r), 0); ImageDraw.Draw(M).ellipse((8, 8, 4 * r - 8, 4 * r - 8), fill=255); cut.putalpha(M.resize(cut.size, Image.LANCZOS))
cut.resize((800, 800), Image.LANCZOS).save(J + "img/znak.webp", quality=88, method=6); cut.resize((192, 192), Image.LANCZOS).save(J + "img/icon.png")
with PW() as p:
    b = p.chromium.launch(args=["--no-sandbox"])
    for l in ("uk", "en"):
        c = b.new_context(viewport={"width": 560, "height": 969}); c.route("**/fonts.g*", lambda r: r.abort()); g = c.new_page()
        g.goto(f"http://127.0.0.1:8123/{J}?lang={l}", wait_until="domcontentloaded"); g.wait_for_timeout(2500)
        g.add_style_tag(content="html,body,.slot,.cv{background:none!important;box-shadow:none!important}.cv video,.odd::before,header{display:none!important}")
        r = g.evaluate("(()=>{const r=document.querySelector('.slot.r').getBoundingClientRect();return[r.x,r.y,r.width,r.height]})()"); print(l, r)
        Image.open(io.BytesIO(g.screenshot(omit_background=True, clip=dict(x=r[0], y=r[1], width=r[2], height=r[3])))).resize((552, 920)).save(f"/tmp/ov-{l}.png"); c.close()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", J + "img/clock.mp4", "-i", f"/tmp/ov-{l}.png", "-filter_complex", "[0]scale=552:-2,crop=552:920:0:(ih-920)*.54[a];[a][1]overlay=0:0", "-an", "-r", "20", "-c:v", "libx264", "-crf", "30", "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{C}chas-{l}.mp4"], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{C}chas-{l}.mp4", "-frames:v", "1", f"/tmp/fr-{l}.png"], check=True)
        Image.open(f"/tmp/fr-{l}.png").save(f"{C}chas-{l}.webp", quality=86, method=6)
    b.close()
W, H = 1200, 630; bg = Image.open(J + "img/clock.jpg").convert("RGB").resize((1200, 2133)).crop((0, 0, 1200, 630)).filter(ImageFilter.GaussianBlur(5)); bg = Image.blend(bg, Image.new("RGB", (W, H), (38, 8, 54)), .6)
cv = Image.open("/tmp/fr-uk.png").convert("RGB").resize((354, 590)); sh = Image.new("L", (W, H), 0); sh.paste(190, (80, 32, 442, 618)); bg.paste((12, 0, 20), (0, 0), sh.filter(ImageFilter.GaussianBlur(16))); bg.paste(cv, (74, 20))
m = Image.open(J + "img/lytyi-uk.webp"); m = m.resize((640, round(640 * m.height / m.width)), Image.LANCZOS); bg.paste(m, (496, (H - m.height) // 2), m); bg.save(J + "img/preview.jpg", quality=88)
