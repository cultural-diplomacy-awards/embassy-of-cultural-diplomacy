"""Лита назва рубрики «Подіум» -> rytm/img/podium-{uk,en,fr}.webp:  python3 tools/rytm/podium.py (літери — tools/grandy-zhurnal/nazva.py)"""
import re, os, sys, io, subprocess, tempfile, numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, R + "/tools")
import lyti_litery as T
src = open(R + "/tools/grandy-zhurnal/nazva.py", encoding="utf-8").read().split("for l, (a, b) in")[0]
exec(src.replace("os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))", "R"))
V = "V3H36L58 66L77 3H66V0H96V3H85L55 102H51L11 3H0Z"
TIGHT |= {"WA", "AY"}; G["W"] = [132, "M0 0H46" + V + "M54 0H100V3H90L112 66L131 3H120V0H150V3H139L109 102H105L65 3H54Z"]
for l, w in {"uk": "ПОДІУМ", "en": "THE RUNWAY", "fr": "LE PODIUM"}.items():
    s, x = line(w); H = 122 if "Д" in w else 104
    f = tempfile.mktemp(".svg"); open(f, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -3 {x+8:.0f} {H+3}">{s}</svg>')
    W, p = 1000, 10 * T.SS; q = W * T.SS - 2 * p
    m = np.asarray(Image.open(io.BytesIO(subprocess.run(["rsvg-convert", "-w", str(q), f], capture_output=True, check=True).stdout)))[..., 3].astype(np.float32) / 255
    e = 100 / (x + 8) * q / .73; A = np.zeros((m.shape[0] + p + int(.2 * e), W * T.SS), np.float32); A[p:p + m.shape[0], p:p + q] = m[:, :q]
    im = Image.fromarray(T.cast(A, e)); im.save(f"{R}/rytm/img/podium-{l}.webp", quality=88, method=6, alpha_quality=92); print(l, im.size)
