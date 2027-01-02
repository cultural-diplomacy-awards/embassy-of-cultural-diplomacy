"""Старовинний пісочний годинник (відео Романа, камера наїжджає) -> нерухомий кадр, де живуть пісок, свічка й пил; коло без ривка, без звуку.
python3 tools/chas-nastav/pisok.py відео.mp4  ->  chas-nastav/img/pisok.mp4|jpg і mytsi-ukrainy/img/pisok.mp4|jpg"""
import cv2, numpy as np, subprocess, sys, shutil
c = cv2.VideoCapture(sys.argv[1]); F = []
while True:
    k, f = c.read()
    if not k: break
    F.append(f)
B = F[0]; h, w = B.shape[:2]; G = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in F]; print(len(F), w, h)
def track(box):
    """рух ділянки box: матриця (кадр 0 -> кадр i)"""
    x0, y0, x1, y1 = box; m = np.zeros((h, w), np.uint8); m[y0:y1, x0:x1] = 255; M = np.eye(2, 3, dtype=np.float32); R = []
    for i, g in enumerate(G):
        if i:
            cc, M = cv2.findTransformECC(G[0], g, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-5), m, 5)
            if i % 60 == 0 or i == len(G) - 1: print(box, i, round(float(cc), 4), M.round(3).tolist())
        R.append(M.copy())
    return R
def soft(pts, s):
    m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [np.int32(pts)], 1); return cv2.GaussianBlur(m, (0, 0), s)[..., None]
X = lambda x: int(x * w / 300); Y = lambda y: int(y * h / 534)
glass = track((X(90), Y(135), X(215), Y(330))); cand = track((X(255), Y(140), X(290), Y(270)))
mg = soft([(X(143), Y(222)), (X(160), Y(222)), (X(166), Y(262)), (X(198), Y(296)), (X(190), Y(308)), (X(112), Y(308)), (X(104), Y(296)), (X(137), Y(262))], 7)
mc = soft([(X(262), Y(118)), (X(279), Y(118)), (X(279), Y(152)), (X(262), Y(152))], 5)
N0, FA = 200, 24; n = N0 - FA; rng = np.random.default_rng(5); P = rng.random((60, 5)); T = 2 * np.pi; yy, xx = np.mgrid[:h, :w].astype(np.float32)
W = np.exp(-(((xx - X(270)) / (w * .33)) ** 2 + ((yy - Y(135)) / (h * .17)) ** 2))
def warp(i, M): return cv2.warpAffine(F[i], M[i], (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
def loop(i, M):
    a = warp(i + 4, M)
    if i < FA: t = i / FA; t = t * t * (3 - 2 * t); a = a * t + warp(i + n + 4, M) * (1 - t)
    return a
o = "chas-nastav/img/pisok"
f = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "24", "-i", "-", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart", o + ".mp4"], stdin=subprocess.PIPE)
for i in range(n):
    t = i / n; A = B.astype(np.float32); A = A * (1 - mg) + loop(i, glass) * mg; A = A * (1 - mc) + loop(i, cand) * mc
    A *= 1 + ((.055 * np.sin(T * 7 * t) + .04 * np.sin(T * 11 * t + 1)) * W)[..., None]
    L = np.zeros((h, w), np.float32)
    for a, b, d, e, q in P:
        px = (.02 + .5 * a * a + .9 * (q > .7) * a * .5 + .02 * np.sin(T * (t + e))) * w; py = (.05 + .55 * ((b - t * (1 + int(q * 2))) % 1)) * h; v = ((b - t * (1 + int(q * 2))) % 1)
        s = .8 + 1.5 * d; k = .75 * np.sin(np.pi * v) * (.45 + .55 * np.sin(T * (2 * t + e))); X0, Y0 = int(px) - 8, int(py) - 8
        if k <= 0 or X0 < 0 or Y0 < 0 or X0 + 17 > w or Y0 + 17 > h: continue
        u, z = np.meshgrid(np.arange(17) - 8 - px % 1, np.arange(17) - 8 - py % 1); L[Y0:Y0 + 17, X0:X0 + 17] += k * np.exp(-(u * u + z * z) / (2 * s * s))
    A = (A + L[..., None] * np.float32([70, 165, 235])).clip(0, 255).astype(np.uint8); f.stdin.write(A.tobytes())
    if i == 0: cv2.imwrite(o + ".jpg", A, [1, 90])
f.stdin.close(); f.wait(); print("кадрів", n)
for e in ("mp4", "jpg"): shutil.copy(f"{o}.{e}", f"mytsi-ukrainy/img/pisok.{e}")
