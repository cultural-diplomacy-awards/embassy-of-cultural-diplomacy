"""Лита золота назва журналу «МИТЦІ УКРАЇНИ» -> mytsi-ukrainy/img/lytyi-{uk,en}.webp:  python3 tools/mytsi-ukrainy/nazva.py"""
import os, sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, R + "/tools")
import lyti_litery as T
def row(t, w):
    """рядок шириною w (у великих пікселях)"""
    f = ImageFont.truetype(T.DJ, 400); K = {"СА": -4, "АЛ": -4, "ТС": -4, "LO": -14, "ET": 0, "TY": -10}; x = 0; P = []
    for i, c in enumerate(t): P.append(x); x += 150 if c == " " else f.getlength(c) + 14 + K.get(t[i:i + 2], 0)
    im = Image.new("L", (int(x) + 80, 600)); d = ImageDraw.Draw(im)
    for c, q in zip(t, P): d.text((q + 20, 450), c, font=f, fill=255, anchor="ls")
    im = im.crop(im.getbbox()); k = w / im.width; return im.resize((w, int(im.height * k)), Image.LANCZOS), 400 * k
W = 1240
for l, L in {"uk": [("МИТЦІ", .74), ("УКРАЇНИ", 1)], "en": [("ARTISTS", 1), ("OF UKRAINE", .96)]}.items():
    out = []
    for t, q in L:
        m, e = row(t, int((W * q - 20) * T.SS)); e *= .8; p = 10 * T.SS
        A = np.zeros((m.height + p + int(.24 * e), W * T.SS), np.float32); x = (A.shape[1] - m.width) // 2
        a = np.asarray(m).astype(np.float32) / 255; A[p:p + m.height, x:x + m.width] = cv2.GaussianBlur(a, (0, 0), .8); out.append(T.cast(A, e))
    a, b = out; g = int(b.shape[0] * .0 - 14); I = Image.new("RGBA", (W, a.shape[0] + b.shape[0] + g)); I.alpha_composite(Image.fromarray(a)); I.alpha_composite(Image.fromarray(b), (0, a.shape[0] + g))
    I = I.crop((0, 0, W, I.getbbox()[3])); I.save(f"{R}/mytsi-ukrainy/img/lytyi-{l}.webp", quality=88, method=6, alpha_quality=92); print(l, I.size)
