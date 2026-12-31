"""Живі обкладинки журналу «Гранди Одеси» для бібліотеки (embassy/zhurnaly/covers/grandy-*) і картка посилання img/preview.jpg.
З кореня, при запущеному  python3 -m http.server 8123:  python3 tools/grandy-zhurnal/obkladynky.py"""
import subprocess, io
from PIL import Image
from playwright.sync_api import sync_playwright as PW
J = "zhurnal-grandy-odesy/"; C = "embassy/zhurnaly/covers/"
with PW() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for l in ("uk", "en"):
        c = b.new_context(viewport={"width": 560, "height": 969}); c.route("**/fonts.g*", lambda r: r.abort()); g = c.new_page()
        g.goto(f"http://127.0.0.1:8123/{J}?lang={l}", wait_until="domcontentloaded"); g.wait_for_timeout(2500)
        g.add_style_tag(content="html,body,.slot,.cv{background:none!important;box-shadow:none!important}.cv video,.cv .gl,.odd::before,header{display:none!important}")
        r = g.evaluate("(()=>{const r=document.querySelector('.slot.r').getBoundingClientRect();return[r.x,r.y,r.width,r.height]})()"); print(l, r)
        Image.open(io.BytesIO(g.screenshot(omit_background=True, clip=dict(x=r[0], y=r[1], width=r[2], height=r[3])))).resize((552, 920)).save(f"/tmp/ov-{l}.png"); c.close()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", J + "img/cover.mp4", "-i", f"/tmp/ov-{l}.png", "-filter_complex", "[0]scale=552:-2,crop=552:920[a];[a][1]overlay=0:0", "-an", "-r", "20", "-c:v", "libx264", "-crf", "30", "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{C}grandy-{l}.mp4"], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{C}grandy-{l}.mp4", "-frames:v", "1", f"/tmp/fr-{l}.png"], check=True)
        Image.open(f"/tmp/fr-{l}.png").save(f"{C}grandy-{l}.webp", quality=86, method=6)
    b.close()
from PIL import ImageFilter
W, H = 1200, 630; bg = Image.open(J + "img/stair.jpg").convert("RGB").resize((1200, 675)).crop((0, 20, 1200, 650)).filter(ImageFilter.GaussianBlur(3)); bg = Image.blend(bg, Image.new("RGB", (W, H), (3, 28, 42)), .55)
cv = Image.open("/tmp/fr-uk.png").convert("RGB").resize((354, 590)); sh = Image.new("L", (W, H), 0); sh.paste(190, (80, 32, 442, 618)); bg.paste((0, 6, 12), (0, 0), sh.filter(ImageFilter.GaussianBlur(16))); bg.paste(cv, (74, 20))
m = Image.open(J + "img/lytyi-uk.webp"); m = m.resize((660, round(660 * m.height / m.width)), Image.LANCZOS); bg.paste(m, (486, (H - m.height) // 2), m); bg.save(J + "img/preview.jpg", quality=88)
