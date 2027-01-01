"""Знімає тривимірні картини журналу «СВІТСЬКИЙ САЛОН» (stseny.html) у відео без ривка -> svitskyi-salon/img/<назва>.mp4 і перший кадр .jpg
З кореня:  python3 -m http.server 8123 &   python3 tools/svitskyi-salon/kadry.py lustra 1080 1920 10 24      (або: kadry.py test <сцена> — один кадр)"""
import sys, base64, subprocess, time, numpy as np, cv2
from playwright.sync_api import sync_playwright as PW
s, w, h, sec, fps = (sys.argv[1:] + [720, 1280, 10, 24])[:5] if len(sys.argv) > 2 and sys.argv[1] != "test" else (sys.argv[-1], 720, 1280, 10, 24)
w, h, sec, fps = int(w), int(h), float(sec), int(fps); test = sys.argv[1] == "test"
def post(j, F=()):
    a = cv2.imdecode(np.frombuffer(base64.b64decode(j.split(",")[1]), np.uint8), 1).astype(np.float32) / 255
    b = np.clip(a - .72, 0, 1) * 2.2; k = cv2.resize(b, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    g = sum(cv2.GaussianBlur(k, (0, 0), r * w / 720) * c for r, c in ((2, .35), (7, .3), (20, .3)))
    a = 1 - (1 - a) * (1 - np.clip(cv2.resize(g, (w, h), interpolation=cv2.INTER_LINEAR), 0, .9))
    # спалахи діамантів: тонкі чотирикутні зорі
    for x, y, k in F:
        if k < .02 or not (0 < x < 1 and 0 < y < 1): continue
        r = int(.085 * w * (.4 + .6 * k)); cx, cy = int(x * w), int(y * h); X0, X1, Y0, Y1 = max(0, cx - r), min(w, cx + r), max(0, cy - r), min(h, cy + r)
        yy, xx = np.mgrid[Y0:Y1, X0:X1]; u, v = np.abs(xx - x * w) / r, np.abs(yy - y * h) / r; d = np.hypot(u, v)
        z = np.clip(np.exp(-v * 60 - u * 4.5) + np.exp(-u * 60 - v * 4.5) + .9 * np.exp(-(d * 11) ** 2) + .25 * np.exp(-d * 7), 0, 1) * k * np.clip(1.15 - d, 0, 1)
        a[Y0:Y1, X0:X1] = 1 - (1 - a[Y0:Y1, X0:X1]) * (1 - z[..., None] * np.array([.86, .96, 1]))
    return (np.clip(a, 0, 1) * 255).astype(np.uint8)
with PW() as p:
    b = p.chromium.launch(args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    g = b.new_page(viewport=dict(width=800, height=800)); g.on("console", lambda m: print(m.text[:600]) if m.type == "error" else None); g.on("pageerror", lambda e: print("ERR", e))
    g.goto(f"http://127.0.0.1:8123/tools/svitskyi-salon/stseny.html?s={s}&w={w}&h={h}"); g.wait_for_function("window.ok", timeout=60000); print("three", g.title())
    if test:
        t = time.time(); cv2.imwrite(f"/tmp/w/t-{s}.jpg", post(g.evaluate("fr(.03)"), g.evaluate("window.fl?fl(.03):[]"))); print(s, time.time() - t); t = time.time(); g.evaluate("fr(.3)"); print("кадр", time.time() - t)
    else:
        n = int(sec * fps); o = f"svitskyi-salon/img/{s}"; crf = sys.argv[6] if len(sys.argv) > 6 else "25"
        f = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", crf, "-pix_fmt", "yuv420p", "-movflags", "+faststart", o + ".mp4"], stdin=subprocess.PIPE)
        for i in range(n):
            a = post(g.evaluate(f"fr({i / n})"), g.evaluate(f"window.fl?fl({i / n}):[]")); f.stdin.write(a.tobytes())
            if i == 0: cv2.imwrite(o + ".jpg", a, [1, 88])
        f.stdin.close(); f.wait(); print(s, "готово")
    b.close()
