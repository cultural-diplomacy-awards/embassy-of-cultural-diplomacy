"""Знак, іконка, живі обкладинки бібліотеки (embassy/zhurnaly/covers/salon-*) і картка посилання журналу «СВІТСЬКИЙ САЛОН».
З кореня, при запущеному  python3 -m http.server 8123:  python3 tools/svitskyi-salon/obkladynky.py"""
import subprocess, io
from PIL import Image, ImageDraw, ImageFilter
from playwright.sync_api import sync_playwright as PW
J = "svitskyi-salon/"; C = "embassy/zhurnaly/covers/"
# знак: люстра в золотому медальйоні
import math
m = Image.open(J + "img/lustra.jpg").convert("RGB"); W, H = m.size
x, y, r = W * .5, H * .44, int(W * .47); S = 1600
cut = m.crop((int(x - r), int(y - r), int(x + r), int(y + r))).resize((S, S), Image.LANCZOS); M = Image.new("L", (S, S), 0); ImageDraw.Draw(M).ellipse((90, 90, S - 90, S - 90), fill=255)
z = Image.new("RGBA", (S, S)); d = ImageDraw.Draw(z)
for i in range(90):  # литий обідок
    k = math.sin(i / 89 * math.pi); q = .55 + .45 * math.sin(i / 89 * 9); d.ellipse((6 + i, 6 + i, S - 6 - i, S - 6 - i), fill=(int(120 + 135 * k * q), int(66 + 150 * k * q), int(14 + 96 * k * q), 255))
z.paste(cut, (0, 0), M); d = ImageDraw.Draw(z)
for i in range(60):
    a = i / 60 * 2 * math.pi; X, Y, R = S / 2 + (S / 2 - 50) * math.cos(a), S / 2 + (S / 2 - 50) * math.sin(a), 17; d.ellipse((X - R, Y - R, X + R, Y + R), fill=(150, 88, 18, 255)); d.ellipse((X - R + 4, Y - R + 2, X + R - 5, Y + R - 7), fill=(255, 238, 188, 255))
z.resize((800, 800), Image.LANCZOS).save(J + "img/znak.webp", quality=90, method=6); z.resize((192, 192), Image.LANCZOS).save(J + "img/icon.png")
with PW() as p:
    b = p.chromium.launch(args=["--no-sandbox"])
    for l in ("uk", "en"):
        c = b.new_context(viewport={"width": 560, "height": 969}); c.route("**/fonts.g*", lambda r: r.abort()); g = c.new_page()
        g.goto(f"http://127.0.0.1:8123/{J}?lang={l}", wait_until="domcontentloaded"); g.wait_for_timeout(2500)
        g.add_style_tag(content="html,body,.slot,.cv{background:none!important;box-shadow:none!important}.cv video,.odd::before,header{display:none!important}")
        r = g.evaluate("(()=>{const r=document.querySelector('.slot.r').getBoundingClientRect();return[r.x,r.y,r.width,r.height]})()"); print(l, r)
        Image.open(io.BytesIO(g.screenshot(omit_background=True, clip=dict(x=r[0], y=r[1], width=r[2], height=r[3])))).resize((552, 920)).save(f"/tmp/ov-{l}.png"); c.close()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", J + "img/lustra.mp4", "-i", f"/tmp/ov-{l}.png", "-filter_complex", "[0]scale=552:-2,crop=552:920:0:(ih-920)*.5[a];[a][1]overlay=0:0", "-an", "-r", "20", "-c:v", "libx264", "-crf", "30", "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{C}salon-{l}.mp4"], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{C}salon-{l}.mp4", "-frames:v", "1", f"/tmp/fr-{l}.png"], check=True)
        Image.open(f"/tmp/fr-{l}.png").save(f"{C}salon-{l}.webp", quality=86, method=6)
    b.close()
W, H = 1200, 630; bg = Image.open(J + "img/lustra.jpg").convert("RGB").resize((1200, 2133)).crop((0, 0, 1200, 630)).filter(ImageFilter.GaussianBlur(5)); bg = Image.blend(bg, Image.new("RGB", (W, H), (4, 40, 28)), .6)
cv = Image.open("/tmp/fr-uk.png").convert("RGB").resize((354, 590)); sh = Image.new("L", (W, H), 0); sh.paste(190, (80, 32, 442, 618)); bg.paste((0, 14, 8), (0, 0), sh.filter(ImageFilter.GaussianBlur(16))); bg.paste(cv, (74, 20))
m = Image.open(J + "img/lytyi-uk.webp"); m = m.resize((640, round(640 * m.height / m.width)), Image.LANCZOS); bg.paste(m, (496, (H - m.height) // 2), m); bg.save(J + "img/preview.jpg", quality=88)
