"""Лита золота назва журналу «Гранди Одеси» -> zhurnal-grandy-odesy/img/lytyi-{uk,en,fr}.webp:  python3 tools/grandy-zhurnal/nazva.py
Літери ті самі, що в «Культурній дипломатії» (logo.js); відлив — tools/lyti_litery.py."""
import re, os, subprocess, tempfile
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
JS = open(R + "/kulturna-dyplomatiia/logo.js", encoding="utf-8").read().split("const W=")[0] + "return G})();console.log(JSON.stringify(KDLOGO))"
import json
G = json.loads(subprocess.run(["node", "-e", JS.replace("window.KDLOGO", "var KDLOGO")], capture_output=True, text=True, check=True).stdout)
r = lambda x, y, w, h: f"M{x} {y}h{w}v{h}h{-w}z"
st = lambda x: r(x - 6, 0, 36, 4.5) + r(x - 6, 95.5, 36, 4.5) + r(x, 0, 24, 100)
G["С"] = G["C"]; G["Е"] = G["E"]
G["G"] = [94, G["C"][1].replace("C67 102 81 90 86 68H83.300C78 88 68 98.500 54 98.500", "C62 102 74 97 82 90V58H92V55H50V58H60V88C58 95 57 98.500 54 98.500")]
G["F"] = [70, st(4) + "M28 0H72V29H69.500C67 13 58 4.500 44 3.500H28ZM28 47.500H36C44 47 48 42 49.500 33H52V66H49.500C48 56 44 51.500 36 51H28Z"]
G["N"] = [100, r(0, 0, 30, 4.5) + r(-2, 95.5, 32, 4.5) + r(11, 0, 7, 100) + r(66, 0, 30, 4.5) + r(78, 0, 7, 100) + "M4 0H34L85 82V100H77L11 0Z"]
G["L"] = [74, st(4) + "M28 100H74V66H71.500C68 86 57 95.500 45 96.500H28Z"]
G["’"] = [26, "M4 0H24V16C24 28 18 36 8 40L6 37C12 33 14 28 14 22H4Z"]
TIGHT = {"РА", "АТ", "RA", "ГР", "’O", "DA", "SA"}
def line(w):
    x, s, p = 4, "", ""
    for c in w:
        if c == " ": x += 34; p = ""; continue
        if p: x += 4 if p + c in TIGHT else 12
        w_, d = G[c]
        s += f'<path fill-rule="{"evenodd" if c in "OОAАД" else "nonzero"}" transform="translate({x:.1f} 0)" d="{d}"/>'; x += w_; p = c
    return s, x + 2
for l, (a, b) in {"uk": ("ГРАНДИ", "ОДЕСИ"), "en": ("GRANDEES", "OF ODESA"), "fr": ("GRANDS", "D’ODESA")}.items():
    (s1, w1), (s2, w2) = line(a), line(b); k1, k2 = 1000 / w1, 1000 / w2; y2 = 100 * k1 + (30 * k1 if "Д" in a else 22 * k1); tail = 17 * k2 if "Д" in b else 0
    H = y2 + 100 * k2 + tail + 4
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 1012 {H + 6:.0f}"><g transform="scale({k1:.4f})">{s1}</g><g transform="translate(0 {y2:.1f}) scale({k2:.4f})">{s2}</g></svg>'
    f = tempfile.mktemp(".svg"); open(f, "w").write(svg)
    # e в cast() рахується від висоти всього логотипа; тут два рядки, тож глибина ділиться навпіл
    import sys; sys.path.insert(0, R + "/tools"); import lyti_litery as T, numpy as np, io
    from PIL import Image
    W, p = 1240, 10 * T.SS; w = W * T.SS - 2 * p
    m = np.asarray(Image.open(io.BytesIO(subprocess.run(["rsvg-convert", "-w", str(w), f], capture_output=True, check=True).stdout)))[..., 3].astype(np.float32) / 255
    e = 100 * k1 / 1000 * w / .73; A = np.zeros((m.shape[0] + p + int(.2 * e), W * T.SS), np.float32); A[p:p + m.shape[0], p:p + w] = m[:, :w]
    im = Image.fromarray(T.cast(A, e)); im.save(f"{R}/zhurnal-grandy-odesy/img/lytyi-{l}.webp", quality=88, method=6, alpha_quality=92); print(l, im.size)
