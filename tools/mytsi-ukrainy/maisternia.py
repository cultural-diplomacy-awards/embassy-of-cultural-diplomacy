"""Оживлює кадр maisternia.jpg: дихає вогник свічки, клубочиться золоте сяйво, здіймається пил -> mytsi-ukrainy/img/maisternia.mp4 (коло 8 с)"""
import cv2, numpy as np, subprocess
J = "mytsi-ukrainy/img/maisternia"; A = cv2.imread("zlatotvir/img/maisternia.jpg").astype(np.float32); A = cv2.resize(A, (720, int(720 * A.shape[0] / A.shape[1]) // 2 * 2)); h, w = A.shape[:2]
yy, xx = np.mgrid[:h, :w].astype(np.float32); hsv = cv2.cvtColor(A.astype(np.uint8), cv2.COLOR_BGR2HSV)
g = ((hsv[..., 0] > 8) & (hsv[..., 0] < 32) & (hsv[..., 2] > 120) & (yy < h * .52)).astype(np.float32); g = cv2.GaussianBlur(g, (0, 0), 9)
lum = cv2.GaussianBlur(A.max(2), (0, 0), 4); y, x = np.unravel_index(np.argmax(lum * (yy > h * .4) * (yy < h * .7)), lum.shape); print("свічка", x / w, y / h)
W = np.exp(-(((xx - x) / (w * .30)) ** 2 + ((yy - y) / (h * .2)) ** 2)); rng = np.random.default_rng(3); P = rng.random((90, 5)); n = 160; T = 2 * np.pi
f = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "20", "-i", "-", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "24", "-pix_fmt", "yuv420p", "-movflags", "+faststart", J + ".mp4"], stdin=subprocess.PIPE)
for i in range(n):
    t = i / n; dx = 7 * g * np.sin(T * (yy / h * 3.2 - 2 * t)); dy = 5 * g * np.cos(T * (xx / w * 2.6 + yy / h * 2 - 2 * t))
    o = cv2.remap(A, xx + dx, yy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    k = .10 * np.sin(T * 5 * t) + .07 * np.sin(T * 9 * t + 1); o *= 1 + (k * W + .16 * g * np.sin(T * 2 * t))[..., None]
    L = np.zeros((h, w), np.float32)
    for a, b, c, d, e in P:
        px, py = (a + .03 * np.sin(T * (t + d))) * w, ((b - t * (1 + int(e * 2))) % 1) * h * .8; s = .9 + 1.7 * c; q = (.5 + .5 * np.sin(T * (2 * t + d))) * np.sin(np.pi * py / h / .8)
        X0, Y0 = int(px) - 8, int(py) - 8
        if X0 < 0 or Y0 < 0 or X0 + 17 > w or Y0 + 17 > h: continue
        u, v = np.meshgrid(np.arange(17) - 8 - px % 1, np.arange(17) - 8 - py % 1); L[Y0:Y0 + 17, X0:X0 + 17] += q * np.exp(-(u * u + v * v) / (2 * s * s))
    o = o + L[..., None] * np.float32([95, 185, 255]); o = o.clip(0, 255).astype(np.uint8); f.stdin.write(o.tobytes())
    if i == 0: cv2.imwrite(J + ".jpg", o, [1, 88])
f.stdin.close(); f.wait()
