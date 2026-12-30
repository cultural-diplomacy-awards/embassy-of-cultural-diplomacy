"""Литі золоті літери для назв сайтів -> assets/lyti/{cyr,lat,cjk}.webp і карта в assets/lyti/karta.js.
Вигляд — як у назві «Велич Жінки України»: опуклий золотий верх, темніший бік донизу, м'яка тінь.
Нова літера: дописати в SETS і запустити  python3 tools/lyti_litery.py  (потрібні шрифти DejaVu Serif, Noto Serif CJK)."""
import json, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
EM, SS, TRACK, PAD = 150, 2, .055, 10
DJ = "/usr/share/fonts/truetype/dejavu/DejaVuSerifCondensed-Bold.ttf"
CJ = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc"
PUN = "«»“”„’'-–·().&"
SETS = {"cyr": ("АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯЁЪЫЭ" + PUN, DJ, 1),
        "lat": ("ABCDEFGHIJKLMNOPQRSTUVWXYZÀÂÄÇÉÈÊËÎÏÔÖÙÛÜŒẞ", DJ, 1),
        "num": ("0123456789,:;!?/…—№%+*#@$€&\"‘‹›•", DJ, 1),
        "lat2": ("ĄĆĘŁŃÓŚŹŻČĎĚŇŘŠŤŮŽÁÍÚÝĽĹŔŐŰĂȘȚŞŢÃÕÆØÅÑÌÒĢĶĻŅĀĒĪŪĖĮŲĐĞİÞÐŐ¿¡ĊĠĦĬŎŬ", DJ, 1),
        "gre": ("ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩΪΫ", DJ, 1),
        "cjk": ("国際賞文化外交「」", CJ, .8)}
TOP, DEPTH, H = 1.02, .125, 1.46            # базова лінія, глибина відливу, висота клітинки (в em)
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets/lyti")

def ramp(t, stops):
    xs = [s[0] for s in stops]
    return np.stack([np.interp(t, xs, [s[1][i] for s in stops]) for i in range(3)], -1)

def cast(a, e):
    """маска літери (float 0..1, розмір уже з полями) -> RGBA литого золота, зменшена у SS разів"""
    # опуклість: фаска по краю
    h, w = a.shape
    d = cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5)
    B = .05 * e
    z = np.sqrt(np.clip(1 - (1 - np.clip(d / B, 0, 1)) ** 2, 0, 1)) * B * .8
    z = cv2.GaussianBlur(z, (0, 0), 1.6 * SS)
    gx, gy = cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=3) / 8
    n = 1 / np.sqrt(gx ** 2 + gy ** 2 + 1)
    L = np.array([-.42, -.72, .62]); L /= np.linalg.norm(L)
    s = (-gx * L[0] - gy * L[1] + L[2]) * n
    yy = np.arange(h, dtype=np.float32)[:, None] / e
    t = np.clip(s + .05 * np.sin((yy - 1.02) * 9), 0, 1)
    top = ramp(t, [(0, (118, 58, 8)), (.3, (176, 104, 20)), (.55, (234, 168, 56)), (.68, (248, 198, 88)), (.82, (255, 226, 138)), (1, (255, 250, 220))])
    rgb = np.zeros((h, w, 3), np.float32); al = np.zeros((h, w), np.float32)
    D = int(DEPTH * e)
    # тінь
    sh = np.roll(a, int(D * 1.1), 0); sh = cv2.GaussianBlur(sh, (0, 0), .028 * e) * .6; al = sh.copy(); rgb[:] = (18, 6, 2); rgb *= 1
    # бік відливу: знизу темніше
    col = ramp(np.linspace(1, 0, D + 1), [(0, (196, 122, 26)), (.18, (142, 78, 12)), (.6, (104, 50, 8)), (1, (70, 28, 4))])
    for i in range(D, 0, -1):
        m = np.zeros_like(a); m[i:] = a[:-i]
        rgb = rgb * (1 - m[..., None]) + col[D - i] * m[..., None]; al = al + m * (1 - al)
    rgb = rgb * (1 - a[..., None]) + top * a[..., None]; al = a + al * (1 - a)
    # згладжене зменшення з домноженою прозорістю
    q = np.dstack([rgb * al[..., None], al * 255])
    q = cv2.resize(q, (w // SS, h // SS), interpolation=cv2.INTER_AREA)
    A = q[..., 3:] / 255; q[..., :3] = np.where(A > .003, q[..., :3] / np.maximum(A, .003), 0)
    return np.clip(q, 0, 255).astype(np.uint8)

def glyph(c, font, k):
    e = EM * SS
    f = ImageFont.truetype(font, int(e * k), index=0)
    x0, y0, x1, y1 = f.getbbox(c, anchor="ls"); adv = f.getlength(c)
    p = PAD * SS; w = int(x1 - x0 + 2 * p); h = int(H * e)
    im = Image.new("L", (w, h)); by = int(TOP * e) - (int(.1 * e) if font == CJ else 0)
    ImageDraw.Draw(im).text((p - x0, by), c, font=f, fill=255, anchor="ls")
    a = np.asarray(im).astype(np.float32) / 255
    if font == DJ: a = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), (0, 0), .8)
    return cast(a, e), (p - x0) / SS, adv / e + TRACK

def main():
    os.makedirs(OUT, exist_ok=True); M = {}
    import sys
    only = sys.argv[2:] if sys.argv[1:2] == ["only"] else None      # only gre — додати аркуш, не чіпаючи інших
    if only: M = json.loads(open(f"{OUT}/karta.js", encoding="utf-8").read()[len("window.LYTI="):].rstrip().rstrip(";"))["g"]
    for name, (chars, font, k) in SETS.items():
        if only and name not in only: continue
        G = [(c, *glyph(c, font, k)) for c in chars]; W = 1800; x = y = 0; hh = int(H * EM); pos = []
        for c, g, ox, adv in G:
            if x + g.shape[1] > W: x = 0; y += hh
            pos.append((c, g, x, y, ox, adv)); x += g.shape[1]
        at = np.zeros((y + hh, W, 4), np.uint8)
        for c, g, x, y, ox, adv in pos:
            at[y:y + g.shape[0], x:x + g.shape[1]] = g
            M[c] = [name, x, y, g.shape[1], round(ox, 1), round(adv, 3)]
        Image.fromarray(at).save(f"{OUT}/{name}.webp", quality=88, method=6, alpha_quality=92)
        print(name, at.shape, os.path.getsize(f"{OUT}/{name}.webp"))
    open(f"{OUT}/karta.js", "w", encoding="utf-8").write("window.LYTI=" + json.dumps({"em": EM, "h": int(H * EM), "top": TOP, "d": DEPTH, "g": M}, ensure_ascii=False, separators=(",", ":")) + ";\n")

def logo(svg, out, W=1240):
    """логотип журналу (SVG з чорними літерами) -> литий webp: python3 tools/lyti_litery.py logo вхід.svg вихід.webp"""
    import subprocess, io
    p = 10 * SS; w = W * SS - 2 * p
    im = Image.open(io.BytesIO(subprocess.run(["rsvg-convert", "-w", str(w), svg], capture_output=True, check=True).stdout))
    m = np.asarray(im)[..., 3].astype(np.float32) / 255; e = m.shape[0] / .73
    a = np.zeros((m.shape[0] + p + int(.2 * e), W * SS), np.float32); a[p:p + m.shape[0], p:p + w] = m[:, :w]
    Image.fromarray(cast(a, e)).save(out, quality=88, method=6, alpha_quality=92)

if __name__ == "__main__":
    import sys
    logo(*sys.argv[2:4]) if sys.argv[1:2] == ["logo"] else main()
