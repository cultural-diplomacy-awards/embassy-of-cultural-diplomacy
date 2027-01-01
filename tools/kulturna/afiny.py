"""Жива «Афінська школа» для с. 2 журналу «Культурна дипломатія»: рухомі Платон і Арістотель (джерело tools/kulturna/ath-src.mp4)
вписані у велику картину img/athens.jpg. Беруться кадри 16–116: раніше рука прозора (стара склейка), далі в Платона проступає друга рука.
python3 tools/kulturna/afiny.py (з кореня сховища)"""
import subprocess, cv2, numpy as np
D = "kulturna-dyplomatiia/img/"; X, Y, S, W, H = 145, 240, 1.583, 1076, 1820
c = cv2.VideoCapture("tools/kulturna/ath-src.mp4"); F = []
while len(F) < 118:
    ok, f = c.read()
    if not ok: break
    F.append(f)
A = cv2.imread(D + "athens.jpg")
BG = cv2.warpAffine(A, np.float64([[S, 0, -X*S], [0, S, -Y*S]]), (W, H), flags=cv2.INTER_CUBIC).astype(np.float32)
M = np.float64([[.6316*S, 0, (274.786-X)*S], [0, .6322*S, (672.508-Y)*S]])
m = np.zeros((720, 720), np.float32); m[40:-40, 40:-40] = 1
m = cv2.warpAffine(cv2.GaussianBlur(m, (0, 0), 14), M, (W, H))[..., None]
def warp(f): return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC).astype(np.float32)
# вирівняти тон відео з картиною
w0 = warp(F[0]); k = m[..., 0] > .99; d = BG[k].mean(0) - w0[k].mean(0); print("тон", d)
L0, L = 16, 100; N = round(L*2.3)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "22", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", D + "athens.mp4"], stdin=subprocess.PIPE)
for i in range(N):
    q = L0 + L*(.5 - .5*np.cos(2*np.pi*i/N + .35)); a = int(q); t = q - a
    f = cv2.addWeighted(F[a], 1-t, F[a+1], t, 0)
    o = np.clip(BG*(1-m) + (warp(f)+d)*m, 0, 255).astype(np.uint8)
    if i == 0: cv2.imwrite(D + "athens-live.jpg", o, [1, 88])
    p.stdin.write(o.tobytes())
p.stdin.close(); p.wait()
