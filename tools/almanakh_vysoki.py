"""Обкладинки альманахів у високому форматі, як у журналів (460:767 ≈ 552:920).
Медаль, написи й кутики рамки лишаються без спотворень: росте лише синє поле між ними.
Запуск з кореня:  python3 tools/almanakh_vysoki.py <вхід 460×651 або 690×977> <вихід.webp> [висота/ширина]
Уже високу обкладинку скрипт не чіпає."""
import sys, numpy as np
from PIL import Image

def gaps(a, x0, x1):
    """Рядки, де у смузі x0..x1 немає ні написів, ні малюнка."""
    H, W = a.shape[:2]
    g = a[:, int(W*x0):int(W*x1)].astype(float).mean(2)
    k = max(3, W//40)
    d = np.abs(g[:, k:] - g[:, :-k])
    return np.percentile(d, 99, axis=1)

def remap(a, w, H2):
    """w — вага рядків (0 = не розтягувати); повертає смугу висотою H2."""
    H = len(w); w = w*(H2-H)/w.sum() + 1
    pos = np.concatenate([[0], np.cumsum(w)])
    y = np.interp(np.arange(H2)+.5, pos, np.arange(H+1)) - .5
    y = np.clip(y, 0, H-1); i = np.minimum(y.astype(int), H-2); f = (y-i)[:, None, None]
    return a[i]*(1-f) + a[i+1]*f

def erode(m, n):
    m = m.copy(); q = m.copy()
    for s in range(1, n+1): q[s:] &= m[:-s]; q[:-s] &= m[s:]
    return q

def smooth(w, n):
    return np.convolve(np.pad(w, n, 'edge'), np.ones(2*n+1)/(2*n+1), 'valid')

def tall(src, out, k=767/460):
    im = Image.open(src).convert('RGB'); W, H = im.size
    if H/W > 1.55: return print('вже високий', src)
    a = np.asarray(im).astype(float); H2 = round(W*k); s = W/460
    d = gaps(a, .16, .92); thr = 26
    ok = erode(d < thr, round(3*s)); e = round(56*s); ok[:e] = ok[-e:] = False
    w = smooth(ok.astype(float), round(2*s))*ok
    res = remap(a, w, H2)
    L = round(W*.0695)                                   # корінець: ребра не товщають
    dl = a[:, 4:L-4].mean((1, 2)); base = np.median(dl)
    rib = np.abs(dl-base) > 12
    if rib[H//8:-H//8].sum() > 8 and rib.mean() < .4:   # без корінця — нічого не робити
        okl = erode(~rib, round(3*s)); okl[:4] = okl[-4:] = False
        res[:, :L] = remap(a[:, :L], smooth(okl.astype(float), 2)*okl, H2)
    Image.fromarray(np.clip(res+.5, 0, 255).astype('uint8')).save(out, quality=92, method=6)
    print(out, (W, H), '->', (W, H2), 'поле', int(ok.sum()), 'x%.2f' % (1+(H2-H)/w.sum()))

if __name__ == '__main__':
    tall(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 767/460)
